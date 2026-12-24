// ====== piezas ======
const NAVY='#070816';
function sky(a='#080a1c',b='#251a44',c='#4a2550'){X.fillStyle=lg(0,0,0,900,a,b,c);X.fillRect(-400,-400,1600,2200)}
function bricks(k,w,h,c1,c2){return once('br'+k,w,h,()=>{X.fillStyle=lg(0,0,0,h,c1,c2);X.fillRect(0,0,w,h);for(let y=0;y<h;y+=26)for(let x=-60+(y/26%2)*30;x<w;x+=60){X.fillStyle=`rgba(${rnd(x+y*3)>.5?'255,200,170':'0,0,10'},${.03+.06*rnd(x*2+y)})`;X.fillRect(x+2,y+2,56,22)}})}
function lamp(x,y,h,on=1){X.fillStyle=lg(x-6,0,x+6,0,'#15141f','#3b3a4c','#101018');X.fillRect(x-5,y-h,10,h);R(x-16,y-14,32,14,4,'#171622');P(`M${x} ${y-h} q0 -40 40 -40 h14`,null,'#2a2938',9);R(x+42,y-h-52,46,18,8,'#22212e');
 if(on){X.save();X.globalCompositeOperation='lighter';X.fillStyle=lg(0,y-h-34,0,y+10,'rgba(255,190,100,.42)','rgba(255,170,80,0)');X.beginPath();X.moveTo(x+46,y-h-34);X.lineTo(x+84,y-h-34);X.lineTo(x+230,y+10);X.lineTo(x-100,y+10);X.fill();X.restore();E(x+65,y-h-34,20,6,'#fff3d0');glow(x+65,y-h-32,130,'255,180,90',.8*on)}}
// fachada: base en y=960
function facade(t,o){const L=o.lit??1,sg=o.sign??1;
 X.drawImage(bricks('w',900,820,'#1d1430','#4b2636'),-90,150);
 X.fillStyle=lg(0,150,0,420,'rgba(5,5,18,.85)','rgba(5,5,18,0)');X.fillRect(-90,150,900,300);
 for(const wx of[40,300,560]){R(wx,210,120,150,6,'#0c0d1e','#38263a',8);X.fillStyle='rgba(120,140,220,.10)';X.beginPath();X.moveTo(wx+10,350);X.lineTo(wx+70,220);X.lineTo(wx+100,220);X.lineTo(wx+40,350);X.fill()}
 // rótulo
 R(70,440,580,104,14,lg(0,440,0,544,'#1b1830','#0e0c1c'),'#443a5c',4);
 al(.18,()=>T('LA TIENDA',360,494,66,'#fff',{w:900}));al(sg,()=>{T('LA TIENDA',360,494,66,'#ffe9f4',{w:900,glow:'#ff4fa0',gb:38});T('LA TIENDA',360,494,66,'#ffe9f4',{w:900,glow:'#ff4fa0',gb:14});glow(360,500,330,'255,70,150',.35)});
 // toldo
 for(let i=0;i<10;i++){const x=60+i*60;X.fillStyle=i%2?lg(0,556,0,640,'#cfc3d4','#8d819c'):lg(0,556,0,640,'#c23a5c','#701d3c');X.beginPath();X.moveTo(x+(i-5)*-1,556);X.lineTo(x+60+(i-4)*-1,556);X.lineTo(x+60,626);X.arc(x+30,626,30,0,PI);X.fill()}
 // vitrina
 R(70,672,350,250,6,'#0a0a16','#2c2a3e',10);X.save();X.beginPath();X.rect(76,678,338,238);X.clip();X.fillStyle=lg(0,678,0,916,'#ffd894','#e08a45');al(.06+.94*L,()=>X.fillRect(76,678,338,238));
 const it=L>.4?1:.28;al(it,()=>{X.fillStyle='#7a4426';X.fillRect(76,790,338,10);X.fillRect(76,900,338,16);
  [['#3b7de0',100],['#e0526b',180],['#3fb08a',260],['#f0b23c',335]].forEach(([c,x])=>P(`M${x} 712 l18 -8 q12 10 24 0 l18 8 l10 22 l-14 8 v44 h-42 v-44 l-14 -8 z`,c));
  [[95,840,60],[165,820,80],[258,846,54],[325,826,74]].forEach(([x,y,s],i)=>{R(x,y,s,900-y,4,lg(x,0,x+s,0,'#c98e55','#9a6234'));X.fillStyle='rgba(255,240,200,.5)';X.fillRect(x+s/2-5,y,10,900-y)})});
 X.fillStyle='rgba(160,190,255,.10)';X.beginPath();X.moveTo(120,916);X.lineTo(250,678);X.lineTo(310,678);X.lineTo(180,916);X.fill();X.restore();
 if(L>.3)glow(245,800,300,'255,170,80',.4*L);
 // puerta
 const op=o.open||0;R(456,662,196,298,6,'#1a1626','#38304a',8);X.fillStyle=L>.4?lg(0,670,0,960,'#ffcf88','#c06f35'):'#05050d';X.fillRect(466,672,176,288);
 X.save();X.translate(466,0);X.transform(1-.72*op,.0,0,1,0,0);X.fillStyle=lg(0,672,176,960,'#4d3048','#2b1a30');X.fillRect(0,672,176,288);R(24,696,128,150,6,L>.4?'#ffd48f':'#10122a','#6a4560',5);X.fillStyle='rgba(170,190,255,.12)';X.beginPath();X.moveTo(40,840);X.lineTo(110,702);X.lineTo(136,702);X.lineTo(66,840);X.fill();E(156,868,8,8,'#e6bd6a');
 R(38,752,100,40,6,L>.6?'#1e9e67':'#b9304a');T(L>.6?'ABIERTO':'CERRADO',88,773,17,'#fff');X.restore();
}
function ground(){X.fillStyle=lg(0,960,0,1280,'#1b1730','#0a0a16','#06060e');X.fillRect(-300,960,1400,700)}
let refl;function street(t,o){sky();E(600,120,34,34,'#dcdcf4');glow(600,120,150,'170,170,255',.5);facade(t,o);ground();
 // reflejo mojado
 const g=X.getTransform();refl=refl||off(360,160,()=>{});const o2=X;X=refl.getContext('2d');X.setTransform(.5,0,0,-.5,0,480);X.fillStyle='#120f22';X.fillRect(-9,0,800,1000);facade(t,o);X=o2;X.setTransform(g);
 X.save();X.globalAlpha=.42;X.filter='blur(5px)';for(let i=0;i<16;i++){const y=i*10;X.drawImage(refl,0,y,360,10,S(t*2+i)*(1+i*.5),962+i*20,720,21)}X.restore();
 X.fillStyle=lg(0,960,0,1280,'rgba(8,8,20,.1)','rgba(5,5,12,.95)');X.fillRect(-300,960,1400,700);X.fillStyle='#2c2740';X.fillRect(-300,956,1400,10);
 lamp(24,970,430,o.lamp??1);
 X.strokeStyle='rgba(170,190,255,.20)';X.lineWidth=1.6;for(let i=0;i<60;i++){const x=rnd(i)*800-20,y=((rnd(i+7)*1400+t*1300)%1500)-100;X.beginPath();X.moveTo(x,y);X.lineTo(x-5,y+36);X.stroke()}}
