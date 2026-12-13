"""The Highlight Reel (faster format).  python3 story2.py highlight plan | test | full"""
from kit3d import page

S = [
 dict(text="Everyone was winning. Except him.", hl=["Except him."], pause=0.1),
 dict(text="A new car. A wedding. A promotion.", hl=[], sp=1.12, pause=0.1),
 dict(text="He put the phone down, and felt smaller.", hl=["smaller"], pause=0.15),
 dict(text="But look closer.", hl=["closer"], sp=1.05, pause=0.1),
 dict(text="Every one of them was alone in the dark, scrolling too.", hl=["scrolling too"]),
 dict(text="And on one screen was his own smiling photo.", hl=["his own"], pause=0.3),
 dict(text="You are comparing your worst day to their best photo.", hl=["best photo"], sp=1.1, pause=0.15),
 dict(text="Never give up.", hl=["Never give up."], sp=1.0, last=True),
]

JS = r"""
skyGrad('#0c0d18','#171a2c','#2a2440');
scene.fog=new THREE.Fog(C('#171a2c'),18,70);
const hemi=new THREE.HemisphereLight(C('#7f8fc0'),C('#202030'),0.8);scene.add(hemi);
const moonL=keyLight('#9fb0e0',0.9,10); moonL.position.set(-8,16,-14); moonL.target.position.set(0,4,2);
const ground=new THREE.Mesh(new THREE.PlaneGeometry(300,300),mat('#1d1d26',{roughness:1}));ground.rotation.x=-Math.PI/2;ground.receiveShadow=true;scene.add(ground);
// stars + moon
(function(){const n=200,pos=new Float32Array(n*3);for(let i=0;i<n;i++){const a=rnd()*Math.PI*2,e=0.2+rnd()*1.1,r=90;pos[i*3]=Math.cos(a)*Math.cos(e)*r;pos[i*3+1]=Math.sin(e)*r;pos[i*3+2]=Math.sin(a)*Math.cos(e)*r;}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));
  scene.add(new THREE.Points(g,new THREE.PointsMaterial({color:0xfff2d8,size:2,sizeAttenuation:false,fog:false,transparent:true,opacity:0.75})));})();
const moonD=new THREE.Mesh(new THREE.CircleGeometry(2.2,40),new THREE.MeshBasicMaterial({color:C('#f4ead6'),fog:false}));moonD.position.set(-14,20,40);moonD.lookAt(0,4,-14);scene.add(moonD);
// ---------- the apartment block: 3 x 3 rooms, open windows facing -z ----------
const RW=3.4, RH=2.8, RD=3.2, COLS=3, ROWS=3;
const facade=mat('#6a5f78'), inner=mat('#3a3a50',{roughness:1}), bedM=mat('#4a4560'), sheetM=mat('#6d6a88');
const rooms=[];
const figs=[];
for(let r=0;r<ROWS;r++)for(let c=0;c<COLS;c++){
  const x=(c-1)*RW, y=r*RH;
  // floor slab, back wall, side walls
  box(RW,0.18,RD,inner,x,y+0.09,RD/2);
  box(RW,RH,0.12,inner,x,y+RH/2,RD);
  box(0.12,RH,RD,inner,x-RW/2,y+RH/2,RD/2);
  // facade around the window opening (opening 2.4 x 1.7)
  box(RW,0.55,0.25,facade,x,y+0.27,0);                 // sill band
  box(RW,RH-2.25,0.25,facade,x,y+2.25+(RH-2.25)/2,0);  // lintel band
  box(0.5,1.7,0.25,facade,x-RW/2+0.25,y+1.4,0);box(0.5,1.7,0.25,facade,x+RW/2-0.25,y+1.4,0);
  // bed
  box(1.8,0.42,1.1,bedM,x+0.15,y+0.39,1.75);box(1.7,0.08,1.0,sheetM,x+0.15,y+0.64,1.75);
  box(1.8,0.8,0.12,bedM,x+0.15,y+0.7,2.35);
  // phone + face glow
  const ph=new THREE.Group();scene.add(ph);
  box(0.09,0.16,0.012,mat('#111'),0,0,0,ph);
  const scr=new THREE.Mesh(new THREE.PlaneGeometry(0.08,0.145),new THREE.MeshBasicMaterial({color:C('#bcd6ff')}));scr.position.z=0.007;ph.add(scr);
  const gl=new THREE.PointLight(C('#a9c8ff'),1.5,1.8,2);scene.add(gl);
  const sp=glowSprite('#9ec2ff',0.5,0.55);
  rooms.push({x,y,c,r,ph,scr,gl,sp,var:rnd()});
  figs.push(makeFig({figure:'#e9e4da',scarf:(r===1&&c===1)?'#F6C26B':['#8aa0c8','#c9a27a','#9c8fb5','#b07a6a'][Math.floor(rnd()*4)],eye:'#2A211A'}));
}
box(COLS*RW+0.4,0.4,RD+0.4,facade,0,ROWS*RH+0.2,RD/2);   // roof slab
box(0.3,ROWS*RH,RD,facade,COLS*RW/2+0.05,ROWS*RH/2,RD/2);
// neighbouring blocks (silhouettes with a few warm windows)
const nb=mat('#26222f');const warm=new THREE.MeshStandardMaterial({color:C('#ffcf8a'),emissive:C('#ffb257'),emissiveIntensity:1.2});
[[-11,6,13],[11.5,5,11],[-19,8,16],[20,9,18]].forEach((b,i)=>{box(b[1],b[2],5,nb,b[0],b[2]/2,6+i*2);
  for(let k=0;k<6;k++){if(rnd()<0.5)continue;box(0.8,0.6,0.05,warm,b[0]-b[1]/2+0.8+rnd()*(b[1]-1.6),1+rnd()*(b[2]-2),6+i*2-2.53);}});
const ME=4, OTHER=6; // his room (middle), the room that shows his photo (top-left)

// ---------- overlay phone ----------
const opEl=document.getElementById('phone'), cards=[...document.querySelectorAll('.card')];
function showCard(k,u){cards.forEach((c,i)=>{const on=i===k; c.style.opacity=on?1:0; c.style.transform=`translateY(${on?(1-u)*60:0}px)`;});}

function setT(t){
  const S=SC, s=n=>S[n-1], id=sceneAt(t), tEnd=s(8).b;
  const down=sm((t-(s(3).a+0.3))/0.8)*(1-sm((t-s(5).a)/0.6));   // his phone goes down, then back up later
  rooms.forEach((rm,i)=>{
    const f=figs[i], seat=0.68, bobb=Math.sin(t*1.3+rm.var*6)*0.004;
    let p=pSit(seat,-0.45,0.18);
    const isMe=i===ME;
    const hy=seat+0.42+(rm.var-0.5)*0.06;
    p.handL=V3(-0.06,hy,-0.3);p.handR=V3(0.06,hy,-0.3);
    p.headDy=8;p.eyeDy=5;p.leanZ=-0.16;p.headDz=-0.04;p.hip.y+=bobb;
    if(isMe&&down>0){p.handL=p.handL.clone().lerp(V3(-0.2,seat+0.06,-0.32),down);p.handR=p.handR.clone().lerp(V3(0.2,seat+0.06,-0.32),down);p.leanZ=lerp(-0.16,-0.34,down);p.headDy=lerp(8,10,down);}
    const turn=(rm.var-0.5)*0.5;
    f(Object.assign(p,{x:rm.x+0.15,y0:rm.y+0.0,z:1.12,turn:turn,t:t}));
    // phone sits between the hands
    const lc=V3(0,(p.handL.y+p.handR.y)/2+0.02,(p.handL.z+p.handR.z)/2-0.02);
    lc.applyAxisAngle(V3(0,1,0),turn); rm.ph.position.set(rm.x+0.15+lc.x,rm.y+lc.y,1.12+lc.z); rm.ph.rotation.set(isMe?-0.5-1.0*down:-0.5,turn,0);
    const lit=isMe?(1-down):1;
    rm.gl.position.set(rm.ph.position.x,rm.ph.position.y+0.12,rm.ph.position.z-0.18); rm.gl.intensity=1.6*lit*(0.9+0.1*Math.sin(t*3+i));
    rm.sp.position.copy(rm.ph.position).add(V3(0,0,-0.02)); rm.sp.material.opacity=lit; rm.scr.material.color.set(lit>0.5?'#bcd6ff':'#151515');
  });
  // ---- overlay phone: posts during 1-2, his own photo in 6 ----
  let k=-1,u=1;
  if(id===1){k=0;u=sm(t/0.3);}
  else if(id===2){const d=(s(2).b-s(2).a)/3, q=Math.min(2,Math.floor((t-s(2).a)/d)); k=1+q; u=sm((t-s(2).a-q*d)/0.25);}
  else if(id===6){k=4;u=sm((t-(s(6).a+0.5))/0.4);}
  const show=(id<=2)?1:(id===6?sm((t-(s(6).a+0.35))/0.3):0);
  opEl.style.opacity=show; if(k>=0) showCard(k,u);
  // ---- counter ----
  const scrolled=id<=2?Math.round(37+t*23):0;
  counter(id<=2?('SCROLLED '+scrolled):'');
  // ---- camera ----
  const me=rooms[ME], ot=rooms[OTHER];
  const close=(rm,dx,dy,dz)=>({P:V3(rm.x+0.15+dx,rm.y+dy,dz),L:V3(rm.x+0.15-0.3,rm.y+1.05,1.2)});
  const wide={P:V3(1.2,4.6,-17),L:V3(0,4.2,1)};
  let P,L;
  if(id<=2){const u=sm(t/s(2).b);const a=close(me,lerp(-1.25,-1.05,u),lerp(1.5,1.45,u),lerp(-1.9,-1.35,u));P=a.P;L=a.L;}
  else if(id===3){const u=sm((t-s(3).a)/(s(3).b-s(3).a));P=V3(me.x+0.15+lerp(-1.05,-0.4,u),me.y+lerp(1.45,2.6,u),lerp(-1.35,-0.9,u));L=V3(me.x+0.15,me.y+lerp(1.15,0.7,u),1.15);}
  else if(id<=5){const u=sm((t-s(4).a)/(s(5).b-s(4).a-0.4));const a={P:V3(me.x-0.25,me.y+2.6,-0.9),L:V3(me.x+0.15,me.y+0.8,1.15)};P=a.P.clone().lerp(wide.P,eo(u));L=a.L.clone().lerp(wide.L,sm(u*1.3));}
  else if(id===6){const u=sm((t-s(6).a)/(s(6).b-s(6).a-0.3));const a=close(ot,-1.15,1.45,-1.5);P=wide.P.clone().lerp(a.P,eo(u));L=wide.L.clone().lerp(a.L,sm(u*1.2));}
  else {const u=sm((t-s(7).a)/(tEnd-s(7).a));const a=close(ot,-1.15,1.45,-1.5);const w2={P:V3(-2.5,6.5,-22),L:V3(0,4.6,1)};P=a.P.clone().lerp(w2.P,eo(u));L=a.L.clone().lerp(w2.L,sm(u*1.3));}
  cam.position.copy(P);cam.lookAt(L);
  renderer.render(scene,cam);
  textFor(t);
}
"""

