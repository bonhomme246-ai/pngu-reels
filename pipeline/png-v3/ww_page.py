"""HTML/JS page for 'The Wrong Wall' (deterministic: setT(t) draws everything)."""
from core import FONT_CSS

JS = r"""
const C={bg:'#2B2420',tx:'#FAF3E6',ac:'#F0B35A',mu:'#CDBFA8',wall:'#3A302A',wallLn:'#312823',dark:'#241D19'};
const GY=1120, WT=520, HZ=430, D=40, HIP0=GY-76, KTOT=10.85;
let SC=[];
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lerp=(a,b,t)=>a+(b-a)*t;
const sm=x=>{x=cl(x);return x*x*(3-2*x)};
const eo=x=>{x=cl(x);return 1-Math.pow(1-x,3)};
const f2=v=>v.toFixed(1);

function init(list){
  SC=list;
  const root=document.getElementById('txt'); root.innerHTML='';
  SC.forEach(s=>{
    const d=document.createElement('div'); d.className='t'; d.style.fontSize=s.fs+'px';
    let idx=0, html='';
    s.words.forEach(w=>{
      html+='<span class="w">';
      w.forEach(ch=>{html+='<span class="c'+(ch.h?' h':'')+'" data-i="'+(idx++)+'">'+ch.c+'</span>';});
      html+='</span> ';
    });
    d.innerHTML=html; root.appendChild(d); s.el=d; s.n=idx; s.cs=[...d.querySelectorAll('.c')];
    s.shown=-1;
  });
}

function ik(S,T,l1,l2,bend){
  let dx=T[0]-S[0], dy=T[1]-S[1], d=Math.hypot(dx,dy);
  const mx=l1+l2-0.5; if(d>mx){dx*=mx/d;dy*=mx/d;d=mx}
  const mn=Math.abs(l1-l2)+1; if(d<mn){d=mn}
  const a=(l1*l1-l2*l2+d*d)/(2*d), h=Math.sqrt(Math.max(0,l1*l1-a*a));
  const ux=dx/d, uy=dy/d, px=S[0]+ux*a, py=S[1]+uy*a;
  return [[px-uy*h*bend, py+ux*h*bend],[S[0]+dx,S[1]+dy]];
}
function ln(p,q,w,c){return `<line x1="${f2(p[0])}" y1="${f2(p[1])}" x2="${f2(q[0])}" y2="${f2(q[1])}" stroke="${c}" stroke-width="${f2(w)}" stroke-linecap="round"/>`}
function pl(a,b,c,w,col){return `<polyline points="${f2(a[0])},${f2(a[1])} ${f2(b[0])},${f2(b[1])} ${f2(c[0])},${f2(c[1])}" fill="none" stroke="${col}" stroke-width="${f2(w)}" stroke-linecap="round" stroke-linejoin="round"/>`}

// character: round head, amber scarf. o: x,y(hip) s, handL,handR,footL,footR,[bAL,bAR,bLL,bLR],face,eyeDy,headDy,headDx,lean,t
function fig(o){
  const s=o.s||1, x=o.x, y=o.y, lean=(o.lean||0)*s;
  const neck=[x+lean,y-62*s];
  const sL=[neck[0]-20*s,neck[1]], sR=[neck[0]+20*s,neck[1]];
  const hL=[x-12*s,y], hR=[x+12*s,y];
  const col=C.tx, w=11*s;
  const aL=ik(sL,o.handL,34*s,34*s,o.bAL===undefined?-1:o.bAL);
  const aR=ik(sR,o.handR,34*s,34*s,o.bAR===undefined?1:o.bAR);
  const lL=ik(hL,o.footL,38*s,38*s,o.bLL===undefined?1:o.bLL);
  const lR=ik(hR,o.footR,38*s,38*s,o.bLR===undefined?-1:o.bLR);
  let g='';
  g+=pl(hL,lL[0],lL[1],w,col)+pl(hR,lR[0],lR[1],w,col);
  g+=ln(hL,hR,w,col);
  g+=ln([x,y],neck,13*s,col);
  g+=ln(sL,sR,w,col);
  g+=pl(sL,aL[0],aL[1],w*0.95,col)+pl(sR,aR[0],aR[1],w*0.95,col);
  const hc=[neck[0]+(o.headDx||0)*s, neck[1]-34*s+(o.headDy||0)*s];
  g+=`<circle cx="${f2(hc[0])}" cy="${f2(hc[1])}" r="${f2(25*s)}" fill="${col}"/>`;
  if(o.face){
    const ey=hc[1]-1*s+(o.eyeDy||0)*s;
    g+=`<circle cx="${f2(hc[0]-9*s)}" cy="${f2(ey)}" r="${f2(3.4*s)}" fill="${C.bg}"/><circle cx="${f2(hc[0]+9*s)}" cy="${f2(ey)}" r="${f2(3.4*s)}" fill="${C.bg}"/>`;
  }
  // scarf
  const wv=Math.sin((o.t||0)*5)*5*s;
  g+=ln([neck[0]-15*s,neck[1]-1*s],[neck[0]+15*s,neck[1]-1*s],11*s,C.ac);
  g+=`<path d="M${f2(neck[0]+10*s)},${f2(neck[1]+2*s)} q ${f2(8*s+wv)},${f2(18*s)} ${f2(4*s+wv*1.6)},${f2(40*s)}" fill="none" stroke="${C.ac}" stroke-width="${f2(9*s)}" stroke-linecap="round"/>`;
  return g;
}

// ---------- climbing ----------
function lr(kk){const n=Math.floor(kk),f=kk-n;return n+sm(Math.min(1,f*2))}
function climbPose(k,t,trem){
  const hy=HIP0-k*D, jx=trem?Math.sin(t*70)*2.4:0, jy=trem?Math.cos(t*83)*1.6:0;
  const x=540+Math.sin(k*Math.PI)*3+jx;
  const hLy=HIP0-86-lr(k)*D, hRy=HIP0-86-lr(k-0.5)*D;
  const fRy=HIP0+74-lr(k)*D,  fLy=HIP0+74-lr(k-0.5)*D;
  return {x:x,y:hy+jy,handL:[515+jx,hLy],handR:[565+jx,hRy],footL:[522,fLy],footR:[558,fRy],bAL:-1,bAR:1,bLL:1,bLR:-1,t:t};
}

function ladderA(){
  let g='';
  g+=ln([490,GY],[490,WT-44],9,C.mu)+ln([590,GY],[590,WT-44],9,C.mu);
  for(let i=0;i<16;i++){const y=GY-2-i*D; if(y<WT-40) break; g+=ln([490,y],[590,y],6,C.mu);}
  return g;
}

function worldA(t,st){
  // st: {k, zoom, reveal, dim, glow, fig..., chips, bubbles}
  let g='';
  // sky
  g+=`<rect x="-400" y="-400" width="1880" height="${WT+400}" fill="url(#sky)"/>`;
  // beyond-the-wall plain (revealed)
  const R=st.reveal||0;
  if(R>0){
    g+=`<g opacity="${f2(R)}">`;
    g+=`<rect x="-400" y="${HZ}" width="1880" height="${WT-HZ}" fill="#352B25"/>`;
    g+=`<line x1="-400" y1="${HZ}" x2="1480" y2="${HZ}" stroke="#4A3E35" stroke-width="3"/>`;
    // lone dead tree
    g+=`<path d="M760,${HZ} v-58 M760,${HZ-34} l-18,-20 M760,${HZ-44} l16,-18 M742,${HZ-54} l-8,-10" stroke="#1F1915" stroke-width="5" fill="none" stroke-linecap="round"/>`;
    // dry tufts
    [[180,22],[300,12],[470,28],[640,10],[880,24],[960,14]].forEach(a=>{g+=`<path d="M${a[0]},${HZ+a[1]+8} l-5,-12 m5,12 l0,-16 m0,16 l5,-12" stroke="#4A3E35" stroke-width="3" fill="none" stroke-linecap="round"/>`});
    // drifting dust
    for(let i=0;i<7;i++){const px=((i*190+t*(18+i*3))%1180)-50, py=HZ+14+((i*37)%70);g+=`<circle cx="${f2(px)}" cy="${f2(py)}" r="2.4" fill="#CDBFA8" opacity="0.28"/>`}
    g+=`</g>`;
  }
  // wall
  g+=`<rect x="-10" y="${WT}" width="1100" height="${GY-WT}" fill="${C.wall}"/>`;
  for(let r=0;(WT+r*36)<GY;r++){
    const y=WT+r*36; g+=`<line x1="-10" y1="${y}" x2="1090" y2="${y}" stroke="#2F2622" stroke-width="2"/>`;
    for(let c=(r%2?-1:0);c<9;c++){const x=c*130+(r%2?65:0); g+=`<line x1="${x}" y1="${y}" x2="${x}" y2="${y+36}" stroke="#2F2622" stroke-width="2"/>`}
  }
  g+=`<rect x="-10" y="${WT-5}" width="1100" height="10" fill="#4D4037"/>`;
  g+=`<rect x="-10" y="${GY}" width="1100" height="420" fill="url(#gnd)"/>`;
  g+=`<line x1="-10" y1="${GY}" x2="1090" y2="${GY}" stroke="#4A3E35" stroke-width="3"/>`;
  g+=ladderA();
  // chips
  (st.chips||[]).forEach(c=>{
    g+=`<g opacity="${f2(c.o)}" transform="translate(${f2(c.x)},${f2(c.y)}) rotate(${f2(c.r)})"><rect x="${-c.w/2}" y="-19" width="${c.w}" height="38" rx="19" fill="#4A3E35"/><text x="0" y="8" text-anchor="middle" font-family="Lato" font-weight="700" font-size="22" letter-spacing="2" fill="${C.mu}">${c.t}</text></g>`;
  });
  if(st.fig) g+=fig(st.fig);
  return g;
}

function worldB(t,w,gp){
  // w: walk progress 0..1 ; gp: sun growth
  const HB=760;
  let g='';
  g+=`<rect x="0" y="200" width="1080" height="${HB-200}" fill="url(#skyB)"/>`;
  // sun
  const sr=70+gp*40;
  g+=`<circle cx="540" cy="${HB}" r="${f2(330+gp*160)}" fill="url(#glwB)"/>`;
  g+=`<circle cx="540" cy="${HB+6}" r="${f2(sr)}" fill="${C.ac}"/>`;
  // hills
  g+=`<path d="M0,${HB} C140,${HB-60} 260,${HB-30} 380,${HB-8} L380,${HB+60} L0,${HB+60}z" fill="#3A2C22"/>`;
  g+=`<path d="M1080,${HB} C940,${HB-70} 800,${HB-26} 700,${HB-6} L700,${HB+60} L1080,${HB+60}z" fill="#34271E"/>`;
  g+=`<rect x="0" y="${HB-1}" width="1080" height="450" fill="url(#gndB)"/>`;
  // path to the light
  g+=`<path d="M525,${HB} L555,${HB} L700,1200 L380,1200z" fill="${C.ac}" opacity="0.12"/>`;
  // the old wall, far right
  g+=`<rect x="905" y="${HB-210}" width="200" height="${210+60}" fill="#1F1915"/><rect x="898" y="${HB-216}" width="214" height="9" fill="#2B231E"/>`;
  // stars
  [[120,300],[260,380],[420,260],[700,320],[860,420],[980,300],[600,240]].forEach((a,i)=>{g+=`<circle cx="${a[0]}" cy="${a[1]}" r="2.2" fill="${C.tx}" opacity="${f2(0.25+0.2*Math.sin(t*2+i))}"/>`});
  // walker (from behind) carrying the ladder
  const s=lerp(1.5,0.62,eo(w)), fy=lerp(1150,880,eo(w));
  const ph=t*2.4, st1=Math.sin(ph*Math.PI*2);
  const bob=Math.abs(st1)*3*s, hipY=fy-76*s-bob, x=540+Math.sin(t*0.9)*6*s*0;
  const neck=[x,hipY-62*s];
  const sh=[neck[0]+20*s,neck[1]];
  g+=`<g transform="rotate(-38 ${f2(sh[0])} ${f2(sh[1])})">`;
  const lw=14*s;
  g+=ln([sh[0]-150*s,sh[1]-lw],[sh[0]+280*s,sh[1]-lw],8*s,C.mu)+ln([sh[0]-150*s,sh[1]+lw],[sh[0]+280*s,sh[1]+lw],8*s,C.mu);
  for(let i=-5;i<=10;i++){const rx=sh[0]+i*26*s; g+=ln([rx,sh[1]-lw],[rx,sh[1]+lw],5*s,C.mu)}
  g+=`</g>`;
  g+=fig({x:x,y:hipY,s:s,t:t,
    handL:[x-34*s+st1*8*s,neck[1]+62*s],handR:[sh[0]+4*s,sh[1]-8*s],
    footL:[x-14*s,fy-Math.max(0,st1)*14*s],footR:[x+14*s,fy-Math.max(0,-st1)*14*s],
    bAL:1,bAR:1,bLL:1,bLR:-1});
  return g;
}

function textFor(t){
  SC.forEach(s=>{
    let o=0;
    if(t>=s.a && t<s.b){ o=Math.min(cl((t-s.a)/0.25),cl((s.b-t)/0.3)); }
    s.el.style.opacity=o;
    if(o>0){
      const cnt=Math.floor(cl((t-s.ta)/s.td)*s.n+0.0001);
      if(cnt!==s.shown){ s.cs.forEach((c,i)=>{c.style.opacity=i<cnt?1:0}); s.shown=cnt; }
    } else if(s.shown!==-1){ s.shown=-1; }
  });
}
function charT(s,idx){return s.ta+(idx/s.n)*s.td}   // time char idx appears

// --------- master timeline ----------
function setT(t){
  const S=SC;
  const idx=S.findIndex(s=>t>=s.a&&t<s.b), i=idx<0?S.length-1:idx, sc=S[i], p=cl((t-sc.a)/(sc.b-sc.a));
  const id=sc.id;
  // climb progress k(t): scenes 1..5
  const endOf=n=>S[n-1].b, startOf=n=>S[n-1].a;
  const kAt=tt=>{
    // piecewise: s1 0->2.4, s2 ->5.6, s3 ->7.4, s4 ->9.9, s5 ->KTOT (done by 45% of s5)
    const pts=[[startOf(1),0],[endOf(1),2.4],[endOf(2),5.6],[endOf(3),7.4],[endOf(4),9.9],[startOf(5)+(endOf(5)-startOf(5))*0.5,KTOT]];
    if(tt<=pts[0][0]) return 0;
    for(let j=1;j<pts.length;j++){ if(tt<=pts[j][0]){const u=(tt-pts[j-1][0])/(pts[j][0]-pts[j-1][0]);return lerp(pts[j-1][1],pts[j][1],u)} }
    return KTOT;
  };
  let A=null, Bw=null, zoom=1;
  const stA={reveal:0,dim:0,glow:0,chips:[],bubbles:[]};
  const k=kAt(t);
  const tremble=(id===4)||(id===5&&p<0.2);
  const cp=climbPose(k,t,tremble);
  // zoom
  const s5=S[4];
  if(id<5) zoom=1; else if(id===5) zoom=lerp(1,1.15,sm((t-s5.a-(s5.b-s5.a)*0.35)/((s5.b-s5.a)*0.5))); else if(id<=8) zoom=1.15; else zoom=1.15;
  // reveal beyond the wall
  if(id===5) stA.reveal=sm((t-s5.a-(s5.b-s5.a)*0.55)/((s5.b-s5.a)*0.35)); else if(id>5) stA.reveal=1;
  // year label
  stA.year=(id<=5)?Math.min(11,Math.floor(k)+1):11;
  // chips scene 2
  const s2=S[1];
  [['SLEEP',0],['WEEKENDS',1],['FRIENDS',2]].forEach(([lab,ci])=>{
    const key=s2.chipIdx[ci]; const t0=charT(s2,key); const dt=t-t0;
    if(dt>0&&dt<2.2){
      const k0=kAt(t0), pp=climbPose(k0,t0,false);
      const x0=pp.x+(ci-1)*26, y0=pp.y-30;
      const x=x0+(ci-1)*120*dt, y=Math.min(GY-24,y0+0.5*1500*dt*dt);
      const o=cl(1-(dt-1.2)/1.0);
      stA.chips.push({t:lab,w:lab.length*17+34,x:x,y:y,r:(ci-1)*30*Math.min(dt,0.8),o:dt<0.15?dt/0.15:o});
    }
  });
  // bubbles scene 3
  const s3=S[2];
  [[0,"Don’t stop now",[300,1020],400,1],[1,"You’re so close",[770,930],410,-1]].forEach(([bi,txt,pos,w,dir])=>{
    const t0=charT(s3,s3.bubIdx[bi]); const pp=(t-t0)/0.35;
    if(pp>0&&id===3){stA.bubbles.push({t:txt,x:pos[0],y:pos[1],w:w,dir:dir,p:pp,fade:cl((t-(s3.b-0.4))/0.4)})}
  });
  // figure states
  const s6=S[5], s7=S[6], s8=S[7];
  const topPose=climbPose(KTOT,t,false);
  let fg=null;
  if(id<=5){
    fg=Object.assign({},cp);
    if(id===5){
      const u=sm((t-s5.a-(s5.b-s5.a)*0.5)/((s5.b-s5.a)*0.4));
      fg.headDy=-5*u; fg.lean=0;
    }
  } else if(id===6){
    fg=Object.assign({},topPose); const u=sm(p*1.6); fg.headDy=-5+u*10; fg.lean=0; fg.y+=u*6;
  } else if(id===7){
    // turn around and sit on top of the wall
    const u=sm((t-s7.a)/0.9);
    const hip=[540, lerp(topPose.y,WT-12,u)];
    const sw=Math.sin(t*2.2)*5;
    fg={x:540,y:hip[1],s:1,t:t,face:u>0.35,eyeDy:5,headDy:7,headDx:0,lean:lerp(0,-4,u),
      handL:[lerp(topPose.handL[0],516,u),lerp(topPose.handL[1],hip[1]-4,u)],
      handR:[lerp(topPose.handR[0],564,u),lerp(topPose.handR[1],hip[1]-4,u)],
      footL:[lerp(topPose.footL[0],522,u)+sw*0.5,lerp(topPose.footL[1],hip[1]+72+sw,u)],
      footR:[lerp(topPose.footR[0],558,u)-sw*0.5,lerp(topPose.footR[1],hip[1]+72-sw,u)],
      bAL:1,bAR:-1,bLL:1,bLR:-1};
    stA.dim=sm(u);
  } else if(id===8){
    const u=sm((t-s8.a)/1.1), pulse=1+0.04*Math.sin(Math.max(0,t-s8.a-1)*3);
    const hipY=lerp(WT-12,WT-76,u);
    const nk=hipY-62;
    fg={x:540,y:hipY,s:1,t:t,face:true,eyeDy:lerp(5,-2,u),headDy:lerp(7,-2,u),lean:0,
      handL:[lerp(516,486,u),lerp(hipY-4,nk-52,u)],handR:[lerp(564,594,u),lerp(hipY-4,nk-52,u)],
      footL:[lerp(522,524,u),lerp(hipY+72,WT,u)],footR:[lerp(558,556,u),lerp(hipY+72,WT,u)],
      bAL:-1,bAR:1,bLL:1,bLR:-1};
    stA.dim=1-sm((t-s8.a)/1.0);
    stA.glow=sm((t-s8.a-0.3)/1.4);
  }
  if(id>=9){ fg=null; }
  stA.fig=fg;
  // compose
  let svg='';
  const mixB=(id>=9)?sm((t-S[8].a)/0.6):0;
  const wA=1-mixB;
  const focus=fg?fg.y:HIP0;
  const Zc=(id===5)?lerp(1.55,1.72,sm((t-s5.a-(s5.b-s5.a)*0.35)/((s5.b-s5.a)*0.5))):(id>5?1.72:1.55);
  const camY=(id===5||id===6)?lerp(760,800,0):760;
  svg+=`<g clip-path="url(#clip)">`;
  if(wA>0.001){
    svg+=`<g opacity="${f2(wA)}"><g transform="translate(540,${camY}) scale(${f2(Zc)}) translate(-540,${f2(-focus)})">${worldA(t,stA)}</g>`;
    // screen-space overlays
    if(stA.glow>0) svg+=`<circle cx="540" cy="1150" r="${f2(300+stA.glow*420)}" fill="url(#glw)" opacity="${f2(stA.glow)}"/>`;
    if(stA.dim>0) svg+=`<rect x="0" y="200" width="1080" height="1010" fill="url(#dimg)" opacity="${f2(stA.dim)}"/>`;
    stA.bubbles.forEach(b=>{
      const e=eo(b.p), o=Math.min(1,b.p*4)*(1-cl(b.fade||0));
      if(o<=0) return;
      const x=b.x, y=b.y-e*26;
      svg+=`<g opacity="${f2(o)}" transform="translate(${f2(x)},${f2(y)}) scale(${f2(0.75+0.25*e)})"><rect x="${-b.w/2}" y="-34" width="${b.w}" height="68" rx="34" fill="${C.tx}"/><path d="M${b.dir*-16},33 l${b.dir*-6},24 l${b.dir*30},-24z" fill="${C.tx}"/><text x="0" y="11" text-anchor="middle" font-family="Lato" font-weight="700" font-size="34" fill="#2A211A">${b.t}</text></g>`;
    });
    svg+=`</g>`;
    if(stA.year&&id<=5) svg+=`<text x="90" y="292" font-family="Lato" font-weight="700" font-size="34" letter-spacing="5" fill="${C.ac}" opacity="${f2(wA)}">YEAR ${stA.year}</text>`;
  }
  if(mixB>0.001){
    const w9=(id===9)?cl((t-S[8].a)/(S[8].b-S[8].a)):1;
    const walkP=(id===9)? w9*0.55 : 0.55+0.45*cl((t-S[9].a)/(S[9].b-S[9].a));
    svg+=`<g opacity="${f2(mixB)}">${worldB(t,walkP,walkP)}</g>`;
  }
  svg+=`<rect x="0" y="200" width="1080" height="150" fill="url(#tf)"/><rect x="0" y="1070" width="1080" height="140" fill="url(#bf)"/>`;
  svg+=`</g>`;
  document.getElementById('stage').innerHTML=svg;
  textFor(t);
}
"""