function hood(x,y,s,o={}){at(x,y,s,0,()=>{const w=o.walk?S(o.walk*7)*16:0;
 X.fillStyle=lg(0,60,0,300,'#15131f','#0a0911');P(`M-34 90 L${-40-w} 300 h34 L0 130 L${8+w} 300 h34 L36 90 z`,X.fillStyle);
 P('M-66 -30 Q-78 70 -58 150 Q0 172 58 150 Q78 70 66 -30 Q40 -72 0 -74 Q-40 -72 -66 -30 z',lg(-70,0,70,0,'#33304a','#1d1b2c','#0f0e18'));
 P('M-62 -20 Q-96 40 -78 120 L-54 116 Q-62 50 -44 0 z','#262339');P('M62 -20 Q96 40 78 120 L54 116 Q62 50 44 0 z','#141320');
 P('M-46 -64 Q-58 -160 0 -168 Q58 -160 46 -64 Q0 -34 -46 -64 z',lg(-50,0,50,0,'#3c3955','#1c1a2a'));if(!o.back){E(0,-104,33,42,'#04040a');if(o.eyes){E(-12,-108,5,3,'#ff5b6b');E(12,-108,5,3,'#ff5b6b');glow(0,-108,50,'255,60,80',.5*o.eyes)}}
 P('M-58 -20 Q-74 40 -58 140',null,'rgba(255,190,110,.45)',3)})}
function key(x,y,s,r,c1,c2,gl){at(x,y,s,r,()=>{if(gl){glow(0,0,170,gl,.8)}const g=lg(-60,-40,60,60,c1,c2);E(0,-46,36,36,null,g,17);X.fillStyle=g;R(-9,-12,18,122,5,g);R(6,58,30,15,3,g);R(6,84,24,15,3,g);E(0,-46,44,44,null,'rgba(255,255,255,.35)',2)})}
function lineCode(x,y,n,seed,h=9){let px=x;const c=['#7dd3fc','#c4b5fd','#fca5a5','#86efac','#94a3b8'];for(let i=0;i<n;i++){const w=24+rnd(seed+i*3)*70;R(px,y,w,h,4,c[Math.floor(rnd(seed*7+i)*5)]);px+=w+10}}
function check(x,y,r,p,c='#25c07a'){at(x,y,bk(p),0,()=>{E(0,0,r,r,c);glow(0,0,r*3,'50,230,140',.4);P(`M${-r*.45} 0 L${-r*.1} ${r*.36} L${r*.5} ${-r*.36}`,null,'#fff',r*.22)})}
function room(c1='#1c1426',c2='#0a0912',g='90,60,120'){X.fillStyle=lg(0,0,0,1280,c2,c1,c2);X.fillRect(-400,-400,1600,2200);X.fillStyle=rg(360,720,620,`rgba(${g},.55)`,`rgba(${g},0)`);X.fillRect(-400,-400,1600,2200)}
