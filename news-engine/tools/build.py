import json,sys
# Monetify news video template. build(id) -> /home/claude/rec/news{id}.html
CSS = r"""
@font-face{font-family:'Tajawal';font-weight:500;src:url(fonts/tajawal-arabic-500-normal.woff2)}
@font-face{font-family:'Tajawal';font-weight:700;src:url(fonts/tajawal-arabic-700-normal.woff2)}
@font-face{font-family:'Tajawal';font-weight:800;src:url(fonts/tajawal-arabic-800-normal.woff2)}
@font-face{font-family:'Tajawal';font-weight:500;src:url(fonts/tajawal-latin-500-normal.woff2);unicode-range:U+0000-00FF}
@font-face{font-family:'Tajawal';font-weight:700;src:url(fonts/tajawal-latin-700-normal.woff2);unicode-range:U+0000-00FF}
@font-face{font-family:'Tajawal';font-weight:800;src:url(fonts/tajawal-latin-800-normal.woff2);unicode-range:U+0000-00FF}
:root{--bg:#070B16;--s1:#0F1626;--s2:#16203A;--ln:#ffffff18;--mut:#93A0BA;--lime:#A8E85C;--gr:#2BB673;--red:#FF4D4D;--or:#D97757}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1920px;height:1080px;overflow:hidden;background:var(--bg);color:#fff;font-family:Tajawal,sans-serif;direction:rtl}
.bg{position:absolute;inset:0;background:
 radial-gradient(900px 520px at 78% 18%,#2BB67322,transparent 70%),
 radial-gradient(800px 600px at 10% 90%,#A8E85C14,transparent 70%),
 linear-gradient(115deg,transparent 0 58%,#2BB6730d 58% 66%,transparent 66% 72%,#A8E85C0a 72% 76%,transparent 76%),
 var(--bg)}
.grid{position:absolute;inset:0;background-image:linear-gradient(var(--ln) 1px,transparent 1px),linear-gradient(90deg,var(--ln) 1px,transparent 1px);background-size:80px 80px;opacity:.35;mask-image:radial-gradient(ellipse at center,#000 30%,transparent 80%)}
.scan{position:absolute;left:0;right:0;height:220px;background:linear-gradient(#ffffff00,#ffffff06,#ffffff00);animation:scan 6s linear infinite}
@keyframes scan{from{top:-220px}to{top:1080px}}
/* top bar */
.top{position:absolute;top:44px;right:64px;left:64px;display:flex;align-items:center;justify-content:space-between;z-index:20}
.brand{display:flex;align-items:center;gap:16px;font-weight:800;font-size:30px}
.brand .m{width:52px;height:52px;border-radius:12px;background:var(--lime);color:#07110a;display:grid;place-items:center;font-size:30px;font-weight:800}
.brand small{display:block;font-size:18px;color:var(--mut);font-weight:500;margin-top:2px}
.live{display:flex;align-items:center;gap:12px;background:#ffffff0d;border:1px solid var(--ln);padding:10px 20px;border-radius:999px;font-weight:700;font-size:22px}
.live i{width:12px;height:12px;border-radius:50%;background:var(--red);box-shadow:0 0 0 0 #ff4d4d88;animation:pulse 1.4s infinite}
@keyframes pulse{70%{box-shadow:0 0 0 14px #ff4d4d00}100%{box-shadow:0 0 0 0 #ff4d4d00}}
/* ticker */
.tick{position:absolute;bottom:0;left:0;right:0;height:64px;background:#0B1222;border-top:2px solid var(--lime);display:flex;align-items:center;z-index:25;overflow:hidden}
.tick b{position:absolute;right:0;top:0;z-index:2;height:100%;display:flex;align-items:center;padding:0 34px;background:var(--lime);color:#07110a;font-weight:800;font-size:26px;white-space:nowrap}
.tick .run{position:absolute;right:0;top:0;height:64px;display:flex;align-items:center;white-space:nowrap;font-size:24px;font-weight:700;color:#dfe6f3;animation:run 60s linear infinite}
.tick .run span{color:var(--lime);margin:0 26px}
@keyframes run{from{transform:translateX(0)}to{transform:translateX(50%)}}
/* captions */
.cap{position:absolute;left:0;right:0;top:922px;text-align:center;font-weight:800;font-size:40px;line-height:1.5;padding:0 240px;z-index:30;text-shadow:0 2px 14px #000}
.cap span{opacity:.92}.cap .on{color:var(--lime);opacity:1}
/* lower third */
.l3{position:absolute;right:64px;top:770px;display:flex;align-items:stretch;z-index:22;transform:translateX(120%);transition:transform .6s cubic-bezier(.2,.9,.2,1)}
.l3.in{transform:none}
.l3 .tag{background:var(--red);color:#fff;font-weight:800;font-size:24px;padding:0 22px;display:flex;align-items:center;border-radius:0 10px 10px 0}
.l3 .hl{background:#fff;color:#0A0E1A;font-weight:800;font-size:34px;padding:12px 30px;border-radius:10px 0 0 10px;max-width:1300px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.l3 .src{position:absolute;top:-40px;right:0;font-size:20px;font-weight:700;color:var(--mut);display:flex;gap:10px;align-items:center}
.dotc{width:14px;height:14px;border-radius:4px;background:var(--or);display:inline-block}
/* stage */
.sc{position:absolute;left:64px;right:64px;top:140px;height:600px;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0;transform:translateY(30px) scale(.98);transition:opacity .45s,transform .6s cubic-bezier(.2,.9,.2,1);pointer-events:none}
.sc.on{opacity:1;transform:none}
[data-s]{opacity:0;transform:translateY(18px);transition:opacity .4s,transform .5s cubic-bezier(.2,.9,.2,1)}
[data-s].v{opacity:1;transform:none}
h1{font-size:92px;font-weight:800;line-height:1.15;text-align:center}
h2{font-size:64px;font-weight:800;text-align:center;line-height:1.2}
.lime{color:var(--lime)}.mut{color:var(--mut)}
.chip{display:inline-flex;align-items:center;gap:12px;background:var(--s2);border:1px solid var(--ln);padding:12px 26px;border-radius:999px;font-weight:700;font-size:30px}
.row{display:flex;gap:26px;justify-content:center;align-items:center;flex-wrap:wrap}
.ic{width:120px;height:120px;border-radius:28px;background:var(--s1);border:1px solid var(--ln);display:grid;place-items:center;font-size:58px}
.stamp{display:inline-block;border:4px solid var(--red);color:var(--red);font-weight:800;font-size:40px;padding:6px 26px;border-radius:12px;transform:rotate(-6deg);letter-spacing:1px}
.big{font-size:120px;font-weight:800;direction:ltr}
.srcpill{display:inline-flex;align-items:center;gap:14px;font-size:32px;font-weight:800;background:#ffffff0e;border:1px solid var(--ln);padding:12px 26px;border-radius:16px}
.srcpill .lg{width:44px;height:44px;border-radius:10px;background:var(--or);display:grid;place-items:center;color:#fff;font-size:28px}
/* window mock */
.win{width:1100px;height:470px;background:#F4F6FA;border-radius:22px;box-shadow:0 30px 80px #000a;overflow:hidden;color:#1a2233;position:relative;direction:rtl}
.win .bar{height:52px;background:#E6EAF1;display:flex;align-items:center;gap:10px;padding:0 20px;direction:ltr}
.win .bar i{width:14px;height:14px;border-radius:50%;background:#FF5F57}.win .bar i:nth-child(2){background:#FEBC2E}.win .bar i:nth-child(3){background:#28C840}
.win .bar span{margin-left:18px;font-size:20px;color:#6a7488;font-weight:700}
.win .body{padding:30px 44px;font-size:30px;line-height:1.7;font-weight:500}
.win .fld{border-bottom:1px solid #d9dee8;padding:6px 0;color:#6a7488;font-size:24px}
.typed{color:#111;min-height:120px;margin-top:16px}
.caret{display:inline-block;width:3px;height:36px;background:#1a73e8;vertical-align:middle;animation:blink 1s steps(2) infinite}
@keyframes blink{50%{opacity:0}}
.keyhold{position:absolute;bottom:26px;left:30px;display:flex;align-items:center;gap:16px;background:#0A0E1A;color:#fff;padding:14px 24px;border-radius:16px;font-size:24px;font-weight:700}
.kbd{background:#fff;color:#0A0E1A;border-radius:8px;padding:4px 14px;font-weight:800;box-shadow:0 4px 0 #9aa}
.wave{display:flex;gap:5px;align-items:center;height:40px}
.wave b{width:6px;border-radius:3px;background:var(--lime);animation:wv 0.9s ease-in-out infinite}
.wave b:nth-child(2){animation-delay:.1s}.wave b:nth-child(3){animation-delay:.2s}.wave b:nth-child(4){animation-delay:.3s}.wave b:nth-child(5){animation-delay:.4s}
@keyframes wv{0%,100%{height:8px}50%{height:38px}}
.toolchips{position:absolute;top:70px;left:30px;display:flex;flex-direction:column;gap:12px}
.toolchips div{background:#0A0E1A;color:#fff;border-radius:12px;padding:10px 18px;font-size:22px;font-weight:700;border:2px solid var(--lime)}
.strike{text-decoration:line-through;color:#c0392b}
/* fact board */
.facts{display:grid;grid-template-columns:repeat(2,560px);gap:26px}
.fact{background:var(--s1);border:1px solid var(--ln);border-radius:22px;padding:26px 30px;display:flex;gap:22px;align-items:center}
.fact .e{font-size:48px}.fact b{display:block;font-size:34px;font-weight:800}.fact small{font-size:24px;color:var(--mut);font-weight:500}
.fact.no{border-color:#ff4d4d55}.fact.no b{color:#ff8a8a}
.fact.ok{border-color:#A8E85C66}
/* impact */
.impact{width:1240px;background:linear-gradient(135deg,#16203A,#0F1626);border:2px solid var(--lime);border-radius:28px;padding:40px 52px}
.impact .t{font-size:30px;font-weight:800;color:var(--lime);margin-bottom:14px}
.impact .q{font-size:52px;font-weight:800;line-height:1.35}
.impact .ex{margin-top:22px;display:inline-block;background:#ffffff10;border-radius:14px;padding:12px 20px;font-size:28px;font-weight:700}
/* phone */
.phone{width:330px;height:560px;border-radius:46px;background:#0b0f1a;border:10px solid #222a3d;box-shadow:0 30px 80px #000a;position:relative;overflow:hidden}
.phone .scr{position:absolute;inset:0;background:linear-gradient(#141c30,#0c1220);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;padding:24px}
.person{width:220px;text-align:center}
.person .av{width:150px;height:150px;border-radius:50%;margin:0 auto 14px;background:var(--s2);border:2px solid var(--ln);display:grid;place-items:center;font-size:76px}
.bub{background:#fff;color:#0A0E1A;border-radius:20px;padding:14px 20px;font-size:26px;font-weight:700;max-width:320px;position:relative}
.bub.g{background:var(--lime)}
.arr{font-size:60px;color:var(--lime);font-weight:800}
.counter{display:flex;align-items:center;gap:50px;direction:ltr}
.counter .old{font-size:120px;font-weight:800;color:#5d6a86;text-decoration:line-through;text-decoration-thickness:6px}
.counter .new{font-size:200px;font-weight:800;color:var(--lime);text-shadow:0 0 60px #A8E85C55}
.end .cta{margin-top:30px;background:var(--lime);color:#07110a;font-size:40px;font-weight:800;padding:20px 44px;border-radius:18px}
"""