CSS = """
#phone{position:absolute;left:668px;top:470px;width:316px;height:590px;border-radius:42px;background:#0d0f16;border:9px solid #1d2030;box-shadow:0 20px 50px rgba(0,0,0,.55);overflow:hidden;opacity:0}
.card{position:absolute;left:14px;right:14px;top:22px;bottom:18px;opacity:0;font-family:'Lato',sans-serif;color:#2A211A}
.ph{width:100%;height:330px;border-radius:18px;overflow:hidden;background:#F4EDE0}
.meta{margin-top:16px;color:#F4EDE0;font-size:24px;font-weight:700}
.cap{margin-top:8px;color:#cfd3e0;font-size:23px;line-height:1.25}
.top{display:flex;align-items:center;gap:10px;margin-bottom:12px;color:#F4EDE0;font-size:20px;font-weight:700}
.av{width:34px;height:34px;border-radius:50%;background:#B5532A}
"""

def card(svg, likes, cap, av="#B5532A"):
    return f'<div class="card"><div class="top"><div class="av" style="background:{av}"></div>&bull; &bull; &bull;</div><div class="ph">{svg}</div><div class="meta">&#9829; {likes} likes</div><div class="cap">{cap}</div></div>'

SUN = '<rect width="288" height="330" fill="#F2C99A"/><circle cx="210" cy="120" r="46" fill="#F28A2E"/><rect y="230" width="288" height="100" fill="#4f8fb0"/><rect y="270" width="288" height="60" fill="#3b7896"/>'
CAR = '<rect width="288" height="330" fill="#EBD9BE"/><rect y="250" width="288" height="80" fill="#9a8c7c"/><path d="M40 238 h208 v-40 l-40 -10 l-30 -42 h-80 l-36 42 l-22 6 z" fill="#B5532A"/><path d="M98 188 l24 -32 h50 l24 32 z" fill="#cfe0f0"/><circle cx="88" cy="240" r="24" fill="#222"/><circle cx="206" cy="240" r="24" fill="#222"/><circle cx="88" cy="240" r="9" fill="#ccc"/><circle cx="206" cy="240" r="9" fill="#ccc"/><rect x="118" y="120" width="56" height="18" rx="9" fill="#2A211A"/><text x="146" y="134" font-size="13" fill="#F4EDE0" text-anchor="middle" font-family="Lato" font-weight="700">NEW</text>'
RINGS = '<rect width="288" height="330" fill="#F4E3E0"/><circle cx="122" cy="170" r="52" fill="none" stroke="#E2B04A" stroke-width="14"/><circle cx="170" cy="170" r="52" fill="none" stroke="#E2B04A" stroke-width="14"/><path d="M162 108 l8 -14 l8 14 l-8 8 z" fill="#ffffff" stroke="#bcd" stroke-width="2"/>'
PROMO = '<rect width="288" height="330" fill="#E3E8EE"/><rect x="44" y="70" width="200" height="190" rx="16" fill="#27384c"/><path d="M144 105 l40 50 h-24 v55 h-32 v-55 h-24 z" fill="#F6C26B"/><text x="144" y="245" font-size="20" fill="#F4EDE0" text-anchor="middle" font-family="Lato" font-weight="700" letter-spacing="3">DIRECTOR</text>'
HIM = '<rect width="288" height="330" fill="#F2C99A"/><circle cx="220" cy="105" r="40" fill="#F28A2E"/><rect y="240" width="288" height="90" fill="#4f8fb0"/><rect x="118" y="170" width="52" height="110" rx="20" fill="#e9e4da"/><circle cx="144" cy="135" r="46" fill="#e9e4da"/><circle cx="128" cy="128" r="6" fill="#2A211A"/><circle cx="160" cy="128" r="6" fill="#2A211A"/><path d="M124 150 Q144 170 164 150" stroke="#2A211A" stroke-width="5" fill="none" stroke-linecap="round"/><rect x="112" y="176" width="64" height="16" rx="8" fill="#F6C26B"/><path d="M162 186 l10 40 l-14 0 z" fill="#F6C26B"/>'

OVERLAY = '<div id="phone">' + "".join([
    card(f'<svg width="288" height="330">{SUN}</svg>', "2,311", "Bali again. Can't complain.", "#4f8fb0"),
    card(f'<svg width="288" height="330">{CAR}</svg>', "1,204", "Finally got her.", "#B5532A"),
    card(f'<svg width="288" height="330">{RINGS}</svg>', "3,880", "We said yes.", "#E2B04A"),
    card(f'<svg width="288" height="330">{PROMO}</svg>', "947", "New title. Same coffee.", "#27384c"),
    card(f'<svg width="288" height="330">{HIM}</svg>', "86", "Best day in ages.", "#F6C26B"),
]) + '</div>'

def html():
    return page(JS, CSS, OVERLAY)