def page():
    return f"""<html><head><style>{FONT_CSS}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:#2B2420}}
body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Lato',sans-serif}}
#svg{{position:absolute;left:0;top:0}}
#txt{{position:absolute;left:90px;top:1222px;width:900px;height:270px}}
.t{{position:absolute;left:0;top:0;width:900px;font-family:'Fraunces',serif;font-weight:700;line-height:1.13;color:#FAF3E6;letter-spacing:-0.005em;opacity:0}}
.w{{white-space:nowrap}}
.c{{opacity:0}}
.c.h{{color:#F0B35A;font-style:italic}}
.handle{{position:absolute;left:90px;bottom:400px;font-weight:700;letter-spacing:.04em;color:#CDBFA8;font-size:34px}}
</style></head><body>
<svg id="svg" width="1080" height="1920" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B2420"/><stop offset="1" stop-color="#3A2E26"/></linearGradient>
<linearGradient id="skyB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B2420"/><stop offset="0.7" stop-color="#4A3322"/><stop offset="1" stop-color="#6B4325"/></linearGradient>
<linearGradient id="gnd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#241D19"/><stop offset="1" stop-color="#2B2420"/></linearGradient>
<linearGradient id="gndB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F2219"/><stop offset="0.6" stop-color="#241D19"/><stop offset="1" stop-color="#2B2420"/></linearGradient>
<linearGradient id="dimg" x1="0" y1="200" x2="0" y2="1210" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#14100d" stop-opacity="0"/><stop offset="0.3" stop-color="#14100d" stop-opacity="0.34"/><stop offset="0.7" stop-color="#14100d" stop-opacity="0.34"/><stop offset="1" stop-color="#14100d" stop-opacity="0"/></linearGradient>
<linearGradient id="tf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B2420" stop-opacity="1"/><stop offset="1" stop-color="#2B2420" stop-opacity="0"/></linearGradient><linearGradient id="bf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B2420" stop-opacity="0"/><stop offset="1" stop-color="#2B2420" stop-opacity="1"/></linearGradient>
<radialGradient id="glw"><stop offset="0" stop-color="#F0B35A" stop-opacity="0.42"/><stop offset="1" stop-color="#F0B35A" stop-opacity="0"/></radialGradient>
<radialGradient id="glwB"><stop offset="0" stop-color="#F0B35A" stop-opacity="0.5"/><stop offset="1" stop-color="#F0B35A" stop-opacity="0"/></radialGradient>
<clipPath id="clip"><rect x="0" y="200" width="1080" height="1010"/></clipPath>
</defs>
<g id="stage"></g></svg>
<div id="txt"></div>
<div class="handle">@projectnevergiveup</div>
<script>{JS}</script></body></html>"""
