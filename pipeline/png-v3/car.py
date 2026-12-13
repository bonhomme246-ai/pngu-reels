"""The Car Outside the House (faster format).  python3 story2.py car plan | test | full"""
from kit3d import page

S = [
 dict(text="He sat in the car for twenty minutes before he could go home.", hl=["twenty minutes"]),
 dict(text="That morning, he lost his job.", hl=["lost his job"], pause=0.15),
 dict(text="He practised his smile in the mirror. Again. And again.", hl=["smile"], sp=1.12),
 dict(text="Then he walked in, and told them the truth.", hl=["the truth"]),
 dict(text="His little girl looked up and said,", hl=[]),
 dict(text="“So you can pick me up from school now?”", say="So you can pick me up from school now?", hl=["pick me up"], sp=1.1, pause=0.25),
 dict(text="Losing a job is not losing you.", hl=["not losing you"], sp=1.08, pause=0.15),
 dict(text="Never give up.", hl=["Never give up."], sp=1.0, last=True),
]

JS = r"""
// ---------- dusk world: house behind, car in the drive ----------
skyGrad('#1a1c2e','#3a3550','#c9805a');
scene.fog=new THREE.Fog(C('#3a3550'),14,46);
const hemi=new THREE.HemisphereLight(C('#8f9cc8'),C('#2a2230'),0.75);scene.add(hemi);
const moon=keyLight('#9fb0e0',0.9,7); moon.position.set(-6,9,-4); moon.target.position.set(0,0,2);
const ground=new THREE.Mesh(new THREE.PlaneGeometry(200,200),mat('#3d3a40',{roughness:1}));ground.rotation.x=-Math.PI/2;ground.receiveShadow=true;scene.add(ground);
const drive=new THREE.Mesh(new THREE.PlaneGeometry(3.4,9),mat('#5b5560',{roughness:1}));drive.rotation.x=-Math.PI/2;drive.position.set(0.2,0.01,2.2);drive.receiveShadow=true;scene.add(drive);
const path=new THREE.Mesh(new THREE.PlaneGeometry(1.1,3),mat('#7a6f6a',{roughness:1}));path.rotation.x=-Math.PI/2;path.position.set(0,0.012,4.6);scene.add(path);
// house
const wallM=mat('#d9b48f'),roofM=mat('#8c3f20'),trimM=mat('#f4ede0');
box(7,3.2,4,wallM,0,1.6,8);
const roof=new THREE.Mesh(new THREE.CylinderGeometry(0.01,3.0,1.6,4,1),roofM);roof.rotation.y=Math.PI/4;roof.scale.set(1.75,1,1.05);roof.position.set(0,4.0,8);roof.castShadow=true;scene.add(roof);
const winM=new THREE.MeshStandardMaterial({color:C('#ffcf8a'),emissive:C('#ffb257'),emissiveIntensity:1.6});
[[-2.3,1.7],[2.3,1.7]].forEach(p=>{box(1.3,1.0,0.06,trimM,p[0],p[1],5.99);box(1.1,0.82,0.08,winM,p[0],p[1],5.97);});
box(1.25,2.25,0.06,trimM,0,1.12,5.99);
const doorway=box(1.0,2.0,0.05,new THREE.MeshStandardMaterial({color:C('#ffd9a0'),emissive:C('#ffb257'),emissiveIntensity:1.8}),0,1.0,5.985);
const doorPiv=new THREE.Group();doorPiv.position.set(-0.5,0,5.94);scene.add(doorPiv);
const door=box(1.0,2.0,0.08,mat('#5b3d2b'),0.5,1.0,0,doorPiv);
const porch=new THREE.PointLight(C('#ffb86b'),4,7,2);porch.position.set(0,2.5,5.3);scene.add(porch);
const spill=new THREE.PointLight(C('#ffc27a'),0,6,2);spill.position.set(0,1.2,5.4);scene.add(spill);
const pg=glowSprite('#ffb257',1.6,0.8);pg.position.set(0,2.45,5.85);
box(0.24,0.16,0.12,mat('#fff2d0',{emissive:C('#ffcf8a'),emissiveIntensity:2}),0,2.45,5.9);
// a few shrubs
const shrubM=mat('#2f3b2f',{roughness:1});[[-2.6,5.4],[2.6,5.4],[-3.4,5.6]].forEach(p=>{const m=new THREE.Mesh(new THREE.SphereGeometry(0.55,12,10),shrubM);m.position.set(p[0],0.4,p[1]);m.castShadow=true;scene.add(m);});
// street lamp
cylM(0.05,0.06,4.2,mat('#22222a'),-3.2,2.1,-1.5);const sl=new THREE.PointLight(C('#ffd7a0'),6,9,2);sl.position.set(-3.2,4.1,-1.5);scene.add(sl);const slg=glowSprite('#ffd7a0',1.4,0.7);slg.position.set(-3.2,4.15,-1.5);
// stars
(function(){const n=160,pos=new Float32Array(n*3);for(let i=0;i<n;i++){const a=rnd()*Math.PI*2,e=0.25+rnd()*1.1,r=80;pos[i*3]=Math.cos(a)*Math.cos(e)*r;pos[i*3+1]=Math.sin(e)*r;pos[i*3+2]=Math.sin(a)*Math.cos(e)*r;}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));
  scene.add(new THREE.Points(g,new THREE.PointsMaterial({color:0xfff2d8,size:2,sizeAttenuation:false,fog:false,transparent:true,opacity:0.7})));})();

// ---------- the car (faces -z, driver on the right) ----------
const car=new THREE.Group();scene.add(car);
const paint=mat('#B5532A',{roughness:0.45,metalness:0.2}),dark=mat('#1b1b22',{roughness:0.6}),chrome=mat('#d8d8d8',{roughness:0.3,metalness:0.6});
box(2.0,0.2,4.4,paint,0,0.4,0,car);                   // floor
box(0.08,0.55,1.8,paint,-0.96,0.75,0.3,car);box(0.08,0.55,1.8,paint,0.96,0.75,0.3,car);
box(2.0,0.55,1.6,paint,0,0.75,-1.4,car);box(2.0,0.55,1.0,paint,0,0.75,1.7,car);
box(1.96,0.12,1.3,paint,0,1.05,-1.45,car);            // bonnet lip
box(1.96,0.12,1.0,paint,0,1.05,1.65,car);             // boot lip
const roofP=box(1.78,0.09,1.75,paint,0,1.95,0.35,car);
[[-0.86,-0.55],[0.86,-0.55],[-0.86,1.22],[0.86,1.22]].forEach(p=>{const pl=box(0.07,0.95,0.07,paint,p[0],1.48,p[1],car);pl.rotation.x=p[1]<0?0.28:-0.2;});
const glass=new THREE.MeshStandardMaterial({color:C('#9fb4d8'),transparent:true,opacity:0.12,roughness:0.05,metalness:0.4,depthWrite:false});
const ws=new THREE.Mesh(new THREE.PlaneGeometry(1.72,0.86),glass);ws.position.set(0,1.48,-0.68);ws.rotation.x=-0.28;car.add(ws);
[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(p=>{const w=new THREE.Mesh(new THREE.CylinderGeometry(0.38,0.38,0.3,20),dark);w.rotation.z=Math.PI/2;w.position.set(p[0]*0.95,0.38,p[1]*1.4);w.castShadow=true;car.add(w);
  const hub=new THREE.Mesh(new THREE.CylinderGeometry(0.16,0.16,0.32,14),chrome);hub.rotation.z=Math.PI/2;hub.position.copy(w.position);car.add(hub);});
const headM=new THREE.MeshStandardMaterial({color:C('#fff6dc'),emissive:C('#fff1c8'),emissiveIntensity:0.0});
const hlL=box(0.42,0.14,0.05,headM,-0.68,0.8,-2.21,car),hlR=box(0.42,0.14,0.05,headM,0.68,0.8,-2.21,car);
const tailM=new THREE.MeshStandardMaterial({color:C('#a01818'),emissive:C('#ff2a2a'),emissiveIntensity:0.4});box(0.4,0.12,0.05,tailM,-0.7,0.86,2.21,car);box(0.4,0.12,0.05,tailM,0.7,0.86,2.21,car);
// interior
box(1.9,0.2,0.42,dark,0,1.0,-0.78,car);            // dashboard
const seatM=mat('#3a2f2a');
box(0.6,0.14,0.6,seatM,0.45,0.57,0.12,car);box(0.6,0.85,0.14,seatM,0.45,0.98,0.48,car);
box(0.6,0.14,0.6,seatM,-0.45,0.57,0.12,car);box(0.6,0.85,0.14,seatM,-0.45,0.98,0.48,car);
const wheel=new THREE.Mesh(new THREE.TorusGeometry(0.2,0.03,8,24),dark);wheel.position.set(0.45,1.12,-0.5);wheel.rotation.x=-0.45;car.add(wheel);
const dash=new THREE.PointLight(C('#8fb8ff'),0.55,1.6,2);dash.position.set(0.45,1.3,-0.35);car.add(dash);
const cabin=new THREE.PointLight(C('#ffd29a'),0.35,2.6,2);cabin.position.set(0,1.7,0.3);car.add(cabin);
// the box on the passenger seat
const cardM=mat('#c49a62');const cbox=new THREE.Group();cbox.position.set(-0.45,0.87,0.08);cbox.scale.setScalar(1.25);car.add(cbox);
box(0.46,0.36,0.36,cardM,0,0,0,cbox);
const flap=box(0.46,0.02,0.18,cardM,0,0.19,-0.26,cbox);flap.rotation.x=-0.9;
const pot=cylM(0.06,0.05,0.12,mat('#8c3f20'),0.1,0.24,0.04,10,cbox);
const leafM=mat('#4f7a4a');[0,1,2,3].forEach(i=>{const l=new THREE.Mesh(new THREE.SphereGeometry(0.06,8,6),leafM);l.scale.set(0.6,1.4,0.6);l.position.set(0.1+Math.cos(i*1.6)*0.04,0.38+i*0.02,0.04+Math.sin(i*1.6)*0.04);l.rotation.z=(i-1.5)*0.4;cbox.add(l);});
box(0.2,0.14,0.03,mat('#e8e2d6'),-0.1,0.22,0.0,cbox).rotation.z=0.2;  // a photo frame
// car door (driver) that opens for the walk
const cdPiv=new THREE.Group();cdPiv.position.set(1.0,0,-0.5);car.add(cdPiv);
const cdoor=box(0.06,0.55,1.5,paint,0,0.75,0.72,cdPiv);

// ---------- figures ----------
const fig=makeFig({figure:'#e9e4da',scarf:'#F6C26B',eye:'#2A211A'});
const kid=makeFig({figure:'#e9e4da',scarf:'#E07A4F',eye:'#2A211A'});

// ---------- mirror overlay (the practised smile) ----------
const mir=document.getElementById('mir'), mouth=document.getElementById('mouth');

function setT(t){
  const S=SC, s=n=>S[n-1], id=sceneAt(t);
  const tEnd=s(8).b;
  // ---- figure state ----
  let fo, ko=Object.assign(pStand(),{vis:false,z:20});
  const inCar=t<s(4).a;
  if(inCar){
    const sit=pSit(0.64,-0.6,0.55);
    sit.handL=V3(-0.16,1.1,-0.46);sit.handR=V3(0.16,1.1,-0.46);
    const look=sm((t-(s(3).a+0.1))/0.5)*(1-sm((t-(s(3).b-0.4))/0.4));
    const slump=1-look;
    sit.headDy=lerp(-1,9,slump); sit.eyeDy=lerp(-1,5,slump); sit.headDz=lerp(-0.02,-0.06,slump); sit.leanZ=lerp(-0.02,-0.16,slump);
    if(look>0){sit.headDx=0.0;}
    // breathe
    sit.hip.y+=Math.sin(t*1.6)*0.006;
    fo=Object.assign(sit,{x:0.45,y0:0,z:0.06,t:t});
  } else if(t<s(5).a){
    // walk from the car to the door
    const u=sm((t-s(4).a)/(s(5).a-s(4).a)), start=V3(1.55,0,0.4), end=V3(0.0,0,4.75);
    const p=start.clone().lerp(end,u), ph=(t-s(4).a)*1.55;
    fo=Object.assign(pWalk(ph,1-sm((u-0.85)/0.15)),{x:p.x,y0:0,z:p.z,turn:Math.PI+Math.atan2(end.x-start.x,end.z-start.z)-Math.PI,t:t});
    fo.turn=Math.atan2(-(end.x-start.x),-(end.z-start.z));
  } else {
    // at the door: daughter looks up, then runs into his arms
    const st=pStand(); const hugU=sm((t-(s(6).a+0.5))/0.7), kn=sm((t-(s(5).a+0.3))/0.8);
    // he kneels down to her height, then they hug
    const knee={hip:V3(0,0.46,0.12),leanZ:-0.12,headDy:4,eyeDy:3,headDz:0,footL:V3(-0.16,0.05,-0.3),footR:V3(0.16,0.06,0.5),handL:V3(-0.24,0.62,-0.25),handR:V3(0.24,0.62,-0.25),pLL:V3(0,1,-1),pLR:V3(0,-1,-0.2)};
    let mp=mix(st,knee,kn); mp.headDy=lerp(4,-2,kn);
    const hug={handL:V3(-0.14,0.86,-0.5),handR:V3(0.14,0.86,-0.5),leanZ:-0.3,headDy:2};
    mp=mix(mp,Object.assign({},mp,hug),hugU);
    fo=Object.assign(mp,{x:0,y0:0,z:4.55,turn:Math.PI,t:t});
    const kst=pStand(); const hop=Math.max(0,Math.sin((t-s(6).a)*7))*0.05*(1-sm((t-(s(6).a+0.45))/0.2))*sm((t-s(6).a)/0.2);
    kst.headDy=lerp(-4,-1,kn); kst.eyeDy=-3;
    kst.handL=V3(-0.3,0.74,0).lerp(V3(-0.3,1.12,-0.25),hugU); kst.handR=V3(0.3,0.74,0).lerp(V3(0.3,1.12,-0.25),hugU);
    const kz=lerp(5.6,5.3,sm((t-(s(5).a+0.2))/0.6)) - 0.18*hugU;
    ko=Object.assign(kst,{x:0,y0:hop,z:kz,sc:0.52,t:t,vis:true});
  }
  fig(fo); kid(ko);
  // car door + doorway
  cdPiv.rotation.y = inCar?0: lerp(0.9,0.9,1)*(1-sm((t-(s(4).a+1.0))/0.6));
  const dOpen=sm((t-(s(4).b-0.8))/0.7);
  doorPiv.rotation.y=-1.6*dOpen; spill.intensity=6*dOpen;
  // ---- counter ----
  const mins=Math.min(20,Math.max(1,Math.round(1+19*cl(t/(s(3).b-0.3)))));
  counter(inCar?('MINUTES '+mins):'');
  // ---- mirror overlay ----
  const mU=sm((t-(s(3).a+0.15))/0.3)*(1-sm((t-(s(3).b-0.35))/0.3));
  mir.style.opacity=mU; mir.style.transform=`translate(-50%,0) scale(${0.92+0.08*mU})`;
  const local=t-s(3).a, dur=s(3).b-s(3).a;
  // smile up, drop, up again, drop, up and hold briefly
  const k=[0,0.15,0.35,0.48,0.62,0.74,1.0].map(x=>x*dur), v=[0,1,1,0.1,1,0.2,0.85];
  let c=0;for(let i=0;i<k.length-1;i++){if(local>=k[i]&&local<k[i+1]){c=lerp(v[i],v[i+1],sm((local-k[i])/(k[i+1]-k[i])));break;} if(local>=k[k.length-1])c=v[v.length-1];}
  const y=lerp(0,26,c); mouth.setAttribute('d',`M 70 120 Q 130 ${120+y} 190 120`);
  // ---- camera ----
  let P,L;
  if(id<=1){ const u=sm(t/(s(1).b));
    P=V3(lerp(0.9,0.75,u),lerp(1.65,1.6,u),lerp(-4.3,-3.5,u)); L=V3(0.3,1.32,0.1);
  } else if(id===2){ const u=sm((t-s(2).a)/(s(2).b-s(2).a));
    P=V3(lerp(-1.5,-1.2,u),lerp(3.0,2.8,u),lerp(-1.6,-1.3,u)); L=V3(lerp(-0.4,-0.05,u),0.85,0.2);
  } else if(id===3){ const u=sm((t-s(3).a)/(s(3).b-s(3).a));
    P=V3(lerp(0.6,0.45,u),lerp(1.57,1.57,u),lerp(-2.3,-1.9,u)); L=V3(0.45,1.5,0.05);
  } else if(id===4){ const u=sm((t-s(4).a)/(s(4).b-s(4).a));
    P=V3(lerp(4.6,4.2,u),lerp(1.7,1.8,u),lerp(1.0,2.4,u)); L=V3(lerp(1.0,0.2,u),1.15,lerp(1.4,4.5,u));
  } else if(id<=6){ const u=sm((t-s(5).a)/(s(6).b-s(5).a));
    P=V3(lerp(3.4,2.9,u),lerp(1.45,1.25,u),lerp(3.9,4.3,u)); L=V3(0,lerp(1.0,0.8,u),5.0);
  } else { const u=sm((t-s(7).a)/(tEnd-s(7).a));
    P=V3(lerp(2.6,3.6,u),lerp(1.6,3.4,u),lerp(3.0,-2.4,u)); L=V3(0,lerp(1.2,1.4,u),lerp(4.8,4.6,u));
  }
  cam.position.copy(P); cam.lookAt(L);
  roofP.visible=(id!==2); cabin.intensity=id===2?1.6:0.35;
  hlL.material.emissiveIntensity=0;
  renderer.render(scene,cam);
  textFor(t);
}
"""

CSS = """
#mir{position:absolute;left:540px;top:300px;width:260px;height:170px;border-radius:30px;background:linear-gradient(160deg,#30344a,#14161f);border:8px solid #111;box-shadow:0 10px 30px rgba(0,0,0,.45);opacity:0}
#mir svg{position:absolute;left:0;top:0}
"""
OVERLAY = """<div id="mir"><svg width="260" height="170" viewBox="0 0 260 170"><circle cx="95" cy="70" r="11" fill="#F4EDE0"/><circle cx="165" cy="70" r="11" fill="#F4EDE0"/>
<path id="mouth" d="M 70 120 Q 130 120 190 120" stroke="#F4EDE0" stroke-width="9" fill="none" stroke-linecap="round"/></svg></div>"""

def html():
    return page(JS, CSS, OVERLAY)
