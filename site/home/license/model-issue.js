// Mount outside the record so Escape dismisses only the topmost dialog.
document.addEventListener('click',event=>{
  const trigger=event.target.closest('[data-model-issue]')
  if(!trigger)return
  const {modelIssue:key,name,recipe}=trigger.dataset
  const dialog=document.createElement('dialog')
  dialog.className='issue-dialog'
  dialog.setAttribute('aria-labelledby','issue-title')
  dialog.innerHTML=`<form method="dialog"><button aria-label="Close" class="issue-close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg></button></form>
    <h2 id="issue-title">Report a model issue</h2>
    <p>Copy this prompt into your agent and describe the issue with <strong></strong>. Include any links that help explain it.</p>
    <textarea readonly aria-label="Prompt for your agent"></textarea>
    <div class="issue-actions"><button type="button" class="button" autofocus>Copy prompt</button><span role="status"></span></div>`
  dialog.querySelector('strong').textContent=name
  const field=dialog.querySelector('textarea')
  field.value=`Help me address an issue with the ${name} model in Tiltshift.
Model page: https://tiltshiftmaps.com/buildings/${key}
Model source: ${recipe}

Ask me what is wrong and what evidence I have. Check the model, its source record, and the relevant original sources. Follow AGENTS.md in https://github.com/tiltshift-maps/tiltshift.

Prefer a correction. If an edit can resolve the issue, make the smallest change that fixes it, run the relevant model checks, and open a pull request explaining what was wrong and how the edit fixes it.

If the evidence shows the model must be removed from the project, open a removal pull request. State the specific reason, explain why editing the model would be insufficient, and include direct links to authoritative evidence. For each link, identify the relevant passage or fact and explain how it applies to this model. If the evidence is insufficient, ask for the missing information before proposing removal.`
  dialog.querySelector('.issue-actions button').onclick=async()=>{
    const status=dialog.querySelector('[role=status]')
    try{
      await navigator.clipboard.writeText(field.value)
      status.textContent='Copied'
    }catch{
      field.focus()
      field.select()
      status.textContent='Prompt selected. Use your device’s Copy command.'
    }
  }
  dialog.addEventListener('close',()=>{dialog.remove();trigger.focus()},{once:true})
  document.body.append(dialog)
  dialog.showModal()
})
