"""So, What Are You Doing Now? (faster format).  python3 story2.py reunion plan | test | full"""
from kit3d import page

S = [
 dict(text="“So, what are you doing these days?”", say="So, what are you doing these days?", hl=["these days?"]),
 dict(text="At the reunion, everyone had a good answer.", hl=["good answer"]),
 dict(text="He dodged the question. Eight times.", hl=["Eight times."], pause=0.6),
 dict(text="The ninth time, he told the truth.", hl=["the truth"], pause=0.1),
 dict(text="“I’m starting over.”", say="I'm starting over.", hl=["starting over"], sp=1.0, pause=0.7),
 dict(text="It went quiet. Then two people said, “Me too.”", say="It went quiet. Then two people said, me too.", hl=["Me too."], sp=1.1, pause=0.3),
 dict(text="Starting over is still a plan.", hl=["still a plan"], sp=1.08, pause=0.15),
 dict(text="Never give up.", hl=["Never give up."], sp=1.0, last=True),
]

JS = r"""
skyGrad('#efe3cf','#efe3cf','#e8d6bb');
scene.fog=new THREE.Fog(C('#efe3cf'),12,40);
const hemi=new THREE.HemisphereLight(C('#fff3e0'),C('#a07a58'),1.1);scene.add(hemi);
const key=keyLight('#ffe2b8',1.6,5); key.position.set(-3,7,-4); key.target.position.set(0,0,0.4);
const floor=new THREE.Mesh(new THREE.PlaneGeometry(40,40),mat('#b98b5e',{roughness:0.8}));floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;scene.add(floor);
const wallM=mat('#efe3cf',{roughness:1});
box(16,4.2,0.2,wallM,0,2.1,4.6); box(0.2,4.2,14,wallM,-6.5,2.1,0); box(0.2,4.2,14,wallM,6.5,2.1,0);
// window on the back wall with dusk outside
box(2.6,1.6,0.05,new THREE.MeshStandardMaterial({color:C('#e9a26b'),emissive:C('#e98a4a'),emissiveIntensity:0.6}),2.6,2.0,4.48);
box(2.8,0.12,0.12,mat('#8c3f20'),2.6,2.85,4.45);box(2.8,0.12,0.12,mat('#8c3f20'),2.6,1.15,4.45);box(0.1,1.6,0.1,mat('#8c3f20'),2.6,2.0,4.45);
// banner on the wall
const ban=canvasTex(1024,180,(g,w,h)=>{g.fillStyle='#B5532A';g.fillRect(0,0,w,h);g.fillStyle='#F4EDE0';g.font='bold 92px Fraunces, serif';g.textAlign='center';g.textBaseline='middle';g.fillText('CLASS OF 2014',w/2,h/2+4);});
window.onInit=()=>ban.redraw((g,w,h)=>{g.fillStyle='#B5532A';g.fillRect(0,0,w,h);g.fillStyle='#F4EDE0';g.font='bold 92px Fraunces, serif';g.textAlign='center';g.textBaseline='middle';g.fillText('CLASS OF 2014',w/2,h/2+4);});
const banM=new THREE.Mesh(new THREE.PlaneGeometry(3.4,0.6),new THREE.MeshStandardMaterial({map:ban.t,roughness:1}));banM.position.set(-1.6,3.1,4.48);banM.rotation.y=Math.PI;scene.add(banM);
// table with cups
box(1.8,0.08,0.8,mat('#7a5233'),-3.6,0.9,2.6);[-0.8,0.8].forEach(dx=>[-0.3,0.3].forEach(dz=>cylM(0.04,0.04,0.88,mat('#5b3d2b'),-3.6+dx,0.44,2.6+dz,8)));
for(let i=0;i<7;i++) cylM(0.05,0.04,0.12,mat(i%2?'#B5532A':'#F4EDE0'),-4.2+i*0.2,1.0,2.5+(i%3)*0.1,10);
// string lights
const bulbs=[];const bulbM=new THREE.MeshStandardMaterial({color:C('#fff0c8'),emissive:C('#ffc46b'),emissiveIntensity:2});
[[-6,6,3.9,2.9],[-6,6,1.0,3.0]].forEach(l=>{for(let i=0;i<=18;i++){const u=i/18,x=lerp(l[0],l[1],u),y=l[3]-Math.sin(u*Math.PI)*0.45;
  const b=new THREE.Mesh(new THREE.SphereGeometry(0.05,8,6),bulbM);b.position.set(x,y,l[2]);scene.add(b);bulbs.push(b);}});
const warmA=new THREE.PointLight(C('#ffc070'),3,8,2);warmA.position.set(-1.5,2.7,1.2);scene.add(warmA);
const warmB=new THREE.PointLight(C('#ffc070'),3,8,2);warmB.position.set(1.8,2.7,2.5);scene.add(warmB);

// ---------- people in a loose circle; he is at angle 0, facing the centre ----------
const R=1.25;
const SCARVES=['#7a9cc6','#c86b5a','#7aa07a','#9c86c0','#d29a4a'];
const ANG=[72,124,180,236,288].map(a=>a*Math.PI/180);
const ppl=ANG.map((a,i)=>({a,fig:makeFig({figure:'#27384c',scarf:SCARVES[i],eye:'#F4EDE0'}),x:R*Math.sin(a),z:R*Math.cos(a),ph:i*1.3}));
const me={fig:makeFig({figure:'#27384c',scarf:'#F6C26B',eye:'#F4EDE0'}),x:0,z:R};
const cupM=mat('#F4EDE0');const cups=[...ppl.map(()=>cylM(0.045,0.035,0.11,cupM,0,0,0,10)),cylM(0.045,0.035,0.11,mat('#B5532A'),0,0,0,10)];
const faceTo=(px,pz,tx,tz)=>Math.atan2(-(tx-px),-(tz-pz));
const l2w=(v,x,z,turn)=>{const w=v.clone().applyAxisAngle(V3(0,1,0),turn);return V3(x+w.x,w.y,z+w.z);};

// ---------- chips ----------
const ov=document.getElementById('ov');
function chip(txt,cls=''){const e=document.createElement('div');e.className='chip '+cls;e.textContent=txt;ov.appendChild(e);return e;}
const ansChips=['SENIOR MANAGER','JUST GOT MARRIED','MOVED TO LONDON','RUNNING MY OWN STARTUP','SECOND BABY'].map(t=>chip(t));
const dodge=['OH, BUSY!','THIS AND THAT','CAN’T COMPLAIN','BIG PLANS!','YOU KNOW…','KEEPING BUSY','SAME OLD','LONG STORY'].map(t=>chip(t,'mine'));
const truth=chip('I’M STARTING OVER.','truth');
const meToo=[chip('ME TOO.','too'),chip('ME TOO.','too')];
const headPos=(x,z,turn,hy=0.76)=>V3(x,hy+0.62+0.34+0.42,z);
function place(el,v,o){const p=toScreen(v);p[0]=cl(p[0],230,850);p[1]=cl(p[1],330,1080);el.style.opacity=o;el.style.transform=`translate(${p[0]}px,${p[1]}px) translate(-50%,-100%) scale(${0.85+0.15*Math.min(1,o)})`;}

function setT(t){
  const S=SC, s=n=>S[n-1], id=sceneAt(t), tEnd=s(8).b;
  const d3=s(3).b-s(3).a-0.6, k3=id===3?Math.min(7,Math.floor((t-s(3).a)/(d3/8))):(id>3?7:-1);
  // who is asking right now (scene 3 cycles through people)
  const asker=id===3?[2,0,4,1,3,2,0,4][k3]:(id===4?1:2);
  const quiet=sm((t-(s(5).a+0.3))/0.4)*(1-sm((t-(s(6).a+1.0))/0.6));
  const tooU=[sm((t-(s(6).a+1.25))/0.35),sm((t-(s(6).a+1.55))/0.35)];
  const tooWho=[1,3];
  ppl.forEach((p,i)=>{
    let st=pStand(); const sway=Math.sin(t*1.4+p.ph)*0.01;
    st.hip.x+=sway; st.headDy=-1;
    st.handR=V3(0.16,1.02,-0.2);   // holding a cup
    const step=tooWho.indexOf(i)>=0?tooU[tooWho.indexOf(i)]:0;
    if(step>0){st.handL=V3(-0.3,0.74,0).lerp(V3(-0.12,1.05,-0.32),step);}
    if(i===asker&&id<=4){st.handL=V3(-0.2,1.0,-0.3);}  // gesturing
    const x=p.x*(1-0.12*step), z=p.z+(R-p.z)*0.12*step;
    const turn=faceTo(x,z,me.x,me.z)+Math.sin(t*0.7+p.ph)*0.06;
    p.fig(Object.assign(st,{x:x,y0:0,z:z,turn:turn,t:t}));
    cups[i].position.copy(l2w(st.handR.clone().add(V3(0,0.05,-0.02)),x,z,turn));
    p.cx=x;p.cz=z;p.turn=turn;
  });
  // him
  const ms=pStand(); ms.handR=V3(0.16,1.02,-0.2);
  const shrink=sm((t-s(3).a)/0.5)*(1-sm((t-(s(4).a))/0.6));
  const honest=sm((t-(s(5).a-0.1))/0.5);
  ms.leanZ=lerp(0,-0.1,shrink)+lerp(0,0.03,honest); ms.headDy=lerp(-1,5,shrink)+lerp(0,-3,honest);
  if(id===3){ms.handL=V3(-0.24,lerp(0.9,1.05,Math.abs(Math.sin((t-s(3).a)*4))),-0.22);}  // waving it away
  const pa=ppl[asker];
  const mturn=faceTo(me.x,me.z,id<=4?pa.cx:0,id<=4?pa.cz:0);
  me.fig(Object.assign(ms,{x:me.x,y0:0,z:me.z,turn:mturn,t:t}));
  cups[5].position.copy(l2w(ms.handR.clone().add(V3(0,0.05,-0.02)),me.x,me.z,mturn));
  // lights go quiet for a moment after the truth
  bulbM.emissiveIntensity=lerp(2,0.7,quiet); warmA.intensity=warmB.intensity=lerp(3,1.0,quiet); hemi.intensity=lerp(1.1,0.75,quiet); key.intensity=lerp(1.6,1.0,quiet);
  // ---- camera ----
  const head=V3(me.x,1.45,me.z);
  let P,L;
  if(id===1){const u=sm(t/s(1).b);P=V3(lerp(0.55,0.4,u),1.75,lerp(-1.9,-1.5,u));L=V3(0,1.5,R);}
  else if(id===2){const u=sm((t-s(2).a)/(s(2).b-s(2).a));const a=lerp(-2.6,-2.3,u);P=V3(Math.sin(a)*5.4,lerp(3.0,2.8,u),Math.cos(a)*5.4+0.3);L=V3(0,1.25,0.3);}
  else if(id===3){const A=[-0.5,0.55,-0.25,0.7,-0.65,0.3,-0.1,0.5][k3];const lu=(t-s(3).a)-k3*(d3/8);const dr=1.75+0.12*lu;
    P=V3(me.x+Math.sin(A+Math.PI)*dr,1.55,me.z+Math.cos(A+Math.PI)*dr);L=V3(me.x,1.4,me.z);}
  else if(id===4||id===5){const u=sm((t-s(4).a)/(s(5).b-s(4).a));P=V3(lerp(0.5,0.3,u),lerp(1.75,1.7,u),lerp(-0.6,-0.15,u));L=V3(0,1.5,R);}
  else if(id===6){const u=sm((t-s(6).a)/(s(6).b-s(6).a));P=V3(lerp(0.75,0.95,u),1.65,lerp(3.0,3.3,u));L=V3(0,1.25,lerp(-0.4,-0.2,u));}
  else {const u=sm((t-s(7).a)/(tEnd-s(7).a));P=V3(lerp(0.95,2.4,u),lerp(1.65,4.6,u),lerp(3.3,4.2,u));L=V3(0,lerp(1.25,0.6,u),lerp(-0.2,0.1,u));}
  cam.position.copy(P);cam.lookAt(L);
  renderer.render(scene,cam);
  // ---- chips (after render so projection matches) ----
  ansChips.forEach((e,i)=>{const p=ppl[i];const t0=s(2).a+0.25+i*0.5;const o=id===2?sm((t-t0)/0.15)*(i===4?1:(1-sm((t-t0-0.5)/0.15))):0;place(e,headPos(p.cx,p.cz,p.turn),o);});
  dodge.forEach((e,i)=>{const o=(id===3&&k3===i)?1:0;place(e,headPos(me.x,me.z,0),o);});
  place(truth,headPos(me.x,me.z,0),(id===5)?sm((t-(s(5).a+0.15))/0.2):0);
  meToo.forEach((e,j)=>{const p=ppl[tooWho[j]];place(e,headPos(p.cx,p.cz,p.turn),id===6?tooU[j]:0);});
  counter(id===3?('ASKED '+(k3+1)):(id===4||id===5?'ASKED 9':''));
  textFor(t);
}
"""

CSS = """
#yr{color:#2A211A;text-shadow:none}
.chip{position:absolute;left:0;top:0;opacity:0;padding:12px 26px;border-radius:30px;background:#2A211A;color:#F4EDE0;font-weight:700;font-size:26px;letter-spacing:2px;white-space:nowrap;box-shadow:0 6px 16px rgba(0,0,0,.18)}
.chip.mine{background:#F4EDE0;color:#2A211A;border:3px solid #2A211A}
.chip.truth{background:#B5532A;color:#F4EDE0;font-size:34px;padding:16px 32px}
.chip.too{background:#F6C26B;color:#2A211A}
"""

def html():
    return page(JS, CSS, "")
