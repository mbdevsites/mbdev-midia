"""Semana 9: Reel de terça (portfólio barbearia, simulação: confraternização na sexta, ele agenda às 23h pelo site) e Reel de quinta
(bastidores só com texto: 5 coisas que eu testo antes de um site ir ao ar).
Mudança pelas métricas (Reel 04/12: 81% de pulos, 7,5 s de 18,7 s assistidos): gancho já visível no 1º quadro e Reels com ~13 s.
Uso: PYTHONPATH=ferramentas python3 semana09_reels.py <pasta_saida> S9b S9d"""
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

def reelS9b():
    css=f".stage{{background:{PRE}}}"
    tg=f'<div class="abs" style="left:90px;top:200px;display:flex;align-items:center;gap:18px"><div style="width:64px;height:64px;border-radius:32px;background:{BOR};display:flex;align-items:center;justify-content:center">{PLAY}</div><div class="tag" style="color:{BEG}">PORTFÓLIO · SIMULAÇÃO</div></div>'
    notif=(f'<div style="margin-top:80px;display:flex;gap:26px;align-items:center;background:#1A1D24;border-radius:36px;padding:30px 36px;{A(("pop",.5,.6))}">'
           f'<div style="flex:none;width:84px;height:84px;border-radius:22px;background:#25D366;display:flex;align-items:center;justify-content:center;font-family:Outfit;font-weight:700;font-size:40px;color:#fff">G</div>'
           f'<div><div style="font-family:Outfit;font-weight:600;font-size:30px;color:#fff">Grupo da firma</div>'
           f'<div style="font-family:Inter;font-size:38px;line-height:1.3;color:#C9C3C6;margin-top:6px">Confraternização sexta, 20h. Ninguém falta! 🎉</div></div></div>')
    body=tg+scene(0,3.2,f'<div class="abs" style="left:90px;right:90px;top:480px;display:flex;flex-direction:column">'+S(f'<div style="{H(120)}">23h de terça. Ele precisa de um corte até {ACC("sexta.")}</div>')+notif+'</div>')
    kf,ph=phone("barbearia",290,700,500,"#1A1D24",A(("rise",.8,3.3)),pan=(1.0,1.0,0,0,0,1))
    css+=kf
    lab=f'<div class="abs" style="left:90px;right:90px;top:330px">'+R(3.3,f'<div style="{H(84)}">A barbearia está fechada. O site, {ACC("não.")}</div>')+'</div>'
    chips=chip("Horário logo no topo","left:40px;top:760px",4.4)+chip("Agendar horário a um toque","right:40px;top:1240px",5.5)+chip("WhatsApp como segunda opção","left:60px;top:1560px",6.6)
    body+=scene(3.2,8.6,lab+ph+chips)
    body+=f'<div class="abs" style="inset:0;background:{BOR};{A(("wipe",.6,8.6),("fadeout",.3,10.9))}"><div class="abs" style="left:90px;right:90px;top:660px">'+R(9.0,f'<div style="{H(104)}">Agendou às 23h04. Sem esperar ninguém {ACC("responder.")}</div>')+'</div></div>'
    body+=endcard(11.0,'Seu site atende até quando você <span class="acc" style="color:#E9DCD8">descansa.</span>',"Comente AGENDA · a gente te responde")
    return page(body,css),14.0

def reelS9d():
    css=f".stage{{background:{BEC}}}@keyframes draw{{from{{stroke-dashoffset:60}}to{{stroke-dashoffset:0}}}}"
    FG=PRE; PS="font-family:Inter;font-size:42px;line-height:1.4;color:#3A3C44;margin-top:36px"
    tg=f'<div class="abs" style="left:90px;top:200px;display:flex;align-items:center;gap:18px"><div style="width:64px;height:64px;border-radius:32px;background:{BOR};display:flex;align-items:center;justify-content:center">{PLAY}</div><div class="tag" style="color:{BOR}">BASTIDORES · EM PRIMEIRA PESSOA</div></div>'
    body=tg+scene(0,2.7,f'<div class="abs" style="left:90px;right:90px;top:620px">'+S(f'<div style="{H(120,FG)}">Antes de um site ir ao ar, eu testo {ACC("5 coisas.",BOR)}</div>')+'</div>')
    Q=[("01","Abro no celular.","No meu e no de outra pessoa. Quase todo cliente chega por ali."),
       ("02","Toco em cada botão.","Todo “Chamar no WhatsApp” precisa abrir a conversa certa."),
       ("03","Envio o formulário.","E confiro se a mensagem chegou mesmo no seu e-mail."),
       ("04","Mando o link no WhatsApp.","Para ver se a prévia mostra o seu nome e uma boa imagem."),
       ("05","Meço a velocidade.","No PageSpeed Insights, a ferramenta gratuita do Google.")]
    t=2.9; step=1.9
    for n,q,s in Q:
        card=(f'<div style="background:#fff;border:3px solid {LN};border-radius:36px;padding:50px 56px 56px;{A(("rise",.45,t+.05))}">'
              f'<div style="display:flex;align-items:center;justify-content:space-between"><div style="font-family:Outfit;font-weight:700;font-size:170px;line-height:.85;letter-spacing:-7px;color:{BOR}">{n}</div>'
              f'<svg width="76" height="76" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="{BOR}"/><path d="M6.5 12.5l3.5 3.5 7.5-8" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="60" style="animation:draw .4s ease-out {t+1.0}s both"/></svg></div>'
              f'<div style="{H(92,FG)};margin-top:36px">{q}</div></div>')
        prog="".join(f'<div style="width:{90 if j==int(n)-1 else 22}px;height:22px;border-radius:11px;background:{BOR if j<int(n) else LN}"></div>' for j in range(5))
        body+=scene(t,t+step,f'<div class="abs" style="left:70px;right:70px;top:500px">'+card+R(t+.45,s,PS+";padding:0 20px")+f'<div style="display:flex;gap:14px;margin:64px 20px 0">{prog}</div></div>')
        t+=step
    body+=endcard(t,'Site no ar é site <span class="acc" style="color:#E9DCD8">testado.</span>',"Quer um site assim? Link na bio")
    return page(body,css),t+3.0

async def main(which):
    for name in which:
        html,dur=globals()["reel"+name]()
        await render(html,OUT/f"reel{name}.mp4",dur,stills=[(x,f"reel{name}_{x}.png") for x in (0.0,1.5,2.5,5.0,7.5,9.8,12.5)])
        print(name,dur)
if __name__=='__main__': OUT.mkdir(parents=True,exist_ok=True); asyncio.run(main(sys.argv[2:]))
