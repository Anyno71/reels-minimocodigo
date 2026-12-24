const goog=(it,q)=>(t,p)=>{bgx('az',t);cam(lerp(1,1.04,p),360,720,()=>{RO(60,400,600,96,48,'#fff',11);ico('mag',600,446,.3,0,{t});const s='tienda de Beto';T(s.slice(0,Math.floor(seg(p,.02,.3)*s.length)),100,450,38,K,{al:'left',w:800});it.forEach(([a,b,c],i)=>at(360,590+i*160,bk(seg(p,q+i*.1,q+i*.1+.1)),0,()=>{RO(-300,-68,600,136,24,c||'#fff',10);ico('store',-225,0,.42,0,{t});T(a,-140,-20,fit(a,410,38),K,{al:'left',w:900});T(b,-140,26,26,'#5a6378',{al:'left',w:700})}))})};
const cli=(x,y,s,t,o={})=>at(x,y,s,0,()=>{O(lg(-150,0,150,0,'#ff6fb0','#d43d86'),'M-150 700 V420 Q-168 190 -96 158 Q0 120 96 158 Q168 190 150 420 V700 z');O('#6b3a1f','M-160 110 Q-190 -190 0 -196 Q190 -190 160 110 Q120 150 110 40 H-110 Q-120 150 -160 110 z');EO(0,0,128,136,rg(-30,-40,240,'#e0a577','#b9784c'));O('#6b3a1f','M-130 -20 Q-140 -160 0 -164 Q140 -160 130 -20 Q60 -100 -40 -84 Q-100 -70 -130 -20 z');for(const k of[-1,1]){EO(k*46,4,27,29,'#fff',7);E(k*46+(o.lk||0)*8,6,12,13,K)}const m=o.talk?Math.abs(S(t*12)):0;m>.2?EO(0,82,24,6+14*m,'#7a1f25',8):P('M-26 78 Q0 96 26 78',null,K,10)});
const SC=[
goog([['Tienda de Marta','4.9 ★ · Abierto','#fff1b8'],['Ropa El Centro','4.7 ★ · Abierto'],['Moda Express','4.5 ★ · Abierto']],.32),
(t,p)=>{ENV.calle(t);ico('store',360,660,2.1,0,{t});plate('ROPA BETO',360,370,1);beto(360,960,.62,{t,e:'grin'})},
who('mo',0,{e:'smug',i:'cel',q:.05,ix:570,iy:880,is:1.1,say:'Con esto sobra',sq:.4,x:290}),
who('gr',0,{e:'ok',s:1.6,y:760,z1:1.3}),
(t,p)=>{ENV.calle(t);beto(190,820,.85,{t,e:'ok',lk:1});cli(530,820,.85,t,{lk:-1,talk:1})},
(t,p)=>{burst('#e8483f','#d43a35',t,360,760);cli(360,820,1.05,t,{talk:1});say_(p<.35?'Te busqué…':p<.62?'No apareciste.':'Le compré a otro.',360,450,seg((p<.35?p:p<.62?p-.35:p-.62),0,.08),54)},
(t,p)=>{X.fillStyle=lg(0,0,0,1280,'#232a6b','#4a3a8f');X.fillRect(0,0,W,H);E(580,400,60,60,'#fff3c8',K,9);beto(330,780,1.1,{t,e:'shock'});O('#37b8a8','M-60 1010 Q300 940 780 1010 V1400 H-60 z')},
num('ro','CLIENTES PERDIDOS',v=>String(Math.round(v)),0,100,{i:'user',sh:1}),
(t,p)=>{room2({b:4});beto(360,620,.95,{t,e:'grin'});ico('lap',360,960,1.5,0,{t,tx:'</>',sc:'#1b2036',tc:'#7dffc4'});for(let i=0;i<8;i++){const a=i*.8+t;E(360+C(a)*300,700+S(a)*300,9,9,'#ffd84d',K,4)}},
list('ve','SU PÁGINA TIENE',[['doc','Catálogo',.05],['pin','Mapa',.4],['call','WhatsApp',.65]]),
num('am','CARGA EN',v=>v.toFixed(1)+' s',9,1.2,{i:'bolt'}),
goog([['Ropa Beto','5.0 ★ · Abierto ahora','#c8f2d4'],['Tienda de Marta','4.9 ★ · Abierto'],['Ropa El Centro','4.7 ★ · Abierto']],.32),
chat('ve','Clientes',[[0,['Hola, vi tu página'],.02],[0,['¿Tienes talla M?'],.22],[0,['Quiero dos :)'],.42],[1,['¡Claro! Ya te envío'],.66]]),
duo('mo','heart','INSTAGRAM: VITRINA','pin','WEB: DIRECCIÓN'),
cta('te','SEGUIR')];