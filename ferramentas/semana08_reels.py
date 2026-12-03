"""Semana 8: Reel de terça (portfólio advocacia, simulação: indicaram você, e a pessoa pesquisa antes de ligar) e Reel de quinta
(bastidores só com texto: as 4 perguntas que eu faço antes de desenhar qualquer site).
Uso: PYTHONPATH=ferramentas python3 semana08_reels.py <pasta_saida> S8b S8d"""
import sys, asyncio, pathlib
from reel import *
OUT=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(".")
BOR,BEG,BEC,PRE,LN="#6D1220","#E9DCD8","#F5EFED","#080C14","#D9C9C4"
def ACC(w,c=BEG): return f'<span class="acc" style="color:{c}">{w}</span>'
def H(sz,c="#FFFFFF"): return f"font-family:Outfit;font-weight:700;font-size:{sz}px;letter-spacing:-3px;line-height:1.04;color:{c}"
P="font-family:Inter;font-size:44px;line-height:1.4;color:#C9C3C6"
def scene(t0,t1,inner,style="inset:0"):
    out=(("fadeout",.3,t1),) if t1 else ()
    return f'<div class="abs" style="{style};{A(("fade",.01,t0),*out)}">{inner}</div>'
def R(t,html,extra=""): return f'<div style="{A(("rise",.55,t))}{extra}">{html}</div>'

def reelS8b():
    css=f".stage{{background:{PRE}}}"
    msg=(f'<div style="margin-top:70px;align-self:flex-start;max-width:820px;background:#1F2C26;border-radius:34px 34px 34px 10px;padding:30px 36px;{A(("pop",.5,1.0))}">'
         f'<div style="font-family:Outfit;font-weight:600;font-size:28px;color:#7FD3A6">Ana</div>'
         f'<div style="font-family:Inter;font-size:42px;line-height:1.35;color:#fff;margin-top:8px">Fala com a dra. Helena, ela resolveu o meu caso. 👍</div></div>')
    body=tag("PORTFÓLIO · SIMULAÇÃO",BEG)
    body+=scene(0,3.4,f'<div class="abs" style="left:90px;right:90px;top:520px;display:flex;flex-direction:column">'+R(.1,f'<div style="{H(118)}">Uma amiga indicou você. Antes de ligar, ele {ACC("pesquisa.")}</div>')+msg+'</div>')
    kf,ph=phone("advocacia",290,700,500,"#1A1D24",A(("rise",.8,3.5)),pan=(1.0,1.0,0,0,0,1))
    css+=kf
    lab=f'<div class="abs" style="left:90px;right:90px;top:300px">'+R(3.5,f'<div style="{H(84)}">E encontra um escritório de {ACC("verdade:")}</div>')+'</div>'
    chips=chip("Nome e marca com cara séria","left:50px;top:820px",4.7)+chip("Uma frase que acolhe","right:60px;top:1180px",6.0)+chip("Fale Conosco a um toque","left:40px;top:1500px",7.3)
    body+=scene(3.4,10.4,lab+ph+chips)
    body+=f'<div class="abs" style="inset:0;background:{BOR};{A(("wipe",.6,10.5),("fadeout",.3,13.6))}"><div class="abs" style="left:90px;right:90px;top:640px">'+R(10.9,f'<div style="{H(104)}">A indicação abriu a porta. O site fez ele {ACC("entrar.")}</div>')+'</div></div>'
    body+=endcard(13.7,'Sua indicação merece um site à <span class="acc" style="color:#E9DCD8">altura.</span>',"Comente SITE · a gente te responde")
    return page(body,css),16.7

