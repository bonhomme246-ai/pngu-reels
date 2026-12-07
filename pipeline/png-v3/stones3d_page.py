"""3D (Three.js) page for 'The Stones' (Paper & terracotta daylight world). Reuses the character rig."""
from core import FONT_CSS
from ww3d_page import JS as WW

RIG = WW[WW.index("// ---------- character"):WW.index("// ---------- carried ladder")]
# allow a forward lean (leanZ, radians, negative = forward) and a forward head offset
RIG = RIG.replace("const hip=o.hip, neck=hip.clone().add(V3(o.lean||0,0.62,0));",
                  "const hip=o.hip, la=o.leanZ||0, neck=hip.clone().add(V3(o.lean||0,0.62*Math.cos(la),0.62*Math.sin(la)));")
RIG = RIG.replace("V3(o.headDx||0,0.34-(o.headDy||0)*0.01,0.02)","V3(o.headDx||0,0.34-(o.headDy||0)*0.01,0.02+(o.headDz||0))")
assert "leanZ" in RIG and "headDz" in RIG

HEAD = r"""
import * as THREE from './three_pkg/node_modules/three/build/three.module.js';
const DEF={bg:'#F4EDE0',skyTop:'#F4EDE0',skyMid:'#EBD9BE',skyHor:'#E5A877',fog:'#EBD9BE',ground:'#D9C7A8',path:'#EFD3A4',hill:'#D58D5E',
 figure:'#27384c',scarf:'#F6C26B',eye:'#F4EDE0',text:'#2A211A',accent:'#B5532A',mu:'#6B5B4B',sunDisc:'#F28A2E',hemiSky:'#fff6e6',hemiGnd:'#b89a78',sun:'#fff0d0',sunI:2.6,hemiI:1.35};
const PAL=Object.assign({},DEF,window.PAL||{});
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
  const gr=g.createLinearGradient(0,0,0,256);gr.addColorStop(0,PAL.skyTop);gr.addColorStop(0.5,PAL.skyMid);gr.addColorStop(0.75,PAL.skyHor);gr.addColorStop(1,PAL.skyHor);
  g.fillStyle=gr;g.fillRect(0,0,4,256);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;scene.background=t;})();
scene.fog=new THREE.Fog(new THREE.Color(PAL.fog),16,70);
const cam=new THREE.PerspectiveCamera(36,W/H,0.1,200);
const hemi=new THREE.HemisphereLight(new THREE.Color(PAL.hemiSky),new THREE.Color(PAL.hemiGnd),PAL.hemiI);scene.add(hemi);
const sun=new THREE.DirectionalLight(new THREE.Color(PAL.sun),PAL.sunI);
sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);
sun.shadow.camera.left=-5;sun.shadow.camera.right=5;sun.shadow.camera.top=5;sun.shadow.camera.bottom=-5;sun.shadow.camera.near=1;sun.shadow.camera.far=40;sun.shadow.bias=-0.0004;sun.shadow.radius=4;
scene.add(sun);scene.add(sun.target);
"""

