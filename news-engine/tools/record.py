"""يسجّل صفحة الخبر بالتوقيت الحقيقي. usage: python3 record.py WORKDIR ITEM.py
ITEM.py فيه dict اسمه N بنفس شكل examples/items2.py (scenes, ev, ticker, ...)"""
import asyncio,json,base64,os,time,sys,re,subprocess,importlib.util,http.server,threading,functools
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import build2
wd=os.path.abspath(sys.argv[1]);spec=importlib.util.spec_from_file_location('it',sys.argv[2]);it=importlib.util.module_from_spec(spec);spec.loader.exec_module(it);n=it.N
os.system(f'rm -rf {wd}/fr {wd}/fonts && mkdir -p {wd}/fr && cp -r {HERE}/../assets/fonts {wd}/fonts')
open(f'{wd}/page.html','w').write(build2.page(n))
caps=json.load(open(f'{wd}/caps.json'))
fix=lambda s:re.sub(r'و([A-Za-z])',r'و \1',s)
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{wd}/tts.mp3'],capture_output=True,text=True).stdout)
EV=list(n['ev'])+[(t+0.01,f"say({json.dumps(fix(c),ensure_ascii=False)},{int(d*1000)})") for t,c,d in caps]
EV.sort(key=lambda e:e[0]);END=dur+0.6
class Q(http.server.SimpleHTTPRequestHandler):
  def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8765),functools.partial(Q,directory=wd))
threading.Thread(target=srv.serve_forever,daemon=True).start()
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    try: b=await p.chromium.launch()
    except Exception: b=await p.chromium.launch(channel='chrome')
    pg=await b.new_page(viewport={'width':1920,'height':1080})
    await pg.goto('http://127.0.0.1:8765/page.html');await pg.wait_for_timeout(1500)
    if '--still' in sys.argv:
      for s in [float(x) for x in sys.argv[sys.argv.index('--still')+1].split(',')]:
        await pg.reload();await pg.wait_for_timeout(600)
        for t,js in EV:
          if t<=s: await pg.evaluate(js)
        await pg.wait_for_timeout(1300);await pg.screenshot(path=f'{wd}/still_{s}.jpg',type='jpeg',quality=70)
      await b.close();return
    cdp=await pg.context.new_cdp_session(pg);F=[]
    async def on(f):
      F.append(f['metadata']['timestamp']);open(f'{wd}/fr/{len(F):06d}.jpg','wb').write(base64.b64decode(f['data']))
      await cdp.send('Page.screencastFrameAck',{'sessionId':f['sessionId']})
    cdp.on('Page.screencastFrame',lambda f:asyncio.ensure_future(on(f)))
    await cdp.send('Page.startScreencast',{'format':'jpeg','quality':88,'maxWidth':1920,'maxHeight':1080,'everyNthFrame':1})
    await pg.wait_for_timeout(300);t0=time.time()
    for t,js in EV:
      dt=t-(time.time()-t0)
      if dt>0: await asyncio.sleep(dt)
      await pg.evaluate(js)
    await asyncio.sleep(max(0,END-(time.time()-t0)))
    await cdp.send('Page.stopScreencast');await b.close()
    json.dump({'ts':F,'t0':t0},open(f'{wd}/ts.json','w'));print('frames',len(F))
asyncio.run(main());srv.shutdown()
