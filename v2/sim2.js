window.KEYS=['preguntas','robado.','encuesta','nombre','nacimiento?','mascota?','fingiendo','chip.','cambiaron.','códigos','swap:','frenarlo.','pin','app','llamada'];
const ask=(n,s,a,b)=>(t,p)=>{bgx(b,t);smoke(t,'140,60,170',.3);at(360,500,bk(seg(p,0,.14)),0,()=>{E(0,0,92,92,'#fff');T(n,0,4,110,'#c2185b',{w:900})});at(360,730,bk(seg(p,.08,.24)),0,()=>{R(-300,-80,600,160,28,'rgba(255,255,255,.95)');T(s,0,2,fit(s,540,50),'#1b2036',{w:900})});const m=a.slice(0,Math.floor(seg(p,.42,.9)*a.length));R(80,900,560,120,20,'rgba(8,10,26,.85)','#ff7d98',4);T(m+(S(t*12)>0?'|':''),110,962,fit(a,480,46),'#ffd166',{al:'left',w:900})};
const SC=[
seqs([.5,who('mo',lucia,{e:'fear',s:1.1})],[.5,big('ro',[['3',0,'#ffd166'],['PREGUNTAS',.25]],{z:190,dy:200,sh:1})]),
(t,p)=>{room('#1c1440','#06050e','120,60,220');smoke(t,'110,70,190',.6);hood(360,600,1.5,{eyes:.6+.4*S(t*3)});at(360,900,bk(seg(p,.1,.3)),-.03,()=>{R(-230,-74,460,148,26,'#e8335a','#ffb0c0',4);T('PARTE 2',0,4,96,'#fff',{w:900})});al(seg(p,.4,.55),()=>T('EL NÚMERO ROBADO',360,1040,52,'#ffd166',{w:900}))},
chat('na','Desconocido · 4:15 PM',[[0,['Hola, le llamamos','de su operadora.'],.02],[0,['Es una encuesta','muy cortita :)'],.4],[1,['Bueno, dígame'],.78]],{c:'#7a3fa0'}),
ask('1','¿Nombre completo?','Lucía Morales','mo'),ask('2','¿Fecha de nacimiento?','14 de marzo','az'),ask('3','¿Nombre de su mascota?','Canela','ro'),
(t,p)=>{sky('#07070f','#1c1230','#33143a');smoke(t,'130,60,140',.6);cam(lerp(1,1.15,p),360,720,()=>{hood(250,690,1.5,{eyes:.7});ico('call',530,650,1.2,0,{t});waves(530,650,t,'120,255,180',4,240,.7)});say_('«Hola, soy Lucía»',400,1010,seg(p,.62,.74),46)},
(t,p)=>{bgx('te',t);ico('user',170,860,1.5,0,{t,c:'#e6ab85',b:'#38bfa0'});at(170,740,1,0,()=>P('M-92 20 A92 92 0 0 1 92 20',null,'#20263a',16));plate('OPERADORA',190,1080,1,'#fff',0,0,34);say_('Perdí mi chip…',400,470,seg(p,.02,.14),46);say_('¿Me lo cambian?',400,620,seg(p,.45,.58),46)},
(t,p)=>{bgx('ro',t);const k=io(seg(p,.1,.6));sim(lerp(190,190,k),700,1.5,-.1,1-k);if(k>.3)al(k,()=>P('M90 580 L290 820 M290 580 L90 820',null,'#ff4d6a',26));sim(530,lerp(1400,700,k),1.5,.1,k);plate('LUCÍA',190,960,1,'#aab2cc',0,0,38);plate('LADRÓN',530,960,seg(p,.4,.55),'#ff8ea2',0,0,38)},
flow('mo','srv','BANCO','cel','LADRÓN','mail',{n:5,sp:.8,z:{sc:'#3a0d22',tx:'482913'}}),
big('ro',[['SIM SWAP',.05,'#fff'],['cambio de chip',.5,'#ffd166']],{z:130,i:'chip',tx:'SIM',hot:1}),
who('az',lucia,{e:'fear',e2:'ok',q2:.6,talk:1,i:'call',q:.05,ix:580,iy:960}),
hero('ve','lock','PIN EN TU LÍNEA',{s:2}),
duo('az','mail','MENSAJE','cel','APP DE CÓDIGOS',{a:{bad:1},z:{sc:'#0f3a2e',tx:'719 204'},q:.35}),
hero('ro','call','SI TÚ NO LLAMASTE, CUELGA',{bad:1,s:1.9,sh:1}),
cta('mo','GUÁRDALO','Mañana, otra historia')];