WORLD = r"""
// ---------- hill ----------
const SLOPE=0.30, TH=Math.atan(SLOPE);
const gY=z=>-z*SLOPE;                       // ground height at world z (forward = -z is uphill)
const holder=new THREE.Group();holder.rotation.x=TH;scene.add(holder);
const slope=new THREE.Mesh(new THREE.PlaneGeometry(60,190),new THREE.MeshStandardMaterial({color:new THREE.Color('#CC8E66'),roughness:1}));
slope.rotation.x=-Math.PI/2;slope.position.set(0,0,-60);slope.receiveShadow=true;holder.add(slope);
const pathM=new THREE.Mesh(new THREE.PlaneGeometry(2.4,190),new THREE.MeshStandardMaterial({color:new THREE.Color('#EBD0A6'),roughness:1}));
pathM.rotation.x=-Math.PI/2;pathM.position.set(0,0.012,-60);pathM.receiveShadow=true;holder.add(pathM);
// level plateau beyond the crest
const CREST=-46;
const plateau=new THREE.Mesh(new THREE.PlaneGeometry(300,300),new THREE.MeshStandardMaterial({color:new THREE.Color('#CC8E66'),roughness:1}));
plateau.rotation.x=-Math.PI/2;plateau.position.set(0,gY(CREST)-0.02,CREST-150);plateau.receiveShadow=true;scene.add(plateau);
// far hills
const hillMat=new THREE.MeshStandardMaterial({color:new THREE.Color(PAL.hill),roughness:1});
[[-40,-110,30,6],[34,-120,36,7],[-4,-135,44,5]].forEach(h=>{const m=new THREE.Mesh(new THREE.SphereGeometry(1,24,12),hillMat);m.scale.set(h[2],h[3],14);m.position.set(h[0],gY(CREST)-1.2,h[1]);scene.add(m)});
// sun
const sunDisc=new THREE.Mesh(new THREE.CircleGeometry(1,48),new THREE.MeshBasicMaterial({color:new THREE.Color(PAL.sunDisc),fog:false}));
sunDisc.position.set(-3,gY(CREST)+1,-100);scene.add(sunDisc);
const glow=(function(){const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');const gr=g.createRadialGradient(128,128,0,128,128,128);
  const col=new THREE.Color(PAL.sunDisc);const rgb=`${Math.round(col.r*255)},${Math.round(col.g*255)},${Math.round(col.b*255)}`;
  gr.addColorStop(0,`rgba(${rgb},0.9)`);gr.addColorStop(0.35,`rgba(${rgb},0.35)`);gr.addColorStop(1,`rgba(${rgb},0)`);g.fillStyle=gr;g.fillRect(0,0,256,256);
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;
  const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:t,blending:THREE.AdditiveBlending,depthWrite:false,fog:false,transparent:true}));sp.scale.set(60,60,1);scene.add(sp);return sp;})();
// rocks and dry tufts along the slope
let seed=11;const rnd=()=>{seed=(seed*16807)%2147483647;return (seed-1)/2147483646};
const rockM=new THREE.MeshStandardMaterial({color:new THREE.Color('#946348'),roughness:1});
const tuftM=new THREE.MeshStandardMaterial({color:new THREE.Color('#a5744f'),roughness:1});
for(let i=0;i<70;i++){const z=14-rnd()*62,x=(rnd()<0.5?-1:1)*(1.8+rnd()*9);
  const m=new THREE.Mesh(new THREE.DodecahedronGeometry(0.12+rnd()*0.4,0),rockM);m.position.set(x,gY(z)+0.08,z);m.rotation.set(rnd()*3,rnd()*3,0);m.castShadow=true;m.receiveShadow=true;scene.add(m);}
for(let i=0;i<90;i++){const z=14-rnd()*62,x=(rnd()-0.5)*20;
  const m=new THREE.Mesh(new THREE.ConeGeometry(0.05,0.3,5),tuftM);m.position.set(x,gY(z)+0.15,z);scene.add(m);}
// dust motes
const dust=[];const dg=new THREE.SphereGeometry(0.014,6,6),dm=new THREE.MeshBasicMaterial({color:new THREE.Color('#cdbfa8'),transparent:true,opacity:0.5});
for(let i=0;i<50;i++){const m=new THREE.Mesh(dg,dm);m.userData={x:(rnd()-0.5)*10,y:rnd()*5+0.3,z:(rnd()-0.5)*10,s:0.1+rnd()*0.2,ph:rnd()*6};scene.add(m);dust.push(m);}

// ---------- the sack ----------
const sack=new THREE.Group();scene.add(sack);
const burlap=new THREE.MeshStandardMaterial({color:new THREE.Color('#8a5a34'),roughness:1});
const sackBody=new THREE.Mesh(new THREE.SphereGeometry(1,22,18),burlap);sackBody.scale.set(0.3,0.36,0.27);sackBody.castShadow=true;sack.add(sackBody);
const knot=new THREE.Mesh(new THREE.ConeGeometry(0.1,0.2,10),burlap);knot.position.y=0.4;knot.castShadow=true;sack.add(knot);
const tie=new THREE.Mesh(new THREE.TorusGeometry(0.07,0.018,6,14),new THREE.MeshStandardMaterial({color:new THREE.Color('#4a3322'),roughness:1}));tie.rotation.x=Math.PI/2;tie.position.y=0.32;sack.add(tie);
const stoneM=new THREE.MeshStandardMaterial({color:new THREE.Color('#7b746c'),roughness:0.9});
const stones=[];
for(let i=0;i<14;i++){const r=0.075+rnd()*0.06;const m=new THREE.Mesh(new THREE.DodecahedronGeometry(r,0),stoneM);
  const a=rnd()*6.28,rr=0.05+rnd()*0.2;m.position.set(Math.cos(a)*rr,0.22+rnd()*0.28,Math.sin(a)*rr);m.rotation.set(rnd()*3,rnd()*3,rnd()*3);m.castShadow=true;m.visible=false;sack.add(m);stones.push(m);}
"""

