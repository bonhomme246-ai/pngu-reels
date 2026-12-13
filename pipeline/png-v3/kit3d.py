"""Shared kit for the faster-format story Reels (Dec 2026 onwards).
A story page = kit HEAD (renderer, lights, helpers, text, counter) + makeFig (the character rig as a factory,
so a scene can hold several figures) + the story's own WORLD and setT.  Used by story2.py."""
from core import FONT_CSS
from ww3d_page import JS as WW

_RIG = WW[WW.index("// ---------- character"):WW.index("// ---------- carried ladder")]
_RIG = _RIG.replace("const V3=(x,y,z)=>new THREE.Vector3(x,y,z);\n", "")
_RIG = _RIG.replace("const hip=o.hip, neck=hip.clone().add(V3(o.lean||0,0.62,0));",
                    "const hip=o.hip, la=o.leanZ||0, neck=hip.clone().add(V3(o.lean||0,0.62*Math.cos(la),0.62*Math.sin(la)));")
_RIG = _RIG.replace("V3(o.headDx||0,0.34-(o.headDy||0)*0.01,0.02)", "V3(o.headDx||0,0.34-(o.headDy||0)*0.01,0.02+(o.headDz||0))")
_RIG = _RIG.replace("PAL.figure", "FC.figure").replace("PAL.scarf", "FC.scarf").replace("PAL.eye", "FC.eye")
_RIG = _RIG.replace("fgp.position.set(o.x||0,o.y0||0,o.z);fgp.rotation.y=o.turn||0;",
                    "fgp.position.set(o.x||0,o.y0||0,o.z||0);fgp.rotation.y=o.turn||0;fgp.scale.setScalar(o.sc||1);fgp.visible=o.vis!==false;")
assert "FC.figure" in _RIG and "fgp.scale" in _RIG and "leanZ" in _RIG
RIG = "function makeFig(FC){\n" + _RIG + "\nreturn figure;}\n"

