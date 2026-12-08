
const data=JSON.parse(document.querySelector('#data').textContent);
const byId=new Map(data.nodes.map(node=>[node.id,node]));
const svg=document.querySelector('#graph');
const region=document.querySelector('#region');
const finder=document.querySelector('#find');
const detail=document.querySelector('#detail');
const width=1000,height=635;
let zoom=1, offsetX=0, offsetY=0, layer, currentNodes=[], currentEdges=[], nodeEls, edgeEls;
let focusedId=null;
let focusAnimation=0;
function element(parent,tag,attrs={},value){
 const el=document.createElementNS('http://www.w3.org/2000/svg',tag);
 for(const [key,val] of Object.entries(attrs))el.setAttribute(key,val);
 if(value)el.textContent=value;
 parent.append(el);
 return el;
}
function transform(){layer.setAttribute('transform','translate('+offsetX+' '+offsetY+') scale('+zoom+')');}
function scale(factor){
 cancelAnimationFrame(focusAnimation);
 const next=Math.max(.45,Math.min(4,zoom*factor));
 const ratio=next/zoom;
 offsetX=width/2-(width/2-offsetX)*ratio;
 offsetY=height/2-(height/2-offsetY)*ratio;
 zoom=next;transform();
}
function connections(nodes,edges){
 const peers=new Map(nodes.map(n=>[n.id,new Set()]));
 for(const e of edges){peers.get(e.source).add(e.target);peers.get(e.target).add(e.source);}
 return peers;
}
function positions(nodes,edges,center,peers){
 const points=new Map(), cx=width/2,cy=height/2;
 if(focusedId){
  points.set(center,[cx,cy]);
  const neighbors=nodes.filter(n=>n.id!==center).sort((a,b)=>a.type.localeCompare(b.type)||a.title.localeCompare(b.title,'zh'));
  neighbors.forEach((n,i)=>{
   const a=-Math.PI/2+i*Math.PI*2/neighbors.length;
   const rx=neighbors.length===1?220:width*.33,ry=height*.31;
   points.set(n.id,neighbors.length===1?[cx+rx,cy]:[cx+Math.cos(a)*rx,cy+Math.sin(a)*ry]);
  });
  return points;
 }
 const linked=nodes.filter(n=>peers.get(n.id).size).sort((a,b)=>peers.get(b.id).size-peers.get(a.id).size);
 const isolated=nodes.filter(n=>!peers.get(n.id).size);
 const local=nodes.length<30, span=local?1:.75;
 linked.forEach((n,i)=>{
  const a=i*2.39996,r=Math.sqrt((i+1)/linked.length);
  points.set(n.id,[cx+Math.cos(a)*width*.35*r,cy+Math.sin(a)*height*.35*r*span]);
 });
 if(center)points.set(center,[cx,cy]);
 const pairs=edges.filter((e,i)=>edges.findIndex(p=>p.source===e.source&&p.target===e.target||p.source===e.target&&p.target===e.source)===i);
 for(let tick=0;tick<125;tick++){
  const cooling=1-tick/148;
  for(let i=0;i<linked.length;i++){
   const a=linked[i],p=points.get(a.id);
   for(let j=i+1;j<linked.length;j++){
    const b=linked[j],q=points.get(b.id);
    const dx=q[0]-p[0],dy=q[1]-p[1],length=Math.max(1,Math.hypot(dx,dy));
    const ideal=local?126:48;
    const push=Math.min(9,ideal*ideal/(length*length)*2.3)*cooling;
    if(a.id!==center){p[0]-=dx/length*push;p[1]-=dy/length*push;}
    if(b.id!==center){q[0]+=dx/length*push;q[1]+=dy/length*push;}
   }
  }
  for(const e of pairs){
   const p=points.get(e.source),q=points.get(e.target);
   const dx=q[0]-p[0],dy=q[1]-p[1],length=Math.max(1,Math.hypot(dx,dy));
   const pull=(length-(local?150:46))*.017*cooling;
   if(e.source!==center){p[0]+=dx/length*pull;p[1]+=dy/length*pull;}
   if(e.target!==center){q[0]-=dx/length*pull;q[1]-=dy/length*pull;}
  }
  for(const n of linked){
   if(n.id===center)continue;
   const p=points.get(n.id);
   p[0]=Math.max(local?118:46,Math.min(width-(local?118:46),p[0]+(cx-p[0])*.009));
   p[1]=Math.max(62,Math.min(height-(isolated.length?178:72),p[1]+(cy-p[1])*.009));
  }
 }
 isolated.forEach((n,i)=>{
  if(n.id===center)return;
  const columns=Math.min(35,isolated.length);
  points.set(n.id,[60+i%columns*(width-120)/Math.max(1,columns-1),height-80+Math.floor(i/columns)*14]);
 });
 return points;
}
function inspect(id){
 const node=byId.get(id);
 detail.replaceChildren();
 const heading=document.createElement('strong');heading.textContent=node.title;detail.append(heading);
 const meta=document.createElement('p');meta.className='meta';
 meta.textContent=data.names[node.type]+' · '+currentEdges.filter(e=>e.source===id||e.target===id).length+' 条关系';
 detail.append(meta);
 const neighbors=new Set([id]),list=document.createElement('ul');
 currentEdges.forEach((e,i)=>{
  const hit=e.source===id||e.target===id;
  edgeEls[i].setAttribute('stroke-opacity',hit?'.94':'.10');
  if(hit){
   neighbors.add(e.source);neighbors.add(e.target);
   const row=document.createElement('li');
   const other=e.source===id?e.target:e.source;
   const link=document.createElement('button');link.type='button';link.className='node-link';
   link.textContent=(e.source===id?'→ ':'← ')+byId.get(other).title;
   link.addEventListener('click',()=>focusNode(other));row.append(link);
   const meta=document.createElement('small');
   const [relation]=e.note.split(' | ');
   const span=e.note.match(/source_span: (.+)$/)?.[1];
   meta.textContent=relation+(span?' · 第 12 章 '+span:'');row.append(meta);list.append(row);
  }
 });
 if(list.children.length)detail.append(list);else detail.append(' · 当前范围暂无关系');
 if(focusedId){
  const back=document.createElement('button');
  back.type='button';back.textContent='返回当前范围';
  back.addEventListener('click',resetView);detail.append(' ',back);
 }
 for(const [key,el] of nodeEls)el.setAttribute('opacity',neighbors.has(key)?'1':'.24');
}
function focusNode(id){
 focusedId=id;
 finder.value='';
 render();
 inspect(id);
 const reduceMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 if(reduceMotion)return;
 const start=performance.now();
 function animate(now){
  const progress=Math.min((now-start)/280,1);
  zoom=.76+.24*(1-Math.pow(1-progress,3));
  offsetX=width*(1-zoom)/2;
  offsetY=height*(1-zoom)/2;
  transform();
  if(progress<1)focusAnimation=requestAnimationFrame(animate);
 }
 animate(start);
}
function resetView(){
 focusedId=null;
 finder.value='';
 render();
}
function render(){
 cancelAnimationFrame(focusAnimation);
 const group=data.regions.find(r=>r.id===region.value);
 const scopeEdges=group?group.indexes.map(i=>data.edges[i]):data.edges;
 currentEdges=focusedId?scopeEdges.filter(e=>e.source===focusedId||e.target===focusedId):scopeEdges;
 const included=new Set(currentEdges.flatMap(e=>[e.source,e.target]));
 if(focusedId)included.add(focusedId);
 currentNodes=focusedId||group?data.nodes.filter(n=>included.has(n.id)):data.nodes;
 const center=focusedId||group?.id;
 const peers=connections(currentNodes,currentEdges);
 const coords=positions(currentNodes,currentEdges,center,peers);
 zoom=1;offsetX=0;offsetY=0;
 svg.replaceChildren();svg.setAttribute('viewBox','0 0 '+width+' '+height);
 const defs=element(svg,'defs');
 const marker=element(defs,'marker',{id:'arrow',markerWidth:7,markerHeight:7,refX:6,refY:3.5,orient:'auto'});
 element(marker,'path',{d:'M0 0L7 3.5L0 7Z',fill:'#657e71'});
 layer=element(svg,'g');
 const radius=id=>id===center?24:Math.min(center?16:12,(center?9:3.8)+Math.sqrt(peers.get(id).size)*1.8);
 edgeEls=currentEdges.map(e=>{
  const [sx,sy]=coords.get(e.source),[tx,ty]=coords.get(e.target);
  const distance=Math.hypot(tx-sx,ty-sy);
  const ux=distance?(tx-sx)/distance:0,uy=distance?(ty-sy)/distance:0;
  const start=radius(e.source)+1,end=radius(e.target)+2;
  const bend=Math.min(34,distance*.15);
  const mx=(sx+tx)/2-uy*bend,my=(sy+ty)/2+ux*bend;
  const edge=element(layer,'path',{class:'edge',d:'M '+(sx+ux*start)+' '+(sy+uy*start)+' Q '+mx+' '+my+' '+(tx-ux*end)+' '+(ty-uy*end),fill:'none',stroke:'#718b7e','stroke-width':center?1.45:.85,'stroke-opacity':center?.56:.34,...(center?{'marker-end':'url(#arrow)'}:{})});
  element(edge,'title',{},e.note);return edge;
 });
 nodeEls=new Map();
 for(const n of currentNodes){
  const [x,y]=coords.get(n.id),r=radius(n.id);
  const node=element(layer,'g',{class:'node',tabindex:0,role:'button','aria-label':n.title});
  if(n.id===center){
   element(node,'circle',{cx:x,cy:y,r:r+8,fill:'none',stroke:'#427963','stroke-width':1.2,'aria-hidden':'true',class:'halo'});
  }
  element(node,'circle',{cx:x,cy:y,r,fill:data.palette[n.type],stroke:n.id===center?'#36644f':'#50695b','stroke-width':1.1,class:'node-dot'});
  if(center||peers.get(n.id).size>=8){
   const label=n.title.split('（')[0];
   const active=n.id===center;
   element(node,'text',{x,y:y+r+19,'text-anchor':'middle','font-size':active?16:13,'font-weight':active?700:400,fill:'#252a24'},label.length>16?label.slice(0,16)+'…':label);
  }
  element(node,'title',{},n.title);
  node.addEventListener('click',()=>focusNode(n.id));
  node.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();focusNode(n.id);}});
  nodeEls.set(n.id,node);
 }
 detail.replaceChildren();
 const counts=document.createElement('strong');
 counts.textContent=currentNodes.length+' 个知识元 · '+currentEdges.length+' 条关系';
 const hint=document.createElement('p');
 hint.textContent='点选节点可展开直接关联。节点越大，当前范围内连接的对象越多。';
 detail.append(counts,hint);
}
finder.addEventListener('input',()=>{
 const q=finder.value.trim().toLowerCase();
 if(!q){render();if(focusedId)inspect(focusedId);return;}
 const results=currentNodes.filter(n=>(n.title+' '+n.id).toLowerCase().includes(q));
 if(results.length===1){inspect(results[0].id);return;}
 const ids=new Set(results.map(n=>n.id));
 for(const [id,el] of nodeEls)el.setAttribute('opacity',ids.has(id)?'1':'.22');
 edgeEls.forEach(el=>el.setAttribute('stroke-opacity','.18'));
 detail.textContent='当前范围匹配 '+results.length+' 个节点。';
});
region.addEventListener('change',resetView);
document.querySelector('#plus').addEventListener('click',()=>scale(1.25));
document.querySelector('#minus').addEventListener('click',()=>scale(.8));
document.querySelector('#reset').addEventListener('click',resetView);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&focusedId)resetView();});
let drag;
svg.addEventListener('pointerdown',e=>{
 if(e.target.closest('.node'))return;
 cancelAnimationFrame(focusAnimation);
 drag=[e.clientX,e.clientY,offsetX,offsetY];svg.setPointerCapture(e.pointerId);
});
svg.addEventListener('pointermove',e=>{
 if(!drag)return;
 const ratio=width/svg.getBoundingClientRect().width;
 offsetX=drag[2]+(e.clientX-drag[0])*ratio;offsetY=drag[3]+(e.clientY-drag[1])*ratio;transform();
});
for(const event of ['pointerup','pointercancel'])svg.addEventListener(event,()=>{drag=null;});
render();
