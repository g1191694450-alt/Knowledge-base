
const data=JSON.parse(document.querySelector('#data').textContent);
const byId=new Map(data.nodes.map(node=>[node.id,node]));
const svg=document.querySelector('#graph');
const region=document.querySelector('#region');
const finder=document.querySelector('#find');
const detail=document.querySelector('#detail');
const width=1080,height=670;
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
function positions(nodes,edges,center){
 const points=new Map();
 const adjacency=new Set(edges.flatMap(e=>e.source===center?[e.target]:e.target===center?[e.source]:[]));
 const rings=center?[nodes.filter(n=>adjacency.has(n.id)),nodes.filter(n=>n.id!==center&&!adjacency.has(n.id))]:[
   nodes.filter((n,i)=>i<36),nodes.filter((n,i)=>i>=36&&i<84),nodes.filter((n,i)=>i>=84&&i<144),nodes.filter((n,i)=>i>=144)];
 if(center)points.set(center,[width/2,height/2]);
 rings.forEach((ring,r)=>{
  const fractions=center?[.71,.88]:[.31,.52,.73,.93];
  ring.forEach((n,i)=>{
   const angle=-Math.PI/2+2*Math.PI*i/ring.length+(r%2)*.085;
   points.set(n.id,[width/2+Math.cos(angle)*width*.44*fractions[r],height/2+Math.sin(angle)*height*.43*fractions[r]]);
  });
 });
 return points;
}
function inspect(id){
 const node=byId.get(id);
 detail.replaceChildren();
 const heading=document.createElement('strong');heading.textContent=node.title+' · '+data.names[node.type];detail.append(heading);
 const neighbors=new Set([id]),list=document.createElement('ul');
 currentEdges.forEach((e,i)=>{
  const hit=e.source===id||e.target===id;
  edgeEls[i].setAttribute('stroke-opacity',hit?'.94':'.10');
  if(hit){
   neighbors.add(e.source);neighbors.add(e.target);
   const row=document.createElement('li');row.textContent=byId.get(e.source).title+' → '+byId.get(e.target).title+'　'+e.note.replaceAll(' | ',' · ');list.append(row);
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
 const coords=positions(currentNodes,currentEdges,center);
 zoom=1;offsetX=0;offsetY=0;
 svg.replaceChildren();svg.setAttribute('viewBox','0 0 '+width+' '+height);
 const defs=element(svg,'defs');
 const marker=element(defs,'marker',{id:'arrow',markerWidth:7,markerHeight:7,refX:6,refY:3.5,orient:'auto'});
 element(marker,'path',{d:'M0 0L7 3.5L0 7Z',fill:'#617065'});
 layer=element(svg,'g');
 const radius=id=>center?id===center?25:15:5;
 edgeEls=currentEdges.map(e=>{
  const [sx,sy]=coords.get(e.source),[tx,ty]=coords.get(e.target);
  const distance=Math.hypot(tx-sx,ty-sy);
  const ux=distance?(tx-sx)/distance:0,uy=distance?(ty-sy)/distance:0;
  const start=radius(e.source)+1,end=radius(e.target)+2;
  const edge=element(layer,'line',{x1:sx+ux*start,y1:sy+uy*start,x2:tx-ux*end,y2:ty-uy*end,stroke:'#617065','stroke-width':center?1.4:.8,'stroke-opacity':center?.45:.24,'marker-end':'url(#arrow)'});
  element(edge,'title',{},e.note);return edge;
 });
 nodeEls=new Map();
 for(const n of currentNodes){
  const [x,y]=coords.get(n.id),r=radius(n.id);
  const node=element(layer,'g',{class:'node',tabindex:0,role:'button','aria-label':n.title});
  element(node,'circle',{cx:x,cy:y,r,fill:data.palette[n.type],stroke:'#33493e','stroke-width':1});
  if(center){
   const label=n.title.split('（')[0];
   const active=n.id===center;
   element(node,'text',{x,y:y+r+19,'text-anchor':'middle','font-size':active?16:13,'font-weight':active?700:400,fill:'#252a24'},label.length>16?label.slice(0,16)+'…':label);
  }
  element(node,'title',{},n.title);
  node.addEventListener('click',()=>focusNode(n.id));
  node.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();focusNode(n.id);}});
  nodeEls.set(n.id,node);
 }
 detail.textContent='当前显示 '+currentNodes.length+' 个知识元、'+currentEdges.length+' 条关系。选择圆形节点查看相关关系和来源行号。';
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
