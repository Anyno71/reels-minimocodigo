// ====== estilo caricatura: contorno negro grueso ======
const K='#17120f',LW=9;const O=(f,d,lw=LW)=>P(d,f,K,lw),RO=(x,y,w,h,r,f,lw=LW)=>R(x,y,w,h,r,f,K,lw),EO=(x,y,a,b,f,lw=LW,ro=0)=>E(x,y,a,b,f,K,lw,ro);
const SKIN=['#f3bd8c','#d9925f'],arm=(x0,y0,cx,cy,x1,y1,c,w=40)=>{const d=`M${x0} ${y0} Q${cx} ${cy} ${x1} ${y1}`;P(d,null,K,w+16);P(d,null,c,w)},hand=(x,y,r=27)=>EO(x,y,r,r,lg(x-r,y-r,x+r,y+r,...SKIN));
// cafetería
function cafe(o={}){const w=once('cafe'+(o.b||0),1100,1300,()=>{X.filter=o.b?`blur(${o.b}px)`:'none';X.fillStyle=lg(0,0,0,800,'#1f6f78','#2f9a9a');X.fillRect(-20,-20,1140,900);for(let x=0;x<1100;x+=70){X.fillStyle='rgba(0,0,0,.10)';X.fillRect(x,0,8,820)}
 X.fillStyle=lg(0,760,0,1000,'#b9602f','#7f3b1c');X.fillRect(-20,760,1140,260);X.fillStyle=K;X.fillRect(-20,752,1140,12);for(let x=30;x<1100;x+=120){X.strokeStyle='rgba(40,15,5,.55)';X.lineWidth=6;X.strokeRect(x,800,92,170)}
 for(let j=0;j<5;j++)for(let i=0;i<13;i++){X.fillStyle=(i+j)%2?'#efe0c4':'#c7563b';X.fillRect(i*90-30,1010+j*62,90,62)}X.fillStyle=K;X.fillRect(-20,1000,1140,12);
 // ventana con ciudad
 RO(70,330,330,340,12,lg(0,330,0,670,'#ffd58a','#ff9a76'),14);for(const[x,h,c]of[[90,120,'#c9607a'],[150,190,'#a94a72'],[215,140,'#c9607a'],[280,220,'#a94a72'],[340,110,'#c9607a']]){X.fillStyle=c;X.fillRect(x,663-h,52,h);X.fillStyle='#ffe1a0';for(let y=0;y<h-30;y+=34){X.fillRect(x+9,675-h+y,12,14);X.fillRect(x+31,675-h+y,12,14)}}X.fillStyle=K;X.fillRect(230,330,12,340);X.fillRect(70,495,330,10);
 // pizarra
 RO(720,330,290,330,10,'#2b3a38',14);T('MENÚ',865,378,42,'#ffe9b8',{w:900});for(let i=0;i<4;i++){R(752,424+i*54,130+(i%2)*26,12,6,'#e9e2d0');R(940,424+i*54,40,12,6,'#ffc857')}
 // estante
 RO(450,560,230,18,4,'#8b4a26',7);for(let i=0;i<4;i++)RO(468+i*54,512,36,46,6,['#e95f4a','#ffc857','#f4efe2','#58b1a6'][i],6);
 for(const x of[250,780]){X.fillStyle=K;X.fillRect(x-4,0,8,130);O(lg(x-80,0,x+80,0,'#ffb84a','#d97a22'),`M${x-34} 130 h68 l50 74 h-168 z`);E(x,208,34,14,'#fff6d8')}});X.drawImage(w,-190,0);
 for(const x of[60,590])glow(x,215,260,'255,215,140',.38)}
