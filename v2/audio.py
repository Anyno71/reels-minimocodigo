import sys,json,subprocess,wave,numpy as np
sys.path.insert(0,'engine')
import reel2
SR=44100
def load(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-ar','44100','-ac','1','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,'<i2').astype(np.float32)/32768
    i=np.where(np.abs(x)>.02*np.abs(x).max())[0]; x=x[max(0,i[0]-1300):i[-1]+4500]; return x*(.8/np.abs(x).max())
def words(txt,x):
    # reparte las palabras sobre el tiempo con voz (las pausas reales no cuentan)
    ws=txt.split(); hop=441; e=np.array([np.abs(x[k:k+hop]).mean() for k in range(0,len(x),hop)])
    v=(np.convolve(e,np.ones(5)/5,'same')>.035).astype(float)+.02; c=np.concatenate([[0],np.cumsum(v)]); c/=c[-1]
    w=[len(a.strip('.,:¿?…'))+1.2 for a in ws]; T=sum(w); acc=0; out=[]
    for a,b in zip(ws,w): out.append([a,round(float(np.interp(acc/T,c,np.arange(len(c))*hop/SR)),3)]); acc+=b
    return out
def build(name,lines,pads,sfx,start=.12,base=None,kit=0):
    cl=[load('work/%s_%02d.mp3'%(name,i)) for i in range(len(lines))]; t=0; sh=[]
    for i,x in enumerate(cl):
        d=len(x)/SR; lead=start if i==0 else .05; dur=lead+d+pads.get(i,.22); sh.append(dict(t0=round(t,3),dur=round(dur,3),lead=lead,sd=round(d,3),words=words(lines[i],x))); t+=dur
    total=t; n=int(total*SR); m=np.zeros(n,np.float32)
    for s,x in zip(sh,cl):
        a=int((s['t0']+s['lead'])*SR); L=min(len(x),n-a); m[a:a+L]+=x[:L]
    cache={}
    for i,nm,fr,g in sfx:
        if nm not in cache: cache[nm]=reel2.SFX[nm][0]()*reel2.SFX[nm][1]
        y=cache[nm]*g; a=int((sh[i]['t0']+fr*sh[i]['dur'])*SR); L=min(len(y),n-a)
        if L>0: m[a:a+L]+=y[:L]
    m+=reel2.s_music(total)[:n]*(1.0); m*=min(1,.95/np.abs(m).max())
    w=wave.open(name+'.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes()); w.close()
    json.dump(dict(total=total,shots=sh,base=base,kit=kit),open(name+'.json','w'),ensure_ascii=False); print(name,round(total,1),[s['dur'] for s in sh])
E1=["Alguien entró a esta tienda a las 3 de la mañana.","Y no rompió ninguna puerta.","Parte dos: la clave olvidada.","Marco había encontrado una línea de código escondida.","La leyó despacio. Era una puerta trasera.","La dejó un programador que trabajó ahí dos años atrás.","Se fue… pero nadie canceló su clave.","Y esa noche, alguien la usó.","Primero, apagó los pagos.","Después, intentó borrar sus huellas.","Pero Marco tenía algo que el intruso no sabía:","una copia de seguridad de la noche anterior.","Restauró la tienda, cambió todas las claves,","y en cuatro horas, volvió a vender.","Haz esto hoy: copia diaria, claves nuevas, y verificación en dos pasos.","¿Quién usó esa clave? Marco nunca lo supo.","Sigue a @minimocodigo. Mañana, otra historia."]
E2=["Beto perdió todo su dinero… por un café.","Bueno, no por el café. Por el wifi gratis.","Se sentó, abrió su laptop y buscó la red.","Había dos: Café Luna, y Café Luna Gratis.","¿Cuál crees que eligió?","Pero esa red no era del café.","Era de este tipo, el de la mesa del fondo.","Beto entró a su banco y escribió su clave.","Y la clave voló directo a la otra laptop.","Diez minutos después, su celular vibró.","Saldo: cero.","Llamó al banco, bloqueó la cuenta y cambió sus claves.","La regla es simple: en un wifi público, nunca entres al banco.","Usa los datos de tu celular, y pregunta cuál es la red real.","Beto aprendió. Ahora, solo pide café.","Sigue a @minimocodigo, antes de tu próximo café."]
ws=lambda n:[(i,'whoosh',0,.6) for i in range(1,n)]
ONLY=sys.argv[1:]
if not ONLY or 'e' in ONLY: build('e',E1,{0:.3,2:.35,7:.5,15:.5,16:1.3},[(0,'hit',0,.9),(0,'sting',.1,.5)]+ws(17)+[(1,'tick',.4,1),(2,'hit',.1,.9),(4,'glitch',.55,.7),(4,'riser',.4,.5),(6,'fail',.6,.5),(7,'riser',0,.7),(7,'hit',.72,1),(8,'fail',.5,.7),(9,'tick',.3,1),(9,'tick',.5,1),(9,'tick',.7,1),(10,'heartbeat',.2,.7),(11,'notify',.35,.7),(12,'pop',.5,.7),(12,'pop',.65,.7),(12,'pop',.8,.7),(13,'notify',.3,.6),(13,'pop',.6,.7),(14,'pop',.27,.8),(14,'pop',.5,.8),(14,'pop',.72,.8),(15,'heartbeat',0,.8),(15,'sting',.3,.5),(16,'notify',.4,.6)])
if not ONLY or 'b' in ONLY: build('b',E2,{0:.3,4:.6,10:.7,15:1.2},[(0,'hit',0,.8),(0,'fail',.35,.5)]+ws(16)+[(1,'pop',.65,.8),(2,'tick',.5,1),(3,'pop',.3,.8),(3,'pop',.6,.8),(4,'pop',.5,.8),(5,'riser',0,.5),(6,'sting',0,.5),(6,'hit',.2,.6)]+[(7,'tick',.5+.06*k,1) for k in range(8)]+[(8,'riser',0,.6),(8,'notify',.85,.6),(9,'buzz',.55,.9),(10,'hit',.35,1),(11,'ring',0,.6),(11,'pop',.5,.7),(11,'pop',.8,.7),(12,'pop',.2,.8),(12,'fail',.8,.4),(13,'pop',.3,.8),(13,'pop',.8,.8),(14,'notify',.3,.5),(15,'notify',.4,.6)])

import os
for n in ONLY:
    if os.path.exists(n+'.cfg.json'):
        c=json.load(open(n+'.cfg.json')); build(n,c['lines'],{int(k):v for k,v in c['pads'].items()},[tuple(x) for x in c['sfx']]+ws(len(c['lines'])),base=c['base'],kit=c.get('kit',0))
