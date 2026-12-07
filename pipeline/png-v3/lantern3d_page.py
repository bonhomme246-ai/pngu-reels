"""3D (Three.js) page for 'The Lantern'. Reuses the character rig from the Wrong Wall page."""
from core import FONT_CSS
from ww3d_page import JS as WW

RIG = WW[WW.index("// ---------- character"):WW.index("// ---------- carried ladder")]

HEAD = r"""
import * as THREE from './three_pkg/node_modules/three/build/three.module.js';
const DEF={bg:'#F4EDE0',text:'#2A211A',accent:'#B5532A',mu:'#6B5B4B',figure:'#27384c',scarf:'#F6C26B',eye:'#F4EDE0'};
const PAL=Object.assign({},DEF,window.PAL||{});
// night-world colours (this story)
const NW={skyTop:'#0c0a10',skyMid:'#171220',skyHor:'#2a1b1a',fog:'#17121c',ground:'#33281f',road:'#5a4632',stone:'#7d6a58',tree:'#120e12',figure:'#dfe6f2',
  hemiSky:'#4a5a8a',hemiGnd:'#1a1410',hemiI:0.85,moon:'#8ea4d8',moonI:1.1,lamp:'#ffb257',glow:'#ff9d3d',dawn:'#e98a4a'};
if(window.PAL&&window.PAL.figureNight) NW.figure=window.PAL.figureNight;
PAL.figure=NW.figure;
document.documentElement.style.setProperty('--bg',PAL.bg);document.documentElement.style.setProperty('--tx',PAL.text);
document.documentElement.style.setProperty('--ac',PAL.accent);document.documentElement.style.setProperty('--mu',PAL.mu);
document.body.style.background=PAL.bg;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lerp=(a,b,t)=>a+(b-a)*t;
const sm=x=>{x=cl(x);return x*x*(3-2*x)};
const eo=x=>{x=cl(x);return 1-Math.pow(1-x,3)};
const W=1080,H=1010;
const renderer=new THREE.WebGLRenderer({canvas:document.getElementById('cv'),antialias:true,preserveDrawingBuffer:true});
renderer.setPixelRatio(1); renderer.setSize(W,H,false);
renderer.shadowMap.enabled=true; renderer.shadowMap.type=THREE.PCFSoftShadowMap;
renderer.toneMapping=THREE.ACESFilmicToneMapping; renderer.toneMappingExposure=1.0;
const scene=new THREE.Scene();
(function(){const c=document.createElement('canvas');c.width=4;c.height=256;const g=c.getContext('2d');
  const gr=g.createLinearGradient(0,0,0,256);gr.addColorStop(0,NW.skyTop);gr.addColorStop(0.6,NW.skyMid);gr.addColorStop(1,NW.skyHor);
  g.fillStyle=gr;g.fillRect(0,0,4,256);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;scene.background=t;})();
scene.fog=new THREE.Fog(new THREE.Color(NW.fog),4,17);
const cam=new THREE.PerspectiveCamera(32,W/H,0.1,160);
const hemi=new THREE.HemisphereLight(new THREE.Color(NW.hemiSky),new THREE.Color(NW.hemiGnd),NW.hemiI);scene.add(hemi);
const moon=new THREE.DirectionalLight(new THREE.Color(NW.moon),NW.moonI);
moon.castShadow=true;moon.shadow.mapSize.set(1024,1024);
moon.shadow.camera.left=-4;moon.shadow.camera.right=4;moon.shadow.camera.top=4;moon.shadow.camera.bottom=-4;moon.shadow.camera.near=1;moon.shadow.camera.far=30;moon.shadow.bias=-0.0005;
scene.add(moon);scene.add(moon.target);
const lamp=new THREE.PointLight(new THREE.Color(NW.lamp),8,6,2);lamp.castShadow=false;scene.add(lamp);
const headL=new THREE.PointLight(new THREE.Color('#ffc58a'),0.9,3.2,2);scene.add(headL);
"""

