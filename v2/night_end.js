// ====== subtítulos: gris lo dicho, blanco lo actual, caja en palabras clave ======
const BOX=new Set(window.KEYS||['tienda','mañana.','puerta.','escondida.','trasera.','programador','clave.','usó.','apagó','huellas.','seguridad','vender.','hoy:','nunca']);
function caps(i,u){const s=TL.shots[i],w=s.words,v=u-s.lead;let cur=-1;for(let k=0;k<w.length;k++)if(v>=w[k][1]-.04)cur=k;if(cur<0)return;
 const gr=[];let a=0;for(let k=0;k<w.length;k++){if(k-a>=5||/[.,:…?]$/.test(w[k][0])&&k-a>=1){gr.push([a,k+1]);a=k+1}}if(a<w.length)gr.push([a,w.length]);if(gr.length>1&&gr.at(-1)[1]-gr.at(-1)[0]===1&&gr.at(-1)[0]-gr.at(-2)[0]<5){gr.at(-2)[1]=gr.pop()[1]}
 const g=gr.find(g=>cur<g[1]);const f='800 50px Montserrat',sp=13;const lines=[[]];let lw=0;for(let k=g[0];k<g[1];k++){const m=mw(w[k][0],f);if(lw+m>560){lines.push([]);lw=0}lines.at(-1).push([k,m,lw]);lw+=m+sp}
 X.fillStyle=lg(0,120,0,420,'rgba(3,3,12,0)','rgba(3,3,12,.62)','rgba(3,3,12,0)');X.fillRect(0,120,W,300);
 lines.forEach((L,li)=>{const tot=L.at(-1)[2]+L.at(-1)[1],x0=360-tot/2,y=232+li*62;L.forEach(([k,m,x])=>{if(k>cur)return;const age=v-w[k][1]+.04,on=k===cur,q=seg(age,0,.12);X.save();X.globalAlpha=q;if(q<1)X.filter=`blur(${(1-q)*9}px)`;const xx=x0+x;if(BOX.has(w[k][0].toLowerCase())&&age<1){R(xx-9,y-31,m+18,60,4,'rgba(40,100,230,.38)','#5b9dff',2.5);for(const[a,b]of[[xx-9,y-31],[xx+m+9,y+29]])E(a,b,5,5,'#fff','#5b9dff',2)}
  T(w[k][0],xx,y,50,on?'#fff':'rgba(205,205,222,.72)',{al:'left',w:800,glow:'rgba(0,0,0,.8)',gb:10});X.restore()})})}
let vg;function render(t){let i=TL.shots.findIndex(s=>t<s.t0+s.dur);if(i<0)i=TL.shots.length-1;const s=TL.shots[i],u=t-s.t0,p=cl(u/s.dur);X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.filter='none';X.fillStyle='#000';X.fillRect(0,0,W,H);
 const k=i&&u<.2?1-u/.2:0;X.save();if(k){const z=1+.22*k*k;X.translate(360,640);X.scale(z,z);X.translate(-360,-640)}SC[i](u,p);X.restore();
 if(k){X.save();X.globalAlpha=.5*k;X.drawImage(cv,-14*k,-24*k,W+28*k,H+48*k);X.restore();X.fillStyle=`rgba(0,0,0,${.45*k})`;X.fillRect(0,0,W,H)}
 X.fillStyle=vg=vg||rg(360,640,860,[0,'rgba(0,0,0,0)'],[.55,'rgba(0,0,0,0)'],[1,'rgba(0,0,8,.7)']);X.fillRect(0,0,W,H);caps(i,u);if(i<SC.length-1)mark(t);if(t>TL.total-.5){X.fillStyle=`rgba(0,0,0,${seg(t,TL.total-.5,TL.total)})`;X.fillRect(0,0,W,H)}}
