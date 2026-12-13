"""Typing... (weekly Risha story, faster format).  python3 story2.py typingstory plan | test | full
Story first. Risha appears only as a small line in the last seconds; the pitch lives in the caption and pinned comment."""
from kit3d import page

S = [
 dict(text="He typed it. Deleted it. Typed it again.", hl=["Deleted it."]),
 dict(text="“I’m not okay. Can we talk?”", say="I'm not okay. Can we talk?", hl=["not okay."], sp=1.05, pause=0.35),
 dict(text="At 2 AM, he sent, “haha all good.”", say="At two A M, he sent, haha, all good.", hl=["haha all good."], sp=1.1, pause=0.35),
 dict(text="What he couldn’t see:", say="What he couldn't see.", hl=[], sp=1.08),
 dict(text="His friend was typing and deleting too.", hl=["typing and deleting too."], pause=0.6),
 dict(text="Someone is waiting for you to say it first.", hl=["say it first."], sp=1.1, pause=1.4),
 dict(text="Never give up.", hl=["Never give up."], sp=1.0, last=True, pause=0.8),
]

JS = r"""
skyGrad('#0c0d18','#141728','#1d1b30');
scene.fog=new THREE.Fog(C('#141728'),8,30);
const hemi=new THREE.HemisphereLight(C('#7080b0'),C('#16161f'),0.5);scene.add(hemi);
const moonL=keyLight('#8fa3d8',0.55,5); moonL.position.set(-4,6,-5);
function room(ox,scarf,lampWarm){
  const inner=mat('#323450',{roughness:1}), bedM=mat('#4a4560'), sheetM=mat('#6a6788');
  box(6,0.1,6,mat('#2b2b3d',{roughness:1}),ox,0,1.5);
  box(6,3,0.12,inner,ox,1.5,3.0);box(0.12,3,6,inner,ox-2.4,1.5,1.0);
  // window with moon light
  box(1.2,1.0,0.05,new THREE.MeshStandardMaterial({color:C('#3c4a78'),emissive:C('#4a5c99'),emissiveIntensity:0.5}),ox+1.3,1.9,2.93);
  box(2.0,0.45,1.3,bedM,ox,0.27,1.95);box(1.9,0.08,1.2,sheetM,ox,0.52,1.95);box(0.6,0.16,0.35,mat('#8a86a8'),ox-0.45,0.62,2.4);
  box(0.5,0.5,0.5,mat('#3d3248'),ox+1.45,0.3,2.5);       // bedside table
  const lampM=new THREE.MeshStandardMaterial({color:C('#ffd9a0'),emissive:C('#ffb257'),emissiveIntensity:lampWarm});
  cylM(0.14,0.2,0.26,lampM,ox+1.45,0.72,2.5,14);
  const ph=new THREE.Group();scene.add(ph);box(0.09,0.16,0.012,mat('#111'),0,0,0,ph);
  const scr=new THREE.Mesh(new THREE.PlaneGeometry(0.08,0.145),new THREE.MeshBasicMaterial({color:C('#bcd6ff')}));scr.position.z=0.007;ph.add(scr);
  const gl=new THREE.PointLight(C('#a9c8ff'),1.6,1.8,2);scene.add(gl);
  const sp=glowSprite('#9ec2ff',0.45,0.5);
  return {ox,ph,scr,gl,sp,fig:makeFig({figure:'#e9e4da',scarf,eye:'#2A211A'})};
}
const A=room(0,'#F6C26B',0.0), B=room(30,'#7aa0c8',0.0);
function sitWithPhone(R,t,down,ph){
  const seat=0.58; let p=pSit(seat,-0.5,0.08);
  const hy=seat+0.42; p.handL=V3(-0.06,hy,-0.3);p.handR=V3(0.06,hy,-0.3);
  p.headDy=8;p.eyeDy=5;p.leanZ=-0.18;p.headDz=-0.04;p.hip.y+=Math.sin(t*1.2+ph)*0.004;
  // thumbs tapping
  p.handR.y+=Math.abs(Math.sin(t*14+ph))*0.012*(1-down);
  if(down>0){p.handL=p.handL.clone().lerp(V3(-0.22,seat+0.05,-0.3),down);p.handR=p.handR.clone().lerp(V3(0.22,seat+0.05,-0.3),down);p.headDy=lerp(8,4,down);}
  const turn=-0.25;
  R.fig(Object.assign(p,{x:R.ox,y0:0.0,z:1.75,turn:turn,t:t}));
  const lc=V3(0,(p.handL.y+p.handR.y)/2+0.02,(p.handL.z+p.handR.z)/2-0.02).applyAxisAngle(V3(0,1,0),turn);
  R.ph.position.set(R.ox+lc.x,lc.y,1.75+lc.z);R.ph.rotation.set(-0.5-0.9*down,turn,0);
  const lit=1-down; R.gl.position.set(R.ph.position.x,R.ph.position.y+0.12,R.ph.position.z-0.18);R.gl.intensity=1.7*lit;
  R.sp.position.copy(R.ph.position);R.sp.material.opacity=lit*0.9;
}
// ---------- chat overlay ----------
const $=id=>document.getElementById(id);
const inA=$('inA'), inB=$('inB'), sentA=$('sentA'), sentA2=$('sentA2'), repA=$('repA'), phA=$('phA'), phB=$('phB'), split=$('split'), risha=$('risha');
const MSG="I’m not okay. Can we talk?", LIE="haha all good", FMSG="Honestly? I’m not okay either.";
// typing script: returns the text in the box at local time u (0..1) of a segment
const typ=(str,u)=>str.slice(0,Math.round(cl(u)*str.length));
function boxText(t){
  const s=n=>SC[n-1]; let txt='', del=0;
  const seg=(a,b)=>cl((t-a)/(b-a));
  const a1=s(1).a,b1=s(1).b,d1=b1-a1;
  if(t<s(2).a){
    if(t<a1+0.38*d1) txt=typ(MSG,seg(a1,a1+0.38*d1)*0.55);
    else if(t<a1+0.58*d1){txt=typ(MSG,0.55*(1-seg(a1+0.38*d1,a1+0.58*d1)));del=1;}
    else {txt=typ(MSG,seg(a1+0.58*d1,b1+0.4));del=1;}
  } else if(t<s(3).a){ const a=s(2).a,b=s(2).b;
    if(t<b-0.5) txt=typ(MSG,Math.max(seg(a1+0.58*d1,b1+0.4),0.0)); else {txt=typ(MSG,1-seg(b-0.5,b-0.1)); del=2;}
    if(t<b-0.5) txt=MSG.slice(0,Math.max(txt.length,Math.round(MSG.length*seg(a-0.6,a+0.6))));
  } else if(t<s(4).a){ const a=s(3).a,b=s(3).b; del=2;
    txt=t<a+0.55*(b-a)?typ(LIE,seg(a+0.15,a+0.5*(b-a))):'';
  }
  return {txt,del};
}
function setT(t){
  const S=SC, s=n=>S[n-1], id=sceneAt(t), tEnd=s(7).b;
  const isSplit=id===4?sm((t-(s(4).a+0.3))/0.4):(id===5?1:(id===6?1-sm((t-s(6).a)/0.35):0));
  const downA=(id===4||id===5)?sm((t-s(4).a)/0.6)*(1-sm((t-(s(5).b-0.5))/0.5)):0;
  sitWithPhone(A,t,id>=7?sm((t-s(7).a-0.3)/0.6):downA,0);
  sitWithPhone(B,t,0,1.7);
  // ---- overlay ----
  const bt=boxText(t); let delCount=bt.del;
  inA.innerHTML=(bt.txt||'')+'<span class="caret"></span>';
  sentA.style.opacity=(t>=s(3).a+0.55*(s(3).b-s(3).a))?1:0;
  // scene 6: he types it again and sends it, the friend answers
  const a6=s(6).a,b6=s(6).b,d6=b6-a6;
  if(id===6){const u=cl((t-(a6+0.25))/(0.35*d6)); inA.innerHTML=(t<a6+0.42*d6?typ(MSG,u):'')+'<span class="caret"></span>';}
  sentA2.style.opacity=(t>=a6+0.42*d6)?1:0; sentA2.style.transform=`translateY(${(1-sm((t-(a6+0.42*d6))/0.2))*20}px)`;
  repA.style.opacity=sm((t-(a6+0.68*d6))/0.2); repA.style.transform=`translateY(${(1-sm((t-(a6+0.68*d6))/0.2))*20}px)`;
  const showA=(id<=3)?1:(id===4?1-isSplit:(id===5?0:(id===6?sm((t-a6)/0.3):1-sm((t-(s(7).a+0.2))/0.4))));
  phA.style.opacity=showA;
  // friend's phone (split screen)
  const a5=s(4).a,b5=s(5).b;const fu=(t-a5)/(b5-a5);
  let ft=''; if(fu<0.45) ft=typ(FMSG,fu/0.45); else if(fu<0.62) ft=typ(FMSG,1-(fu-0.45)/0.17); else ft=typ(FMSG,(fu-0.62)/0.3);
  inB.innerHTML=ft+'<span class="caret"></span>';
  phB.style.opacity=isSplit; split.style.opacity=isSplit;
  risha.style.opacity=sm((t-(s(7).a+0.6))/0.4);
  // clock counter
  const mins=3+Math.floor(t/4.5);
  counter((isSplit>0.5)?'':('2:0'+Math.min(9,mins)+' AM'));
  // ---- cameras ----
  const camFor=(R,u,close)=>{const P=V3(R.ox-1.0+0.15*u,1.3,-0.1+0.3*u-(close?0:0.6));const L=V3(R.ox-0.15,0.95,1.75);return [P,L];};
  let pa;
  if(id<=3){const u=sm(t/s(3).b);pa=[V3(lerp(-1.2,-0.85,u),lerp(1.45,1.3,u),lerp(-0.9,-0.2,u)),V3(-0.2,lerp(1.0,0.95,u),1.75)];}
  else if(id<=5){const u=sm((t-s(4).a)/(s(5).b-s(4).a));pa=[V3(lerp(-1.35,-1.2,u),1.5,lerp(-1.0,-0.8,u)),V3(-0.15,0.85,1.75)];}
  else if(id===6){const u=sm((t-a6)/d6);pa=[V3(lerp(-1.1,-0.95,u),1.38,lerp(-0.6,-0.3,u)),V3(-0.15,0.95,1.75)];}
  else {const u=sm((t-s(7).a)/(tEnd-s(7).a));pa=[V3(lerp(-0.55,-1.6,u),lerp(1.3,2.0,u),lerp(0.35,-1.6,u)),V3(-0.1,lerp(0.95,1.1,u),1.75)];}
  renderer.setScissorTest(true);
  if(isSplit>0.001){
    const wA=Math.round(W*(1-0.5*isSplit));
    cam.aspect=wA/H;cam.updateProjectionMatrix();cam.position.copy(pa[0]);cam.lookAt(pa[1]);
    renderer.setViewport(0,0,wA,H);renderer.setScissor(0,0,wA,H);renderer.render(scene,cam);
    const pb=[V3(30-1.25,1.5,-0.9),V3(30-0.1,0.85,1.75)];
    cam.aspect=(W-wA)/H;cam.updateProjectionMatrix();cam.position.copy(pb[0]);cam.lookAt(pb[1]);
    renderer.setViewport(wA,0,W-wA,H);renderer.setScissor(wA,0,W-wA,H);renderer.render(scene,cam);
    split.style.left=(60+wA*960/W)+'px';
  } else {
    cam.aspect=W/H;cam.updateProjectionMatrix();cam.position.copy(pa[0]);cam.lookAt(pa[1]);
    renderer.setViewport(0,0,W,H);renderer.setScissor(0,0,W,H);renderer.render(scene,cam);
  }
  textFor(t);
}
"""