WORLD = r"""
// ---------- world ----------
const ground=new THREE.Mesh(new THREE.PlaneGeometry(400,400),new THREE.MeshStandardMaterial({color:new THREE.Color(NW.ground),roughness:1}));
ground.rotation.x=-Math.PI/2;ground.receiveShadow=true;scene.add(ground);
const road=new THREE.Mesh(new THREE.PlaneGeometry(2.3,400),new THREE.MeshStandardMaterial({color:new THREE.Color(NW.road),roughness:0.95}));
road.rotation.x=-Math.PI/2;road.position.y=0.01;road.receiveShadow=true;scene.add(road);
// road edge markers + trees, placed every metre along the way (z negative = ahead)
const stoneM=new THREE.MeshStandardMaterial({color:new THREE.Color(NW.stone),roughness:0.9});
const treeM=new THREE.MeshStandardMaterial({color:new THREE.Color(NW.tree),roughness:1});
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return (seed-1)/2147483646};
const worldItems=[];
for(let i=-14;i<90;i++){
  const z=-i*1.25;
  [-1,1].forEach(side=>{
    if(side<0&&rnd()<0.85){
      const g=new THREE.Group();
      const b=new THREE.Mesh(new THREE.CylinderGeometry(0.13,0.17,0.46,9),stoneM);b.position.y=0.23;b.castShadow=true;b.receiveShadow=true;g.add(b);
      const c=new THREE.Mesh(new THREE.SphereGeometry(0.14,10,8,0,Math.PI*2,0,Math.PI/2),stoneM);c.position.y=0.46;c.castShadow=true;g.add(c);
      g.position.set(side*(1.55+rnd()*0.25),0,z+rnd()*0.6);scene.add(g);worldItems.push(g);
    }
    if(rnd()<0.55){
      const g=new THREE.Group();const h=2.2+rnd()*2.4;
      const trunk=new THREE.Mesh(new THREE.CylinderGeometry(0.08,0.14,h,7),treeM);trunk.position.y=h/2;trunk.castShadow=true;g.add(trunk);
      const crown=new THREE.Mesh(new THREE.ConeGeometry(0.9+rnd()*0.5,h*0.9,8),treeM);crown.position.y=h*0.95;crown.castShadow=true;g.add(crown);
      g.position.set(side*(side>0?7.5+rnd()*5:3.2+rnd()*5),0,z+rnd()*1.2);scene.add(g);worldItems.push(g);
    }
  });
}
// small pebbles on the road so the light has something to catch
const pebM=new THREE.MeshStandardMaterial({color:new THREE.Color('#6d5a45'),roughness:1});
for(let i=0;i<260;i++){const m=new THREE.Mesh(new THREE.DodecahedronGeometry(0.03+rnd()*0.045,0),pebM);m.position.set((rnd()-0.5)*2.1,0.03,-rnd()*120+14);m.castShadow=true;scene.add(m);}
// stars (follow the camera so they never pass)
const stars=(function(){const n=220,pos=new Float32Array(n*3);for(let i=0;i<n;i++){const a=rnd()*Math.PI*2,e=0.12+rnd()*1.2,r=90;pos[i*3]=Math.cos(a)*Math.cos(e)*r;pos[i*3+1]=Math.sin(e)*r*0.8+4;pos[i*3+2]=Math.sin(a)*Math.cos(e)*r;}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));
  const p=new THREE.Points(g,new THREE.PointsMaterial({color:0xfff2d8,size:2.2,sizeAttenuation:false,fog:false,transparent:true,opacity:0.8}));scene.add(p);return p;})();
// dawn glow far ahead (appears at the very end)
const dawn=(function(){const c=document.createElement('canvas');c.width=8;c.height=256;const g=c.getContext('2d');
  const gr=g.createLinearGradient(0,256,0,0);const col=new THREE.Color(NW.dawn);const rgb=`${Math.round(col.r*255)},${Math.round(col.g*255)},${Math.round(col.b*255)}`;
  gr.addColorStop(0,`rgba(${rgb},0.95)`);gr.addColorStop(0.35,`rgba(${rgb},0.4)`);gr.addColorStop(1,`rgba(${rgb},0)`);g.fillStyle=gr;g.fillRect(0,0,8,256);
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;
  const m=new THREE.Mesh(new THREE.PlaneGeometry(220,34),new THREE.MeshBasicMaterial({map:t,transparent:true,opacity:0,depthWrite:false,fog:false}));
  m.position.set(0,17,-70);scene.add(m);return m;})();
const dawnSun=new THREE.Mesh(new THREE.CircleGeometry(3.2,40),new THREE.MeshBasicMaterial({color:new THREE.Color('#ffb36a'),transparent:true,opacity:0,fog:false,depthWrite:false}));
dawnSun.position.set(-1.0,0.2,-69.5);scene.add(dawnSun);

// ---------- the lantern ----------
const lan=new THREE.Group();scene.add(lan);
const frameM=new THREE.MeshStandardMaterial({color:new THREE.Color('#3a2a20'),roughness:0.6,metalness:0.4});
const coreM=new THREE.MeshBasicMaterial({color:new THREE.Color('#ffd08a'),fog:false});
const body=new THREE.Mesh(new THREE.CylinderGeometry(0.075,0.075,0.2,14),new THREE.MeshBasicMaterial({color:new THREE.Color('#ffc46a'),fog:false,transparent:true,opacity:0.95}));lan.add(body);
const topC=new THREE.Mesh(new THREE.ConeGeometry(0.1,0.07,14),frameM);topC.position.y=0.135;lan.add(topC);
const botC=new THREE.Mesh(new THREE.CylinderGeometry(0.09,0.09,0.035,14),frameM);botC.position.y=-0.118;lan.add(botC);
const ring=new THREE.Mesh(new THREE.TorusGeometry(0.05,0.008,6,16),frameM);ring.position.y=0.19;lan.add(ring);
[0,1,2,3].forEach(i=>{const a=i*Math.PI/2+Math.PI/4;const r=new THREE.Mesh(new THREE.CylinderGeometry(0.007,0.007,0.2,5),frameM);r.position.set(Math.cos(a)*0.077,0,Math.sin(a)*0.077);lan.add(r)});
const glowTex=(function(){const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');const gr=g.createRadialGradient(128,128,0,128,128,128);
  gr.addColorStop(0,'rgba(255,190,100,0.95)');gr.addColorStop(0.25,'rgba(255,150,60,0.4)');gr.addColorStop(1,'rgba(255,120,40,0)');g.fillStyle=gr;g.fillRect(0,0,256,256);
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t;})();
const glowS=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex,blending:THREE.AdditiveBlending,depthWrite:false,fog:false,transparent:true}));lan.add(glowS);
// light pool on the road (additive decal)
const poolTex=(function(){const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');const gr=g.createRadialGradient(128,128,0,128,128,128);
  gr.addColorStop(0,'rgba(255,170,80,0.34)');gr.addColorStop(0.5,'rgba(255,140,60,0.2)');gr.addColorStop(1,'rgba(255,120,40,0)');g.fillStyle=gr;g.fillRect(0,0,256,256);
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t;})();
const pool=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:poolTex,blending:THREE.AdditiveBlending,depthWrite:false,transparent:true,fog:false}));
pool.rotation.x=-Math.PI/2;pool.position.y=0.03;scene.add(pool);
// warm motes around the lantern
const motes=[];const mg=new THREE.SphereGeometry(0.012,6,6),mm=new THREE.MeshBasicMaterial({color:0xffcf8a,transparent:true,opacity:0.7,fog:false});
for(let i=0;i<26;i++){const m=new THREE.Mesh(mg,mm);m.userData={a:rnd()*6.28,r:0.3+rnd()*1.1,y:rnd()*1.2,s:0.2+rnd()*0.4};scene.add(m);motes.push(m);}
"""