JS = r"""
const $=s=>document.querySelector(s);let capT;
window.scene=id=>{document.querySelectorAll('.sc').forEach(e=>e.classList.toggle('on',e.id===id));};
window.step=n=>{const sc=document.querySelector('.sc.on');if(!sc)return;sc.querySelectorAll('[data-s]').forEach(e=>{if(+e.dataset.s<=n)e.classList.add('v')})};
window.l3=on=>$('#l3').classList.toggle('in',on);
window.type=(id,txt,ms)=>{const el=$('#'+id);let i=0;const n=txt.length;const t0=performance.now();clearInterval(el._t);el._t=setInterval(()=>{const k=Math.min(n,Math.floor((performance.now()-t0)/ms*n));el.innerHTML=txt.slice(0,k)+'<span class="caret"></span>';if(k>=n)clearInterval(el._t)},40)};
window.setHTML=(id,h)=>{const el=$('#'+id);clearInterval(el._t);el.innerHTML=h};
window.count=(id,a,b,ms)=>{const el=$('#'+id);const t0=performance.now();const f=()=>{const p=Math.min(1,(performance.now()-t0)/ms);el.textContent=Math.round(a+(b-a)*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f)};f()};
window.say=(text,ms)=>{clearInterval(capT);const w=text.split(/\s+/).filter(Boolean);const per=ms/w.length;const t0=performance.now();const N=7;
 const draw=()=>{const k=Math.min(w.length-1,Math.floor((performance.now()-t0)/per));const g=Math.floor(k/N)*N;
  $('#cap').innerHTML=w.slice(g,g+N).map((x,j)=>`<span class="${g+j===k?'on':''}">${x}</span>`).join(' ');if(performance.now()-t0>ms)clearInterval(capT)};draw();capT=setInterval(draw,50)};
"""

def page(n):
    t=n['ticker']
    run=''.join(f'{x}<span>●</span>' for x in t*6)
    return f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="bg"></div><div class="grid"></div><div class="scan"></div>
<div class="top"><div class="brand"><div class="m">M</div><div>أخبار مونتفاي<small>جديد الذكاء الاصطناعي</small></div></div><div class="live"><i></i>{n['date']}</div></div>
{n['scenes']}
<div class="l3" id="l3"><div class="src"><span class="dotc"></span>{n['src']} · {n['date']}</div><div class="hl">{n['headline']}</div><div class="tag">جديد</div></div>
<div class="cap" id="cap"></div>
<div class="tick"><b>آخر الأخبار</b><div class="run">{run}</div></div>
<script>{JS}</script></body></html>"""

if __name__=='__main__':
    sys.path.insert(0,'/home/claude/news')
    import items
    for k,n in items.N.items():
        open(f'/home/claude/rec/news{k}.html','w').write(page(n))
        print('wrote',k)
