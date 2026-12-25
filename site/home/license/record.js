// A building's record, for the gallery and for its own page. The Worker
// imports this too, so it cannot use the document.
export const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')
export const size=n=>n<1e6?Math.round(n/1000)+' KB':(n/1e6).toFixed(1)+' MB'
export const grant=(r,key)=>`<section class="grant" aria-label="Model details">
  <dl data-authors hidden><dt>Author</dt><dd></dd></dl>
  <details class="model-license">
    <summary>License <span>MIT <svg viewBox="0 0 16 16" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg></span></summary>
    <div class="license-body">
      <dl><div><dt>Tiltshift model license</dt><dd><a class="text" href="https://github.com/tiltshift-maps/tiltshift/blob/main/LICENSE">MIT license</a></dd></div>
      <div><dt>Commercial use</dt><dd>Allowed under MIT</dd></div>
      <div><dt>Include</dt><dd>${r.bundle?'MIT notice and survey credits':'MIT notice'}</dd></div></dl>
      ${zip(r)}${rights(r,key)}
    </div>
  </details>
</section>`
const rights=(r,key)=>`<p class="rights">Data licenses apply separately. Tiltshift cannot grant rights in third-party designs, artwork or trademarks. <span class="issue-addendum">Have an issue with this model? <button type="button" class="text" aria-haspopup="dialog" data-model-issue="${esc(key)}" data-name="${esc(r.name)}" data-recipe="${esc(r.recipe)}">Send this to your agent</button>.</span></p>`
export const download=r=>{
  const {file,bytes}=r.bundle||r
  return `<a class="button download" href="${esc(file)}" download>
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></svg>Download${r.bundle?' ZIP':''}<small>${size(bytes)}</small></a>`
}
export const notes=r=>r.description?`<h3>Model notes</h3><p>${esc(r.description)}</p>`:''
const zip=r=>r.bundle?'<p>The ZIP includes both levels of detail, the source record and credits for data adapted from <a class="text" href="https://opendata.dc.gov/">Open Data DC</a> under <a class="text" href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Keep the credits and indicate any changes.</p>':''
export const evidence=r=>`<h3>Public records behind it</h3>
    <ul>${r.data.map(d=>`<li><a href="${esc(d.url)}">${esc(d.name)}</a>, ${esc(d.by)}<small>${esc(d.use.replace(/\.$/,""))}. <a href="${esc(d.terms)}">${esc(d.license)}</a>.${d.records.map(([t,u])=>` <a href="${esc(u)}">${esc(t)}</a>`).join('')}</small></li>`).join('')}</ul>
    ${r.reading.length?`<h3>Research</h3><ul class="reading">${r.reading.map(([t,u])=>`<li><a href="${esc(u)}">${esc(t)}</a></li>`).join('')}</ul>`:''}
    <h3>Verified build</h3>
    <ul><li>Rebuilt from its <a href="${esc(r.recipe)}">source code</a> on ${new Date(r.checked+'T12:00Z').toLocaleDateString('en-US',{month:'long',day:'numeric',year:'numeric',timeZone:'UTC'})}. The result was identical to the published model.<code class="digest"><span>SHA-256</span>${esc(r.sha256)}</code>${r.bundle?`<code class="digest"><span>ZIP SHA-256</span>${esc(r.bundle.sha256)}</code>`:''}</li></ul>`
