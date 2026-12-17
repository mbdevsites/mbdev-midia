"""Semana 10: Reel de terça (portfólio pediatra, simulação: 3 pediatras indicadas, só uma tinha site) e Reel de quinta
(bastidores só com texto: 24/12, antes do recesso eu confiro os sites dos clientes).
Mudança pelas métricas (Reels de 04/12 e 09/12: 83% e 78% de pulos nos 3 primeiros segundos): frase curta e grande já no
quadro 0, movimento desde o início, Reels de ~13-14 s.
Uso: PYTHONPATH=ferramentas python3 semana10_reels.py <pasta_saida> S10b S10d"""
import sys, asyncio, pathlib
from reel import *
OUT=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(".")
BOR,BEG,BEC,PRE,LN="#6D1220","#E9DCD8","#F5EFED","#080C14","#D9C9C4"
def ACC(w,c=BEG): return f'<span class="acc" style="color:{c}">{w}</span>'
def H(sz,c="#FFFFFF"): return f"font-family:Outfit;font-weight:700;font-size:{sz}px;letter-spacing:-3px;line-height:1.04;color:{c}"
def scene(t0,t1,inner,style="inset:0"):
    out=(("fadeout",.3,t1),) if t1 else ()
    anims=((("fade",.01,t0),) if t0>0 else ())+out
    return f'<div class="abs" style="{style};{A(*anims) if anims else ""}">{inner}</div>'
def R(t,html,extra=""): return f'<div style="{A(("rise",.55,t))}{extra}">{html}</div>'
def S(html,extra=""): return f'<div style="{extra}">{html}</div>'   # estático: visível no quadro 0
def TAG(text,color): return f'<div class="abs" style="left:90px;top:200px;display:flex;align-items:center;gap:18px"><div style="width:64px;height:64px;border-radius:32px;background:{BOR};display:flex;align-items:center;justify-content:center">{PLAY}</div><div class="tag" style="color:{color}">{text}</div></div>'

def reelS10b():
    css=f".stage{{background:{PRE}}}@keyframes drift{{from{{transform:scale(1.0)}}to{{transform:scale(1.03)}}}}"
    msg=(f'<div style="margin-top:80px;display:flex;gap:26px;align-items:flex-start;background:#1A1D24;border-radius:36px;padding:32px 36px;{A(("pop",.5,.35))}">'
         f'<div style="flex:none;width:84px;height:84px;border-radius:22px;background:#25D366;display:flex;align-items:center;justify-content:center;font-family:Outfit;font-weight:700;font-size:40px;color:#fff">M</div>'
         f'<div><div style="font-family:Outfit;font-weight:600;font-size:30px;color:#fff">Mães da turma B</div>'
         f'<div style="font-family:Inter;font-size:38px;line-height:1.35;color:#C9C3C6;margin-top:6px">Indico a Dra. Mariana, a Dra. Paula ou a Dra. Sílvia. As três são ótimas!</div></div></div>')
    line2=R(1.3,f'<div style="{H(84)}">Ela pesquisou as {ACC("três.")}</div>',";margin-top:80px")
    body=TAG("PORTFÓLIO · SIMULAÇÃO",BEG)+scene(0,3.0,f'<div class="abs" style="left:90px;right:90px;top:430px;display:flex;flex-direction:column;animation:drift 3s linear both">'+S(f'<div style="{H(116)}">3 pediatras indicadas. Qual {ACC("escolher?")}</div>')+msg+line2+'</div>')
    kf,ph=phone("pediatra",290,700,500,"#1A1D24",A(("rise",.8,3.1)),pan=(1.0,1.0,0,0,0,1))
    css+=kf
    lab=f'<div class="abs" style="left:90px;right:90px;top:330px">'+R(3.1,f'<div style="{H(84)}">Só uma tinha {ACC("site.")}</div>')+'</div>'
    chips=chip("Horário e telefone no topo","left:40px;top:780px",4.0)+chip("Do nascimento à adolescência","right:30px;top:1230px",5.0)+chip("Agendar consulta a um toque","left:50px;top:1560px",6.0)
    body+=scene(3.0,8.0,lab+ph+chips)
    body+=f'<div class="abs" style="inset:0;background:{BOR};{A(("wipe",.6,8.0),("fadeout",.3,10.3))}"><div class="abs" style="left:90px;right:90px;top:660px">'+R(8.4,f'<div style="{H(104)}">Ela marcou com quem conseguiu {ACC("conhecer")} antes.</div>')+'</div></div>'
    body+=endcard(10.4,'Seu site apresenta você antes da primeira <span class="acc" style="color:#E9DCD8">conversa.</span>',"Comente SITE · a gente te responde")
    return page(body,css),13.2