def reelS8d():
    css=f".stage{{background:{BEC}}}@keyframes draw{{from{{stroke-dashoffset:60}}to{{stroke-dashoffset:0}}}}"
    FG=PRE; PS="font-family:Inter;font-size:42px;line-height:1.4;color:#3A3C44;margin-top:40px"
    body=tag("BASTIDORES · EM PRIMEIRA PESSOA",BOR)
    body+=scene(0,3.0,f'<div class="abs" style="left:90px;right:90px;top:620px">'+R(.1,f'<div style="{H(118,FG)}">Antes de desenhar qualquer tela, eu faço {ACC("4 perguntas.",BOR)}</div>')+'</div>')
    Q=[("01","Quem é o seu cliente?","Não é a mesma conversa com quem tem 25 ou 65 anos."),
       ("02","O que ele precisa fazer no site?","Ligar, agendar, comprar, pedir orçamento. Uma ação principal guia cada tela."),
       ("03","Que site você admira?","Pode ser de outra área. É ali que eu entendo o seu gosto."),
       ("04","O que você não quer de jeito nenhum?","Às vezes essa resposta diz mais que todas as outras.")]
    t=3.1
    for n,q,s in Q:
        card=(f'<div style="background:#fff;border:3px solid {LN};border-radius:36px;padding:56px 56px 60px;'
              f'{A(("rise",.55,t+.1))}">'
              f'<div style="display:flex;align-items:center;justify-content:space-between"><div class="tag" style="color:{BOR}">PERGUNTA</div>'
              f'<svg width="64" height="64" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="{BOR}"/><path d="M6.5 12.5l3.5 3.5 7.5-8" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="60" style="animation:draw .5s ease-out {t+1.9}s both"/></svg></div>'
              f'<div style="font-family:Outfit;font-weight:700;font-size:200px;line-height:.85;letter-spacing:-8px;color:{BOR};margin-top:40px">{n}</div>'
              f'<div style="{H(100,FG)};margin-top:36px">{q}</div></div>')
        prog="".join(f'<div style="width:{90 if j==int(n)-1 else 22}px;height:22px;border-radius:11px;background:{BOR if j<int(n) else LN}"></div>' for j in range(4))
        body+=scene(t,t+3.0,f'<div class="abs" style="left:70px;right:70px;top:460px">'+card+R(t+.9,s,PS+";padding:0 20px")+f'<div style="display:flex;gap:14px;margin:70px 20px 0">{prog}</div></div>')
        t+=3.1
    body+=endcard(t,'Todo site começa por uma boa <span class="acc" style="color:#E9DCD8">conversa.</span>',"Quer conversar? Link na bio")
    return page(body,css),t+3.0

