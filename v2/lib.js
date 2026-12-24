const W=720,H=1280,cv=document.getElementById('c');let X=cv.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k,seg=(t,a,b)=>cl((t-a)/(b-a)),io=x=>x*x*(3-2*x),eo=x=>1-Math.pow(1-x,3),
bk=x=>x<=0?0:x>=1?1:1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2),S=Math.sin,C=Math.cos,PI=Math.PI;
const rnd=s=>{let x=S(s*127.1+11.7)*43758.5453;return x-Math.floor(x)};
function at(x,y,s,r,f){X.save();X.translate(x,y);if(r)X.rotate(r);if(s!==1)X.scale(s,s);f();X.restore()}
function al(a,f){if(a<=.003)return;X.save();X.globalAlpha*=a;f();X.restore()}
function lg(x0,y0,x1,y1,...c){const g=X.createLinearGradient(x0,y0,x1,y1);c.forEach((k,i)=>Array.isArray(k)?g.addColorStop(k[0],k[1]):g.addColorStop(i/(c.length-1),k));return g}
function rg(x,y,r,...c){const g=X.createRadialGradient(x,y,0,x,y,r);c.forEach((k,i)=>Array.isArray(k)?g.addColorStop(k[0],k[1]):g.addColorStop(i/(c.length-1),k));return g}
function R(x,y,w,h,r,f,s,lw){X.beginPath();X.roundRect(x,y,w,h,r||0);if(f){X.fillStyle=f;X.fill()}if(s){X.strokeStyle=s;X.lineWidth=lw||2;X.stroke()}}
function E(x,y,a,b,f,s,lw,ro=0){X.beginPath();X.ellipse(x,y,Math.max(0,a),Math.max(0,b),ro,0,7);if(f){X.fillStyle=f;X.fill()}if(s){X.strokeStyle=s;X.lineWidth=lw||2;X.stroke()}}
function P(d,f,s,lw){const p=new Path2D(d);if(f){X.fillStyle=f;X.fill(p)}if(s){X.strokeStyle=s;X.lineWidth=lw||2;X.lineJoin=X.lineCap='round';X.stroke(p)}}
function glow(x,y,r,col,a=1){X.save();X.globalCompositeOperation='lighter';X.globalAlpha*=a;X.fillStyle=rg(x,y,r,[0,`rgba(${col},.9)`],[.25,`rgba(${col},.35)`],[1,`rgba(${col},0)`]);X.fillRect(x-r,y-r,2*r,2*r);X.restore()}
function T(s,x,y,sz,f,o={}){X.save();X.font=`${o.w||800} ${sz}px ${o.font||'Montserrat'}`;X.textAlign=o.al||'center';X.textBaseline='middle';if(o.glow){X.shadowColor=o.glow;X.shadowBlur=o.gb||24}if(o.st){X.strokeStyle=o.st;X.lineWidth=o.lw||8;X.lineJoin='round';X.strokeText(s,x,y)}X.fillStyle=f;X.fillText(s,x,y);X.restore()}
function cam(z,x,y,f,ro=0){X.save();X.translate(360,640);X.rotate(ro);X.scale(z,z);X.translate(-x,-y);f();X.restore()}
function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const o=X;X=c.getContext('2d');f();X=o;return c}
const cache={};function once(k,w,h,f){return cache[k]||(cache[k]=off(w,h,f))}
// humo suave (nubes) precalculado
function smoke(t,col,a){const c=once('smk'+col,900,900,()=>{for(let i=0;i<70;i++){const x=rnd(i)*900,y=rnd(i+99)*900,r=90+rnd(i+7)*170;for(const dx of[-900,0,900])for(const dy of[-900,0,900]){if(x+dx+r<0||x+dx-r>900||y+dy+r<0||y+dy-r>900)continue;X.fillStyle=rg(x+dx,y+dy,r,`rgba(${col},.10)`,`rgba(${col},0)`);X.fillRect(0,0,900,900)}}});
al(a,()=>{const ox=(t*22)%900,oy=(t*9)%900;for(let i=-1;i<2;i++)for(let j=-1;j<2;j++)X.drawImage(c,i*900+ox,j*900+oy)})}
function dust(t,n,col,a=.6){for(let i=0;i<n;i++){const x=(rnd(i)*W+t*12*(rnd(i+3)-.3)+W)%W,y=(rnd(i+50)*H-t*(10+22*rnd(i+9))%H+H)%H;al(a*(.4+.6*S(t*2+i)**2),()=>E(x,y,1.5+rnd(i+5)*1.8,1.5+rnd(i+5)*1.8,col))}}
function igmark(x,y,s,a,name=true){al(a,()=>{X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=6;R(x-s/2,y-s/2,s,s,s*.28,null,'#fff',s*.09);E(x,y,s*.23,s*.23,null,'#fff',s*.09);E(x+s*.27,y-s*.27,s*.05,s*.05,'#fff');if(name)T('@minimocodigo',x,y+s*.95,s*.46,'#fff',{w:700})})}
// marca que cambia de lado como sello discreto
function mark(t){const k=Math.floor(t/9)%2,u=t%9,a=.9*seg(u,0,.4)*(1-seg(u,8.6,9));k?igmark(92,900,34,a):igmark(628,372,34,a)}
let _m;function mw(s,f){X.font=f;return X.measureText(s).width}
