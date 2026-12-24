const uno=(n,b,i,s,o={})=>(t,p)=>{bgx(b,t);ico(i,400,700,1.8*bk(seg(p,.05,.2)),S(t*2)*.05,{t,p,...o});at(130,430,bk(seg(p,0,.12)),-.08,()=>{EO(0,0,82,82,'#ffd84d',12);T(n,0,4,110,K,{w:900})});plate(s,360,1045,seg(p,.3,.44))};
const fies=t=>{X.fillStyle=lg(0,0,0,1280,'#232a6b','#6b3fa0');X.fillRect(0,0,W,H);for(let i=0;i<8;i++){const q=(t*.55+rnd(i))%1,x=80+rnd(i+3)*560,y=330+rnd(i+6)*260;if(q>.2){const k=(q-.2)/.8;al(1-k,()=>{for(let j=0;j<12;j++){const a=j*PI/6;E(x+C(a)*140*eo(k),y+S(a)*140*eo(k),9,9,['#ffd84d','#ff6fb0','#7be0ff','#9be8b0'][i%4],K,4)}})}}};
const SC=[
(t,p)=>{burst('#e8483f','#d43a35',t,360,700);cam(lerp(1.15,1,eo(p)),360,720,()=>{beto(360,760,1.15,{t,e:'shock',sweat:1});for(let i=0;i<5;i++){const a=i*1.257+t*.8;ico(['lock','bug','mail','card','cel'][i],360+C(a)*280,700+S(a)*280,.5,0,{t,bad:1,open:1})}})},
grid('mo','lock',4,{c:2,all:.05,o:{open:1},l:'QUÉ AÑO…',q:.5}),
(t,p)=>{room2({b:4});beto(200,800,.95,{t,e:'grin',lk:1});at(520,700,bk(seg(p,.1,.3)),.05,()=>{RO(-160,-220,320,440,12,'#fff',11);T('2027',0,-160,60,'#e8483f',{w:900});for(let i=0;i<6;i++){EO(-115,-90+i*50,14,14,'#fff',6);R(-85,-97+i*50,150+rnd(i)*50,13,6,'#9aa6c0')}})},
uno('1','ro','key','CLAVES DISTINTAS'),
flow('ve','fold','GESTOR','globe','CADA SITIO','key',{n:5,a:{tx:'1 CLAVE'}}),
uno('2','az','cel','DOS PASOS',{tx:'✓✓',sc:'#1f8f6a'}),uno('3','te','cloud','COPIA AUTOMÁTICA',{ok:1}),uno('4','ve','upd','ACTUALIZAR'),uno('5','am','mail','PENSAR ANTES',{n:'?'}),
who('mo',0,{e:'smug',s:1.4,y:780}),
(t,p)=>{burst('#ff9a3c','#f28c2c',t,360,700);const y=430+Math.abs(S(t*5))*110;for(const s of[-1,1])arm(360+s*140,1050,360+s*260,900,360+s*190,y+20,'#f07b1e',50);beto(360,820,1.05,{t,e:'shock',sweat:1});R(60,y-12,600,24,12,'#8790a8',K,8);for(const s of[-1,1]){RO(360+s*270-26,y-86,52,172,14,'#3b4358',10);RO(360+s*225-18,y-60,36,120,12,'#5d688a',9);hand(360+s*190,y+12,32)}},
(t,p)=>{burst('#5b63d6','#5159c9',t,360,700);beto(360,800,1.1,{t,e:'smug'});at(360,420,bk(seg(p,.1,.25)),-.05,()=>T('5 / 6',0,0,190,'#ffd84d',{w:900,st:K,lw:34}))},
list('te','GUÁRDALA',[['key','Claves distintas',.02],['cel','Dos pasos',.1],['cloud','Copia',.18],['upd','Actualizar',.26],['mail','Pensar antes',.34]].slice(0,4)),
(t,p)=>{fies(t);beto(360,820,1.1,{t,e:'happy'});O('#e8483f','M260 610 L360 400 L450 612 Q360 570 260 610 z');EO(360,400,24,24,'#ffd84d',7);arm(510,1090,650,980,590,800,'#f07b1e',48);mug(585,760,.7,t);hand(600,790,32)},
(t,p)=>{fies(t+2);beto(360,lerp(1500,850,eo(seg(p,.03,.2))),1.05,{t,e:'grin'});at(360,430,bk(seg(p,.05,.2)),-.03,()=>{RO(-300,-64,600,128,30,'#fff',13);igmark(-242,0,58,0);T('@minimocodigo',0,2,62,K,{w:900})});at(360,575,bk(seg(p,.4,.55)),0,()=>{RO(-180,-52,360,104,48,'#ffd84d',11);T('¡2027!',0,3,56,K,{w:900})})}];