CSS = """
.phone{position:absolute;width:330px;height:560px;border-radius:42px;background:#0d0f16;border:9px solid #1d2030;box-shadow:0 20px 50px rgba(0,0,0,.55);overflow:hidden;opacity:0;font-family:'Lato',sans-serif}
#phA{left:660px;top:500px}
#phB{left:752px;top:640px;width:250px;height:440px}
.hdr{height:70px;border-bottom:1px solid #262a3a;display:flex;align-items:center;gap:12px;padding:0 20px;color:#F4EDE0;font-weight:700;font-size:24px}
.av{width:38px;height:38px;border-radius:50%}
.chat{position:absolute;left:16px;right:16px;bottom:96px;display:flex;flex-direction:column;gap:10px;align-items:flex-end}
.b{max-width:240px;padding:12px 18px;border-radius:22px;font-size:22px;line-height:1.25}
.me{background:#3f6fd8;color:#fff;border-bottom-right-radius:6px}
.them{background:#2a2e40;color:#F4EDE0;align-self:flex-start;border-bottom-left-radius:6px}
.inp{position:absolute;left:14px;right:14px;bottom:18px;min-height:62px;border-radius:30px;background:#1d2130;color:#F4EDE0;font-size:22px;line-height:1.25;padding:17px 20px}
.caret{display:inline-block;width:3px;height:24px;background:#9ec2ff;vertical-align:-4px;margin-left:2px}
#split{position:absolute;top:215px;width:6px;height:898px;background:#F4EDE0;margin-left:-3px;opacity:0}
#risha{position:absolute;left:90px;top:1330px;width:900px;font-size:30px;line-height:1.35;color:#6B5B4B;opacity:0}
#risha b{color:#B5532A}
"""

OVERLAY = """
<div id="phA" class="phone"><div class="hdr"><div class="av" style="background:#7aa0c8"></div>Sam</div>
 <div class="chat"><div class="b them" style="opacity:.85">you up?</div><div id="sentA" class="b me" style="opacity:0">haha all good</div>
 <div id="sentA2" class="b me" style="opacity:0">I’m not okay. Can we talk?</div><div id="repA" class="b them" style="opacity:0">Me too. Calling you now.</div></div>
 <div class="inp" id="inA"></div></div>
<div id="phB" class="phone"><div class="hdr"><div class="av" style="background:#F6C26B"></div>Him</div>
 <div class="chat"><div class="b me" style="opacity:.85">you up?</div><div class="b them">haha all good</div></div>
 <div class="inp" id="inB"></div></div>
<div id="split"></div>
<div id="risha">If tonight is a heavy one, <b>Risha</b> is free to talk to. Link in bio.</div>
"""

def html():
    return page(JS, CSS, OVERLAY)
