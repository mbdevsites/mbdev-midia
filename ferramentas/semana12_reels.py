"""Semana 12: Reel de terça (portfólio escritório de advocacia, simulação: janeiro, contrato de aluguel novo,
procurou advogado no almoço e mandou mensagem pelo site) e Reel de quinta (bastidores só com texto:
as 4 perguntas que eu faço antes de começar um site). Frase grande no quadro 0, movimento desde o início, ~13-15 s.
Uso: PYTHONPATH=ferramentas python3 semana12_reels.py <pasta_saida> S12b S12d"""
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
def S(html,extra=""): return f'<div style="{extra}">{html}</div>'
def TAG(text,color): return f'<div class="abs" style="left:90px;top:200px;display:flex;align-items:center;gap:18px"><div style="width:64px;height:64px;border-radius:32px;background:{BOR};display:flex;align-items:center;justify-content:center">{PLAY}</div><div class="tag" style="color:{color}">{text}</div></div>'

def reelS12b():
    css=f".stage{{background:{PRE}}}@keyframes drift{{from{{transform:scale(1.0)}}to{{transform:scale(1.03)}}}}"
    note=(f'<div style="margin-top:80px;background:#1A1D24;border-radius:36px;padding:36px 40px;{A(("pop",.5,.35))}">'
          f'<div style="display:flex;justify-content:space-between;font-family:Outfit;font-weight:600;font-size:30px;letter-spacing:3px;color:{BEG}"><span>PROPRIETÁRIO</span><span style="letter-spacing:0;font-family:Inter;font-weight:400;color:#9A9CA6">8:12</span></div>'
          f'<div style="font-family:Inter;font-size:42px;line-height:1.35;color:#fff;margin-top:20px">O contrato novo chega amanhã. Leia com atenção, mudou bastante coisa.</div></div>')
    line2=R(1.3,f'<div style="{H(84)}">Ele procurou um advogado no {ACC("almoço.")}</div>',";margin-top:80px")
    body=TAG("PORTFÓLIO · SIMULAÇÃO",BEG)+scene(0,3.0,f'<div class="abs" style="left:90px;right:90px;top:430px;display:flex;flex-direction:column;animation:drift 3s linear both">'+S(f'<div style="{H(116)}">Janeiro. O aluguel {ACC("venceu.")}</div>')+note+line2+'</div>')
    kf,ph=phone("advocacia",290,700,500,"#1A1D24",A(("rise",.8,3.1)),pan=(1.0,1.04,0,0,3.4,4.6))
    css+=kf
    lab=f'<div class="abs" style="left:90px;right:90px;top:330px">'+R(3.1,f'<div style="{H(84)}">Em segundos, ele {ACC("confiou.")}</div>')+'</div>'
    chips=chip("Diz logo o que faz","left:40px;top:800px",4.0)+chip("Visual sério, sem exagero","right:30px;top:1240px",5.0)+chip("Fale Conosco a um toque","left:60px;top:1570px",6.0)
    body+=scene(3.0,8.0,lab+ph+chips)
    body+=f'<div class="abs" style="inset:0;background:{BOR};{A(("wipe",.6,8.0),("fadeout",.3,10.3))}"><div class="abs" style="left:90px;right:90px;top:660px">'+R(8.4,f'<div style="{H(104)}">Mandou mensagem antes de voltar ao {ACC("trabalho.")}</div>')+'</div></div>'
    body+=endcard(10.4,'Confiança se decide em <span class="acc" style="color:#E9DCD8">segundos.</span>',"Comente CONFIANÇA · a gente te responde")
    return page(body,css),13.4

def reelS12d():
    css=f".stage{{background:{BEC}}}@keyframes drift{{from{{transform:scale(1.0)}}to{{transform:scale(1.03)}}}}"
    FG=PRE; PS="font-family:Inter;font-size:42px;line-height:1.4;color:#3A3C44;margin-top:36px"
    intro=(f'<div class="abs" style="left:90px;right:90px;top:560px;animation:drift 2.8s linear both">'
           +S(f'<div style="font-family:Outfit;font-weight:600;font-size:44px;letter-spacing:2px;color:{BOR};margin-bottom:40px">ANTES DA PRIMEIRA TELA</div>')
           +S(f'<div style="{H(116,FG)}">Eu faço 4 {ACC("perguntas",BOR)} antes de começar o seu site.</div>')+'</div>')
    body=TAG("BASTIDORES · EM PRIMEIRA PESSOA",BOR)+scene(0,2.8,intro)
    Q=[("01","O que você faz, em uma frase?","Se coube numa frase, cabe no topo do site."),
       ("02","Quem é o seu cliente?","Eu escrevo para ele, não para todo mundo."),
       ("03","O que ele deve fazer no site?","Chamar no WhatsApp, agendar ou comprar: um caminho só."),
       ("04","Que sites você admira?","Referências me ajudam a acertar o seu jeito.")]
    t=3.0; step=2.2
    for n,q,s in Q:
        card=(f'<div style="background:#fff;border:3px solid {LN};border-radius:36px;padding:50px 56px 56px;{A(("rise",.45,t+.05))}">'
              f'<div style="font-family:Outfit;font-weight:700;font-size:170px;line-height:.85;letter-spacing:-7px;color:{BOR}">{n}</div>'
              f'<div style="{H(84,FG)};margin-top:36px">{q}</div></div>')
        prog="".join(f'<div style="width:{90 if j==int(n)-1 else 22}px;height:22px;border-radius:11px;background:{BOR if j<int(n) else LN}"></div>' for j in range(4))
        body+=scene(t,t+step,f'<div class="abs" style="left:70px;right:70px;top:500px">'+card+R(t+.4,s,PS+";padding:0 20px")+f'<div style="display:flex;gap:14px;margin:64px 20px 0">{prog}</div></div>')
        t+=step
    body+=endcard(t,'Todo site bom começa por uma boa <span class="acc" style="color:#E9DCD8">conversa.</span>',"Responda a 1ª pergunta nos comentários")
    return page(body,css),t+2.8

async def main(which):
    for name in which:
        html,dur=globals()["reel"+name]()
        await render(html,OUT/f"reel{name}.mp4",dur,stills=[(x,f"reel{name}_{x}.png") for x in (0.0,1.5,2.5,4.0,6.5,8.0,9.5,11.0,13.0)])
        print(name,dur)
if __name__=='__main__': OUT.mkdir(parents=True,exist_ok=True); asyncio.run(main(sys.argv[2:]))
