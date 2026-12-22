N={}
N['901']=dict(src='Claude',date='١٧ ديسمبر',headline='Claude يكتب عنك بصوتك في أي برنامج: Quick Write',
ticker=['Quick Write: تكلّم بدل ما تكتب في أي تطبيق','الإملاء صار يدعم ٦٠ لغة','الميزة تجريبية في تطبيق Claude للكمبيوتر'],
scenes='''
<div class="sc" id="s1"><h1 data-s="1">تكتب كثير <span class="lime">في يومك؟</span></h1>
 <div class="row" style="margin-top:50px"><div class="ic" data-s="2">✉️</div><div class="ic" data-s="2">💬</div><div class="ic" data-s="2">📝</div></div></div>
<div class="sc" id="s2"><div class="stamp" data-s="1">خبر جديد</div>
 <div class="srcpill" data-s="1" style="margin-top:34px"><span class="lg">✳</span>Claude</div>
 <h1 data-s="2" style="margin-top:26px;font-size:120px;direction:ltr">Quick Write</h1>
 <div class="chip" data-s="2" style="margin-top:20px">🎙️ تكلّم بدل ما تكتب</div></div>
<div class="sc" id="s3"><div class="win" data-s="1"><div class="bar"><i></i><i></i><i></i><span>Mail · رد على عميل</span></div>
 <div class="body"><div class="fld">إلى: عميل</div><div class="fld">الموضوع: بخصوص طلبك</div><div class="typed" id="tp"><span class="caret"></span></div></div>
 <div class="toolchips" id="tch" style="opacity:0;transition:.4s"><div>✨ رتّب كلامي</div><div>🎯 خلّه رسمي</div></div>
 <div class="keyhold" data-s="2"><span class="kbd">اختصار</span> ضاغط ويسمعك <div class="wave"><b></b><b></b><b></b><b></b><b></b></div></div></div></div>
<div class="sc" id="s4"><h2 data-s="1" style="margin-bottom:40px">وين <span class="lime">ومين</span> يقدر يستخدمها؟</h2>
 <div class="facts"><div class="fact" data-s="1"><span class="e">🧪</span><div><b>تجريبية</b><small>Beta</small></div></div>
 <div class="fact" data-s="2"><span class="e">💻</span><div><b>تطبيق Claude للكمبيوتر</b><small>مو المتصفح</small></div></div>
 <div class="fact" data-s="3"><span class="e">🖥️</span><div><b>ماك · ويندوز · لينكس</b><small>كل الأنظمة</small></div></div>
 <div class="fact ok" data-s="4"><span class="e">✅</span><div><b>حتى الباقة المجانية</b><small style="direction:ltr;display:block;text-align:right">Free · Pro · Max · Ultra</small></div></div></div></div>
<div class="sc" id="s5"><h2 data-s="1" style="margin-bottom:40px">انتبه <span class="lime">لهذي</span></h2>
 <div class="facts"><div class="fact no" data-s="1"><span class="e">⛔</span><div><b>ما تشتغل في التيرمنال</b><small>Terminal</small></div></div>
 <div class="fact no" data-s="2"><span class="e">🔑</span><div><b>ولا في خانات كلمة السر</b><small>لحمايتك</small></div></div>
 <div class="fact ok" data-s="3" style="grid-column:1/3;justify-content:center"><span class="e">🔒</span><div><b>الصوت ما ينحفظ</b><small>يسمعك بس وأنت ضاغط الاختصار</small></div></div></div></div>
<div class="sc" id="s6"><div class="chip" data-s="1" style="margin-bottom:30px">🌍 لغات الإملاء</div>
 <div class="counter" data-s="1"><span class="old">23</span><span class="arr">→</span><span class="new" id="cn">23</span></div>
 <div class="mut" data-s="2" style="font-size:34px;font-weight:700;margin-top:10px">لغة بنفس التحديث</div></div>
<div class="sc" id="s7"><div class="impact" data-s="1"><div class="t">وش يغيّر في شغلك؟</div>
 <div class="q">ترد على عملائك كل يوم؟ قلها بصوتك، وتطلع <span class="lime">مرتبة وجاهزة.</span></div>
 <div class="ex" data-s="2">💡 جرّبها على أول رد تكتبه بكرة الصبح</div></div></div>
<div class="sc end" id="s8"><h2 data-s="1">جرّبها <span class="lime">اليوم</span></h2>
 <div class="mut" data-s="1" style="font-size:36px;font-weight:700;margin-top:14px">وقول لنا وش رأيك</div>
 <div class="cta" data-s="2">شاركنا في المجتمع</div></div>
''',
ev=[(0,"scene('s1');step(1)"),(1.4,"step(2)"),
(3.5,"scene('s2');step(1)"),(4.6,"step(2)"),(5.6,"l3(1)"),
(6.3,"scene('s3');step(1)"),(10.48,"step(2)"),(13.2,"type('tp','أهلًا، طلبك جاهز وبيوصلك بكرة إن شاء الله، وإذا تحتاج أي شي أنا موجودة.',4500)"),
(15.18,"document.getElementById('tch').style.opacity=1"),
(19.62,"setHTML('tp','أهلًا، طلبك جاهز وبيوصلك <span class=\"strike\">اليوم</span> بكرة إن شاء الله.<span class=\"caret\"></span>')"),
(22.0,"setHTML('tp','أهلًا، طلبك جاهز وبيوصلك بكرة إن شاء الله.<span class=\"caret\"></span>')"),
(23.92,"scene('s4');step(1)"),(25.66,"step(2)"),(27.4,"step(3)"),(29.4,"step(4)"),
(31.48,"scene('s5');step(1)"),(33.36,"step(2)"),(34.52,"step(3)"),
(38.3,"scene('s6');step(1)"),(39.9,"count('cn',23,60,1800);step(2)"),
(42.68,"l3(0);scene('s7');step(1)"),(45.26,"step(2)"),
(47.2,"scene('s8');step(1)"),(48.6,"step(2)")])