def reelS10d():
    css=f".stage{{background:{BEC}}}@keyframes draw{{from{{stroke-dashoffset:60}}to{{stroke-dashoffset:0}}}}@keyframes drift{{from{{transform:scale(1.0)}}to{{transform:scale(1.03)}}}}"
    FG=PRE; PS="font-family:Inter;font-size:42px;line-height:1.4;color:#3A3C44;margin-top:36px"
    intro=(f'<div class="abs" style="left:90px;right:90px;top:560px;animation:drift 2.8s linear both">'
           +S(f'<div style="font-family:Outfit;font-weight:600;font-size:44px;letter-spacing:2px;color:{BOR};margin-bottom:40px">24 DE DEZEMBRO</div>')
           +S(f'<div style="{H(116,FG)}">Antes do recesso, eu confiro os sites dos {ACC("clientes.",BOR)}</div>')+'</div>')
    body=TAG("BASTIDORES · EM PRIMEIRA PESSOA",BOR)+scene(0,2.8,intro)
    Q=[("01","Backup feito.","Uma cópia do site guardada, pronta para qualquer imprevisto."),
       ("02","Cadeado em dia.","O certificado de segurança, aquele cadeado ao lado do endereço, precisa estar válido."),
       ("03","Plugins atualizados.","Peças do WordPress em dia fecham brechas de segurança."),
       ("04","Formulário chegando.","Envio uma mensagem de teste e confiro se ela chegou no e-mail.")]
    t=3.0; step=1.8
    for n,q,s in Q:
        card=(f'<div style="background:#fff;border:3px solid {LN};border-radius:36px;padding:50px 56px 56px;{A(("rise",.45,t+.05))}">'
              f'<div style="display:flex;align-items:center;justify-content:space-between"><div style="font-family:Outfit;font-weight:700;font-size:170px;line-height:.85;letter-spacing:-7px;color:{BOR}">{n}</div>'
              f'<svg width="76" height="76" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="{BOR}"/><path d="M6.5 12.5l3.5 3.5 7.5-8" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="60" style="animation:draw .4s ease-out {t+.9}s both"/></svg></div>'
              f'<div style="{H(92,FG)};margin-top:36px">{q}</div></div>')
        prog="".join(f'<div style="width:{90 if j==int(n)-1 else 22}px;height:22px;border-radius:11px;background:{BOR if j<int(n) else LN}"></div>' for j in range(4))
        body+=scene(t,t+step,f'<div class="abs" style="left:70px;right:70px;top:500px">'+card+R(t+.4,s,PS+";padding:0 20px")+f'<div style="display:flex;gap:14px;margin:64px 20px 0">{prog}</div></div>')
        t+=step
    body+=f'<div class="abs" style="inset:0;background:{BOR};{A(("wipe",.6,t),("fadeout",.3,t+2.0))}"><div class="abs" style="left:90px;right:90px;top:720px">'+R(t+.4,f'<div style="{H(120)}">Tudo certo. Aí sim: feliz {ACC("Natal.")}</div>')+'</div></div>'
    t+=2.1
    body+=endcard(t,'Site no ar é site <span class="acc" style="color:#E9DCD8">acompanhado.</span>',"Quer um site assim? Link na bio")
    return page(body,css),t+2.8

async def main(which):
    for name in which:
        html,dur=globals()["reel"+name]()
        await render(html,OUT/f"reel{name}.mp4",dur,stills=[(x,f"reel{name}_{x}.png") for x in (0.0,1.0,2.5,5.0,7.0,9.0,11.0,12.8)])
        print(name,dur)
if __name__=='__main__': OUT.mkdir(parents=True,exist_ok=True); asyncio.run(main(sys.argv[2:]))