def reelS8g():
    """Quarta 09/12 (pedido do usuário em 03/12): quem compra o domínio e a hospedagem é o cliente; a MBDev ajuda por ligação ou vídeo."""
    css=f".stage{{background:{BEC}}}@keyframes stamp{{0%{{opacity:0;transform:rotate(-8deg) scale(1.6)}}70%{{opacity:1;transform:rotate(-8deg) scale(.95)}}100%{{opacity:1;transform:rotate(-8deg) scale(1)}}}}"
    FG=PRE; PS="font-family:Inter;font-size:42px;line-height:1.4;color:#3A3C44"
    body=tag("COMO FUNCIONA",BOR)
    body+=scene(0,3.2,f'<div class="abs" style="left:90px;right:90px;top:600px">'+R(.1,f'<div style="{H(124,FG)}">Quem compra o domínio do seu site? {ACC("Você.",BOR)}</div>')+R(.8,"E, se quiser ter a sua própria hospedagem, ela também é comprada à parte.",PS+";margin-top:44px")+'</div>')
    def card(t,lbl,line,stamp_t,sub="Pagamento direto, sem intermediário",stamp="NO SEU NOME"):
        return (f'<div style="position:relative;background:#fff;border:3px solid {LN};border-radius:36px;padding:44px 48px;{A(("rise",.55,t))}">'
                f'<div class="tag" style="color:{BOR}">{lbl}</div>'
                f'<div style="font-family:Outfit;font-weight:700;font-size:60px;letter-spacing:-1.5px;color:{FG};margin-top:18px">{line}</div>'
                f'<div style="font-family:Inter;font-size:34px;color:#5A5C66;margin-top:10px">{sub}</div>'
                f'<div style="position:absolute;right:36px;top:-34px;background:{BOR};color:#fff;font-family:Outfit;font-weight:700;font-size:32px;letter-spacing:2px;padding:16px 28px;border-radius:14px;box-shadow:0 12px 30px rgba(109,18,32,.3);{A(("stamp",.45,stamp_t))}">{stamp}</div></div>')
    body+=scene(3.2,7.8,f'<div class="abs" style="left:90px;right:90px;top:400px;display:flex;flex-direction:column;gap:70px">'
        +R(3.3,f'<div style="{H(96,FG)}">Tudo no seu nome, e com {ACC("ajuda.",BOR)}</div>')
        +card(4.2,"DOMÍNIO","Comprado por você",5.0)+card(5.4,"HOSPEDAGEM PRÓPRIA","Quer a sua? Compra à parte",6.2,"E a gente analisa junto o melhor plano","OPCIONAL")+'</div>')
    PH='<svg width="64" height="64" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></svg>'
    PL='<svg width="64" height="64" viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="4.5" width="19" height="15" rx="3" fill="none" stroke="#fff" stroke-width="2"/><path d="M10 9l5 3-5 3z" fill="#fff"/></svg>'
    def opt(t,ic,title,sub):
        return (f'<div style="display:flex;gap:36px;align-items:center;background:#fff;border:3px solid {LN};border-radius:36px;padding:40px 44px;{A(("pop",.5,t))}">'
                f'<div style="flex:none;width:120px;height:120px;border-radius:30px;background:{BOR};display:flex;align-items:center;justify-content:center">{ic}</div>'
                f'<div><div style="font-family:Outfit;font-weight:700;font-size:58px;letter-spacing:-1.5px;color:{FG};line-height:1.05">{title}</div>'
                f'<div style="font-family:Inter;font-size:36px;color:#5A5C66;margin-top:10px">{sub}</div></div></div>')
    body+=scene(7.9,12.6,f'<div class="abs" style="left:90px;right:90px;top:420px;display:flex;flex-direction:column;gap:56px">'
        +R(8.0,f'<div style="{H(92,FG)}">Se precisar, te damos todo o {ACC("suporte",BOR)} na hora da compra.</div>')
        +opt(9.0,PH,"Ligação rápida","Eu te guio clique a clique")+R(10.6,'<div style="font-family:Outfit;font-weight:600;font-size:40px;color:#5A5C66;text-align:center">ou</div>')
        +opt(10.9,PL,"Vídeo passo a passo","Para você fazer no seu tempo")+'</div>')
    body+=endcard(12.7,'Ficou com alguma dúvida? A gente te <span class="acc" style="color:#E9DCD8">explica.</span>',"Comente DOMÍNIO · link na bio")
    return page(body,css),15.7

