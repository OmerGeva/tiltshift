// Check every texel against the original HTML image upload. A faster image
// path must preserve orientation, colors and alpha on both sizes and themes.
import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

await session(async(browser,site,family)=>{
  const page=await browser.newPage(),errors=watch(page)
  await page.route('**/blank',r=>r.fulfill({contentType:'text/html',body:'<!doctype html><canvas></canvas>'}))
  await page.goto(site+'/blank')
  for(const theme of ['day','night']){
    const results=await page.evaluate(async theme=>{
      const {createPlanet}=await import('/home/planet.js')
      const canvas=document.createElement('canvas'),gl=canvas.getContext('webgl2')
      const upload=gl.texImage2D.bind(gl),frame=gl.createFramebuffer()
      function pixels(width,height){
        gl.bindFramebuffer(gl.FRAMEBUFFER,frame)
        gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,gl.getParameter(gl.TEXTURE_BINDING_2D),0)
        const data=new Uint8Array(width*height*4)
        gl.readPixels(0,0,width,height,gl.RGBA,gl.UNSIGNED_BYTE,data)
        gl.bindFramebuffer(gl.FRAMEBUFFER,null)
        if(gl.getError())throw Error('Globe readback failed')
        return data
      }
      const images=[]
      gl.texImage2D=(...args)=>{
        upload(...args)
        if(args.length===6)images.push(pixels(args[5].width,args[5].height))
      }
      let done
      const full=new Promise(resolve=>{done=resolve})
      const planet=createPlanet(canvas,{theme},done)
      await planet.load(theme)
      await Promise.race([full,new Promise(resolve=>setTimeout(resolve,6000))])
      gl.bindTexture(gl.TEXTURE_2D,gl.createTexture())
      const matches=[]
      for(const suffix of ['-small','']){
        const image=new Image()
        image.src='/home/earth-'+theme+suffix+'.webp'
        await image.decode()
        upload(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,image)
        const actual=images.shift(),expected=pixels(image.width,image.height)
        matches.push(actual?.length===expected.length&&actual.every((byte,i)=>byte===expected[i]))
      }
      return matches
    },theme)
    assert.deepEqual(results,[true,true],family+' '+theme)
    console.log(family,theme,'small and full globe textures match')
  }
  assert.deepEqual(errors,[])
  await page.close()
})
