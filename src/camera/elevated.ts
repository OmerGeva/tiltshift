import {toLocal} from '../camera'
import {pointerMesh} from '../gl/pointer/mesh'
import type {Engine,Batch} from '../gl/scene'
import {Mesh,norm,pack,UP} from '../mesh'
import {groundAt} from '../terrain'
import type {CityManifest,Vec3} from '../types'
import {RouteCamera} from './route'

// Both the paint and the vehicle share the landmark's depth buffer. Use one
// datum for the entire span, independent of the terrain under its piers.
export class ElevatedRoute {
  readonly trip:RouteCamera
  private line?:Batch
  private arrow?:Batch
  private segment=-1
  private position=0
  private base=0
  private points:Vec3[]=[]
  constructor(private landmark:string,private path:Vec3[]){
    this.trip=new RouteCamera(path)
    for(let i=1;i<path.length;i++)if(this.trip.distanceAt(i)<=this.trip.distanceAt(i-1))
      throw RangeError('Expected distinct deck points')
  }
  update(metres:number){
    this.position=metres
  }
  elevation(metres:number,city?:CityManifest){
    let i=1
    while(i<this.path.length-1&&this.trip.distanceAt(i)<metres)i++
    const start=this.trip.distanceAt(i-1)
    const t=(metres-start)/(this.trip.distanceAt(i)-start)
    const height=this.path[i-1][2]*(1-t)+this.path[i][2]*t
    if(!city||!this.line)return height
    const [x,y]=toLocal(city,this.trip.pointAt(metres))
    return this.base+height-groundAt(city.relief,x,y)
  }
  release(){
    this.line?.destroy()
    this.arrow?.destroy()
    this.line=this.arrow=undefined
  }
  draw(engine:Engine,city:CityManifest,batches:Batch[]){
    if(!this.line){
      const model=city.landmarks.find(p=>p.id===this.landmark)
      if(!model)return
      const [x,y,z]=model.position
      this.base=z+groundAt(city.relief,x,y)
      this.points=this.path.map(([lng,lat,h])=>[...toLocal(city,[lng,lat]),this.base+h])
      const mesh=new Mesh()
      // A 1.25 m stripe with a narrow white edge on either side.
      let prev:number[]=[]
      for(let i=0;i<this.points.length;i++){
        const [x,y,z]=this.points[i]
        const a=this.points[Math.max(0,i-1)],b=this.points[Math.min(i+1,this.points.length-1)]
        const dx=b[0]-a[0],dy=b[1]-a[1],length=Math.hypot(dx,dy)||1
        const row:number[]=[]
        for(const [left,right,paint] of [[-.79,-.625,pack(69,231,246,255)],[-.625,.625,pack(69,14,111,255)],[.625,.79,pack(69,231,246,255)]]){
          const k=row.length
          for(const d of [left,right])row.push(mesh.vertex(x+d*dy/length,y-d*dx/length,z+.085,UP,paint))
          if(i){
            mesh.tri(prev[k],prev[k+1],row[k])
            mesh.tri(row[k],prev[k+1],row[k+1])
          }
        }
        prev=row
      }
      this.line=engine.upload(mesh.finish())
    }
    let i=0
    while(i<this.points.length-2&&this.trip.distanceAt(i+1)<=this.position)i++
    const a=this.points[i],b=this.points[i+1]
    if(!this.arrow||this.segment!==i){
      this.arrow?.destroy()
      this.segment=i
      this.arrow=engine.upload(arrow(a,b))
    }
    const t=(this.position-this.trip.distanceAt(i))/(this.trip.distanceAt(i+1)-this.trip.distanceAt(i))
    this.arrow.offset=[a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1]),a[2]+t*(b[2]-a[2])+.12]
    batches.push(this.line,this.arrow)
  }
}

// Transform the SDK's rounded navigation mesh into the sloped lane frame.
// The renderer supplies the contact shadow, so omit the screen-space shadow.
function arrow(a:Vec3,b:Vec3){
  const dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2]
  const flat=Math.hypot(dx,dy),len=Math.hypot(flat,dz)
  const c=dy/flat,s=dx/flat,cos=flat/len,sin=dz/len
  const rotate=(x:number,y:number,z:number):Vec3=>[
    c*x+s*(cos*y-sin*z),-s*x+c*(cos*y-sin*z),sin*y+cos*z]
  const mesh=new Mesh(),{vertices:v,indices}=pointerMesh()
  // Use one finish per triangle so the pearl rim has clean edges on
  // both graphics APIs, regardless of which vertex supplies flat colors.
  for(let i=0;i<indices.length;i+=3){
    const a=10*indices[i],b=10*indices[i+1],c=10*indices[i+2]
    const finish=Math.min(v[a+6],v[b+6],v[c+6])
    if(finish<0)continue
    const blue=Math.round(105+65*(v[a+1]+v[b+1]+v[c+1])/3)
    const paint=finish<.1?pack(64,14,45,109):finish<1.5?pack(69,199,230,255):pack(69,8,blue,255)
    const add=(j:number)=>mesh.vertex(...rotate(v[j]*3.55,v[j+1]*4.2,v[j+2]*3.55),
      norm(...rotate(v[j+3],v[j+4],v[j+5])),paint)
    mesh.tri(add(a),add(b),add(c))
  }
  return mesh.finish()
}