function table(y=1010){O(lg(0,y,0,1300,'#e2a765','#a96830'),`M-120 ${y} H840 V1400 H-120 z`);X.fillStyle='rgba(255,240,200,.35)';X.fillRect(-100,y+8,920,12);for(const[a,b]of[[60,60],[300,110],[520,70],[620,150]])P(`M${a} ${y+b} q40 -10 90 0`,null,'rgba(90,45,15,.35)',5)}
function mug(x,y,s=1,t=0){at(x,y,s,0,()=>{EO(0,64,92,18,'#f4efe2',7);P('M52 -20 q58 0 50 40 q-8 34 -52 28',null,K,24);P('M52 -20 q58 0 50 40 q-8 34 -52 28',null,'#f4efe2',9);O(lg(-60,0,60,0,'#fff','#e3d8c4'),'M-60 -44 H60 Q60 60 24 62 H-24 Q-60 60 -60 -44 z',8);EO(0,-44,60,16,'#6b3a1f',7);O('#c7563b','M0 26 q-26 -20 -12 -32 q8 -5 12 5 q4 -10 12 -5 q14 12 -12 32 z',4);for(let i=0;i<3;i++)al(.5,()=>P(`M${-28+i*28} -66 q${14*S(t*3+i)} -24 0 -46 q${-14*S(t*3+i)} -20 0 -40`,null,'#fff',7))})}
function laptopBack(x,y,s,c='#56657d',st='#ffc857'){at(x,y,s,0,()=>{O(lg(0,-200,0,0,c,'#36435a'),'M-170 0 L-156 -196 Q-154 -210 -140 -210 H140 Q154 -210 156 -196 L170 0 z');E(0,-108,26,26,st,K,6);RO(-196,-6,392,24,10,'#2f3a4e',8)})}
// Beto: mechón, audífonos, sudadera naranja
function beto(x,y,s,o={}){const t=o.t||0,e=o.e||'ok',br=S(t*2.6)*4;at(x,y+br,s,o.r||0,()=>{
 if(o.body!==0){O(lg(-150,0,150,0,'#ff9a3c','#f07b1e','#c95a10'),'M-150 700 V420 Q-168 190 -96 158 Q0 120 96 158 Q168 190 150 420 V700 z');O('#e0690f','M-70 150 Q0 214 70 150 Q84 184 0 220 Q-84 184 -70 150 z',7);P('M-24 200 v56 M24 200 v56',null,'#fff3df',7)}
 RO(-28,112,56,50,14,'#d9925f',7);
 EO(-148,-10,24,34,'#d9925f');EO(148,-10,24,34,'#d9925f');
 O(rg(-40,-60,260,...SKIN),'M-146 -20 Q-150 -168 0 -170 Q150 -168 146 -20 Q144 132 0 136 Q-144 132 -146 -20 z');
 O(lg(0,-220,0,-60,'#4a2f7a','#2f1d52'),'M-150 -40 Q-172 -150 -96 -178 Q-104 -214 -62 -204 Q-34 -246 8 -212 Q56 -240 74 -196 Q130 -196 128 -152 Q168 -120 150 -40 Q132 -96 92 -104 Q60 -70 28 -102 Q-6 -66 -40 -100 Q-74 -66 -96 -100 Q-138 -92 -150 -40 z');
 P('M-150 -20 Q-168 -206 0 -210 Q168 -206 150 -20',null,K,30);P('M-150 -20 Q-168 -206 0 -210 Q168 -206 150 -20',null,'#37c4b8',14);RO(-186,-52,46,92,20,'#37c4b8',8);RO(140,-52,46,92,20,'#37c4b8',8);
 const lk=o.lk||0,bl=(t%2.4)<.09&&e!=='shock';const eye=(sx)=>{const ex=sx*58;if(e==='happy'){P(`M${ex-30} 6 q30 -38 60 0`,null,K,11);return}if(e==='smug'){EO(ex,-2,36,38,'#fff',7);E(ex+lk*12+6,4,13,15,K);X.save();X.beginPath();X.ellipse(ex,-2,33,35,0,0,7);X.clip();X.fillStyle='#d9975f';X.fillRect(ex-40,-44,80,36);X.restore();P(`M${ex-38} -8 h76`,null,K,9);return}
  const r=e==='shock'?46:37;if(bl){P(`M${ex-30} 2 h60`,null,K,10);return}EO(ex,-4,r,r+4,'#fff',7);const q=e==='shock'?9:15;E(ex+lk*15,(e==='sad'?8:-2),q,q+2,K);if(q>10)E(ex+lk*15+5,-8,5,5,'#fff')};eye(-1);eye(1);
 const b=e==='sad'?[-52,-76]:e==='shock'?[-84,-84]:e==='smug'?[-46,-76]:e==='det'?[-46,-66]:[-68,-68];for(const q of[-1,1]){let a=b[0],c=b[1];if(e==='smug'&&q>0){a=-86;c=-92}if(e==='det'){a=-70;c=-50}P(`M${q*92} ${a} Q${q*58} ${Math.min(a,c)-10} ${q*28} ${c}`,null,'#2f1d52',14)}
 const talk=o.talk?Math.abs(S(t*13)):0;
 if(e==='shock')EO(0,84,24,28+3*S(t*20),'#7a1f25',8);else if(e==='happy'||e==='grin'){O('#7a1f25','M-52 58 Q0 74 52 58 Q48 116 0 116 Q-48 116 -52 58 z',8);X.fillStyle='#fff';X.beginPath();X.moveTo(-42,65);X.quadraticCurveTo(0,76,42,65);X.lineTo(38,80);X.quadraticCurveTo(0,88,-38,80);X.fill()}else if(e==='sad')P('M-36 92 Q0 58 36 92',null,K,10);else if(e==='smug')P('M-34 78 Q14 104 46 62',null,K,10);else if(talk>.15)EO(0,80,26,8+16*talk,'#7a1f25',8);else P('M-32 74 Q0 96 32 74',null,K,10);
 if(o.tear){const q=(t*.9)%1;al(1-q*.6,()=>O('#7fd0ff',`M-66 ${40+q*70} q-16 26 0 32 q16 -6 0 -32 z`,5))}if(o.sweat)O('#7fd0ff','M118 -110 q-18 30 0 38 q18 -8 0 -38 z',6)})}