RIGTAIL = RIG

STORY = r"""
// ---------- timeline ----------
let SC=[],TL=null;
function init(list){
  SC=list; const root=document.getElementById('txt'); root.innerHTML='';
  SC.forEach(s=>{
    const d=document.createElement('div'); d.className='t'; d.style.fontSize=s.fs+'px';
    let html='';
    s.words.forEach(w=>{html+='<span class="w">';w.forEach(ch=>{html+='<span class="c'+(ch.h?' h':'')+'">'+ch.c+'</span>';});html+='</span> ';});
    d.innerHTML=html; root.appendChild(d); s.el=d; s.n=s.words.reduce((a,w)=>a+w.length,0); s.cs=[...d.querySelectorAll('.c')]; s.shown=-1;
  });
  buildTL();
}
function textFor(t){
  SC.forEach(s=>{
    let o=0; if(t>=s.a&&t<s.b){o=Math.min(cl((t-s.a)/0.25),cl((s.b-t)/0.3));}
    s.el.style.opacity=o;
    if(o>0){const cnt=Math.floor(cl((t-s.ta)/s.td)*s.n+0.0001); if(cnt!==s.shown){s.cs.forEach((c,i)=>{c.style.opacity=i<cnt?1:0});s.shown=cnt;}}
  });
}
// distance / gait tables
function buildTL(){
  const S=SC, end=S[S.length-1].b, dt=1/120, n=Math.ceil(end/dt)+2;
  const tFearA=S[2].a-0.4, walkStart=S[6].a+1.5, s8=S[7].a;
  const speed=t=>{
    if(t<walkStart){ return 0.8*(1-sm((t-tFearA)/1.2)); }
    return 0.46*sm((t-walkStart)/0.9)+0.30*sm((t-s8)/1.2);
  };
  const z=new Float32Array(n),ph=new Float32Array(n),sp=new Float32Array(n),stp=new Float32Array(n);
  let zz=0,pp=0,stepCount=0,phWalk=0;
  for(let i=0;i<n;i++){const t=i*dt,v=speed(t);zz-=v*dt;pp+=v*dt/1.0;if(t>=walkStart)phWalk+=v*dt/1.0;z[i]=zz;ph[i]=pp;sp[i]=v;stp[i]=Math.floor(phWalk*2)+ (t>=walkStart?1:0);}
  TL={z,ph,sp,stp,dt,walkStart};
}
const at=(arr,t)=>arr[Math.min(arr.length-1,Math.max(0,Math.round(t/TL.dt)))];
const gait=(u)=>{u=((u%1)+1)%1; if(u<0.5){return [0.25-(u/0.5)*0.5,0]} const w=(u-0.5)/0.5; return [-0.25+w*0.5,Math.sin(Math.PI*w)*0.13]};
const lerp3=(a,b,u)=>[lerp(a[0],b[0],u),lerp(a[1],b[1],u),lerp(a[2],b[2],u)];
function lerpPose(a,b,u){return {hy:lerp(a.hy,b.hy,u),lean:lerp(a.lean,b.lean,u),hL:lerp3(a.hL,b.hL,u),hR:lerp3(a.hR,b.hR,u),fL:lerp3(a.fL,b.fL,u),fR:lerp3(a.fR,b.fR,u),hd:lerp(a.hd,b.hd,u),ed:lerp(a.ed,b.ed,u)}}

function setT(t){
  const S=SC, id=(S.findIndex(s=>t>=s.a&&t<s.b)+1)||S.length, s=(n)=>S[n-1];
  const wz=at(TL.z,t), phase=at(TL.ph,t), v=at(TL.sp,t), amt=sm(v/0.18);
  // walk pose
  const bob=amt*0.028*Math.abs(Math.sin(phase*Math.PI*2));
  const gL=gait(phase), gR=gait(phase+0.5);
  const hyW=0.76+bob;
  const walk={hy:hyW,lean:0.02*amt,hL:[-0.3,hyW-0.02,0.2*Math.sin(phase*Math.PI*2)*amt],hR:[0.32,hyW-0.2,-0.36],
    fL:[-0.14,0.05+gL[1]*amt,-gL[0]*amt],fR:[0.14,0.05+gR[1]*amt,-gR[0]*amt],hd:0,ed:0};
  const stand=Object.assign({},walk);
  // fear pose: lantern held out and trembling, other hand at the chest
  const fearU=sm((t-(s(3).a+0.15))/0.5)*(1-sm((t-(s(4).b-0.5))/0.5));
  const jx=Math.sin(t*61)*0.012,jy=Math.cos(t*73)*0.012;
  const fear={hy:0.74,lean:-0.05,hL:[-0.14,0.74+0.5,-0.16],hR:[0.3+jx,0.74+0.2+jy,-0.62],fL:[-0.2,0.05,0.04],fR:[0.2,0.05,-0.12],hd:-2,ed:-3};
  // sitting pose: lantern set down beside him
  const sitU=sm((t-(s(5).a+0.25))/1.0)*(1-sm((t-(s(7).a+0.1))/0.9));
  const sit={hy:0.17,lean:0.0,hL:[-0.2,0.40,-0.42],hR:[0.55,0.30,-0.28],fL:[-0.18,0.05,-0.62],fR:[0.18,0.05,-0.62],hd:6,ed:4};
  let pose=lerpPose(walk,fear,fearU); pose=lerpPose(pose,sit,sitU);
  const pose2={hip:V3(0,pose.hy,0),lean:pose.lean,handL:V3(...pose.hL),handR:V3(...pose.hR),footL:V3(...pose.fL),footR:V3(...pose.fR),headDy:pose.hd,eyeDy:pose.ed,x:0,z:wz,t:t,turn:0};
  if(sitU>0.02){pose2.pLL=V3(-0.2,1,-0.3);pose2.pLR=V3(0.2,1,-0.3);pose2.pAL=V3(-1,-0.4,-0.6);pose2.pAR=V3(0.6,-0.3,-0.8);}
  else if(fearU>0.02){pose2.pAR=V3(0.8,0.6,0.2);pose2.pAL=V3(-0.5,0.2,-0.9);}
  else {pose2.pAR=V3(0.9,-0.4,0.4);pose2.pLL=V3(0,0,-1);pose2.pLR=V3(0,0,-1);}
  figure(pose2);
  // lantern hangs under the right hand (works for carrying and sitting)
  const lw=V3(pose.hR[0],pose.hR[1]-0.17,wz+pose.hR[2]);
  const sway=Math.sin(t*3.1)*0.012*(1-sitU)*(0.4+amt);
  lan.position.set(lw.x+sway,lw.y,lw.z);
  const flick=1+0.06*Math.sin(t*23)+0.04*Math.sin(t*37.3);
  // light pool: darkness feels bigger when he is afraid
  const fac=lerp(1,0.62,fearU)*lerp(1,0.78,sitU);
  lamp.position.set(lan.position.x,lan.position.y+0.05,lan.position.z);
  lamp.distance=6.0*fac; lamp.intensity=4.2*fac*flick;
  headL.position.set(0.25,pose.hy+1.0,wz-0.9); headL.intensity=0.9*(1-0.8*sitU);
  glowS.scale.setScalar(0.9*fac*flick);
  pool.position.set(lan.position.x*0.6,0.03,lan.position.z); pool.scale.set(5.2*fac*flick,5.2*fac*flick,1);
  // moon light follows
  moon.position.set(-5,7,wz+3); moon.target.position.set(0,0,wz);
  // motes
  motes.forEach(m=>{const u=m.userData;const a=u.a+t*u.s;m.position.set(lan.position.x+Math.cos(a)*u.r*fac,0.2+((u.y+t*0.08*u.s*3)%1.4),lan.position.z+Math.sin(a)*u.r*fac);});
  // camera: in front and to the right, arcing round behind him at the end
  const arc=sm((t-s(9).a-0.4)/((s(10).b-s(9).a)*0.55));
  const low=sitU;
  const ang=lerp(-0.58,1.1,arc), rad=lerp(5.1,5.6,arc);
  const camY=lerp(lerp(1.6,1.05,low),1.6,arc);
  cam.position.set(Math.cos(ang)*rad,camY,wz+Math.sin(ang)*rad);
  const tilt=sm((arc-0.72)/0.28);
  const look=lerp3([0,lerp(0.85,0.5,low),0.2],[-0.2,1.15,-6],tilt);
  cam.lookAt(look[0],look[1],wz+look[2]);
  if(id===3||id===4){const pu=fearU*0.35;cam.position.x-=pu*0.8;cam.position.z+=pu*0.4;}
  // sky
  stars.position.set(0,0,wz); stars.material.opacity=0.8*(1-0.7*arc*sm((t-s(10).a)/3));
  const dw=sm((t-(s(9).a+1.0))/((s(10).b-s(9).a)*0.9))*0.75;
  dawn.position.z=wz-70; dawn.material.opacity=dw; dawnSun.position.z=wz-69.5; dawnSun.material.opacity=dw*1.2; dawnSun.position.y=lerp(-0.2,1.1,dw/0.75);
  // step counter
  const lbl=document.getElementById('yr'); const stepN=at(TL.stp,t);
  lbl.textContent=(t>=TL.walkStart&&id>=7)?('STEP '+stepN):'';
  // fade in at the start
  document.getElementById('fade').style.opacity=cl(1-t/0.6);
  renderer.render(scene,cam);
  textFor(t);
}
window.init=init; window.setT=setT; window.READY=true;
"""