def reelS8h():
    """Ideia do usuário em 03/12 (data a definir): começo de 2027, gente querendo mudar de hábitos pesquisa nutricionista (academia e pilates citados na abertura) no Google; o site com informações e chamada abre portas."""
    css=f".stage{{background:{PRE}}}@keyframes type{{from{{width:0}}to{{width:600px}}}}@keyframes caret{{50%{{opacity:0}}}}"
    body=tag("SIMULAÇÃO · JANEIRO DE 2027",BEG)
    cal=(f'<div style="width:250px;border-radius:30px;overflow:hidden;background:#fff;box-shadow:0 30px 70px rgba(0,0,0,.45);{A(("pop",.6,.1))}">'
         f'<div style="background:{BOR};color:#fff;font-family:Outfit;font-weight:600;font-size:28px;letter-spacing:6px;text-align:center;padding:16px 0">JANEIRO</div>'
         f'<div style="font-family:Outfit;font-weight:700;font-size:150px;line-height:1;color:{PRE};text-align:center;padding:18px 0 24px">2</div></div>')
    quote=(f'<div style="position:relative;margin-top:60px;{A(("rise",.8,.6))}">'
           f'<div style="position:relative;font-family:Fraunces,Georgia,serif;font-style:italic;font-weight:500;font-variation-settings:\'opsz\' 9;font-size:96px;line-height:1.12;color:#fff;letter-spacing:-1px">“2027 vai ser o ano da <span style="color:{BEG}">mudança.</span>”</div></div>')
    body+=scene(0,3.3,f'<div class="abs" style="left:90px;right:90px;top:480px">'+cal+quote+R(1.2,"Nutricionista, academia, pilates: tudo começa com uma busca no Google.",P+";margin-top:50px")+'</div>')
    bar=(f'<div style="display:flex;align-items:center;gap:24px;background:#fff;border-radius:999px;padding:30px 40px;{A(("pop",.5,3.5))}">'
         f'<svg width="44" height="44" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="#5A5C66" stroke-width="2.4"/><path d="M15.5 15.5L21 21" stroke="#5A5C66" stroke-width="2.4" stroke-linecap="round"/></svg>'
         f'<div style="font-family:Inter;font-size:46px;color:{PRE};white-space:nowrap;overflow:hidden;width:0;animation:type 1.3s steps(26) 3.9s forwards">nutricionista perto de mim</div>'
         f'<div style="width:4px;height:52px;background:{BOR};animation:caret .5s step-end 3.6s 6"></div></div>')
    def res(t,name,line,hi=False):
        bg="#fff" if hi else "#1A1D24"; fg=PRE if hi else "#C9C3C6"; nm=BOR if hi else "#fff"
        chipx=f'<div style="font-family:Outfit;font-weight:600;font-size:28px;color:#fff;background:{BOR};border-radius:999px;padding:10px 22px">Site completo</div>' if hi else ""
        return (f'<div style="background:{bg};border-radius:28px;padding:34px 40px;display:flex;justify-content:space-between;align-items:center;gap:20px;{A(("rise",.5,t))}{"box-shadow:0 20px 60px rgba(109,18,32,.5);transform-origin:center" if hi else ""}">'
                f'<div><div style="font-family:Outfit;font-weight:700;font-size:44px;color:{nm}">{name}</div><div style="font-family:Inter;font-size:32px;color:{fg};margin-top:6px">{line}</div></div>{chipx}</div>')
    body+=scene(3.3,7.0,f'<div class="abs" style="left:70px;right:70px;top:380px;display:flex;flex-direction:column;gap:34px">'
        +R(3.4,f'<div style="{H(92)};padding:0 20px">Ela pesquisa. E {ACC("compara.")}</div>')+bar
        +res(5.3,"Consultório A","Nutricionista · 4,8 ★")+res(5.6,"Clínica B","Nutricionista · 4,9 ★")+res(5.9,"Clara Mendes","Nutricionista · 4,9 ★",True)+'</div>')
    li=lambda x:f'<div style="display:flex;gap:14px;align-items:center;font-family:Inter;font-size:24px;color:#3A3C44;padding:16px 0;border-bottom:2px solid {LN}"><span style="width:12px;height:12px;border-radius:6px;background:{BOR};flex:none"></span>{x}</div>'
    screen=(f'<div style="background:{BEC};height:100%;display:flex;flex-direction:column">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;padding:30px 28px 18px"><div style="font-family:Outfit;font-weight:700;font-size:26px;color:{BOR}">Clara Mendes · Nutri</div><div style="width:34px;height:4px;background:{PRE};box-shadow:0 10px 0 {PRE},0 -10px 0 {PRE}"></div></div>'
            f'<div style="margin:6px 18px;height:260px;border-radius:24px;background:linear-gradient(160deg,#C9A79F,#8E6F69 60%,{BOR});display:flex;align-items:flex-end;padding:24px"><div style="font-family:Outfit;font-weight:700;font-size:44px;line-height:1.02;color:#fff;letter-spacing:-1px">Comece 2027 cuidando de você.</div></div>'
            f'<div style="padding:18px 28px 0">{li("Reeducação alimentar")}{li("Depoimentos")}{li("Como funciona a primeira consulta")}{li("Endereço e horários")}</div>'
            f'<div style="margin:auto 22px 34px;background:{BOR};color:#fff;font-family:Outfit;font-weight:700;font-size:28px;text-align:center;border-radius:999px;padding:24px">Agendar consulta</div></div>')
    phone_=(f'<div class="abs" style="left:290px;top:640px;width:500px;height:1000px;{A(("rise",.8,7.1))}"><div class="phone" style="width:100%;height:100%;background:#1A1D24;box-shadow:0 40px 90px rgba(0,0,0,.35),0 0 0 3px #2A2E38"><div class="screen">{screen}</div></div></div>')
    lab=f'<div class="abs" style="left:90px;right:90px;top:300px">'+R(7.1,f'<div style="{H(84)}">Abre o site e encontra {ACC("tudo:")}</div>')+'</div>'
    chips=chip("Especialidades","right:40px;top:1030px",8.2)+chip("Depoimentos de pacientes","left:40px;top:1300px",9.4)+chip("Agendar consulta em um toque","left:180px;top:1690px",10.6)
    body+=scene(7.0,12.6,lab+phone_+chips)
    css+="@keyframes twinkle{{0%,100%{{transform:scale(1);opacity:1}}50%{{transform:scale(.55);opacity:.55}}}}@keyframes grow{{from{{opacity:0;transform:scale(.85)}}to{{opacity:1;transform:scale(1)}}}}"
    STAR=lambda w:f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0C13 7 17 11 24 12C17 13 13 17 12 24C11 17 7 13 0 12C7 11 11 7 12 0Z" fill="#E9DCD8"/></svg>'
    stars="".join(f'<div class="abs" style="left:{x}px;top:{y}px;{A(("pop",.45,t))}"><div style="animation:twinkle 1.1s ease-in-out {t+.5}s infinite">{STAR(w)}</div></div>' for x,y,w,t in ((120,520,70,13.3),(860,470,90,13.6),(930,1180,56,13.9),(110,1290,48,14.2),(640,1420,64,14.4),(470,380,40,14.0)))
    big=f'<div class="abs" style="left:0;right:0;top:420px;text-align:center;font-family:Outfit;font-weight:700;font-size:400px;letter-spacing:-12px;line-height:1;color:transparent;-webkit-text-stroke:3px rgba(233,220,216,.35);animation:grow 1.4s cubic-bezier(.2,.8,.2,1) 12.9s both">2027</div>'
    body+=f'<div class="abs" style="inset:0;background:{BOR};{A(("wipe",.6,12.7),("fadeout",.3,15.6))}">'+big+stars+'<div class="abs" style="left:90px;right:90px;top:820px;text-align:center">'+R(13.1,f'<div style="{H(110)}">Seus pacientes vão começar 2027 com {ACC("tudo.")}</div>')+'</div></div>'
    body+=endcard(15.7,'Vamos fazer o seu site para você começar com <span class="acc" style="color:#E9DCD8">tudo</span> também?',"Comente JANEIRO · a gente te responde")
    return page(body,css),18.7

async def main(which):
    for name in which:
        html,dur=globals()["reel"+name]()
        await render(html,OUT/f"reel{name}.mp4",dur,stills=[(x,f"reel{name}_{x}.png") for x in (1.5,2.5,5.0,8.5,12.0,15.5)])
if __name__=='__main__': OUT.mkdir(parents=True,exist_ok=True); asyncio.run(main(sys.argv[2:]))
