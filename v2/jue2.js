window.KEYS=['tres','adentro.','carpeta','dos','minar','luz','avión.','peor.','claves','tarjeta','desconocido.','otro','trampa.','última'];
const santi=hom('#5a2a7a','#8f4fc0','#2a1a14',['#b77b5d','#ecb692','#c98a69'],1);
const SC=[
(t,p)=>{bgx('ro',t);rays('ro',t,560);ico('pad',360,560,1.7,S(t*3)*.08,{t});[['bolt','LUZ'],['key','CLAVES'],['card','TARJETA']].forEach(([i,s],n)=>{const k=bk(seg(p,.3+n*.18,.42+n*.18));at(130+n*230,920,k,0,()=>{ico(i,0,0,.7,0,{t});plate(s,0,120,1,'#ff8ea2',0,0,30)})})},
(t,p)=>{bgx('mo',t);ico('gift',360,640,1.7,S(t*20)*.03,{t});if(p>.3)ico('bug',360,lerp(640,470,eo(seg(p,.3,.5))),.9*seg(p,.3,.4),0,{t});at(360,950,bk(seg(p,.05,.2)),-.03,()=>{R(-230,-74,460,148,26,'#e8335a','#ffb0c0',4);T('PARTE 2',0,4,96,'#fff',{w:900})})},
who('cuarto',santi,{e:'ok',i:'fold',q:.1,ix:540,iy:960,is:1.1,io:{tx:'JUEGO'}}),
win('gr','C:/Juegos/JUEGO',(t,p)=>{[['pad','juego.exe',0],['chip','svc_mnr.exe',.4],['key','svc_cpy.exe',.62]].forEach(([i,s,q],n)=>{const k=bk(seg(p,q,q+.1)),b=n>0;at(0,-150+n*150,k,0,()=>{R(-270,-62,540,124,18,b?'#ffe1e6':'#eef1f8',b?'#e5304f':'#b9c1d3',b?6:3);ico(i,-200,0,.42,0,{t,hot:1,bad:1});T(s,-120,0,40,b?'#b3123c':'#1b2036',{al:'left',w:900})})})}),
flow('am','pc','TU PC','coin','SU DINERO','bolt',{n:5,sp:.8,a:{hot:1}}),
seqs([.45,hero('ro','user','OTRA PERSONA',{s:1.8,c:'#b9794c',b:'#e5304f'})],[.55,num('ro','RECIBO DE LUZ',v=>'$'+Math.round(v),20,95,{i:'store'})]),
hero('na','pc','AL 100% TODO EL DÍA',{hot:1,s:1.9,sh:1}),
(t,p)=>{X.fillStyle='#050308';X.fillRect(0,0,W,H);glow(360,700,520,'200,20,60',.3+.12*S(t*5));hood(360,700,1.7,{eyes:.7+.3*S(t*4)});al(seg(p,.3,.5),()=>T('#2',360,1090,110,'#ff5470',{w:900,glow:'#ff2850',gb:30}))},
grid('ro','key',9,{c:3,all:.3,l:'COPIADAS',q:.55}),
list('mo','SE LLEVÓ',[['mail','Correo',.02],['pad','Juego',.3],['card','Tarjeta',.5]],{m:'x'}),
(t,p)=>{sky('#07070f','#1c1230','#33143a');smoke(t,'130,60,140',.5);ico('lap',170,950,1,0,{t});hood(540,620,1.25,{eyes:.8});for(let i=0;i<5;i++){const q=(t*.55+i/5)%1;al(Math.min(q*6,(1-q)*6),()=>{const x=lerp(190,520,q),y=lerp(900,650,q)-S(q*PI)*90;glow(x,y,80,'255,90,120',.6);ico('key',x,y,.42,q*5,{t,bad:1})})}},
duo('ve','trash','BORRÓ TODO','cel','CLAVES DESDE OTRO',{a:{},z:{tx:'✓',sc:'#0f3a2e'}}),
duo('ro','pc','PC INFECTADA','key','ROBADA OTRA VEZ',{a:{hot:1},z:{bad:1}}),
(t,p)=>{bgx('na',t);rays('na',t,600);ico('shield',360,610,1.9,0,{t,bad:p<.55});at(360,980,lerp(2,1,eo(seg(p,.6,.75)))*(p>.6?1:0),-.04,()=>{R(-260,-70,520,140,22,'#e8335a','#fff',5);T('ES TRAMPA',0,4,80,'#fff',{w:900})})},
cta('mo','ÚLTIMA HISTORIA','Mañana · 8:30 PM')];