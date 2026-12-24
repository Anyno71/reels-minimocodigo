window.KEYS=['ceros.','1999.','fiesta.','memoria','dos','85.','99.','2000?','1900.','fallar.','código,','doce.','nada.','mentira.','trabajo.'];
const roll=(x,y,s,a,b,k)=>{R(x-62*s,y-92*s,124*s,184*s,14*s,lg(0,y-92*s,0,y+92*s,'#0c0f1e','#2a3154','#0c0f1e'),'rgba(255,255,255,.4)',3);X.save();X.beginPath();X.roundRect(x-62*s,y-92*s,124*s,184*s,14*s);X.clip();const o={w:900};T(a,x,y+6-k*184*s,150*s,'#fff',o);T(b,x,y+6+(1-k)*184*s,150*s,'#ffd166',o);X.restore();R(x-62*s,y-1,124*s,3,0,'rgba(0,0,0,.6)')};
const cohete=(t,n)=>{for(let i=0;i<n;i++){const q=(t*.55+rnd(i))%1,x=80+rnd(i+3)*560,y=420+rnd(i+6)*380,c=['255,210,90','255,90,140','90,200,255','120,255,180'][i%4];if(q<.3)R(x-3,lerp(1200,y,q/.3),6,40,3,`rgb(${c})`);else{const k=(q-.3)/.7;al(1-k,()=>{glow(x,y,120*k+40,c,.6);for(let j=0;j<14;j++){const a=j*PI/7;E(x+C(a)*170*eo(k),y+S(a)*170*eo(k)+60*k*k,6,6,`rgb(${c})`)}})}}};
const prog=hom('#22406b','#3f74b8','#4a2f22',['#b77b5d','#ecb692','#c98a69'],1);
const SC=[
(t,p)=>{bgx('ro',t);rays('ro',t,680);cam(lerp(1.2,1,eo(p)),360,700,()=>{for(const s of[-1,1]){T('0',360+s*130,690,380,'#fff',{w:900,glow:'#ff2f55',gb:50})}glow(360,690,360,'255,40,80',.3+.2*S(t*6))})},
hero('mo','cal','31 DE DICIEMBRE',{tt:'AÑO',tx:'1999',s:2}),
who('ofi',prog,{e:'sad',i:'mon',q:.05,ix:540,iy:980,is:1.1,io:{tx:'01001'}}),
hero('am','chip','CARÍSIMA',{tx:'RAM',s:1.9,f:'#ffd166'}),
(t,p)=>{bgx('te',t);const k=io(seg(p,.45,.7));al(1-k*.85,()=>{roll(120,700,1.05,'1','1',0);roll(280,700,1.05,'9','9',0)});roll(440,700,1.05,'8','8',0);roll(600,700,1.05,'5','5',0);if(k>0)P(`M50 ${830} L${50+300*k} 570`,null,'#ff3d5e',22);plate('SOLO DOS NÚMEROS',360,960,seg(p,.65,.78),'#7dffc4')},
(t,p)=>{bgx('az',t);[['1985','85',.02],['1999','99',.5]].forEach(([a,b,q],i)=>at(360,570+i*280,bk(seg(p,q,q+.1)),0,()=>{R(-310,-100,620,200,28,'rgba(255,255,255,.1)','rgba(255,255,255,.4)',3);T(a,-150,4,96,'#fff',{w:900});P('M0 0 H60 M36 -24 L62 0 L36 24',null,'#fff',10);T(b,190,4,120,'#7dffc4',{w:900})}))},
(t,p)=>{bgx('ro',t);const k=eo(seg(p,.45,.65));roll(230,700,2,'9','0',k);roll(490,700,2,'9','0',k);if(k>.9)glow(360,700,460,'255,60,90',.5)},
(t,p)=>{bgx('na',t);cam(1+.1*p,360,720,()=>ico('mon',360,680,2,S(t*50)*.01,{t,tx:p<.3?'00':'1900',tc:'#ff8ea2'}));plate('ERROR DE CIEN AÑOS',360,1050,seg(p,.4,.55),'#ff8ea2')},
list('ro','EN RIESGO',[['card','Bancos',.02],['pin','Aviones',.22],['bolt','Luz',.42]],{m:'x'}),
code('ve',['fecha = leer("85")','if (año < 50)','   año = 2000 + año','else','   año = 1900 + año','guardar(año)'],2,{ty:.7}),
(t,p)=>{X.fillStyle=lg(0,0,0,1280,'#060818','#1c1a48');X.fillRect(0,0,W,H);cam(lerp(1,1.15,p),360,700,()=>{c_(360,700,270,270,'#fffaf0');for(let i=0;i<12;i++)P(`M${360+C(i*PI/6)*235} ${700+S(i*PI/6)*235} L${360+C(i*PI/6)*200} ${700+S(i*PI/6)*200}`,null,'#1b2036',i%3?8:16);const a=lerp(-.22,0,eo(seg(p,.1,.7)));P(`M360 700 L${360+S(a)*190} ${700-C(a)*190}`,null,'#e5304f',12);P(`M360 700 L${360+S(a/3)*130} ${700-C(a/3)*130}`,null,'#1b2036',18);E(360,700,16,16,'#1b2036')})},
(t,p)=>{X.fillStyle=lg(0,0,0,1280,'#060818','#2a1c58');X.fillRect(0,0,W,H);cohete(t+1,9);T('2000',360,980,200,'#fff',{w:900,glow:'#ffd166',gb:40})},
who('gr',hom('#7a3fa0','#b06be0','#1a1312'),{e:'mad',talk:1,say:'¡Era mentira!',sq:.15}),
who('ve',prog,{e:'happy',i:'shield',q:.2,ix:560,iy:960,is:1}),
(t,p)=>{X.fillStyle=lg(0,0,0,1280,'#060818','#2a1c58');X.fillRect(0,0,W,H);cohete(t,8);at(360,520,bk(seg(p,.03,.18)),-.03,()=>{R(-280,-72,560,144,26,'#e8335a','#ffb0c0',4);T('¡FELIZ 2027!',0,4,78,'#fff',{w:900})});at(360,780,bk(seg(p,.35,.48)),0,()=>igmark(0,0,130,1,false));al(seg(p,.4,.52),()=>T('@minimocodigo',360,920,58,'#fff',{w:900,glow:'#ff4fa0',gb:26}));at(360,1040,bk(seg(p,.5,.62)),0,()=>{R(-170,-44,340,88,44,'#e8335a');T('SEGUIR',0,2,42,'#fff',{w:900})})}];