window.KEYS=['número','404.','significa.','servidor.','200:','500:','404:','existe.','apartamento.','dirección,','borrada.','negocio:','404','cliente','buscador,'];
const edif=(t,o={})=>{ENV.dia(t);R(150,430,420,620,10,lg(150,0,570,0,'#e9785a','#b8452f'),'#7a2a1c',6);for(let j=0;j<5;j++)for(let i=0;i<3;i++){const x=190+i*125,y=470+j*108,m=j===1&&i===1;if(m){R(x,y,90,80,4,'#4a1a12','#ffd166',o.k?6:0);if(o.k)T('?',x+45,y+42,64,'#ffd166',{w:900})}else{R(x,y,90,80,4,'#bfe6ff','#7a2a1c',5);T(String(400+j*3+i),x+45,y+42,24,'#2a4a6a',{w:900})}}R(310,1000,100,60,4,'#5a2a1a');};
const SC=[
(t,p)=>{bgx('az',t);for(let i=0;i<26;i++){const q=(t*.22+rnd(i))%1;al(Math.min(q*5,(1-q)*5)*.7,()=>T('404',rnd(i+7)*720,lerp(1150,380,q),40+rnd(i+3)*90,'#8fb4ff',{w:900}))}cam(1+.1*p,360,720,()=>ico('lap',360,730,1.8,0,{t,tx:'404',sc:'#e5304f'}))},
(t,p)=>{bgx('ro',t);rays('ro',t,700);const g=S(t*40)>.6?14:0;cam(1+.1*p,360,700,()=>{T('404',360-g,700,300,'rgba(255,60,100,.8)',{w:900});T('404',360+g,700,300,'rgba(80,220,255,.7)',{w:900});T('404',360,700,300,'#fff',{w:900,glow:'#ff2f55',gb:40})});plate('ERROR',360,920,seg(p,.3,.45),'#ff8ea2')},
who('mo',hom('#7a3fa0','#b06be0','#1a1312'),{e:'ok',say:'¿Eh?',sq:.35,i:'globe',q:.1,is:.9}),
flow('az','lap','TÚ','srv','SERVIDOR','doc',{n:3}),
flow('ve','srv','SERVIDOR','lap','TÚ','mail',{n:4}),
hero('ve','shield','200 · TODO BIEN',{s:1.9,f:'#7dffc4'}),
hero('na','srv','500 · FALLÉ YO',{bad:1,s:1.8,sh:1,f:'#ffb27a'}),
hero('ro','mag','404 · NO EXISTE',{s:1.9,f:'#ff8ea2'}),
(t,p)=>cam(lerp(.95,1.35,io(p)),360,lerp(740,640,p),()=>edif(t,{k:1})),
duo('az','store','EDIFICIO ✓','pin','DIRECCIÓN ✕',{q:.45}),
win('mo','tienda.com/zapatso',(t,p)=>{T('404',0,-60,170,'#e5304f',{w:900});T('zapatso',0,70,50,'#8a93ab',{w:800});al(seg(p,.4,.5),()=>R(-110,96,220,8,4,'#e5304f'));al(seg(p,.55,.65),()=>T('zapatos',0,160,56,'#1f9e67',{w:900}))},{ty:.35}),
hero('am','store','TU NEGOCIO',{s:2,f:'#ffd166'}),
(t,p)=>{bgx('ro',t);ico('store',220,640,1.3,0,{t});for(let i=0;i<4;i++){const q=(p*1.3+i*.25)%1.3;ico('user',lerp(260,800,q/1.2),940,.62,S(t*9+i)*.05,{t,b:['#ff7a62','#5ab8ff','#ffd84d','#9b6bff'][i]})}at(560,560,bk(seg(p,.4,.55)),.06,()=>{T('−1',0,0,150,'#ff5470',{w:900,glow:'#ff2850'})})},
win('ve','tutienda.com/404',(t,p)=>{T('¡Ups! No está aquí',0,-160,46,'#1b2036',{w:900});at(0,-50,bk(seg(p,.08,.2)),0,()=>{R(-250,-42,500,84,42,'#eef1f8','#9aa6c0',4);T('Buscar en la tienda…',-210,2,28,'#7a86a0',{al:'left',w:700});ico('mag',200,0,.32,0,{t})});at(0,100,bk(seg(p,.5,.64)),0,()=>{R(-190,-48,380,96,48,'#1f9e67');T('IR AL INICIO',0,2,40,'#fff',{w:900})})}),
cta('az','404','Revisa la de tu página')];