STORY = r"""
// ---------- timeline ----------
let SC=[],TL=null;const chipEls=[];
function init(list){
  SC=list; const root=document.getElementById('txt'); root.innerHTML='';
  SC.forEach(s=>{
    const d=document.createElement('div'); d.className='t'; d.style.fontSize=s.fs+'px';
    let html='';
    s.words.forEach(w=>{html+='<span class="w">';w.forEach(ch=>{html+='<span class="c'+(ch.h?' h':'')+'">'+ch.c+'</span>';});html+='</span> ';});
    d.innerHTML=html; root.appendChild(d); s.el=d; s.n=s.words.reduce((a,w)=>a+w.length,0); s.cs=[...d.querySelectorAll('.c')]; s.shown=-1;
  });
  const ov=document.getElementById('ov'); ov.innerHTML='';
  ['REGRET','HARSH WORD','FAILURE'].forEach(t=>{const e=document.createElement('div');e.className='chip';e.textContent=t;ov.appendChild(e);chipEls.push(e)});
  buildTL();
}
function textFor(t){
  SC.forEach(s=>{
    let o=0; if(t>=s.a&&t<s.b){o=Math.min(cl((t-s.a)/0.25),cl((s.b-t)/0.3));}
    s.el.style.opacity=o;
    if(o>0){const cnt=Math.floor(cl((t-s.ta)/s.td)*s.n+0.0001); if(cnt!==s.shown){s.cs.forEach((c,i)=>{c.style.opacity=i<cnt?1:0});s.shown=cnt;}}
  });
}
const charT=(s,idx)=>s.ta+(idx/s.n)*s.td;
function buildTL(){
  const S=SC,end=S[S.length-1].b,dt=1/120,n=Math.ceil(end/dt)+2;
  const tStop=S[4].a+0.9, tGo=S[7].a;
  const speed=t=>{
    if(t<tGo){ const a=lerp(0.50,0.46,sm((t-S[0].a)/(S[2].b-S[0].a)));const dec=1-sm((t-S[3].a)/(tStop-S[3].a));return t<S[3].a?a:lerp(0.06,a,dec); }
    return 0.85*sm((t-tGo)/1.1);
  };
  const z=new Float32Array(n),ph=new Float32Array(n),sp=new Float32Array(n);
  let zz=0,pp=0;
  for(let i=0;i<n;i++){const t=i*dt,v=speed(t);zz-=v*dt;pp+=v*dt/0.9;z[i]=zz;ph[i]=pp;sp[i]=v;}
  TL={z,ph,sp,dt,tStop};
}
const at=(arr,t)=>arr[Math.min(arr.length-1,Math.max(0,Math.round(t/TL.dt)))];
const gait=(u)=>{u=((u%1)+1)%1; if(u<0.5){return [0.225-(u/0.5)*0.45,0]} const w=(u-0.5)/0.5; return [-0.225+w*0.45,Math.sin(Math.PI*w)*0.12]};
const lerp3=(a,b,u)=>[lerp(a[0],b[0],u),lerp(a[1],b[1],u),lerp(a[2],b[2],u)];
function lerpPose(a,b,u){return {hy:lerp(a.hy,b.hy,u),la:lerp(a.la,b.la,u),hL:lerp3(a.hL,b.hL,u),hR:lerp3(a.hR,b.hR,u),fL:lerp3(a.fL,b.fL,u),fR:lerp3(a.fR,b.fR,u),hd:lerp(a.hd,b.hd,u),ed:lerp(a.ed,b.ed,u),hz:lerp(a.hz,b.hz,u)}}
const tmpv=new THREE.Vector3();
function toScreen(v){tmpv.copy(v).project(cam);return [(tmpv.x*0.5+0.5)*W*(960/1080)+60,(-tmpv.y*0.5+0.5)*H*(898/1010)+215];}

function setT(t){
  const S=SC, s=n=>S[n-1], id=(S.findIndex(q=>t>=q.a&&t<q.b)+1)||S.length;
  const wz=at(TL.z,t), phase=at(TL.ph,t), v=at(TL.sp,t), amt=sm(v/0.12), y0=gY(wz);
  const foot=(g,side)=>{const dz=-g[0]*amt;return [side*0.14,0.05+g[1]*amt-SLOPE*dz,dz]};
  const gL=gait(phase), gR=gait(phase+0.5);
  const bob=amt*0.02*Math.abs(Math.sin(phase*Math.PI*2));
  // weights
  const loadN=sm((t-s(2).a)/(s(3).a-s(2).a+0.6));            // sack fills during scene 2
  const sackS=lerp(0.62,1.0,loadN)*lerp(1,1.12,sm((t-s(3).a)/(s(5).a-s(3).a)));
  const carryU=1-sm((t-(s(6).a+0.1))/1.1);                  // sack on his back until scene 6
  const tiredU=sm((t-s(3).a)/(s(5).a-s(3).a));              // gets heavier
  const haltU=sm((t-(s(5).a))/0.8)*(1-sm((t-(s(6).a+0.15))/0.9));
  const reliefU=sm((t-(s(6).a+0.9))/0.7);
  // poses
  const hyC=0.72-0.03*tiredU+bob;
  const carry={hy:hyC,la:-0.30-0.18*tiredU,hL:[-0.22,hyC+0.38,-0.16],hR:[0.22,hyC+0.38,-0.16],fL:foot(gL,-1),fR:foot(gR,1),hd:2+3*tiredU,ed:2*tiredU,hz:-0.07};
  const halt={hy:0.56,la:-0.78,hL:[-0.17,0.44,-0.3],hR:[0.17,0.44,-0.3],fL:[-0.16,0.05+0.0,-0.02],fR:[0.16,0.05-SLOPE*(-0.2),-0.2],hd:7,ed:5,hz:-0.12};
  const reach={hy:0.62,la:-0.5,hL:[-0.26,0.95,0.45],hR:[0.26,0.95,0.45],fL:[-0.16,0.05,-0.02],fR:[0.16,0.05+SLOPE*0.2,-0.2],hd:5,ed:3,hz:-0.08};
  const hyF=0.76+bob;
  const free={hy:hyF,la:-0.05,hL:[-0.3,hyF-0.02+0.0,0.2*Math.sin(phase*Math.PI*2)*amt],hR:[0.3,hyF-0.02,-0.2*Math.sin(phase*Math.PI*2)*amt],fL:foot(gL,-1),fR:foot(gR,1),hd:-2,ed:-2,hz:0};
  const stretch={hy:0.76,la:0,hL:[-0.34,1.7,0.0],hR:[0.34,1.7,0.0],fL:[-0.14,0.05,0],fR:[0.14,0.05,0],hd:-6,ed:-4,hz:0};
  let pose=carry;
  pose=lerpPose(pose,halt,haltU);
  // set-down: reach back while the sack comes off (scene 6)
  const dropU=sm((t-(s(6).a+0.15))/1.0);
  const reachU=Math.sin(Math.PI*cl(dropU))*sm(haltU*3+dropU*3);
  if(t>s(6).a) pose=lerpPose(pose,reach,Math.max(reachU,haltU*0));
  // stand up and stretch, then walk free
  const upU=sm((t-(s(6).a+1.0))/0.9);
  if(t>s(6).a+0.9){ const stretchU=Math.sin(Math.PI*cl((t-(s(7).a+0.1))/1.6))*sm((t-(s(6).a+0.9))/0.8); pose=lerpPose(lerpPose(reach,free,upU),stretch,stretchU*(t<tGo?1:0)); if(t>=s(8).a) pose=lerpPose(pose,free,1);}
  const fo={hip:V3(0,pose.hy,0),leanZ:pose.la,handL:V3(...pose.hL),handR:V3(...pose.hR),footL:V3(...pose.fL),footR:V3(...pose.fR),headDy:pose.hd,eyeDy:pose.ed,headDz:pose.hz,x:0,y0:y0,z:wz,t:t,turn:0,
    pAL:V3(-0.9,-0.4,0.5),pAR:V3(0.9,-0.4,0.5),pLL:V3(0,0.3,-1),pLR:V3(0,0.3,-1)};
  figure(fo);
  // sack: on his back, then lowered to the ground behind him, then left there
  const tSet=s(6).a+1.2, zSet=at(TL.z,tSet)+0.95;
  const onBack=V3(0,y0+pose.hy+0.45+0.05*Math.sin(phase*Math.PI*2)*amt,wz+0.36);
  const ground=V3(0,gY(zSet)+0.3*sackS,zSet);
  const dU=sm((t-(s(6).a+0.1))/1.1);
  const sp=onBack.clone().lerp(ground,dU); sp.y+=Math.sin(Math.PI*dU)*0.18;
  if(t>=tSet){sp.copy(ground);}
  sack.position.copy(sp); sack.scale.setScalar(sackS); sack.rotation.set(0.12*(1-dU),0,0);
  // stones fill the sack as the words land
  const landT=[0,1,2].map(ci=>charT(s(2),s(2).chipIdx[ci])+0.95);
  const nStones=[0,1,2].reduce((a,ci)=>a+(t>=landT[ci]?4:0),2)+ (t>=s(3).a?2:0);
  stones.forEach((m,i)=>{m.visible=i<Math.min(14,nStones)});
  // falling word chips (projected above the sack)
  [0,1,2].forEach(ci=>{
    const t0=charT(s(2),s(2).chipIdx[ci]), dt=t-t0, el=chipEls[ci];
    if(dt>0&&dt<1.0&&id<=3){
      const top=V3(sack.position.x,sack.position.y+0.55,sack.position.z);
      const startP=top.clone().add(V3((ci-1)*0.5,2.2,0.1));
      const k=eo(dt/0.9); const pos=startP.clone().lerp(top,k);
      const sp2=toScreen(pos); const o=Math.min(1,dt/0.15)*(dt>0.8?cl(1-(dt-0.8)/0.2):1);
      el.style.opacity=o; el.style.transform=`translate(${sp2[0]}px,${sp2[1]}px) translate(-50%,-50%) rotate(${(ci-1)*14*(1-k)}deg) scale(${1-0.25*k})`;
    } else el.style.opacity=0;
  });
  // lights and camera
  sun.position.set(-4.5,y0+6,wz+5); sun.target.position.set(0,y0,wz);
  const arcU=sm((t-(s(8).a+0.2))/(s(10).a-s(8).a+0.2));
  const sunU=sm((t-s(8).a)/(s(10).b-s(8).a));
  const heavy=tiredU*(1-reliefU);
  const ang=lerp(-0.35,1.35,arcU), rad=lerp(5.9,5.5,arcU);
  const camY=y0+lerp(1.35+0.1*heavy,1.3,arcU);
  cam.position.set(Math.cos(ang)*rad,camY,wz+Math.sin(ang)*rad);
  // sun rises over the crest: its elevation is measured against the crest line seen from the camera
  const crestAng=Math.atan((gY(CREST)-camY)/Math.max(8,(cam.position.z-CREST)));
  const elev=crestAng+lerp(-0.07,0.075,sunU), sunZ=wz-100, sunY=camY+100*Math.tan(elev);
  sunDisc.position.set(-6,sunY,sunZ);sunDisc.scale.setScalar(4.6+sunU*1.2);glow.position.set(-6,sunY,sunZ+1);glow.scale.setScalar(50+sunU*25);
  const tilt=sm((arcU-0.6)/0.4);
  cam.lookAt(lerp(0,-0.5,tilt),lerp(y0+0.85-0.1*heavy,camY+0.75,tilt),lerp(wz-0.5,wz-12,tilt));
  dust.forEach(m=>{const u=m.userData;m.position.set(u.x+Math.sin(t*0.4+u.ph)*0.3,y0+((u.y+t*u.s)%5)+0.2,wz+u.z)});
  // counter
  const lbl=document.getElementById('yr'); const nShown=Math.min(12,Math.round((nStones-2)*1.0)+(t>=s(2).a?1:0));
  lbl.textContent=(id>=2&&id<=5)?('STONES '+Math.max(0,Math.min(12,nStones))):(id===6||id===7?'STONES 0':'');
  if(id===6){lbl.textContent=t<s(6).a+1.2?('STONES '+Math.min(12,nStones)):'STONES 0';}
  document.getElementById('fade').style.opacity=cl(1-t/0.6);
  renderer.render(scene,cam);
  textFor(t);
}
const tGo=0; // placeholder overwritten below
window.init=init; window.setT=setT; window.READY=true;
"""

