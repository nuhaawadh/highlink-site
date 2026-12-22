import sys
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import build
CSS2 = r"""
/* ---- clipping-board style ---- */
.bg{background:
 radial-gradient(1200px 700px at 50% 40%,#1b2540 0%,#0b1120 70%),#0b1120}
.grid{opacity:.18}
.sc{top:120px;height:640px}
.paper{position:relative;background:#F4EFE6;color:#15181f;box-shadow:0 18px 40px #0009,0 2px 0 #fff8 inset;
 background-image:radial-gradient(#0000000a 1px,transparent 1.4px),linear-gradient(#fffdf8,#efe8da);background-size:6px 6px,100% 100%}
.torn{clip-path:polygon(0 3%,4% 0,9% 2%,15% 0,22% 3%,30% 1%,37% 3%,45% 0,53% 2%,61% 0,69% 3%,77% 1%,85% 3%,92% 0,100% 2%,99% 30%,100% 60%,98% 97%,92% 100%,85% 98%,77% 100%,69% 97%,61% 100%,53% 98%,45% 100%,37% 97%,30% 100%,22% 98%,15% 100%,9% 97%,3% 100%,0 96%,1% 60%,0 30%)}
.tape{position:absolute;width:150px;height:44px;background:#f1d98bcc;box-shadow:0 2px 4px #0003;top:-18px;left:50%;margin-left:-75px;transform:rotate(-4deg);z-index:3}
.tape.r{transform:rotate(7deg)}
.pin{position:absolute;top:-14px;left:50%;margin-left:-14px;width:28px;height:28px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff8a8a,#c62828);box-shadow:0 4px 6px #0006;z-index:3}
.note{padding:30px 34px 26px;min-width:330px;text-align:center}
.note b{display:block;font-size:40px;font-weight:800;line-height:1.25}
.note small{display:block;font-size:24px;font-weight:700;color:#5b5f6a;margin-top:6px}
.note .e{font-size:54px;display:block;margin-bottom:6px}
.y{background:#FBE68A}.lm{background:#CFF29A}.pk{background:#FFC9D2}.bl{background:#CFE3FF}
.y,.lm,.pk,.bl{background-image:radial-gradient(#00000008 1px,transparent 1.4px);background-size:6px 6px}
.clip{padding:44px 60px;text-align:center}
.clip h1{color:#111;font-size:104px}
.clip .kick{display:inline-block;background:#111;color:#fff;font-weight:800;font-size:30px;padding:6px 22px;margin-bottom:18px}
.redstamp{display:inline-block;border:6px double #D62828;color:#D62828;font-weight:800;font-size:46px;padding:6px 30px;border-radius:10px;transform:rotate(-8deg);background:#ffffff10;letter-spacing:1px;mix-blend-mode:normal}
.label{display:inline-block;background:#111;color:#fff;font-weight:800;font-size:28px;padding:8px 22px;transform:rotate(-2deg)}
.label.lime{background:var(--lime);color:#111}
.hl{background:linear-gradient(transparent 55%,#A8E85Caa 55%,#A8E85Caa 92%,transparent 92%);padding:0 6px}
.ann{width:820px;padding:34px 40px;text-align:right;direction:rtl}
.ann .who{display:flex;gap:14px;align-items:center;font-weight:800;font-size:28px;color:#333;margin-bottom:18px}
.ann .who .lg{width:48px;height:48px;border-radius:12px;background:var(--or);color:#fff;display:grid;place-items:center;font-size:28px}
.ann .who small{color:#888;font-weight:700;font-size:22px;margin-right:auto}
.ann .ttl{font-size:56px;font-weight:800;color:#111;direction:ltr;text-align:left;display:inline-block;position:relative}
.ann p{font-size:30px;font-weight:700;color:#444;margin-top:34px;line-height:1.5}
svg.mk{position:absolute;overflow:visible;pointer-events:none;z-index:4}
svg.mk path{fill:none;stroke:#E53935;stroke-width:7;stroke-linecap:round;stroke-dasharray:2200;stroke-dashoffset:2200}
.v svg.mk path,svg.mk.v path{animation:draw .9s ease-out forwards}
.v svg.mk.d2 path{animation-delay:.5s}
@keyframes draw{to{stroke-dashoffset:0}}
[data-s]{opacity:0;transform:scale(1.18) rotate(var(--r,0deg));transition:opacity .18s,transform .35s cubic-bezier(.3,1.6,.5,1)}
[data-s].v{opacity:1;transform:scale(1) rotate(var(--r,0deg))}
.board{position:relative;width:1700px;height:620px}
.abs{position:absolute}
.polaroid{background:#fbfaf7;padding:18px 18px 60px;box-shadow:0 18px 40px #0009}
.polaroid .cap2{position:absolute;bottom:14px;left:0;right:0;text-align:center;font-weight:800;font-size:26px;color:#333}
.sticker{white-space:nowrap;background:#111;color:#fff;border-radius:14px;padding:12px 20px;font-weight:800;font-size:24px;display:flex;gap:12px;align-items:center;box-shadow:0 8px 18px #0008}
.num{font-size:190px;font-weight:800;line-height:1;direction:ltr}
.scrib{position:relative;display:inline-block}
"""

def page(n):
    h=build.page(n)
    return h.replace('</style>',CSS2+'</style>',1)

def circ(w,h,x=0,y=0,cls=''):
    # hand-drawn ellipse around a w x h box
    return f'<svg class="mk {cls}" style="left:{x-30}px;top:{y-24}px" width="{w+60}" height="{h+48}"><path d="M{w*0.55+30},{8} C{w+40},{2} {w+64},{h*0.5+10} {w*0.8+30},{h+36} C{w*0.5},{h+56} {4},{h+40} {10},{h*0.45+20} C{14},{10} {w*0.4},{2} {w*0.62+30},{14}"/></svg>'

def arrow(x,y,w,h,flip=False,cls=''):
    d=f"M6,{h-10} C{w*0.3},{h*0.2} {w*0.7},{h*0.1} {w-14},{18} M{w-14},18 l-34,4 M{w-14},18 l-6,34"
    t='transform:scaleX(-1);' if flip else ''
    return f'<svg class="mk {cls}" style="left:{x}px;top:{y}px;{t}" width="{w}" height="{h}"><path d="{d}"/></svg>'

if __name__=='__main__':
    import items2
    for k,n in items2.N.items():
        open(f'/home/claude/rec/news{k}.html','w').write(page(n));print('wrote',k)
