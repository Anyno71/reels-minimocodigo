window.KEYS=['ana','todo','diciembre.','minutos','proyecto.','clic.','negra.','diez','encontrado.','lloró.','mañana.','automática?','sí.','todo.','año.'];
const ana=fem('#b5752f','#6b3f14','#14504f','#2a8f8c');
const mesa=(t,tx,tc,sc)=>{ENV.ofi(t);glow(360,900,420,'110,160,255',.35);ico('lap',360,930,1.7,0,{t,tx,tc,sc})};
const SC=[
(t,p)=>{bgx('ro',t);rays('ro',t,640);cam(lerp(1.15,1,eo(p)),360,700,()=>{ico('lap',360,700,1.9,S(t*30)*.01*(p>.4?1:0),{t,tx:p>.4?'✕':'2026',tc:p>.4?'#ff5470':'#fff',sc:p>.4?'#07080e':null})});plate('11:00 PM',360,1030,seg(p,.1,.25),'#ffd166')},
hero('mo','cal',null,{s:2.1}),
(t,p)=>{ENV.ofi(t);cam(lerp(1,1.12,p),360,700,()=>{ana(360,690,1.05,{t,e:'ok'});R(140,1010,440,330,24,'#23263a','#5a5f86',5);glow(360,1010,360,'110,160,255',.5)})},
(t,p)=>{mesa(t,'MI 2026');X.fillStyle='rgba(5,6,20,.2)';X.fillRect(0,0,W,H)},
list('az','TODO SU AÑO',[['film','Fotos',.02],['doc','Proyecto',.25],['fold','Trabajo',.5]]),
hero('na','hdd','CLIC… CLIC…',{s:1.9,bad:1,sh:1,f:'#ffd166'}),
(t,p)=>{const k=seg(p,.1,.25);mesa(t,'','#fff',k<.5?null:'#020206');X.fillStyle=`rgba(0,0,0,${.75*k})`;X.fillRect(0,0,W,H);if(k<1)R(220,840-2,280,4+30*(1-k),2,'#fff')},
num('gr','REINICIOS',v=>String(Math.round(v)),1,10,{i:'upd'}),
(t,p)=>{X.fillStyle='#02030a';X.fillRect(0,0,W,H);glow(360,700,420,'255,40,80',.25);['BIOS v2.1','Buscando disco…','Buscando disco…','ERROR:','DISCO NO ENCONTRADO'].forEach((s,i)=>{if(p>i*.13)T(s,60,520+i*84,i>2?46:38,i>2?'#ff5470':'#9fb0c8',{al:'left',font:'DejaVu Sans Mono',w:700})});if(S(t*10)>0)R(60,930,26,44,0,'#ff5470')},
(t,p)=>{bgx('az',t);X.fillStyle='rgba(3,4,14,.45)';X.fillRect(0,0,W,H);cam(lerp(1,1.15,p),360,680,()=>{ana(360,720,1.05,{t,e:'sad'});for(const s of[-1,1]){const q=(t*.6+(s>0?.4:0))%1;al(1-q,()=>E(360+s*62,770+q*170,8,13,'#8fd0ff'))}})},
who('am',ana,{e:'fear',say:'¡Esta mañana!',sq:.4}),
(t,p)=>{bgx('ve',t);at(360,720,bk(seg(p,0,.14)),0,()=>{R(-300,-220,600,440,34,'#fff');ico('cloud',0,-110,.8,0,{t});T('¿Activar copia',0,20,44,'#1b2036',{w:900});T('automática?',0,70,44,'#1b2036',{w:900});R(-250,120,230,74,18,'#dfe3ee');T('Ahora no',-135,158,32,'#6a7488',{w:900});R(20,120,230,74,18,'#1f9e67');T('SÍ',135,158,42,'#fff',{w:900})})},
(t,p)=>{bgx('ve',t);rays('ve',t,700);at(360,700,lerp(2.2,1,eo(seg(p,.1,.4)))*(p>.1?1:0),0,()=>{R(-200,-120,400,240,40,'#1f9e67','#fff',7);T('SÍ',0,8,180,'#fff',{w:900})})},
(t,p)=>{bgx('az',t);rays('az',t,560);ico('cloud',360,540,1.8,0,{t,ok:p>.6});ico('cel',360,940,1.1,0,{t});['film','doc','fold'].forEach((n,i)=>{const q=(t*.6+i/3)%1;al(Math.min(q*6,(1-q)*6),()=>ico(n,360+S(i*2.1+t)*90,lerp(620,880,q),.42,0,{t}))})},
num('am','SEGUNDOS',v=>String(Math.round(v)),0,10,{i:'clock',sp:8}),
(t,p)=>{X.fillStyle=lg(0,0,0,1280,'#060818','#2a1c58');X.fillRect(0,0,W,H);for(let i=0;i<8;i++){const q=(t*.55+rnd(i))%1,x=80+rnd(i+3)*560,y=420+rnd(i+6)*380,c=['255,210,90','255,90,140','90,200,255','120,255,180'][i%4];if(q>.3){const k=(q-.3)/.7;al(1-k,()=>{for(let j=0;j<14;j++){const a=j*PI/7;E(x+C(a)*170*eo(k),y+S(a)*170*eo(k),6,6,`rgb(${c})`)}})}}at(360,520,bk(seg(p,.03,.18)),-.03,()=>{R(-300,-72,600,144,26,'#e8335a','#ffb0c0',4);T('FELIZ AÑO NUEVO',0,4,60,'#fff',{w:900})});at(360,780,bk(seg(p,.4,.52)),0,()=>igmark(0,0,130,1,false));al(seg(p,.45,.57),()=>T('@minimocodigo',360,920,58,'#fff',{w:900,glow:'#ff4fa0',gb:26}));at(360,1040,bk(seg(p,.55,.67)),0,()=>{R(-170,-44,340,88,44,'#e8335a');T('SEGUIR',0,2,42,'#fff',{w:900})})}];