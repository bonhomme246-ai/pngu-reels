"""3D (Three.js) version of The Wrong Wall. Writes ww3d.html; setT(t) renders one frame."""
from core import FONT_CSS

JS = r"""
import * as THREE from './three_pkg/node_modules/three/build/three.module.js';
const DEF={bg:'#2B2420',skyTop:'#241d19',skyMid:'#3a2c22',skyHor:'#7a4a28',fog:'#3a2c22',
 brickBase:'#26201c',brickRGB:[64,59,54],wall:'#ffffff',cap:'#5a4a3f',ground:'#2a211b',plain:'#3b2f27',tree:'#1a1411',tuft:'#4a3e35',
 ladder:'#CDBFA8',figure:'#fffaf0',scarf:'#F0B35A',eye:'#1a1411',text:'#FAF3E6',accent:'#F0B35A',mu:'#CDBFA8',
 hemiSky:'#fff1dc',hemiGnd:'#2a1f18',sun:'#ffd7a0',sunI:2.5,hemiI:1.0,rim:'#8fa6ff',rimI:0.5,dust:'#cdbfa8',exposure:0.92};
const PAL=Object.assign({},DEF,window.PAL||{});
const C={bg:parseInt(PAL.bg.slice(1),16)};
document.documentElement.style.setProperty('--bg',PAL.bg);document.documentElement.style.setProperty('--tx',PAL.text);
document.documentElement.style.setProperty('--ac',PAL.accent);document.documentElement.style.setProperty('--mu',PAL.mu);
document.body.style.background=PAL.bg;
const GY=1120, WT=520, D=40, HIP0=GY-76, KTOT=10.85;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lerp=(a,b,t)=>a+(b-a)*t;
const sm=x=>{x=cl(x);return x*x*(3-2*x)};
const eo=x=>{x=cl(x);return 1-Math.pow(1-x,3)};
const U=0.01;
const X=px=>(px-540)*U, Y=py=>(GY-py)*U;

// ---------- renderer / scene ----------
const W=1080,H=1010;
const renderer=new THREE.WebGLRenderer({canvas:document.getElementById('cv'),antialias:true,preserveDrawingBuffer:true});
renderer.setPixelRatio(1); renderer.setSize(W,H,false);
renderer.shadowMap.enabled=true; renderer.shadowMap.type=THREE.PCFSoftShadowMap;
renderer.toneMapping=THREE.ACESFilmicToneMapping; renderer.toneMappingExposure=PAL.exposure;
const scene=new THREE.Scene();
// gradient sky
(function(){const c=document.createElement('canvas');c.width=4;c.height=256;const g=c.getContext('2d');
  const gr=g.createLinearGradient(0,0,0,256);gr.addColorStop(0,PAL.skyTop);gr.addColorStop(0.55,PAL.skyMid);gr.addColorStop(1,PAL.skyHor);
  g.fillStyle=gr;g.fillRect(0,0,4,256);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;scene.background=t;})();
scene.fog=new THREE.Fog(new THREE.Color(PAL.fog),14,46);
const cam=new THREE.PerspectiveCamera(30,W/H,0.1,120);

// lights
const hemi=new THREE.HemisphereLight(new THREE.Color(PAL.hemiSky),new THREE.Color(PAL.hemiGnd),PAL.hemiI);scene.add(hemi);
const sun=new THREE.DirectionalLight(new THREE.Color(PAL.sun),PAL.sunI);
sun.castShadow=true; sun.shadow.mapSize.set(2048,2048);
sun.shadow.camera.left=-5;sun.shadow.camera.right=5;sun.shadow.camera.top=5;sun.shadow.camera.bottom=-5;sun.shadow.camera.near=1;sun.shadow.camera.far=30;
sun.shadow.bias=-0.0004; sun.shadow.radius=4;
scene.add(sun); scene.add(sun.target);
const rim=new THREE.DirectionalLight(new THREE.Color(PAL.rim),PAL.rimI); rim.position.set(6,8,-6); scene.add(rim);

// brick texture
function brickTex(){
  const c=document.createElement('canvas');c.width=1024;c.height=1024;const g=c.getContext('2d');
  g.fillStyle=PAL.brickBase;g.fillRect(0,0,1024,1024);
  const rh=64,bw=170;
  for(let r=0;r<16;r++){for(let b=-1;b<7;b++){
    const x=b*bw+(r%2?bw/2:0), y=r*rh;
    const v=Math.random()*22-8,B=PAL.brickRGB; g.fillStyle=`rgb(${Math.round(B[0]+v)},${Math.round(B[1]+v*0.9)},${Math.round(B[2]+v*0.8)})`;
    g.fillRect(x+4,y+4,bw-8,rh-8);}}
  const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(6.67,1);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t;}
function bumpTex(){
  const c=document.createElement('canvas');c.width=1024;c.height=1024;const g=c.getContext('2d');
  g.fillStyle='#000';g.fillRect(0,0,1024,1024);const rh=64,bw=170;g.fillStyle='#fff';
  for(let r=0;r<16;r++)for(let b=-1;b<7;b++){const x=b*bw+(r%2?bw/2:0),y=r*rh;g.fillRect(x+6,y+6,bw-12,rh-12);}
  const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(6.67,1);t.anisotropy=8;return t;}
const WH=6.0;
const wallMat=new THREE.MeshStandardMaterial({map:brickTex(),bumpMap:bumpTex(),bumpScale:3.0,roughness:0.95,color:0xffffff});
const wall=new THREE.Mesh(new THREE.BoxGeometry(30,WH,1.2),wallMat);
wall.position.set(0,WH/2,-0.9); wall.castShadow=true; wall.receiveShadow=true; scene.add(wall);
const cap=new THREE.Mesh(new THREE.BoxGeometry(30,0.14,1.4),new THREE.MeshStandardMaterial({color:new THREE.Color(PAL.cap),roughness:0.9}));
cap.position.set(0,WH+0.05,-0.9);cap.castShadow=true;cap.receiveShadow=true;scene.add(cap);
// ground in front
const gm=new THREE.MeshStandardMaterial({color:new THREE.Color(PAL.ground),roughness:1});
const ground=new THREE.Mesh(new THREE.PlaneGeometry(120,80),gm);ground.rotation.x=-Math.PI/2;ground.position.set(0,0,12);ground.receiveShadow=true;scene.add(ground);
// plain beyond the wall (a little lower than the top)
const plain=new THREE.Mesh(new THREE.PlaneGeometry(200,200),new THREE.MeshStandardMaterial({color:new THREE.Color(PAL.plain),roughness:1}));
plain.rotation.x=-Math.PI/2;plain.position.set(0,WH-0.9,-100);plain.receiveShadow=true;scene.add(plain);
// dead tree + tufts
const treeMat=new THREE.MeshStandardMaterial({color:new THREE.Color(PAL.tree),roughness:1});
function branch(a,b,r){const m=new THREE.Mesh(new THREE.CylinderGeometry(r*0.7,r,1,8),treeMat);const d=new THREE.Vector3().subVectors(b,a);m.position.copy(a).addScaledVector(d,0.5);m.scale.set(1,d.length(),1);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().normalize());m.castShadow=true;return m;}
const base=new THREE.Vector3(2.2,WH-0.9,-7);
[[0,0,0, 0,1.6,0,0.07],[0,1.1,0, -0.5,1.7,0.1,0.04],[0,1.3,0, 0.5,1.9,-0.1,0.04],[ -0.5,1.7,0.1, -0.8,2.0,0.1,0.025]].forEach(a=>{const br=branch(base.clone().add(new THREE.Vector3(a[0],a[1],a[2])),base.clone().add(new THREE.Vector3(a[3],a[4],a[5])),a[6]);br.userData.A=true;scene.add(br)});
for(let i=0;i<40;i++){const m=new THREE.Mesh(new THREE.ConeGeometry(0.05,0.28,5),new THREE.MeshStandardMaterial({color:new THREE.Color(PAL.tuft),roughness:1}));m.position.set((Math.random()-0.5)*20,WH-0.9+0.14,-2-Math.random()*14);m.userData.A=true;scene.add(m);}
// dust motes
const dust=[];const dg=new THREE.SphereGeometry(0.014,6,6),dm=new THREE.MeshBasicMaterial({color:new THREE.Color(PAL.dust),transparent:true,opacity:0.28});
for(let i=0;i<60;i++){const m=new THREE.Mesh(dg,dm);m.userData={x:(Math.random()-0.5)*12,y:Math.random()*7+0.5,z:(Math.random()-0.2)*6-1,s:0.1+Math.random()*0.2,ph:Math.random()*6};scene.add(m);dust.push(m);}

// ladder (leans against the wall)
const TOPY=WH+0.45, LZ0=0.55, LZT=-0.2; // z at ground, z at top
const lz=y=>lerp(LZ0,LZT,cl(y/TOPY));
const ladMat=new THREE.MeshStandardMaterial({color:new THREE.Color(PAL.ladder),roughness:0.7});
(function(){
  const g=new THREE.Group();
  [-0.5,0.5].forEach(x=>{const a=new THREE.Vector3(x,0,LZ0),b=new THREE.Vector3(x,TOPY,LZT);const m=new THREE.Mesh(new THREE.CylinderGeometry(0.045,0.045,1,10),ladMat);const d=new THREE.Vector3().subVectors(b,a);m.position.copy(a).addScaledVector(d,0.5);m.scale.set(1,d.length(),1);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().normalize());m.castShadow=true;m.receiveShadow=true;g.add(m);});
  for(let i=0;i<16;i++){const y=0.02+i*(D*U);if(y>TOPY-0.1)break;const m=new THREE.Mesh(new THREE.CylinderGeometry(0.03,0.03,1.0,8),ladMat);m.rotation.z=Math.PI/2;m.position.set(0,y,lz(y));m.castShadow=true;g.add(m);}
  g.userData.A=true;scene.add(g);
})();

// ---------- character (local space: faces -z; group rotated for turn) ----------
const cream=new THREE.MeshStandardMaterial({color:new THREE.Color(PAL.figure),roughness:0.5,metalness:0});
const amber=new THREE.MeshStandardMaterial({color:new THREE.Color(PAL.scarf),roughness:0.6});
const eyeM=new THREE.MeshStandardMaterial({color:new THREE.Color(PAL.eye),roughness:0.3});
const fgp=new THREE.Group();scene.add(fgp);
const cyl=(r)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,1,14),cream);m.castShadow=true;fgp.add(m);return m};
const sph=(r)=>{const m=new THREE.Mesh(new THREE.SphereGeometry(r,20,16),cream);m.castShadow=true;fgp.add(m);return m};
const P={torso:cyl(0.095),shoulder:cyl(0.065),hipbar:cyl(0.07),
  aL1:cyl(0.055),aL2:cyl(0.05),aR1:cyl(0.055),aR2:cyl(0.05),lL1:cyl(0.062),lL2:cyl(0.056),lR1:cyl(0.062),lR2:cyl(0.056)};
const J={};['sL','sR','eL','eR','hL','hR','kL','kR','fL','fR','hipL','hipR','neckb','chest'].forEach(n=>{J[n]=sph(n[0]=='h'||n[0]=='f'?0.07:0.06)});
const head=sph(0.26);
const eyeL=new THREE.Mesh(new THREE.SphereGeometry(0.035,12,10),eyeM),eyeR=eyeL.clone();fgp.add(eyeL,eyeR);
const scarf=new THREE.Mesh(new THREE.TorusGeometry(0.15,0.052,12,28),amber);scarf.rotation.x=Math.PI/2;scarf.castShadow=true;fgp.add(scarf);
const tail1=new THREE.Mesh(new THREE.CylinderGeometry(0.05,0.045,1,10),amber),tail2=new THREE.Mesh(new THREE.CylinderGeometry(0.045,0.03,1,10),amber);tail1.castShadow=tail2.castShadow=true;fgp.add(tail1,tail2);
const V3=(x,y,z)=>new THREE.Vector3(x,y,z);
function seg(m,a,b){const d=new THREE.Vector3().subVectors(b,a);m.position.copy(a).addScaledVector(d,0.5);m.scale.set(1,Math.max(0.001,d.length()),1);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().normalize());}
// 3D two-bone IK with a pole vector (direction the joint bends toward)
function ik3(S,T,l1,l2,pole){
  const d3=new THREE.Vector3().subVectors(T,S); let d=d3.length();
  const mx=l1+l2-0.005; if(d>mx){d3.multiplyScalar(mx/d);d=mx}
  const mn=Math.abs(l1-l2)+0.01; if(d<mn){d=mn}
  const dir=d3.clone().normalize();
  const a=(l1*l1-l2*l2+d*d)/(2*d), h=Math.sqrt(Math.max(0,l1*l1-a*a));
  const pp=pole.clone().sub(dir.clone().multiplyScalar(pole.dot(dir))); if(pp.lengthSq()<1e-6) pp.set(0,0,-1); pp.normalize();
  const E=S.clone().addScaledVector(dir,a).addScaledVector(pp,h);
  return [E,S.clone().add(d3)];
}
// j: hip, lean, handL/handR/footL/footR (local Vector3), poles, headDy, eyeDy, t
function figure(o){
  const hip=o.hip, neck=hip.clone().add(V3(o.lean||0,0.62,0));
  const sL=neck.clone().add(V3(-0.2,0,0)), sR=neck.clone().add(V3(0.2,0,0));
  const hL=hip.clone().add(V3(-0.12,0,0)), hR=hip.clone().add(V3(0.12,0,0));
  const aL=ik3(sL,o.handL,0.34,0.34,o.pAL||V3(-1,-0.3,0.4)), aR=ik3(sR,o.handR,0.34,0.34,o.pAR||V3(1,-0.3,0.4));
  const lL=ik3(hL,o.footL,0.38,0.38,o.pLL||V3(-0.5,0,-1)), lR=ik3(hR,o.footR,0.38,0.38,o.pLR||V3(0.5,0,-1));
  seg(P.torso,hip,neck);seg(P.shoulder,sL,sR);seg(P.hipbar,hL,hR);
  seg(P.aL1,sL,aL[0]);seg(P.aL2,aL[0],aL[1]);seg(P.aR1,sR,aR[0]);seg(P.aR2,aR[0],aR[1]);
  seg(P.lL1,hL,lL[0]);seg(P.lL2,lL[0],lL[1]);seg(P.lR1,hR,lR[0]);seg(P.lR2,lR[0],lR[1]);
  J.sL.position.copy(sL);J.sR.position.copy(sR);J.eL.position.copy(aL[0]);J.eR.position.copy(aR[0]);
  J.hL.position.copy(aL[1]);J.hR.position.copy(aR[1]);J.kL.position.copy(lL[0]);J.kR.position.copy(lR[0]);
  J.fL.position.copy(lL[1]).add(V3(0,-0.02,-0.05));J.fR.position.copy(lR[1]).add(V3(0,-0.02,-0.05));
  J.fL.scale.set(1,0.75,1.5);J.fR.scale.set(1,0.75,1.5);
  J.hipL.position.copy(hL);J.hipR.position.copy(hR);J.neckb.position.copy(neck);
  J.chest.position.copy(hip.clone().add(V3(0,0.34,0)));J.chest.scale.set(1.5,2.6,1.2);
  const hc=neck.clone().add(V3(o.headDx||0,0.34-(o.headDy||0)*0.01,0.02));
  head.position.copy(hc);
  const ey=hc.y+0.01-(o.eyeDy||0)*0.01;
  eyeL.position.set(hc.x-0.09,ey,hc.z-0.224);eyeR.position.set(hc.x+0.09,ey,hc.z-0.224);
  scarf.position.copy(neck).add(V3(0,0,0.02));
  const wv=Math.sin((o.t||0)*5)*0.06;
  const t0=neck.clone().add(V3(0.1,0.02,0.15)), t1=t0.clone().add(V3(0.05+wv,-0.22,0.06)), t2=t1.clone().add(V3(0.06+wv*1.6,-0.22,0.05));
  seg(tail1,t0,t1);seg(tail2,t1,t2);
  fgp.position.set(o.x||0,o.y0||0,o.z);fgp.rotation.y=o.turn||0;
}

// ---------- carried ladder, hills, sun (world B) ----------
function buildLadder(len,w){
  const g=new THREE.Group();
  [-w/2,w/2].forEach(x=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(0.045,0.045,len,10),ladMat);m.position.set(x,0,0);m.castShadow=true;g.add(m)});
  for(let i=0;i<Math.floor(len/0.4);i++){const m=new THREE.Mesh(new THREE.CylinderGeometry(0.03,0.03,w,8),ladMat);m.rotation.z=Math.PI/2;m.position.set(0,-len/2+0.25+i*0.4,0);m.castShadow=true;g.add(m)}
  return g;
}
const carry=buildLadder(2.6,0.7); scene.add(carry);
const GB=new THREE.Group(); scene.add(GB);
const hillMat=new THREE.MeshStandardMaterial({color:new THREE.Color(PAL.hill||PAL.cap),roughness:1});
[[-34,-70,28,5],[26,-78,34,6],[-6,-96,40,4.5]].forEach(h=>{const m=new THREE.Mesh(new THREE.SphereGeometry(1,24,12),hillMat);m.scale.set(h[2],h[3],14);m.position.set(h[0],-1.2,h[1]);GB.add(m)});
const pathM=new THREE.Mesh(new THREE.PlaneGeometry(2.6,140),new THREE.MeshStandardMaterial({color:new THREE.Color(PAL.path||PAL.ground),roughness:1}));
pathM.rotation.x=-Math.PI/2;pathM.position.set(0,0.012,-55);pathM.receiveShadow=true;GB.add(pathM);
const sunDisc=new THREE.Mesh(new THREE.CircleGeometry(1,48),new THREE.MeshBasicMaterial({color:new THREE.Color(PAL.sunDisc||PAL.accent),fog:false}));
sunDisc.position.set(-1.5,4,-88);GB.add(sunDisc);
(function(){const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');const gr=g.createRadialGradient(128,128,0,128,128,128);
  const col=new THREE.Color(PAL.sunDisc||PAL.accent);const rgb=`${Math.round(col.r*255)},${Math.round(col.g*255)},${Math.round(col.b*255)}`;
  gr.addColorStop(0,`rgba(${rgb},0.9)`);gr.addColorStop(0.35,`rgba(${rgb},0.35)`);gr.addColorStop(1,`rgba(${rgb},0)`);g.fillStyle=gr;g.fillRect(0,0,256,256);
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;
  const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:t,blending:THREE.AdditiveBlending,depthWrite:false,fog:false,transparent:true}));
  sp.scale.set(70,70,1);sp.position.set(-1.5,4,-87);GB.add(sp);window._glow=sp;})();
// second sky for the sunrise world
const bgB=(function(){const c=document.createElement('canvas');c.width=4;c.height=256;const g=c.getContext('2d');
  const gr=g.createLinearGradient(0,0,0,256);gr.addColorStop(0,PAL.skyTop);gr.addColorStop(0.45,PAL.skyMid);gr.addColorStop(0.68,PAL.skyHor);gr.addColorStop(1,PAL.skyHor);
  g.fillStyle=gr;g.fillRect(0,0,4,256);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t;})();
const bgA=scene.background;
// warm light that comes up from the front while he stands (scene 8)
const glowL=new THREE.PointLight(new THREE.Color(PAL.accent),0,0,2);glowL.position.set(0,4.2,7);scene.add(glowL);
const worldA=[wall,cap,plain,...scene.children.filter(o=>o.userData&&o.userData.A)];

// ---------- animation state (same timeline as the 2D version) ----------
function lr(kk){const n=Math.floor(kk),f=kk-n;return n+sm(Math.min(1,f*2))}
function climbPx(k,t,trem){
  const hy=HIP0-k*D, jx=trem?Math.sin(t*70)*2.4:0, jy=trem?Math.cos(t*83)*1.6:0;
  const x=540+Math.sin(k*Math.PI)*3+jx;
  return {x:x,y:hy+jy,handL:[515+jx,HIP0-86-lr(k)*D],handR:[565+jx,HIP0-86-lr(k-0.5)*D],footL:[522,HIP0+74-lr(k-0.5)*D],footR:[558,HIP0+74-lr(k)*D]};
}
// px pose -> local 3D figure input at depth zf (targets follow the leaning ladder)
function poseFromPx(pp,zf,t,extra){
  const hip=V3(X(pp.x),Y(pp.y),0);
  const tg=(p,dz)=>V3(X(p[0]),Y(p[1]),(extra&&extra.flat)?0:(lz(Y(p[1]))-zf+dz));
  return Object.assign({hip:hip,x:0,z:zf,t:t,
    handL:tg(pp.handL,0.0),handR:tg(pp.handR,0.0),footL:tg(pp.footL,0.05),footR:tg(pp.footR,0.05)},extra||{});
}
let SC=[];
const chipEls=[],bubEls=[];
function init(list){
  SC=list; const root=document.getElementById('txt'); root.innerHTML='';
  SC.forEach(s=>{
    const d=document.createElement('div'); d.className='t'; d.style.fontSize=s.fs+'px';
    let html='';
    s.words.forEach(w=>{html+='<span class="w">';w.forEach(ch=>{html+='<span class="c'+(ch.h?' h':'')+'">'+ch.c+'</span>';});html+='</span> ';});
    d.innerHTML=html; root.appendChild(d); s.el=d; s.n=s.words.reduce((a,w)=>a+w.length,0); s.cs=[...d.querySelectorAll('.c')]; s.shown=-1;
  });
  const ov=document.getElementById('ov'); ov.innerHTML='';
  ['SLEEP','WEEKENDS','FRIENDS'].forEach(t=>{const e=document.createElement('div');e.className='chip';e.textContent=t;ov.appendChild(e);chipEls.push(e)});
  ['Don’t stop now','You’re so close'].forEach(t=>{const e=document.createElement('div');e.className='bub';e.textContent=t;ov.appendChild(e);bubEls.push(e)});
}
function textFor(t){
  SC.forEach(s=>{
    let o=0; if(t>=s.a&&t<s.b){o=Math.min(cl((t-s.a)/0.25),cl((s.b-t)/0.3));}
    s.el.style.opacity=o;
    if(o>0){const cnt=Math.floor(cl((t-s.ta)/s.td)*s.n+0.0001); if(cnt!==s.shown){s.cs.forEach((c,i)=>{c.style.opacity=i<cnt?1:0});s.shown=cnt;}}
  });
}
const charT=(s,idx)=>s.ta+(idx/s.n)*s.td;
const tmpv=new THREE.Vector3();
function toScreen(v){tmpv.copy(v).project(cam);return [(tmpv.x*0.5+0.5)*W,(-tmpv.y*0.5+0.5)*H+200];}
function ik2dummy(){}

function setT(t){
  const S=SC, endOf=n=>S[n-1].b, startOf=n=>S[n-1].a;
  const idx=S.findIndex(s=>t>=s.a&&t<s.b), i=idx<0?S.length-1:idx, sc=S[i], p=cl((t-sc.a)/(sc.b-sc.a)), id=sc.id;
  const s5=S[4], s7=S[6], s8=S[7], s9=S[8], s10=S[9];
  const kAt=tt=>{
    const pts=[[startOf(1),0],[endOf(1),2.4],[endOf(2),5.6],[endOf(3),7.4],[endOf(4),9.9],[startOf(5)+(endOf(5)-startOf(5))*0.5,KTOT]];
    if(tt<=pts[0][0]) return 0;
    for(let j=1;j<pts.length;j++){ if(tt<=pts[j][0]){const u=(tt-pts[j-1][0])/(pts[j][0]-pts[j-1][0]);return lerp(pts[j-1][1],pts[j][1],u)} }
    return KTOT;
  };
  const tsw=s9.a+0.35;                       // world switch moment (fade through bg)
  const inB=t>=tsw;
  worldA.forEach(o=>o.visible=!inB); GB.visible=inB; carry.visible=inB; fgp.visible=true;
  scene.background=inB?bgB:bgA;
  const baseSun=PAL.sunI, baseHemi=PAL.hemiI;
  let hipY=0, focusZ=0;
  if(!inB){
    const k=kAt(t), trem=(id===4)||(id===5&&p<0.2);
    let pp=climbPx(k,t,trem), zf=lz(Y(pp.y))+0.16, extra={}, turn=0, y0=0;
    if(id===5){const u=sm((t-s5.a-(s5.b-s5.a)*0.5)/((s5.b-s5.a)*0.4)); extra.headDy=-5*u;}
    const top=climbPx(KTOT,t,false), zTop=lz(Y(top.y))+0.16;
    if(id===6||id===7||id===8){
      const s6=S[5]; const u6=id===6?sm(p*1.6):1; extra.headDy=-5+u6*10;
      pp=Object.assign({},top); pp.y+=u6*6; zf=zTop;
    }
    if(id===7){
      const u=sm((t-s7.a)/0.9), sw=Math.sin(t*2.2)*5, hip=lerp(top.y+6,WT-12,u);
      pp={x:540,y:hip,handL:[lerp(top.handL[0],516,u),lerp(top.handL[1]+6,hip-4,u)],handR:[lerp(top.handR[0],564,u),lerp(top.handR[1]+6,hip-4,u)],
          footL:[lerp(top.footL[0],522,u)+sw*0.5,lerp(top.footL[1]+6,hip+72+sw,u)],footR:[lerp(top.footR[0],558,u)-sw*0.5,lerp(top.footR[1]+6,hip+72-sw,u)]};
      zf=lerp(zTop,-0.1,u); turn=Math.PI*sm((t-s7.a-0.05)/0.8); extra.headDy=7; extra.eyeDy=5; extra.flat=u>0.98;
      if(u>0.5){extra.pLL=V3(-0.3,0,-1);extra.pLR=V3(0.3,0,-1);extra.pAL=V3(-1,0,-0.3);extra.pAR=V3(1,0,-0.3);}
    }
    if(id===8){
      const u=sm((t-s8.a)/1.1), hipPx=lerp(WT-12,WT-76,u);
      const nk=hipPx-62;
      pp={x:540,y:hipPx,handL:[lerp(516,486,u),lerp(hipPx-4,nk-52,u)],handR:[lerp(564,594,u),lerp(hipPx-4,nk-52,u)],
          footL:[lerp(522,524,u),lerp(hipPx+72,WT,u)],footR:[lerp(558,556,u),lerp(hipPx+72,WT,u)]};
      zf=lerp(-0.1,-0.75,u); turn=Math.PI; extra.headDy=lerp(7,-2,u); extra.eyeDy=lerp(5,-2,u); extra.flat=true;
      extra.pLL=V3(-0.3,0,-1);extra.pLR=V3(0.3,0,-1);extra.pAL=V3(-1,-0.2,-0.2);extra.pAR=V3(1,-0.2,-0.2);
    }
    const fo=poseFromPx(pp,zf,t,extra); fo.turn=turn; figure(fo);
    carry.visible=false;
    hipY=Y(pp.y);
    // lights follow
    sun.position.set(-4.5,hipY+5.5,6.5); sun.target.position.set(0,hipY,zf);
    let dimU=0; if(id===6) dimU=0.5*sm(p*1.5); if(id===7) dimU=lerp(0.5,1,sm((t-s7.a)/0.9)); if(id===8) dimU=1-sm((t-s8.a)/1.0);
    sun.intensity=baseSun*lerp(1,0.55,dimU); hemi.intensity=baseHemi*lerp(1,0.7,dimU);
    glowL.intensity=(id===8)?60*sm((t-s8.a-0.3)/1.4):0;
    // camera
    const rise=(id===5)?sm((t-s5.a-(s5.b-s5.a)*0.35)/((s5.b-s5.a)*0.5)):(id>5?1:0);
    let dist=lerp(9.0,6.8,rise), drift=Math.sin(t*0.35)*0.6, tx=0, ty=hipY+0.45+rise*0.9, cx=-2.4+drift-rise*0.8, cy=ty+0.2+rise*0.9;
    if(id===8){const u=sm((t-s8.a)/1.4); dist=lerp(6.8,6.0,u); cy=lerp(cy,hipY+0.2,u); ty=lerp(ty,hipY+0.9,u); cx=lerp(cx,-1.2+drift,u);}
    cam.position.set(cx,cy,dist); cam.lookAt(tx,ty+rise*0.2,0);
    // falling words (screen-projected)
    const s2=S[1];
    [0,1,2].forEach(ci=>{
      const t0=charT(s2,s2.chipIdx[ci]), dt=t-t0, el=chipEls[ci];
      if(dt>0&&dt<2.2&&id<=3){
        const k0=kAt(t0), p0=climbPx(k0,t0,false);
        const w0=V3((p0.x-540)*U+(ci-1)*0.25,Y(p0.y)-0.3,lz(Y(p0.y))+0.35);
        const pos=w0.clone().add(V3((ci-1)*1.0*dt,-0.5*15*dt*dt,0.5*dt)); if(pos.y<0.22) pos.y=0.22;
        const sp=toScreen(pos); sp[1]=Math.min(sp[1],1120); const o=dt<0.15?dt/0.15:cl(1-(dt-1.2)/1.0);
        el.style.opacity=o; el.style.transform=`translate(${sp[0]}px,${sp[1]}px) translate(-50%,-50%) rotate(${(ci-1)*30*Math.min(dt,0.8)}deg)`;
      } else el.style.opacity=0;
    });
    // bubbles
    const s3=S[2];
    [[0,[300,1020]],[1,[770,930]]].forEach(([bi,pos])=>{
      const t0=charT(s3,s3.bubIdx[bi]), pq=(t-t0)/0.35, el=bubEls[bi];
      if(pq>0&&id===3){const e=eo(pq),o=Math.min(1,pq*4)*(1-cl((t-(s3.b-0.4))/0.4));el.style.opacity=o;el.style.transform=`translate(${pos[0]}px,${pos[1]-e*26}px) translate(-50%,-50%) scale(${0.75+0.25*e})`;}
      else el.style.opacity=0;
    });
    document.getElementById('yr').textContent=(id<=6)?('YEAR '+Math.min(11,Math.floor(kAt(t))+1)):'';
  } else {
    chipEls.forEach(e=>e.style.opacity=0); bubEls.forEach(e=>e.style.opacity=0);
    document.getElementById('yr').textContent='';
    const wp=cl((t-tsw)/(s10.b-tsw));
    const wz=-wp*11.5, ph=t*1.9, c1=Math.sin(ph*Math.PI*2), c2=-c1;
    const hy=0.76+Math.abs(c1)*0.035;
    const footAt=(c)=>{const st=0.34*c, lift=Math.max(0,-Math.cos(ph*Math.PI*2*(c===c1?1:1)+ (c===c1?0:Math.PI)))*0.0; return st};
    const sL=-0.34*Math.sin(ph*Math.PI*2), sR=0.34*Math.sin(ph*Math.PI*2);
    const liftL=Math.max(0,Math.cos(ph*Math.PI*2))*0.16, liftR=Math.max(0,-Math.cos(ph*Math.PI*2))*0.16;
    const fo={hip:V3(0,hy,0),x:0,z:wz,t:t,turn:0,
      handL:V3(-0.3,hy+0.62-0.52,-sL*0.9),handR:V3(0.3,hy+0.62+0.06,0.02),
      footL:V3(-0.14,0.05+liftL,sL),footR:V3(0.14,0.05+liftR,sR),
      pAL:V3(-0.4,0,-1),pAR:V3(1,0.5,0.6),pLL:V3(0,0,-1),pLR:V3(0,0,-1)};
    figure(fo);
    // ladder over the right shoulder
    const sh=V3(0.2,hy+0.62,wz), d=V3(0.8,0.42,0.4).normalize();
    carry.position.copy(sh).addScaledVector(d,0.45); carry.quaternion.setFromUnitVectors(V3(0,1,0),d);
    hipY=hy;
    // sunrise grows
    const g=wp; sunDisc.scale.setScalar(6.0+g*3.5); sunDisc.position.y=3.2+g*3.4; window._glow.position.y=sunDisc.position.y; window._glow.scale.setScalar(70+g*40);
    sun.position.set(-2,2.4,wz-40); sun.target.position.set(0,0.8,wz); sun.intensity=baseSun*0.9; hemi.intensity=baseHemi; glowL.intensity=0;
    cam.position.set(1.2+Math.sin(t*0.3)*0.4,1.45+g*0.3,wz+6.4); cam.lookAt(-0.2,1.7+g*0.5,wz-9);
  }
  dust.forEach(m=>{const u=m.userData;m.position.set(u.x+Math.sin(t*0.4+u.ph)*0.3,((u.y+t*u.s)%8)+0.2,u.z+(inB?cam.position.z-5:0)*(inB?1:0))});
  // fade through the background colour at the world switch
  document.getElementById('fade').style.opacity=cl(1-Math.abs(t-tsw)/0.35);
  renderer.render(scene,cam);
  textFor(t);
}
window.init=init; window.setT=setT; window.READY=true;
"""

