// Chrome records a presentation callback for the originating animation frame.
// Several records can refer to one frame. The trace clock is in microseconds.
export function feedback(events) {
  const start=events.find(e=>e.name==='pan-start');
  const end=start&&events.find(e=>e.name==='pan-end'&&e.pid===start.pid&&e.ts>start.ts);
  if(!start||!end)throw Error('Missing pan timing marks');
  const left=start.ts+100000,right=end.ts-100000;
  const byFrame=new Map(),full=new Set();
  let reports=0;
  for(const {name,pid,ts,args} of events){
    if(pid!==start.pid||ts<left||ts>=right)continue;
    if(name==='AnimationFrame::Presentation'){
      const id=args?.begin_frame_id;
      if(id?.source_id==null||id.sequence_number==null)continue;
      const key=id.source_id+'-'+id.sequence_number;
      byFrame.set(key,Math.min(ts,byFrame.get(key)??Infinity));
    }
    const frame=name==='PipelineReporter'&&args?.frame_reporter;
    if(frame){
      reports++;
      if(frame.state==='STATE_PRESENTED_ALL')full.add(frame.frame_source+'-'+frame.frame_sequence);
    }
  }
  const times=[...new Set(byFrame.values())].sort((a,b)=>a-b);
  if(times.length<3||times.at(-1)<=times[0])throw Error('Missing Chrome presentation feedback');
  const gaps=times.slice(1).map((t,i)=>(t-times[i])/1000);
  return {duration:(end.ts-start.ts)/1e6,delivered:times.length,
    fps:times.length*1e6/(right-left),completeFPS:reports?full.size*1e6/(right-left):undefined,
    gaps,late:gaps.filter(t=>t>25).length,stuck:gaps.filter(t=>t>50).length};
}
