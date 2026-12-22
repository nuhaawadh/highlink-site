"""يرفع الفيديو على Bunny عن طريق n8n ويطبع رقم الفيديو. usage: python3 upload.py VIDEO.mp4 "title"
env: N8N_BASE, MONETIFY_KEY"""
import sys,os,json,uuid,urllib.request,urllib.parse
f,title=sys.argv[1],sys.argv[2];b='----'+uuid.uuid4().hex
body=(f'--{b}\r\nContent-Disposition: form-data; name="video"; filename="news.mp4"\r\nContent-Type: video/mp4\r\n\r\n').encode()+open(f,'rb').read()+f'\r\n--{b}--\r\n'.encode()
u=os.environ['N8N_BASE'].rstrip('/')+'/webhook/monetify-news-upload?title='+urllib.parse.quote(title)
r=json.load(urllib.request.urlopen(urllib.request.Request(u,data=body,headers={'Content-Type':'multipart/form-data; boundary='+b,'x-monetify-key':os.environ['MONETIFY_KEY']}),timeout=600))
print(r['guid'])
