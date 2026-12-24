// Transfer one decoded globe texture. Some browsers can create a bitmap
// here but cannot transfer it. The page still has the original WebP.
self.onmessage=async({data})=>{
  try{
    const image=await createImageBitmap(data)
    self.postMessage(image,[image])
  }catch{self.postMessage(null)}
}
