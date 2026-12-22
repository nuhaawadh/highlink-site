import items
from build2 import circ,arrow
N={k:dict(v) for k,v in items.N.items()}

N['901']['scenes']=f'''
<div class="sc" id="s1"><div class="board">
 <div class="abs paper torn clip" data-s="1" style="--r:-3deg;left:430px;top:110px;width:840px"><div class="tape"></div><h1>تكتب كثير<br><span class="hl">في يومك؟</span></h1></div>
 <div class="abs paper note y" data-s="2" style="--r:-9deg;left:70px;top:60px;min-width:280px"><div class="pin"></div><span class="e">✉️</span><b>إيميلات</b></div>
 <div class="abs paper note pk" data-s="2" style="--r:7deg;left:110px;top:350px;min-width:280px"><div class="tape r"></div><span class="e">💬</span><b>ردود</b></div>
 <div class="abs paper note bl" data-s="2" style="--r:-6deg;left:1340px;top:250px;min-width:280px"><div class="pin"></div><span class="e">📝</span><b>بوستات</b></div>
</div></div>
<div class="sc" id="s2"><div class="board">
 <div class="abs redstamp" data-s="1" style="--r:-10deg;left:1300px;top:20px">خبر جديد</div>
 <div class="abs paper ann" data-s="1" style="--r:-2deg;left:440px;top:90px"><div class="tape"></div>
  <div class="who"><span class="lg">✳</span>Claude<small>١٧ ديسمبر</small></div>
  <div class="ttl">Quick Write (beta){circ(420,70,0,0,'d2')}</div>
  <p>تكلّم بدل ما تكتب، في أي برنامج أو موقع على جهازك.</p></div>
 <div class="abs label lime" data-s="2" style="--r:3deg;left:200px;top:470px;font-size:40px">🎙️ تكلّم بدل ما تكتب</div>
 <div data-s="2" class="abs" style="left:300px;top:330px">{arrow(0,0,200,130,False)}</div>
</div></div>
<div class="sc" id="s3"><div class="board">
 <div class="abs polaroid" data-s="1" style="--r:-2deg;left:330px;top:10px"><div class="tape"></div>
  <div class="win" style="width:1000px;height:440px;box-shadow:none"><div class="bar"><i></i><i></i><i></i><span>Mail · رد على عميل</span></div>
  <div class="body"><div class="fld">إلى: عميل</div><div class="fld">الموضوع: بخصوص طلبك</div><div class="typed" id="tp"><span class="caret"></span></div></div></div>
  <div class="cap2">✍️ كلامك ينكتب مكان المؤشر</div></div>
 <div id="tch" style="opacity:0;transition:.4s">
  <div class="abs paper note lm" style="--r:-8deg;transform:rotate(-8deg);left:30px;top:60px;min-width:260px"><div class="pin"></div><b>✨ رتّب كلامي</b></div>
  <div class="abs paper note y" style="--r:6deg;transform:rotate(6deg);left:50px;top:260px;min-width:260px"><div class="tape"></div><b>🎯 خلّه رسمي</b></div></div>
 <div class="abs sticker" data-s="2" style="--r:4deg;left:1340px;top:470px"><span class="kbd">اختصار</span> ضاغط ويسمعك <div class="wave"><b></b><b></b><b></b><b></b><b></b></div></div>
</div></div>
<div class="sc" id="s4"><div class="board">
 <div class="abs label" data-s="1" style="--r:-2deg;left:640px;top:0;font-size:40px">وين ومين يقدر يستخدمها؟</div>
 <div class="abs paper note y" data-s="1" style="--r:-6deg;left:1250px;top:150px"><div class="pin"></div><span class="e">🧪</span><b>تجريبية</b><small>Beta</small></div>
 <div class="abs paper note bl" data-s="2" style="--r:4deg;left:850px;top:200px"><div class="tape"></div><span class="e">💻</span><b>تطبيق Claude<br>للكمبيوتر</b></div>
 <div class="abs paper note pk" data-s="3" style="--r:-3deg;left:440px;top:160px"><div class="pin"></div><span class="e">🖥️</span><b>ماك · ويندوز<br>لينكس</b></div>
 <div class="abs paper note lm" data-s="4" style="--r:7deg;left:40px;top:210px"><div class="tape r"></div><span class="e">✅</span><b>حتى الباقة<br>المجانية</b><small style="direction:ltr">Free · Pro · Max · Ultra</small></div>
</div></div>
<div class="sc" id="s5"><div class="board">
 <div class="abs label" data-s="1" style="--r:2deg;left:740px;top:0;font-size:44px;background:#D62828">انتبه لهذي</div>
 <div class="abs paper note" data-s="1" style="--r:-5deg;left:1080px;top:150px;min-width:420px"><div class="tape"></div><span class="e">⌨️</span><b>التيرمنال</b><small>Terminal</small>
  <svg class="mk" style="left:60px;top:30px" width="300" height="200"><path d="M10,10 L290,190 M290,10 L10,190"/></svg></div>
 <div class="abs paper note" data-s="2" style="--r:4deg;left:580px;top:190px;min-width:420px"><div class="pin"></div><span class="e">🔑</span><b>خانات كلمة السر</b><small>لحمايتك</small>
  <svg class="mk" style="left:60px;top:30px" width="300" height="200"><path d="M10,10 L290,190 M290,10 L10,190"/></svg></div>
 <div class="abs paper note lm" data-s="3" style="--r:-4deg;left:80px;top:150px;min-width:420px"><div class="tape r"></div><span class="e">🔒</span><b>الصوت ما ينحفظ</b><small>يسمعك بس وأنت ضاغط الاختصار</small></div>
</div></div>
<div class="sc" id="s6"><div class="board">
 <div class="abs label" data-s="1" style="--r:-2deg;left:700px;top:0;font-size:40px">🌍 لغات الإملاء</div>
 <div class="abs paper torn clip" data-s="1" style="--r:-4deg;left:1000px;top:140px;width:420px"><div class="tape"></div><div class="num" style="color:#777">23</div>
  <svg class="mk" style="left:40px;top:90px" width="340" height="120"><path d="M10,70 C80,30 140,100 200,50 S300,40 330,60"/></svg></div>
 <div data-s="2" class="abs" style="left:780px;top:260px">{arrow(0,0,200,120,True)}</div>
 <div class="abs paper torn clip lm" data-s="2" style="--r:3deg;left:280px;top:110px;width:480px"><div class="pin"></div><div class="num" id="cn">23</div><b style="font-size:36px;font-weight:800">لغة</b></div>
</div></div>
<div class="sc" id="s7"><div class="board">
 <div class="abs paper torn clip" data-s="1" style="--r:-1.5deg;left:200px;top:60px;width:1300px;text-align:right"><div class="tape"></div><div class="tape r" style="left:10%"></div>
  <div class="kick">وش يغيّر في شغلك؟</div>
  <div style="font-size:60px;font-weight:800;line-height:1.4;color:#111">ترد على عملائك كل يوم؟<br>قلها بصوتك، وتطلع <span class="hl">مرتبة وجاهزة.</span></div></div>
 <div class="abs paper note y" data-s="2" style="--r:5deg;left:120px;top:420px;min-width:520px"><div class="pin"></div><b style="font-size:32px">💡 جرّبها على أول رد تكتبه بكرة</b></div>
</div></div>
<div class="sc" id="s8"><div class="board">
 <div class="abs paper torn clip" data-s="1" style="--r:-3deg;left:480px;top:90px;width:740px"><div class="tape"></div><h1>جرّبها <span class="hl">اليوم</span></h1><div style="font-size:36px;font-weight:700;color:#444;margin-top:10px">وقول لنا وش رأيك</div></div>
 <div class="abs redstamp" data-s="2" style="--r:-8deg;left:620px;top:420px;font-size:52px;border-color:var(--lime);color:var(--lime)">شاركنا في المجتمع</div>
</div></div>
'''