N['902']=dict(src='Claude',date='١٧ ديسمبر',headline='Claude يترجم بينك وبين عميلك بصوت مسموع',
ticker=['الترجمة الفورية في تطبيق Claude للجوال','وضع الصوت صار يدعم ٥٠ لغة','تقدر تعطيه مهام وأنت تكلمه بصوتك'],
scenes='''
<div class="sc" id="s1"><h1 data-s="1">عميلك <span class="lime">ما يتكلم لغتك؟</span></h1>
 <div class="row" style="margin-top:50px;gap:60px"><div class="bub" data-s="2">مرحبا، أبي أحجز موعد</div><div class="arr" data-s="2">?</div><div class="bub" data-s="2" style="direction:ltr">Hello, I need help…</div></div></div>
<div class="sc" id="s2"><div class="stamp" data-s="1">خبر جديد</div>
 <div class="srcpill" data-s="1" style="margin-top:34px"><span class="lg">✳</span>Claude</div>
 <h1 data-s="2" style="margin-top:26px;font-size:110px">الترجمة الفورية</h1>
 <div class="chip" data-s="2" style="margin-top:20px;direction:ltr">Live Translation</div></div>
<div class="sc" id="s3"><div class="row" style="gap:70px;align-items:center">
 <div class="person" data-s="2"><div class="av">🧔🏻</div><div class="bub" style="direction:ltr">How much is it?</div></div>
 <div class="phone" data-s="1"><div class="scr"><div style="font-size:26px;font-weight:800">Claude</div><div class="wave" style="height:80px"><b></b><b></b><b></b><b></b><b></b></div><div style="color:var(--mut);font-size:22px;font-weight:700">يترجم بصوت مسموع</div></div></div>
 <div class="person" data-s="2"><div class="av">🧕🏻</div><div class="bub g" id="tb">…</div></div></div></div>
<div class="sc" id="s4"><h2 data-s="1" style="margin-bottom:40px">وين <span class="lime">ومين</span> يقدر يستخدمها؟</h2>
 <div class="facts"><div class="fact" data-s="1"><span class="e">🧪</span><div><b>تجريبية</b><small>Beta</small></div></div>
 <div class="fact" data-s="2"><span class="e">📱</span><div><b>آيفون وأندرويد</b><small>تطبيق Claude للجوال</small></div></div>
 <div class="fact ok" data-s="3"><span class="e">💳</span><div><b>الباقات المدفوعة</b><small style="direction:ltr;display:block;text-align:right">Pro · Max · Ultra</small></div></div>
 <div class="fact ok" data-s="4"><span class="e">🌍</span><div><b>خمسين لغة</b><small>لغات وضع الصوت</small></div></div></div></div>
<div class="sc" id="s5"><div class="impact" data-s="1" style="border-color:#FFB84D"><div class="t" style="color:#FFB84D">⚠️ انتبه</div>
 <div class="q">قل للشخص الثاني إن Claude هو اللي يترجم</div>
 <div class="ex" data-s="2">وتأكد بنفسك من الأشياء المهمة: الأسعار والمواعيد</div></div></div>
<div class="sc" id="s6"><div class="chip" data-s="1" style="margin-bottom:30px">🎙️ لغات وضع الصوت</div>
 <div class="counter" data-s="1"><span class="old">15</span><span class="arr">→</span><span class="new" id="cn">15</span></div>
 <div class="mut" data-s="2" style="font-size:34px;font-weight:700;margin-top:10px">لغة بنفس التحديث</div></div>
<div class="sc" id="s7"><h2 data-s="1">تكلمه، <span class="lime">ويشتغل وهو يسمعك</span></h2>
 <div class="row" style="margin-top:50px"><div class="fact" data-s="2"><span class="e">📊</span><div><b>شرائح</b></div></div><div class="fact" data-s="2"><span class="e">📄</span><div><b>مستند</b></div></div><div class="fact" data-s="2"><span class="e">📋</span><div><b>يعدّل جدول</b></div></div></div>
 <div class="chip" data-s="3" style="margin-top:40px"><div class="wave"><b></b><b></b><b></b><b></b><b></b></div> وهو يكمل يسمعك</div></div>
<div class="sc" id="s8"><div class="impact" data-s="1"><div class="t">وش يغيّر في شغلك؟</div>
 <div class="q">عملاءك من جنسيات مختلفة؟ صار التفاهم معهم <span class="lime">أسهل.</span></div>
 <div class="ex" data-s="2">💡 جرّبها مع أول عميل ما يتكلم عربي</div></div></div>
<div class="sc end" id="s9"><h2 data-s="1">جرّبها</h2>
 <div class="mut" data-s="1" style="font-size:36px;font-weight:700;margin-top:14px">وقول لنا وش صار معك</div>
 <div class="cta" data-s="2">شاركنا في المجتمع</div></div>
''',
ev=[(0,"scene('s1');step(1)"),(1.2,"step(2)"),
(2.77,"scene('s2');step(1)"),(4.0,"step(2)"),(5.4,"l3(1)"),
(6.08,"scene('s3');step(1)"),(7.66,"step(2)"),(9.64,"setHTML('tb','كم سعره؟')"),
(13.58,"scene('s4');step(1)"),(14.74,"step(2)"),(17.18,"step(3)"),(20.84,"step(4)"),
(23.0,"scene('s5');step(1)"),(26.56,"step(2)"),
(28.56,"scene('s6');step(1)"),(29.9,"count('cn',15,50,1800);step(2)"),
(33.0,"scene('s7');step(1)"),(34.98,"step(2)"),(38.5,"step(3)"),
(39.84,"l3(0);scene('s8');step(1)"),(43.16,"step(2)"),
(44.56,"scene('s9');step(1)"),(45.5,"step(2)")])
