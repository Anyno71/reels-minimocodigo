const perm=(b,i,s)=>(t,p)=>{bgx(b,t);const k=p>.72;cam(1+.05*p,360,720,()=>{at(360,690,bk(seg(p,0,.12)),0,()=>{RO(-280,-280,560,560,44,'#fff',14);ico(i,0,-120,1.15,0,{t});T('¿Permitir acceso',0,45,38,K,{w:900});T(s,0,95,40,'#2468e8',{w:900});for(const[x,l,c]of[[-132,'NO','#dfe3ee'],[132,'PERMITIR',k?'#2f9e5c':'#4bbf73']]){RO(x-118,150,236,88,22,c,8);T(l,x,196,l==='NO'?40:32,l==='NO'?K:'#fff',{w:900})}});finger(lerp(690,500,io(seg(p,.35,.7))),lerp(1200,960,io(seg(p,.35,.7))),.85,-.3)})};
const SC=[
(t,p)=>{burst('#7b4dff','#6f43ec',t,360,700);cam(lerp(1.12,1,eo(p)),360,720,()=>{ico('torch',360,640,1.9,S(t*3)*.12,{t});for(const s of[-1,1]){EO(360+s*34,650,24,26,'#fff',7);E(360+s*34+5,654,9,11,K)}});say_('¿Dónde vives?',360,1010,seg(p,.35,.5),50)},
(t,p)=>{X.fillStyle='#1b1838';X.fillRect(0,0,W,H);ico('torch',360,960,1.4,0,{t});beto(360,620,.75,{t,e:'grin'});plate('100% GRATIS',360,400,seg(p,.1,.25),'#fff','#4bbf73')},
who('am',0,{e:'ok',i:'torch',q:.05,ix:560,iy:900,is:.8,say:'¿Eh?',sq:.5,x:300}),
perm('te','user','a tus contactos?'),perm('mo','mic','a tu micrófono?'),perm('ro','pin','a tu ubicación?'),
who('am',0,{e:'smug',say:'Sí, sí, sí…',s:1.25,y:760,sq:.1}),
(t,p)=>{X.fillStyle='#1b1838';X.fillRect(0,0,W,H);ico('torch',360,1000,1.6,S(t*2)*.1,{t});glow(360,520,380,'255,240,170',.6);beto(360,620,.75,{t,e:'happy'})},
flow('mo','torch','LINTERNA','cloud','¿QUIÉN?','user',{n:5,sp:.8,z:{bad:1}}),
(t,p)=>{cafe({b:7});X.fillStyle='rgba(14,10,40,.62)';X.fillRect(0,0,W,H);villain(300,740,1.15,{t,gl:1,smile:1});for(let i=0;i<4;i++){const q=(t*.6+i/4)%1;ico('coin',lerp(720,480,q),lerp(420,900,q),.42,0,{t:t+i})}plate('SE VENDE: BETO',360,1050,seg(p,.3,.45),'#fff','#e8483f')},
phs('ro','23 nuevos',[['DESCONOCIDO','¡Compre ya!',.02],['DESCONOCIDO','Llamada perdida',.3],['DESCONOCIDO','¡Ganó un premio!',.6]]),
(t,p)=>{burst('#3b3f8f','#32357d',t,360,700);ico('torch',200,650,1.2,-.1,{t,on:0});ico('user',530,650,1.2,.05,{t});T('+',365,650,120,'#fff',{w:900,st:K,lw:22});at(360,930,bk(seg(p,.4,.55)),0,()=>T('= ¿¿??',0,0,120,'#ffd84d',{w:900,st:K,lw:26}))},
(t,p)=>{burst('#e8483f','#d43a35',t,360,760);beto(230,850,1.05,{t,e:'det'});at(510,600,bk(seg(p,.2,.4)),.06,()=>{RO(-180,-110,360,220,34,'#fff',14);T('NO',0,6,170,'#e8483f',{w:900})})},
list('ve','REVÍSALO HOY',[['cel','Ajustes',.12],['lock','Privacidad',.4],['doc','Permisos',.7]]),
cta('am','SEGUIR')];