// The verified ledger resolves public names and the PR for each credited person.
const github='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 .3a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2.2c-3.3.7-4-1.4-4-1.4-.5-1.4-1.3-1.8-1.3-1.8-1.1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1.1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.8-1.6-2.7-.3-5.5-1.3-5.5-5.9 0-1.3.5-2.4 1.2-3.2-.1-.3-.5-1.5.1-3.2 0 0 1-.3 3.3 1.2a11.4 11.4 0 0 1 6 0C17.3 5 18.3 5.3 18.3 5.3c.6 1.7.2 2.9.1 3.2.8.8 1.2 1.9 1.2 3.2 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .3Z"/></svg>'

export async function loadAuthors(row,key){
  if(!row)return
  try{
    const response=await fetch('/api/models/'+key+'/authors')
    if(!response.ok)return
    const authors=await response.json()
    for(const {login,pr} of authors){
      const author=document.createElement(pr?'a':'span')
      if(pr)author.href='https://github.com/tiltshift-maps/tiltshift/pull/'+pr
      author.innerHTML=github
      author.append(login)
      row.querySelector('dd').append(author)
    }
    row.querySelector('dt').textContent=authors.length>1?'Authors':'Author'
    row.hidden=!authors.length
  }catch{/* Keep the license readable if credits are unavailable. */}
}
