window.KEYS=['clave','mundo.','sala.','admin.','1234.','caja.','cambió.','internet,','fábrica.','entran.','días.','larga,','cámara,','router.','desconéctala.'];
const diego=hom('#1f3f3a','#3f8f80','#1a1312');
const login=(u,c,b)=>(t,p)=>{bgx(b,t);cam(lerp(1,1.12,p),360,720,()=>{R(90,470,540,520,30,'#f4f6fc');ico('cam',360,560,.55,0,{t,bad:1});for(const[l,v,y,k]of[['Usuario',u,700,0],['Clave',c,850,1]]){T(l,130,y-52,26,'#6a7488',{al:'left',w:800});const on=c?k===1:k===0;R(124,y-32,472,84,14,on?'#fff6d6':'#fff',on?'#e5304f':'#b9c1d3',4);const n=on?Math.floor(seg(p,.25,.7)*v.length):v.length;T(v.slice(0,n)+(on&&S(t*12)>0?'|':''),150,y+12,48,'#1b2036',{al:'left',w:900})}})};
const SC=[
(t,p)=>{bgx('ro',t);rays('ro',t,660);cam(lerp(1.15,1,eo(p)),360,700,()=>{ico('cam',360,600,1.6,0,{t,bad:1});at(360,930,bk(seg(p,.25,.4)),-.02,()=>{R(-230,-80,460,160,26,'rgba(8,10,26,.92)','#ff7d98',5);T('••••',0,6,130,'#fff',{w:900})})})},
(t,p)=>{ENV.sala(t);glow(360,700,480,'220,30,70',.35+.1*S(t*6));hood(360,640,1.5,{eyes:.8});at(360,920,bk(seg(p,.1,.3)),-.03,()=>{R(-230,-74,460,148,26,'#e8335a','#ffb0c0',4);T('PARTE 2',0,4,96,'#fff',{w:900})});al(seg(p,.4,.55),()=>T('LA VOZ EN LA SALA',360,1050,50,'#ffd166',{w:900}))},
who('sala',diego,{e:'ok',lk:1,i:'lap',q:.1,ix:500,iy:1000,is:1.2,io:{tx:'Ajustes'}}),
login('admin','','az'),login('admin','1234','ro'),
(t,p)=>{bgx('na',t);cam(lerp(1,1.15,p),360,740,()=>{at(360,740,1.1,0,()=>{P('M-220 -110 L0 -190 L220 -110 V130 L0 220 L-220 130 z',lg(-220,0,220,0,'#d79a60','#a3683a'),'rgba(255,230,190,.5)',4);P('M-220 -110 L0 -30 L220 -110 M0 -30 V220',null,'rgba(70,35,10,.5)',5);R(-190,-20,170,130,8,'#fff');T('admin',-105,18,34,'#1b2036',{w:900});T('1234',-105,70,48,'#e5304f',{w:900})});ico('cam',480,520,.8,0,{t})})},
who('gr',diego,{e:'sad',s:1.1,say:'Se me olvidó…',sq:.2}),
(t,p)=>{bgx('az',t);cam(lerp(1,1.2,p),360,720,()=>{ico('globe',360,720,2.3,0,{t});for(let i=0;i<9;i++){const a=i*.7+t*.5,k=seg(p,i*.08,i*.08+.1);ico('cam',360+C(a)*290,720+S(a)*250,.34*bk(k),0,{t,bad:i%3===0})}})},
(t,p)=>{X.fillStyle='#04070d';X.fillRect(0,0,W,H);const ps=['admin / admin','admin / 0000','root / root','admin / 12345','user / user','admin / password','guest / guest','admin / 1234'],n=Math.floor(seg(p,.05,.9)*8);glow(360,700,500,'40,200,120',.3);ps.forEach((s,i)=>{if(i>n)return;const ok=i===7;T(s,70,470+i*76,40,ok?'#7dffc4':'#8fb3a4',{al:'left',font:'DejaVu Sans Mono',w:700});if(i<n||p>.9)T(ok?'✓':'✕',650,470+i*76,46,ok?'#7dffc4':'#ff5470',{w:900})})},
hero('ro','lock','ADENTRO',{open:1,bad:1,s:2,f:'#ff8ea2'}),
(t,p)=>{ENV.sala(t);X.fillStyle='rgba(20,0,10,.5)';X.fillRect(0,0,W,H);ico('cam',360,560,1.3,0,{t,on:1,bad:1});waves(360,560,t,'255,90,120',4,360,.7);['¡Diego!','Diego, la cena','Ya voy, Diego'].forEach((s,i)=>say_(s,[200,480,300][i],[830,950,1080][i],seg(p,.25+i*.2,.36+i*.2),36))},
hero('ve','key','CLAVE LARGA Y ÚNICA',{s:1.9,f:'#7dffc4'}),
hero('az','cam','1. TU CÁMARA',{s:1.9,on:1}),
(t,p)=>{bgx('te',t);waves(360,650,t,'120,230,255',5,460,.8);router(360,700,1.7);plate('2. TU ROUTER',360,1040,seg(p,.2,.4))},
hero('na','bolt','3. DESCONÉCTALA',{s:1.9,f:'#ffd166'}),
cta('mo','GUÁRDALO','Mañana, otra historia')];