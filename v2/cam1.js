window.KEYS=['sola.','madrugada.','agua.','siguió.','esposa,','dormida.','dos.','otro?','habló.','diego.','desconectó','cerrado.','instaló.','olvidó.'];
const diego=hom('#1f3f3a','#3f8f80','#1a1312'),eye=(t,p,r)=>{ENV.sala(t);R(440,520,190,40,4,'#3a2a3a');at(535,470,.62,0,()=>{X.save();IC.cam({t:0,on:0,bad:1});X.restore()});glow(535,505,120,'255,40,70',.5+.4*S(t*6))};
const pov=(t,f)=>{f();X.fillStyle='rgba(20,60,40,.35)';X.fillRect(0,0,W,H);for(let y=0;y<H;y+=6){X.fillStyle='rgba(0,0,0,.16)';X.fillRect(0,y,W,2)}P('M40 400 V350 H100 M620 350 H680 V400 M40 1080 V1130 H100 M620 1130 H680 V1080',null,'#fff',5);if(S(t*6)>0)E(70,400,11,11,'#ff2f4f');T('REC  02:40',94,401,26,'#fff',{al:'left',w:800,font:'DejaVu Sans Mono'})};
const SC=[
(t,p)=>{ENV.sala(t);X.fillStyle='rgba(4,4,16,.45)';X.fillRect(0,0,W,H);cam(lerp(1,1.35,io(p)),360,700,()=>{ico('cam',360,720,2.2,lerp(-.3,.3,io(seg(p,.3,.7))),{t:0,on:0,bad:1})});glow(360,850,240,'255,40,70',.35+.2*S(t*7))},
(t,p)=>{bgx('az',t);at(360,700,1+.06*p,0,()=>{R(-270,-120,540,240,30,'#0a0a16','#3c3f66',5);T(S(t*7)>0?'2:40':'2 40',0,4,170,'#ff5470',{w:900,glow:'#ff2850',gb:30,font:'DejaVu Sans Mono'})})},
who('sala',diego,{e:'ok',y:760,x:300,i:'bolt',q:9}),
(t,p)=>pov(t,()=>{ENV.sala(t);cam(1.1,lerp(300,420,p),700,()=>diego(lerp(120,600,p),900,.55,{t,lk:-1}))}),
duo('mo','cel','¿LA APP?','heart','¿SU ESPOSA?'),
(t,p)=>{cam(lerp(1,1.2,p),300,780,()=>{bedroom(t);R(-60,1010,900,300,20,'#3a2a4a');R(-40,900,330,150,50,lg(0,900,0,1050,'#dfe4ff','#8f98cf'));at(180,890,.62,-1.35,()=>{E(0,-20,150,170,'#1d1518');E(0,20,128,150,'#c98a69');for(const q of[-1,1])P(`M${q*54-28} 24 q28 20 56 0`,null,'#2a1418',7)});P('M250 1060 Q280 890 480 895 Q700 900 800 960 V1330 H200 z',lg(0,880,0,1280,'#8a4b8f','#3a2250'));for(let i=0;i<3;i++)T('z',330+i*34,800-i*52-((t*30)%40),44+i*16,'#c8d4ff',{w:900})})},
who('sala',diego,{e:'ok',i:'cel',q:.1,ix:560,iy:960,is:1.2,io:{tx:'CAM'}}),
phs('ro','Cámara sala',[['CONECTADO','Diego',.05,'#25c07a'],['CONECTADO','Desconocido',.5]],{l:'USUARIOS: 2',z:38}),
(t,p)=>{bgx('ro',t);cam(lerp(1,1.12,p),360,700,()=>{ico('user',210,720,1.6,0,{t});hood(530,650,1.1,{eyes:seg(p,.4,.7)});T('?',530,1010,130*bk(seg(p,.5,.65)),'#ffd166',{w:900})});plate('DIEGO',210,960,1,'#7dffc4',0,0,36)},
(t,p)=>{bgx('mo',t);ico('cam',360,600,1.9,0,{t:0,bad:1});waves(360,620,t*1.5,'255,80,110',5,420,.9);for(let i=0;i<30;i++){const h=10+80*Math.abs(S(t*12+i*.8)*S(t*5+i*.3));R(70+i*20,960-h,11,h*2,5,'#ff7d98')}},
(t,p)=>{X.fillStyle='#050308';X.fillRect(0,0,W,H);glow(360,700,520,'200,20,60',.35+.1*S(t*5));hood(360,700,1.8,{eyes:.7+.3*S(t*4)});al(seg(p,.1,.3),()=>T('«Buenas noches, Diego»',360,1080,50,'#ff8ea2',{w:900,glow:'#ff2850',gb:26}))},
(t,p)=>{bgx('gr',t);const k=eo(seg(p,.35,.55));R(250,560,220,220,24,'#e9ecf4','#9aa3b8',5);for(const x of[325,395])R(x-8,640,16,50,8,'#2a2f42');at(360,lerp(665,960,k),1,lerp(0,.3,k),()=>{R(-60,-70,120,140,20,'#2a3045');R(-43,-110,14,46,4,'#c9d0de');R(27,-110,14,46,4,'#c9d0de');P('M0 70 Q10 180 -80 260 T-60 480',null,'#2a3045',22)});if(k>0&&k<1)for(let i=0;i<9;i++)P(`M360 700 L${360+C(i)*130*k} ${700+S(i)*130*k}`,null,'#ffe08a',7)},
list('az','TODO NORMAL',[['globe','Wifi',.12],['lock','Puertas',.4],['store','Ventanas',.65]],{m:'v'}),
who('mo',diego,{e:'fear',s:1.1,say:'No puede ser…',sq:.5,sy:440}),
cta('ro','PARTE 2','Mañana · 8:30 PM')];