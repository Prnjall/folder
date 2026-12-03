const listEl=document.getElementById("file-list"),searchEl=document.getElementById("search"),filterEl=document.getElementById("type-filter"),crumbEl=document.getElementById("breadcrumbs");
const copyBtn=document.getElementById("copy-code"),copyStatusEl=document.getElementById("copy-status");
let files=[],currentFolder="",currentPreviewCode="",copyResetTimer=null;
const iconFor=t=>({py:"🐍",pdf:"📕",docx:"📘",doc:"📘",txt:"📄",r:"🧩",csv:"📊",xlsx:"📊",png:"🖼️",jpg:"🖼️"}[t]||"📄");
const prettySize=n=>n<1024?n+" B":n<1048576?(n/1024).toFixed(1)+" KB":(n/1048576).toFixed(1)+" MB";
const safePath=p=>p.split("/").map(encodeURIComponent).join("/");
function render(){
  const q=searchEl.value.trim().toLowerCase(),type=filterEl.value;
  const inFolder=files.filter(f=>currentFolder?f.path.startsWith(currentFolder+"/"):true);
  const folders=[...new Set(inFolder.map(f=>{const rest=currentFolder?f.path.slice(currentFolder.length+1):f.path;return rest.includes("/")?rest.split("/")[0]:null}).filter(Boolean))].sort((a,b)=>a.localeCompare(b));
  const shown=(q?files:inFolder).filter(f=>{const rest=currentFolder&& !q?f.path.slice(currentFolder.length+1):f.path;const direct=q||!rest.includes("/");return direct&&(!type||f.type===type)&&(!q||(f.title&&f.title.toLowerCase().includes(q))||f.name.toLowerCase().includes(q)||f.path.toLowerCase().includes(q))});
  listEl.innerHTML="";
  if(!q&&!type) folders.forEach(folder=>{const path=currentFolder?currentFolder+"/"+folder:folder;const row=document.createElement("div");row.className="file-row";row.innerHTML=`<div class="file-name"><span class="file-icon">📁</span><button>${folder}</button></div><span class="kind">Folder</span><span class="size">—</span><div class="actions"><button>Open</button></div>`;row.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>{currentFolder=path;render()}));listEl.appendChild(row)});
  shown.forEach(f=>{const row=document.createElement("div");row.className="file-row";const url="files/"+safePath(f.path);row.innerHTML=`<div class="file-name"><span class="file-icon">${iconFor(f.type)}</span><div class="file-title-wrap"><button class="open-name"></button>${f.title?`<span class="file-sub"></span>`:""}</div></div><span class="kind">${(f.type||"FILE").toUpperCase()}</span><span class="size">${prettySize(f.size)}</span><div class="actions"><button class="view">View</button><a href="${url}" download>Download</a></div>`;row.querySelector(".open-name").textContent=f.title||f.name;if(f.title)row.querySelector(".file-sub").textContent=f.name;row.querySelector(".open-name").addEventListener("click",()=>preview(f,url));row.querySelector(".view").addEventListener("click",()=>preview(f,url));listEl.appendChild(row)});
  if(!folders.length&&!shown.length)listEl.innerHTML='<p class="empty">No files found in this folder.</p>';
  renderCrumbs();
}
function renderCrumbs(){crumbEl.innerHTML="";const root=document.createElement("button");root.textContent="All files";root.onclick=()=>{currentFolder="";render()};crumbEl.appendChild(root);let path="";currentFolder.split("/").filter(Boolean).forEach(part=>{path=path?path+"/"+part:part;const sep=document.createElement("span");sep.textContent=" / ";crumbEl.appendChild(sep);const b=document.createElement("button");b.textContent=part;const target=path;b.onclick=()=>{currentFolder=target;render()};crumbEl.appendChild(b)})}
const dlg=document.getElementById("preview-dialog");
function resetCopyState(){
  if(copyResetTimer){clearTimeout(copyResetTimer);copyResetTimer=null}
  copyBtn.textContent="Copy Code";
  copyStatusEl.textContent="";
  copyStatusEl.classList.remove("error");
}
async function copyText(text){
  if(navigator.clipboard&&navigator.clipboard.writeText){
    try{await navigator.clipboard.writeText(text);return}catch(e){}
  }
  const ta=document.createElement("textarea");
  ta.value=text;
  ta.setAttribute("readonly","");
  ta.style.position="fixed";
  ta.style.opacity="0";
  ta.style.pointerEvents="none";
  dlg.appendChild(ta);
  ta.select();
  const ok=document.execCommand("copy");
  dlg.removeChild(ta);
  if(!ok)throw Error("Copy command failed");
}
copyBtn.addEventListener("click",async()=>{
  if(!currentPreviewCode){
    copyStatusEl.textContent="No code loaded to copy.";
    copyStatusEl.classList.add("error");
    return;
  }
  try{
    await copyText(currentPreviewCode);
    if(copyResetTimer)clearTimeout(copyResetTimer);
    copyBtn.textContent="Copied!";
    copyStatusEl.textContent="Code copied to clipboard.";
    copyStatusEl.classList.remove("error");
    copyResetTimer=setTimeout(()=>{
      copyBtn.textContent="Copy Code";
      copyStatusEl.textContent="";
      copyResetTimer=null;
    },2000);
  }catch(e){
    copyStatusEl.textContent="Failed to copy code. Please copy manually.";
    copyStatusEl.classList.add("error");
  }
});
async function preview(f,url){
  resetCopyState();
  currentPreviewCode="";
  document.getElementById("preview-title").textContent=f.title||f.name;
  document.getElementById("preview-subtitle").textContent=f.path;
  document.getElementById("preview-download").href=url;
  document.getElementById("preview-download").download=f.name;
  const area=document.getElementById("preview-content");
  area.innerHTML="";
  const isText=["py","txt","r","csv","md","json","log"].includes(f.type);
  copyBtn.style.display=isText?"":"none";
  copyBtn.disabled=isText;
  dlg.showModal();
  if(f.type==="pdf"){const frame=document.createElement("iframe");frame.src=url;area.appendChild(frame)}
  else if(isText){
    const pre=document.createElement("pre");
    pre.textContent="Loading…";
    area.appendChild(pre);
    try{
      const res=await fetch(url);
      if(!res.ok)throw Error("HTTP "+res.status);
      const text=await res.text();
      currentPreviewCode=text;
      pre.textContent=text;
      copyBtn.disabled=false;
    }catch(e){
      pre.textContent="Preview unavailable. Please download the file.";
    }
  }else{area.innerHTML='<p>This file type is best opened after downloading.</p>'}
}
document.getElementById("close-preview").onclick=()=>{resetCopyState();dlg.close()};
dlg.addEventListener("click",e=>{if(e.target===dlg){resetCopyState();dlg.close()}});
dlg.addEventListener("cancel",()=>resetCopyState());
searchEl.addEventListener("input",()=>{currentFolder="";render()});filterEl.addEventListener("change",()=>{currentFolder="";render()});
fetch("files.json").then(r=>{if(!r.ok)throw Error("Could not load file list");return r.json()}).then(data=>{files=data;document.getElementById("file-count").textContent=files.length;render()}).catch(()=>{listEl.innerHTML='<p class="empty">Could not load the file list. Make sure files.json is uploaded beside index.html.</p>'});