N['902']['scenes']=f'''
<div class="sc" id="s1"><div class="board">
 <div class="abs paper torn clip" data-s="1" style="--r:-3deg;left:420px;top:90px;width:860px"><div class="tape"></div><h1>عميلك <span class="hl">ما يتكلم<br>لغتك؟</span></h1></div>
 <div class="abs paper note y" data-s="2" style="--r:-8deg;left:1330px;top:120px;min-width:300px"><div class="pin"></div><b style="font-size:32px">مرحبا، أبي أحجز موعد</b></div>
 <div class="abs paper note bl" data-s="2" style="--r:7deg;left:60px;top:300px;min-width:300px;direction:ltr"><div class="tape"></div><b style="font-size:32px">Hello, I need help…</b></div>
 <div class="abs" data-s="2" style="left:1180px;top:330px;font-size:150px;font-weight:800;color:#E53935;--r:10deg">؟</div>
</div></div>
<div class="sc" id="s2"><div class="board">
 <div class="abs redstamp" data-s="1" style="--r:-10deg;left:1300px;top:20px">خبر جديد</div>
 <div class="abs paper ann" data-s="1" style="--r:-2deg;left:440px;top:90px"><div class="tape"></div>
  <div class="who"><span class="lg">✳</span>Claude<small>١٧ ديسمبر</small></div>
  <div class="ttl">Live Translation (beta){circ(560,70,0,0,'d2')}</div>
  <p>Claude يترجم بين شخصين يتكلمون لغات مختلفة، بصوت مسموع.</p></div>
 <div class="abs label lime" data-s="2" style="--r:3deg;left:180px;top:470px;font-size:44px">الترجمة الفورية</div>
 <div data-s="2" class="abs" style="left:300px;top:330px">{arrow(0,0,200,130,False)}</div>
</div></div>
<div class="sc" id="s3"><div class="board">
 <div class="abs polaroid" data-s="2" style="--r:5deg;left:1250px;top:60px;width:330px"><div class="tape"></div><div style="height:240px;background:#dfe6f3;display:grid;place-items:center;font-size:130px">🧔🏻</div><div class="cap2" style="direction:ltr">How much is it?</div></div>
 <div class="abs phone" data-s="1" style="--r:-2deg;left:690px;top:20px"><div class="scr"><div style="font-size:26px;font-weight:800">Claude</div><div class="wave" style="height:80px"><b></b><b></b><b></b><b></b><b></b></div><div style="color:var(--mut);font-size:22px;font-weight:700">يترجم بصوت مسموع</div></div></div>
 <div class="abs polaroid" data-s="2" style="--r:-5deg;left:120px;top:60px;width:330px"><div class="tape r"></div><div style="height:240px;background:#e9f6d8;display:grid;place-items:center;font-size:130px">🧕🏻</div><div class="cap2">أنا صاحبة المحل</div></div>
 <div class="abs paper note lm" data-s="2" style="--r:-4deg;left:170px;top:430px;min-width:300px"><div class="pin"></div><b id="tb" style="font-size:36px">…</b></div>
</div></div>
<div class="sc" id="s4"><div class="board">
 <div class="abs label" data-s="1" style="--r:-2deg;left:640px;top:0;font-size:40px">وين ومين يقدر يستخدمها؟</div>
 <div class="abs paper note y" data-s="1" style="--r:-6deg;left:1250px;top:150px"><div class="pin"></div><span class="e">🧪</span><b>تجريبية</b><small>Beta</small></div>
 <div class="abs paper note bl" data-s="2" style="--r:4deg;left:850px;top:200px"><div class="tape"></div><span class="e">📱</span><b>آيفون<br>وأندرويد</b></div>
 <div class="abs paper note pk" data-s="3" style="--r:-3deg;left:440px;top:160px"><div class="pin"></div><span class="e">💳</span><b>الباقات<br>المدفوعة</b><small style="direction:ltr">Pro · Max · Ultra</small></div>
 <div class="abs paper note lm" data-s="4" style="--r:7deg;left:60px;top:210px"><div class="tape r"></div><span class="e">🌍</span><b>خمسين<br>لغة</b></div>
</div></div>
<div class="sc" id="s5"><div class="board">
 <div class="abs label" data-s="1" style="--r:2deg;left:760px;top:0;font-size:44px;background:#D62828">⚠️ انتبه</div>
 <div class="abs paper torn clip" data-s="1" style="--r:-2deg;left:250px;top:110px;width:1200px"><div class="tape"></div><div style="font-size:58px;font-weight:800;color:#111;line-height:1.4">قل للشخص الثاني إن <span class="hl">Claude هو اللي يترجم</span></div></div>
 <div class="abs paper note y" data-s="2" style="--r:4deg;left:420px;top:400px;min-width:860px"><div class="pin"></div><b style="font-size:34px">وتأكد بنفسك من الأشياء المهمة: الأسعار والمواعيد</b></div>
</div></div>
<div class="sc" id="s6"><div class="board">
 <div class="abs label" data-s="1" style="--r:-2deg;left:700px;top:0;font-size:40px">🎙️ لغات وضع الصوت</div>
 <div class="abs paper torn clip" data-s="1" style="--r:-4deg;left:1000px;top:140px;width:420px"><div class="tape"></div><div class="num" style="color:#777">15</div>
  <svg class="mk" style="left:40px;top:90px" width="340" height="120"><path d="M10,70 C80,30 140,100 200,50 S300,40 330,60"/></svg></div>
 <div data-s="2" class="abs" style="left:780px;top:260px">{arrow(0,0,200,120,True)}</div>
 <div class="abs paper torn clip lm" data-s="2" style="--r:3deg;left:280px;top:110px;width:480px"><div class="pin"></div><div class="num" id="cn">15</div><b style="font-size:36px;font-weight:800">لغة</b></div>
</div></div>
<div class="sc" id="s7"><div class="board">
 <div class="abs paper torn clip" data-s="1" style="--r:-2deg;left:330px;top:20px;width:1040px"><div class="tape"></div><h1 style="font-size:74px">تكلّمه، <span class="hl">ويشتغل وهو يسمعك</span></h1></div>
 <div class="abs paper note y" data-s="2" style="--r:-7deg;left:1150px;top:300px"><div class="pin"></div><span class="e">📊</span><b>شرائح</b></div>
 <div class="abs paper note bl" data-s="2" style="--r:5deg;left:700px;top:330px"><div class="tape"></div><span class="e">📄</span><b>مستند</b></div>
 <div class="abs paper note pk" data-s="2" style="--r:-4deg;left:250px;top:300px"><div class="pin"></div><span class="e">📋</span><b>يعدّل جدول</b></div>
 <div class="abs sticker" data-s="3" style="--r:3deg;left:720px;top:540px"><div class="wave"><b></b><b></b><b></b><b></b><b></b></div> وهو يكمل يسمعك</div>
</div></div>
<div class="sc" id="s8"><div class="board">
 <div class="abs paper torn clip" data-s="1" style="--r:-1.5deg;left:200px;top:60px;width:1300px;text-align:right"><div class="tape"></div><div class="tape r" style="left:10%"></div>
  <div class="kick">وش يغيّر في شغلك؟</div>
  <div style="font-size:60px;font-weight:800;line-height:1.4;color:#111">عملاءك من جنسيات مختلفة؟<br>صار التفاهم معهم <span class="hl">أسهل.</span></div></div>
 <div class="abs paper note y" data-s="2" style="--r:5deg;left:120px;top:420px;min-width:560px"><div class="pin"></div><b style="font-size:32px">💡 جرّبها مع أول عميل ما يتكلم عربي</b></div>
</div></div>
<div class="sc" id="s9"><div class="board">
 <div class="abs paper torn clip" data-s="1" style="--r:-3deg;left:520px;top:90px;width:660px"><div class="tape"></div><h1><span class="hl">جرّبها</span></h1><div style="font-size:36px;font-weight:700;color:#444;margin-top:10px">وقول لنا وش صار معك</div></div>
 <div class="abs redstamp" data-s="2" style="--r:-8deg;left:620px;top:420px;font-size:52px;border-color:var(--lime);color:var(--lime)">شاركنا في المجتمع</div>
</div></div>
'''
