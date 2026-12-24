window.KEYS=['mintiendo.','mueve.','fotos.','cerebro','cuadro.','fps','24.','60.','144','suave.','límite.','hercios,','sombras.','programas,'];
const run=(x,y,s,f)=>at(x,y,s,0,()=>{const a=f*1.05;for(const q of[0,PI]){P(`M0 40 l${S(a+q)*46} 50 l${S(a+q)*20-26*Math.max(0,C(a+q))} 46`,null,q?'#1b56b8':'#2f7bff',22);P(`M0 -30 l${-S(a+q)*40} 34 l${26} ${-14+S(a+q)*14}`,null,q?'#c97f4f':'#ffc59a',16)}R(-28,-52,56,104,24,G('#ff7a62','#c22a3c'));E(6,-88,36,38,'#ffc59a');P('M-32 -94 Q-28 -134 12 -130 Q50 -124 42 -96 Q10 -110 -32 -94 z','#2a1a16');E(20,-88,5,7,'#1b1010')});
const pista=(t,f,y,sp,c)=>{R(40,y-120,640,240,20,'rgba(10,14,34,.75)',c,4);X.save();X.beginPath();X.roundRect(40,y-120,640,240,20);X.clip();const k=Math.floor(t*f)/f;for(let i=0;i<9;i++){const x=((i*110-k*sp)%880+880)%880-60;R(x,y+88,60,10,4,'rgba(255,255,255,.35)');P(`M${x} ${y+76} l34 -90 l34 90 z`,'rgba(90,150,255,.25)')}run(300,y-20,.82,k*9);X.restore()};
const SC=[
(t,p)=>{bgx('ro',t);rays('ro',t,680);cam(lerp(1.15,1,eo(p)),360,700,()=>{ico('mon',360,680,2,0,{t,sc:'#1b2f6b'});for(const s of[-1,1]){E(360+s*70,630,34,40,'#fff');E(360+s*70+S(t*3)*12,634,14,17,'#101428')}P(`M290 720 Q360 ${760+S(t*6)*8} 440 705`,null,'#fff',12)})},
(t,p)=>{bgx('az',t);pista(p<.55?t:0.55*t/Math.max(p,.01),p<.55?30:1000,720,300,'#5ab8ff');if(p>.55){X.fillStyle='rgba(150,190,255,.18)';X.fillRect(0,0,W,H);plate('PAUSA',360,480,seg(p,.55,.65),'#ffd166')}},
(t,p)=>{bgx('mo',t);for(let i=0;i<6;i++){const k=bk(seg(p,i*.1,i*.1+.12));at(190+(i%3)*170,560+Math.floor(i/3)*280,k,(rnd(i)-.5)*.12,()=>{R(-76,-116,152,232,10,'#fff');R(-64,-104,128,170,4,'#1b2f6b');run(0,-20,.6,i*.75);T(String(i+1),0,92,30,'#1b2036',{w:900})})}},
(t,p)=>{bgx('te',t);pista(t,lerp(2,60,p*p),720,340,'#7dffc4');plate(p<.4?'LENTO: FOTOS':'RÁPIDO: MOVIMIENTO',360,930,1,p<.4?'#ff8ea2':'#7dffc4',0,0)},
hero('na','film','1 FOTO = 1 CUADRO',{s:2,f:'#ffd166'}),
num('ve','CUADROS POR SEGUNDO',v=>String(Math.round(v)),0,60,{i:'clock',sp:9}),
hero('gr','film','CINE · 24',{s:2}),hero('az','pad','JUEGO · 60',{s:2,f:'#7dffc4'}),hero('ro','bolt','PRO · 144+',{s:2,f:'#ffd166'}),
(t,p)=>{bgx('az',t);pista(t,8,560,320,'#ff7d98');pista(t,60,900,320,'#7dffc4');plate('8 FPS',150,712,1,'#ff8ea2',0,0,32);plate('30 FPS',150,1052,1,'#7dffc4',0,0,32)},
hero('mo','mon','EL LÍMITE: HERCIOS',{s:2,tx:'60 Hz'}),
flow('ro','pc','144 FPS','mon','60 Hz','film',{n:6,sp:.9,z:{tx:'60'}}),
(t,p)=>{bgx('ve',t);const k=io(seg(p,.45,.75));T('SOMBRAS',360,480,60,'#fff',{w:900});R(100,560,520,46,23,'rgba(255,255,255,.18)');R(100,560,lerp(520,90,k),46,23,lerp(1,0,k)>.5?'#ff5470':'#58f0a5');E(lerp(610,180,k),583,38,38,'#fff');T(Math.round(lerp(28,60,k))+' FPS',360,800,140,k>.5?'#7dffc4':'#ff8ea2',{w:900,glow:'#000',gb:20})},
list('az','SUBE TUS FPS',[['bolt','Sombras bajas',.03],['trash','Cierra programas',.2],['chip','Actualiza gráficos',.55]]),
cta('mo',null,'¿A cuántos FPS juegas?')];