def html():
    return f"""<html><head><style>{FONT_CSS}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:var(--bg,#2B2420)}}
body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Lato',sans-serif}}
#cv{{position:absolute;left:0;top:200px;width:1080px;height:1010px;
 -webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 130px,#000 880px,transparent 1010px);}}
#yr{{position:absolute;left:90px;top:262px;font-weight:700;font-size:34px;letter-spacing:5px;color:var(--tx,#FAF3E6)}}
#ov{{position:absolute;left:0;top:0;width:1080px;height:1920px;pointer-events:none}}
.chip{{position:absolute;left:0;top:0;opacity:0;padding:10px 24px;border-radius:30px;background:var(--tx,#FAF3E6);color:var(--bg,#2B2420);font-weight:700;font-size:24px;letter-spacing:3px;white-space:nowrap}}
.bub{{position:absolute;left:0;top:0;opacity:0;padding:16px 36px;border-radius:44px;background:var(--tx,#FAF3E6);color:var(--bg,#2B2420);font-weight:700;font-size:34px;white-space:nowrap}}
#fade{{position:absolute;left:0;top:200px;width:1080px;height:1010px;background:var(--bg,#2B2420);opacity:0;pointer-events:none}}
#txt{{position:absolute;left:90px;top:1222px;width:900px;height:270px}}
.t{{position:absolute;left:0;top:0;width:900px;font-family:'Fraunces',serif;font-weight:700;line-height:1.13;color:var(--tx,#FAF3E6);letter-spacing:-0.005em;opacity:0}}
.w{{white-space:nowrap}} .c{{opacity:0}} .c.h{{color:var(--ac,#F0B35A);font-style:italic}}
.handle{{position:absolute;left:90px;bottom:400px;font-weight:700;letter-spacing:.04em;color:var(--mu,#CDBFA8);font-size:34px}}
</style></head><body>
<canvas id="cv" width="1080" height="1010"></canvas>
<div id="fade"></div><div id="ov"></div><div id="yr"></div><div id="txt"></div>
<div class="handle">@projectnevergiveup</div>
<script type="module">{JS}</script></body></html>"""