HEAD = r"""
import * as THREE from './three_pkg/node_modules/three/build/three.module.js';
const DEF={bg:'#F4EDE0',text:'#2A211A',accent:'#B5532A',mu:'#6B5B4B'};
const PAL=Object.assign({},DEF,window.PAL||{});
document.documentElement.style.setProperty('--bg',PAL.bg);document.documentElement.style.setProperty('--tx',PAL.text);
document.documentElement.style.setProperty('--ac',PAL.accent);document.documentElement.style.setProperty('--mu',PAL.mu);
document.body.style.background=PAL.bg;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lerp=(a,b,t)=>a+(b-a)*t;
const sm=x=>{x=cl(x);return x*x*(3-2*x)};
const eo=x=>{x=cl(x);return 1-Math.pow(1-x,3)};
const V3=(x,y,z)=>new THREE.Vector3(x,y,z);
const C=c=>new THREE.Color(c);
const W=1080,H=1010;
const renderer=new THREE.WebGLRenderer({canvas:document.getElementById('cv'),antialias:true,preserveDrawingBuffer:true});
renderer.setPixelRatio(1); renderer.setSize(W,H,false);
renderer.shadowMap.enabled=true; renderer.shadowMap.type=THREE.PCFSoftShadowMap;
renderer.toneMapping=THREE.ACESFilmicToneMapping; renderer.toneMappingExposure=1.0;
const scene=new THREE.Scene();
const cam=new THREE.PerspectiveCamera(36,W/H,0.1,200);
function skyGrad(top,mid,hor){const c=document.createElement('canvas');c.width=4;c.height=256;const g=c.getContext('2d');
  const gr=g.createLinearGradient(0,0,0,256);gr.addColorStop(0,top);gr.addColorStop(0.55,mid);gr.addColorStop(1,hor);
  g.fillStyle=gr;g.fillRect(0,0,4,256);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;scene.background=t;}
function keyLight(col,I,size=5){const l=new THREE.DirectionalLight(C(col),I);l.castShadow=true;l.shadow.mapSize.set(2048,2048);
  l.shadow.camera.left=-size;l.shadow.camera.right=size;l.shadow.camera.top=size;l.shadow.camera.bottom=-size;l.shadow.camera.near=0.5;l.shadow.camera.far=60;l.shadow.bias=-0.0004;l.shadow.radius=4;
  scene.add(l);scene.add(l.target);return l;}
const mat=(c,o={})=>new THREE.MeshStandardMaterial(Object.assign({color:C(c),roughness:0.9},o));
function box(w,h,d,m,x=0,y=0,z=0,parent=scene){const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y,z);b.castShadow=true;b.receiveShadow=true;parent.add(b);return b;}
function cylM(r1,r2,h,m,x=0,y=0,z=0,seg=16,parent=scene){const b=new THREE.Mesh(new THREE.CylinderGeometry(r1,r2,h,seg),m);b.position.set(x,y,z);b.castShadow=true;b.receiveShadow=true;parent.add(b);return b;}
function canvasTex(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');draw(g,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return {t,c,g,redraw:(fn)=>{fn(g,w,h);t.needsUpdate=true;}};}
function glowSprite(col,scale,op=0.9){const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');const gr=g.createRadialGradient(64,64,0,64,64,64);
  const k=C(col);const rgb=`${Math.round(k.r*255)},${Math.round(k.g*255)},${Math.round(k.b*255)}`;
  gr.addColorStop(0,`rgba(${rgb},${op})`);gr.addColorStop(0.4,`rgba(${rgb},${op*0.35})`);gr.addColorStop(1,`rgba(${rgb},0)`);g.fillStyle=gr;g.fillRect(0,0,128,128);
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;
  const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:t,blending:THREE.AdditiveBlending,depthWrite:false,transparent:true}));sp.scale.set(scale,scale,1);scene.add(sp);return sp;}
let seed=11;const rnd=()=>{seed=(seed*16807)%2147483647;return (seed-1)/2147483646};
// ---- poses (local space, faces -z) ----
const gait=(u)=>{u=((u%1)+1)%1; if(u<0.5){return [0.225-(u/0.5)*0.45,0]} const w=(u-0.5)/0.5; return [-0.225+w*0.45,Math.sin(Math.PI*w)*0.12]};
function pStand(){return {hip:V3(0,0.76,0),handL:V3(-0.3,0.74,0.02),handR:V3(0.3,0.74,0.02),footL:V3(-0.14,0.05,0),footR:V3(0.14,0.05,0),headDy:0,eyeDy:0,leanZ:0,headDz:0}}
function pWalk(phase,amt=1){const gL=gait(phase),gR=gait(phase+0.5),s=Math.sin(phase*Math.PI*2)*amt,bob=amt*0.02*Math.abs(s);
  return {hip:V3(0,0.76+bob,0),handL:V3(-0.3,0.74,0.2*s),handR:V3(0.3,0.74,-0.2*s),footL:V3(-0.14,0.05+gL[1]*amt,-gL[0]*amt),footR:V3(0.14,0.05+gR[1]*amt,-gR[0]*amt),headDy:0,eyeDy:0,leanZ:-0.04,headDz:0}}
function pSit(seat=0.5,footZ=-0.42,footY=0.05){return {hip:V3(0,seat,0.04),handL:V3(-0.22,seat+0.12,-0.3),handR:V3(0.22,seat+0.12,-0.3),footL:V3(-0.15,footY,footZ),footR:V3(0.15,footY,footZ),headDy:0,eyeDy:0,leanZ:-0.06,headDz:0,pLL:V3(0,1,-1),pLR:V3(0,1,-1)}}
function mix(a,b,u){const o={};for(const k in a){const x=a[k],y=b[k];if(x&&x.isVector3&&y&&y.isVector3)o[k]=x.clone().lerp(y,u);else if(typeof x==='number'&&typeof y==='number')o[k]=lerp(x,y,u);else o[k]=u<0.5?x:(y===undefined?x:y);}
  for(const k in b) if(!(k in o)) o[k]=b[k]; return o;}
const tmpv=new THREE.Vector3();
function toScreen(v){tmpv.copy(v).project(cam);return [(tmpv.x*0.5+0.5)*960+60,(-tmpv.y*0.5+0.5)*898+215];}
// ---- text (typewriter) and counter ----
let SC=[];
function initText(list){
  SC=list; const root=document.getElementById('txt'); root.innerHTML='';
  SC.forEach(s=>{
    const d=document.createElement('div'); d.className='t'; d.style.fontSize=s.fs+'px';
    let html='';
    s.words.forEach(w=>{html+='<span class="w">';w.forEach(ch=>{html+='<span class="c'+(ch.h?' h':'')+'">'+ch.c+'</span>';});html+='</span> ';});
    d.innerHTML=html; root.appendChild(d); s.el=d; s.n=s.words.reduce((a,w)=>a+w.length,0); s.cs=[...d.querySelectorAll('.c')]; s.shown=-1;
  });
}
function textFor(t){
  SC.forEach((s,i)=>{
    let o=0; if(t>=s.a&&t<s.b){o=Math.min(i===0?1:cl((t-s.a)/0.15),i===SC.length-1?1:cl((s.b-t)/0.15));}
    s.el.style.opacity=o;
    if(o>0){const cnt=Math.floor(cl((t-s.ta)/s.td)*s.n+0.0001); if(cnt!==s.shown){s.cs.forEach((c,k)=>{c.style.opacity=k<cnt?1:0});s.shown=cnt;}}
  });
}
const sceneAt=t=>(SC.findIndex(q=>t>=q.a&&t<q.b)+1)||SC.length;
const counter=txt=>{document.getElementById('yr').textContent=txt||'';};
"""

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:var(--bg,#F4EDE0)}
body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Lato',sans-serif}
#cv{position:absolute;left:60px;top:215px;width:960px;height:898px;border-radius:44px}
#ov{position:absolute;left:0;top:0;width:1080px;height:1920px;pointer-events:none}
#yr{position:absolute;left:110px;top:262px;font-weight:700;font-size:32px;letter-spacing:5px;color:var(--yrc,#F4EDE0);opacity:0.95;text-shadow:0 2px 8px rgba(0,0,0,.25)}
#txt{position:absolute;left:90px;top:1222px;width:900px;height:270px}
.t{position:absolute;left:0;top:0;width:900px;font-family:'Fraunces',serif;font-weight:700;line-height:1.13;color:var(--tx,#2A211A);letter-spacing:-0.005em;opacity:0}
.w{white-space:nowrap} .c{opacity:0} .c.h{color:var(--ac,#B5532A);font-style:italic}
.handle{position:absolute;left:90px;bottom:400px;font-weight:700;letter-spacing:.04em;color:var(--mu,#6B5B4B);font-size:34px}
"""

def page(js, extra_css="", overlay=""):
    return f"""<html><head><style>{FONT_CSS}{CSS}{extra_css}</style></head><body>
<canvas id="cv" width="1080" height="1010"></canvas>
<div id="ov">{overlay}</div><div id="yr"></div><div id="txt"></div>
<div class="handle">@projectnevergiveup</div>
<script type="module">{HEAD}{RIG}{js}
window.init=(l)=>{{initText(l); if(window.onInit) window.onInit(l);}}; window.setT=setT; window.READY=true;</script></body></html>"""