// el tipo del fondo: sombrero, lentes, gabardina
function villain(x,y,s,o={}){const t=o.t||0;at(x,y+S(t*2)*4,s,0,()=>{O(lg(-150,0,150,0,'#7c8a5a','#4e5a38'),'M-156 420 Q-170 190 -100 160 Q0 126 100 160 Q170 190 156 420 z');O('#61704a','M-100 160 L-40 250 L0 190 L40 250 L100 160 L64 118 H-64 z',8);
 O(rg(-30,-40,230,'#e9c9a8','#b98a66'),'M-112 -40 Q-116 130 0 142 Q116 130 112 -40 z');for(const q of[-1,1]){RO(q*52-42,-34,84,56,18,'#0f1420',7);al(o.gl?1:.8,()=>{R(q*52-32,-26,64,40,12,lg(0,-26,0,14,o.gl?'#5affb0':'#5b6a8c',o.gl?'#0c6b46':'#1b2338'))})}P('M-10 -12 h20',null,K,8);
 O('#3a2a22','M-58 58 Q-26 28 0 48 Q26 28 58 58 Q28 74 0 62 Q-28 74 -58 58 z',6);if(o.smile)O('#fff','M-40 84 Q0 108 48 78 Q34 118 0 116 Q-30 114 -40 84 z',7);else P('M-24 96 h48',null,K,9);
 O(lg(0,-220,0,-60,'#5d6b43','#39442a'),'M-104 -66 Q-108 -196 -40 -194 Q0 -170 40 -194 Q108 -196 104 -66 z');O('#c0392b','M-106 -100 H106 V-64 H-106 z',7);O(lg(0,-80,0,-30,'#5d6b43','#39442a'),'M-190 -56 Q0 -96 190 -56 Q196 -30 160 -30 Q0 -58 -160 -30 Q-196 -30 -190 -56 z')})}
function wifi(x,y,s,c,a=3,lw=16){at(x,y,s,0,()=>{for(let i=0;i<3;i++){const r=26+i*28;al(i<a?1:.22,()=>{for(const[q,w]of[[K,lw+12],[c,lw]]){X.beginPath();X.arc(0,0,r,-PI*.75,-PI*.25);X.strokeStyle=q;X.lineWidth=w;X.lineCap='round';X.stroke()}})}EO(0,0,11,11,c,6)})}
function phone(x,y,s,r,f){at(x,y,s,r,()=>{RO(-170,-320,340,640,46,'#2b2f3d',12);R(-146,-292,292,584,28,'#eef3fb');X.save();X.beginPath();X.roundRect(-146,-292,292,584,28);X.clip();f();X.restore();R(-44,-284,88,18,9,'#2b2f3d')})}
function burst(c1,c2,t,cx=360,cy=640){X.fillStyle=c1;X.fillRect(-300,-300,1400,2000);X.fillStyle=c2;for(let i=0;i<16;i++){const a=i*PI/8+t*.15;X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+1500*C(a),cy+1500*S(a));X.lineTo(cx+1500*C(a+PI/16),cy+1500*S(a+PI/16));X.fill()}}
function ptr(x,y,s=1){at(x,y,s,0,()=>O('#fff','M0 0 V70 L18 54 L32 86 L48 78 L34 48 H58 z',7))}
function netScreen(sel,t){R(0,0,720,1280,0,lg(0,0,0,1280,'#25406b','#142444'))}