# 'tGo' is needed inside setT: define it from the plan right after init builds the timeline
STORY = STORY.replace("const tGo=0; // placeholder overwritten below\n","")
STORY = STORY.replace("let SC=[],TL=null;const chipEls=[];","let SC=[],TL=null,tGo=1e9;const chipEls=[];")
STORY = STORY.replace("const tStop=S[4].a+0.9, tGo=S[7].a;","const tStop=S[4].a+0.9; tGo=S[7].a;")

JS = HEAD + WORLD + RIG + STORY

def html():
    return f"""<html><head><style>{FONT_CSS}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:var(--bg,#F4EDE0)}}
body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Lato',sans-serif}}
#cv{{position:absolute;left:60px;top:215px;width:960px;height:898px;border-radius:44px}}
#fade{{position:absolute;left:60px;top:215px;width:960px;height:898px;border-radius:44px;background:var(--bg,#F4EDE0);opacity:0;pointer-events:none}}
#ov{{position:absolute;left:0;top:0;width:1080px;height:1920px;pointer-events:none}}
.chip{{position:absolute;left:0;top:0;opacity:0;padding:10px 24px;border-radius:30px;background:var(--tx,#2A211A);color:var(--bg,#F4EDE0);font-weight:700;font-size:24px;letter-spacing:3px;white-space:nowrap}}
#yr{{position:absolute;left:110px;top:262px;font-weight:700;font-size:32px;letter-spacing:5px;color:var(--tx,#2A211A);opacity:0.9}}
#txt{{position:absolute;left:90px;top:1222px;width:900px;height:270px}}
.t{{position:absolute;left:0;top:0;width:900px;font-family:'Fraunces',serif;font-weight:700;line-height:1.13;color:var(--tx,#2A211A);letter-spacing:-0.005em;opacity:0}}
.w{{white-space:nowrap}} .c{{opacity:0}} .c.h{{color:var(--ac,#B5532A);font-style:italic}}
.handle{{position:absolute;left:90px;bottom:400px;font-weight:700;letter-spacing:.04em;color:var(--mu,#6B5B4B);font-size:34px}}
</style></head><body>
<canvas id="cv" width="1080" height="1010"></canvas>
<div id="fade"></div><div id="ov"></div><div id="yr"></div><div id="txt"></div>
<div class="handle">@projectnevergiveup</div>
<script type="module">{JS}</script></body></html>"""
