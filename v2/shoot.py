import sys,json,base64,subprocess,time,os
import multiprocessing; Process=multiprocessing.get_context('fork').Process
from playwright.sync_api import sync_playwright
name=sys.argv[1]; mode=sys.argv[2]; J=json.load(open(name+'.json')); FPS=30; BASE=J.get('base')
html='<body style="margin:0;background:#000"><canvas id=c width=720 height=1280></canvas><script>const TL=%s;</script><script>%s</script><script>%s</script>'%(json.dumps(J),open('lib.js').read(),''.join(open(f).read()+'\n' for f in ([BASE+'.js']+(['kit_'+BASE+'.js','kit.js'] if J.get('kit') else [])+[name+'.js',BASE+'_end.js'] if BASE else [name+'.js'])))
def page(p):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport=dict(width=720,height=1280))
    g.on('console',lambda m:print('JS',m.text)); g.on('pageerror',lambda e:print('ERR',e)); g.set_content(html)
    g.evaluate("Promise.all(['500 40px Montserrat','700 40px Montserrat','800 40px Montserrat','900 40px Montserrat'].map(f=>document.fonts.load(f)))"); return b,g
def grab(g,t,q=.93): return base64.b64decode(g.evaluate("([t,q])=>{render(t);return cv.toDataURL('image/jpeg',q)}",[t,q]).split(',')[1])
def part(k,a,b):
    with sync_playwright() as p:
        br,g=page(p); ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-threads','1','%s_p%d.mp4'%(name,k)],stdin=subprocess.PIPE)
        for f in range(a,b): ff.stdin.write(grab(g,f/FPS))
        ff.stdin.close(); ff.wait(); br.close()
if mode=='sheet':
    fr=[float(x) for x in sys.argv[3].split(',')]; only=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(len(J['shots']))
    from PIL import Image; import io
    ims=[]
    with sync_playwright() as p:
        br,g=page(p); t0=time.time()
        for i in only:
            s=J['shots'][i]
            for f in fr: ims.append(Image.open(io.BytesIO(grab(g,s['t0']+f*s['dur']))).resize((270,480)))
        print('s/frame',(time.time()-t0)/len(ims)); br.close()
    c=7; o=Image.new('RGB',(270*c,480*((len(ims)+c-1)//c)))
    for i,m in enumerate(ims): o.paste(m,(i%c*270,i//c*480))
    o.save(name+'_sheet.jpg',quality=88)
else:
    N=int(J['total']*FPS); ps=[Process(target=part,args=(0,0,N//2)),Process(target=part,args=(1,N//2,N))]; t0=time.time(); [p.start() for p in ps]; [p.join() for p in ps]
    open(name+'_l.txt','w').write("file '%s_p0.mp4'\nfile '%s_p1.mp4'\n"%(name,name))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i',name+'_l.txt','-i',name+'.wav','-c:v','libx264','-preset','fast','-crf','21','-maxrate','4M','-bufsize','8M','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',name+'.mp4'],check=True); print('listo',time.time()-t0,os.path.getsize(name+'.mp4')/1e6)
