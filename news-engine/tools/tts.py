"""صوت الخبر: يرسل النص لـn8n (ElevenLabs بصوت نهى) ويرجع tts.mp3 + caps.json.
usage: python3 tts.py WORKDIR SCRIPT.txt
env: N8N_BASE, MONETIFY_KEY, (VOICE_NAME, MODEL_ID اختياري)"""
import sys,os,json,base64,re,urllib.request
wd,sp=sys.argv[1],sys.argv[2];os.makedirs(wd,exist_ok=True)
text=open(sp).read().strip()
req=urllib.request.Request(os.environ['N8N_BASE'].rstrip('/')+'/webhook/monetify-news-tts',
 data=json.dumps({'text':text,'voice_name':os.environ.get('VOICE_NAME','Nuha - Monetify'),'model_id':os.environ.get('MODEL_ID','eleven_v3')}).encode(),
 headers={'Content-Type':'application/json','x-monetify-key':os.environ['MONETIFY_KEY']})
r=json.load(urllib.request.urlopen(req,timeout=300))
open(f'{wd}/tts.mp3','wb').write(base64.b64decode(r['audio_base64']))
al=r.get('normalized_alignment') or r['alignment']
ch,st,en=al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds']
full=''.join(ch)
# جمل الشاشة: نقسم على علامات الترقيم مثل align_gen القديم، ونشيل التشكيل من الكابشن
caps=[];i=0
for m in re.finditer(r'[^\.،؟!:\n]+[\.،؟!:]?',full):
  s=m.group().strip()
  if not s: continue
  a=m.start()+(len(m.group())-len(m.group().lstrip()))
  caps.append([round(st[a],2),re.sub(r'[\u064B-\u0652]','',s)])
dur=en[-1]
for j in range(len(caps)):
  end=caps[j+1][0] if j+1<len(caps) else dur
  caps[j].append(round(end-caps[j][0],2))
json.dump(caps,open(f'{wd}/caps.json','w'),ensure_ascii=False)
print('audio',round(dur,1),'s, captions',len(caps))