JS = HEAD + WORLD + RIGTAIL + STORY

def html():
    return f"""<html><head><style>{FONT_CSS}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:var(--bg,#F4EDE0)}}
body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Lato',sans-serif}}
#cv{{position:absolute;left:60px;top:215px;width:960px;height:898px;border-radius:44px}}
#fade{{position:absolute;left:60px;top:215px;width:960px;height:898px;border-radius:44px;background:#0c0a10;opacity:0;pointer-events:none}}
#yr{{position:absolute;left:110px;top:262px;font-weight:700;font-size:32px;letter-spacing:5px;color:#F4EDE0;opacity:0.92}}
#txt{{position:absolute;left:90px;top:1222px;width:900px;height:270px}}
.t{{position:absolute;left:0;top:0;width:900px;font-family:'Fraunces',serif;font-weight:700;line-height:1.13;color:var(--tx,#2A211A);letter-spacing:-0.005em;opacity:0}}
.w{{white-space:nowrap}} .c{{opacity:0}} .c.h{{color:var(--ac,#B5532A);font-style:italic}}
.handle{{position:absolute;left:90px;bottom:400px;font-weight:700;letter-spacing:.04em;color:var(--mu,#6B5B4B);font-size:34px}}
</style></head><body>
<canvas id="cv" width="1080" height="1010"></canvas>
<div id="fade"></div><div id="yr"></div><div id="txt"></div>
<div class="handle">@projectnevergiveup</div>
<script type="module">{JS}</script></body></html>"""
