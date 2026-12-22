"""يضيف الخبر لأول قائمة الأخبار في المنصة. usage: python3 add_news.py ITEM.json POSTER.jpg
ITEM.json: {id,src,c,date,dur,g,t,url,srcName,what,pts[],tip,who[[دور,نص]],say,course}  (id حروف إنجليزية بدون شرطة)"""
import sys,json,os,re,shutil
R=os.path.dirname(os.path.abspath(__file__))+'/../..'
it=json.load(open(sys.argv[1]))
assert re.fullmatch(r'[a-z0-9]+',it['id']),'id: a-z0-9 only'
p=f'{R}/news.js';s=open(p).read()
assert f"id:'{it['id']}'" not in s and f'"id": "{it["id"]}"' not in s,'already exists'
i=s.index('var NEWS=[')+len('var NEWS=[')
s=s[:i]+'\n'+json.dumps(it,ensure_ascii=False)+','+s[i:]
open(p,'w').write(s);shutil.copy(sys.argv[2],f'{R}/v/{it["id"]}.jpg');print('added',it['id'])
