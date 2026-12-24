window.KEYS=['romper','magia.','texto,','uno.','cero.','ojos','cabeza.','rayado?','30','1994,','trampa.','falso','dirección.'];
const SC=[
(t,p)=>{bgx('az',t);rays('az',t,700);const k=seg(p,.3,.42);cam(lerp(1.12,1,eo(p)),360,700,()=>{ico('qr',360,700,2.1,0,{t,scan:p>.6});if(k>0){const f=k*k;P('M480 800 L640 760 L650 990 L440 985 L500 890 z','#16245c');at(360+f*50,700+f*250,2.1,f*.35,()=>{X.save();X.clip(new Path2D('M57 48 L126 32 L126 126 L42 126 L67 90 z'));IC.qr({t});X.restore()})}});if(p>.72)check(560,470,54,seg(p,.72,.84))},
hero('mo','star','NO ES MAGIA',{s:1.8}),
(t,p)=>{bgx('te',t);const k=io(seg(p,.45,.8));al(1-k,()=>T('tienda.com',360,700,lerp(100,60,k),'#fff',{w:900,glow:'#35d0ff'}));if(k>0)ico('qr',360,700,2*k,0,{t})},
(t,p)=>{bgx('gr',t);for(let j=0;j<4;j++)for(let i=0;i<4;i++){const v=QR[j+8][i+7],k=bk(seg(p,(j*4+i)*.03,(j*4+i)*.03+.1));at(135+i*150,520+j*150,k,0,()=>{R(-68,-68,136,136,6,v?'#11162a':'#fff','#8fa0d0',3);T(v?'1':'0',0,4,80,v?'#7dffc4':'#2a3350',{w:900})})}},
(t,p)=>{bgx('ro',t);cam(lerp(1,1.08,p),360,700,()=>ico('qr',360,720,2.3,0,{t,hi:p>.15}))},
(t,p)=>{bgx('az',t);ico('qr',360,710,1.7,io(seg(p,.05,.9))*PI*2,{t,hi:1});plate('SIEMPRE LO LEE',360,1090,seg(p,.4,.55),'#7dffc4')},
hero('na','qr',null,{s:2.1,dirty:1,sh:1}),
num('ve','PUEDE FALTAR',v=>Math.round(v)+'%',0,30,{i:'qr',dirty:1}),
seqs([.45,hero('ro','cal',null,{tt:'JAPÓN',tx:'1994',s:2})],[.55,hero('az','car','PIEZAS DE AUTOS',{s:1.8})]),
list('te','HOY ESTÁ EN',[['doc','Menús',.1],['card','Pagos',.4],['star','Boletos',.65]]),
(t,p)=>{bgx('ro',t);glow(360,680,440,'255,40,80',.3+.2*S(t*6));ico('qr',360,700,2.1,0,{t});at(360,700,bk(seg(p,.3,.5)),0,()=>T('!',0,0,430,'#ff3d5e',{w:900,st:'#fff',lw:26}))},
who('mo',hom('#7a3fa0','#b06be0','#1a1312'),{e:'fear',i:'qr',q:.05,is:.95,say:'¿Qué dice?',sq:.35}),
(t,p)=>{bgx('na',t);ico('qr',360,720,2,0,{t});const k=eo(seg(p,.25,.55));at(lerp(900,366,k),lerp(500,726,k),2,lerp(.8,.06,k),()=>{R(-128,-128,256,256,18,'#fff3f3','#e5304f',4);QR.forEach((l,y)=>l.forEach((v,x)=>{if(QR[x][y])R(-105+x*10,-105+y*10,10.4,10.4,0,'#7a1026')}))});plate('QR FALSO',360,1080,seg(p,.6,.74),'#ff8ea2')},
(t,p)=>{bgx('ve',t);cel(360,740,1.2,0,()=>{X.fillStyle='#1a2036';X.fillRect(-150,-310,300,620);ico('qr',0,-90,.85,0,{t,scan:1});at(0,130,bk(seg(p,.2,.35)),0,()=>{R(-136,-52,272,104,20,'#fff');T('¿Abrir este sitio?',0,-22,22,'#6a7488');T('menu-cafe.com',0,16,28,'#1f9e67',{w:900})})});at(520,960,.8*bk(seg(p,.45,.6)),0,()=>ico('mag',0,0,1.3,0,{t}))},
cta('az',null,'Mira antes de abrir')];