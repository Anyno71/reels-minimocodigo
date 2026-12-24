window.KEYS=['google.','así.','número.','ip.','memorizar','agenda','nombre.','pregunta:','entras.','parpadeo.','cae?','encuentra.','internet.'];
const book=(t,p,hi,k)=>{at(360,730,1,0,()=>{X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=40;R(-300,-320,600,640,18,'#8a2440');X.shadowBlur=0;R(-276,-300,552,600,8,'#fdf6e3');X.fillStyle='rgba(0,0,0,.10)';X.fillRect(-8,-300,16,600);T('AGENDA DNS',0,-252,42,'#8a2440',{w:900});[['noticias.com','203.0.113.8'],['musica.com','198.51.100.4'],['tienda.com','192.0.2.44'],['juegos.com','203.0.113.77'],['recetas.com','198.51.100.9']].forEach(([a,b],i)=>{const y=-170+i*92;if(i===hi&&k>0)R(-262,y-38,524*k,76,10,'rgba(255,209,102,.8)');T(a,-246,y,30,'#2a3350',{al:'left',w:800});T(b,250,y,28,'#c2185b',{al:'right',w:800,font:'DejaVu Sans Mono'});R(-262,y+44,524,2,0,'rgba(60,60,100,.2)')})})};
const SC=[
(t,p)=>{bgx('az',t);rays('az',t,680);cam(lerp(1.2,1,eo(p)),360,700,()=>{R(60,600,600,130,65,'#fff');T('google.com',110,666,58,'#2a3350',{al:'left',w:800});ico('mag',590,664,.42,0,{t})});al(seg(p,.5,.62),()=>P('M90 740 L640 590',null,'#ff3d5e',26));},
big('mo',[['142.250.',.1,'#7dffc4'],['190.78',.3,'#7dffc4']],{z:140,i:'pc'}),
grid('az','globe',12,{c:3,cy:760,l:'TODAS TIENEN UNO',q:.4}),
hero('te','pin','DIRECCIÓN IP',{s:2,f:'#7dffc4'}),
(t,p)=>{bgx('ro',t);for(let i=0;i<34;i++){const y=((rnd(i)*1500+t*(70+rnd(i+2)*120))%1500)-100;al(.25+.6*rnd(i+4),()=>T([0,1,2,3].map(k=>Math.floor(rnd(i*4+k)*255)).join('.'),rnd(i+8)*720,y,26+rnd(i)*20,'#ff9db0',{font:'DejaVu Sans Mono',w:800}))}cam(1+.1*p,360,720,()=>hom('#2b62c4','#5b9bf0','#2a1a18')(360,760,1,{t,e:'fear'}))},
(t,p)=>{bgx('ro',t);cam(lerp(.8,1.05,eo(p)),360,720,()=>book(t,p,-1,0))},
win('az','tienda.com',(t,p)=>{T('▌',0,-60,1,'#fff');ico('lap',0,40,1.5,0,{t,tx:'…'})},{ty:.8}),
flow('mo','lap','TÚ','srv','DNS','mag',{n:3}),
(t,p)=>{bgx('ve',t);cam(lerp(1,1.15,p),360,lerp(720,690,p),()=>book(t,p,2,io(seg(p,.1,.4))));plate('192.0.2.44 ✓',360,1130,seg(p,.45,.6),'#7dffc4')},
(t,p)=>{bgx('am',t);const b=Math.abs(S(p*PI*2));at(360,680,1,0,()=>{E(0,0,250,Math.max(6,140*b),'#fff');X.save();X.beginPath();X.ellipse(0,0,250,Math.max(6,140*b),0,0,7);X.clip();E(0,0,100,100,rg(0,0,100,'#0b0f1e','#2f6be0','#123b8f'));E(0,0,44,44,'#05070f');E(-30,-34,18,18,'#fff');X.restore();P(`M-250 0 Q0 ${-280*b} 250 0`,null,'#f3c08f',26)});plate('MENOS DE 0.1 SEGUNDOS',360,1000,seg(p,.4,.55),'#ffd166')},
hero('ro','srv','DNS CAÍDO',{bad:1,s:1.9,sh:1,f:'#ff8ea2'}),
(t,p)=>{ENV.dia(t);X.fillStyle='rgba(5,8,30,.55)';X.fillRect(0,0,W,H);glow(360,700,320,'255,210,120',.5);cam(lerp(1.25,.95,io(p)),360,740,()=>{ico('store',360,740,1.8,0,{t});for(let i=0;i<5;i++)ico('user',90+i*135,1050,.5,0,{t,b:['#ff7a62','#5ab8ff','#ffd84d','#9b6bff','#4be3a0'][i]});for(let i=0;i<5;i++)T('?',90+i*135,955+S(t*4+i)*8,60,'#ffd166',{w:900})})},
grid('gr','globe',12,{c:3,cy:760,all:.2,l:'¿SE CAYÓ TODO?',q:.5,o:{}}),
duo('te','globe','INTERNET: BIEN','doc','AGENDA: PERDIDA'),
cta('az',null,'¿Lo sabías?')];