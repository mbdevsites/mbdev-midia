"""Semana 8 (07 a 11/12/2026): carrosséis de segunda (o link do seu site no WhatsApp: título, descrição e imagem de prévia),
quarta (publicações no Perfil da Empresa no Google) e sexta (análise gratuita por dentro, com site fictício).
Uso: python3 semana08.py <pasta_saida>"""
import carrossel, pathlib, sys
from carrossel import *
carrossel.G=pathlib.Path(sys.argv[1]); carrossel.G.mkdir(parents=True,exist_ok=True)
G=carrossel.G
def A_(w,th): return acc(w,TH[th]["acc"])
def custom(name,title,th,tag,page,inner,right=None):
    t=TH[th]; (G/f"{name}.dc.html").write_text(wrap(title,t,head(t,tag,page)+inner,right if right is not None else swipe(t)))

# SEGUNDA · O link do seu site no WhatsApp
T="PARA SALVAR"
cover("S8a1","Seg · slide 1","light",T,"1/7",f"Mande o link do seu site no WhatsApp. O que {A_('aparece?','light')}","Esse quadradinho é a primeira impressão de quem recebe uma indicação sua.")
def bubble(label,good,inner):
    lc="#6D1220" if good else "#5A5C66"
    return (f'<div style="flex: 1; display: flex; flex-direction: column; gap: 22px">'
            f'<div style="font-family: Outfit, sans-serif; font-weight: 600; font-size: 24px; letter-spacing: 5px; color: {lc}">{label}</div>'
            f'<div style="background: #E7F6DC; border-radius: 28px 28px 8px 28px; padding: 16px; box-shadow: 0 6px 18px rgba(8,12,20,0.08)">{inner}'
            f'<div style="text-align: right; font-size: 22px; color: #5A5C66; margin-top: 10px; padding-right: 8px">19:02 ✓✓</div></div></div>')
bad=('<div style="background: rgba(8,12,20,0.05); border-radius: 18px; padding: 22px 24px; display: flex; flex-direction: column; gap: 8px">'
     '<div style="font-family: Outfit, sans-serif; font-weight: 700; font-size: 32px; color: #080C14">Home</div>'
     '<div style="font-size: 24px; color: #5A5C66">seusite.com.br</div></div>'
     '<div style="font-size: 28px; color: #2B6CB0; margin-top: 16px; padding: 0 8px; word-break: break-all">https://seusite.com.br/</div>')
good=('<div style="background: rgba(8,12,20,0.05); border-radius: 18px; overflow: hidden">'
      '<div style="height: 210px; background: linear-gradient(135deg, #C9A79F 0%, #8E6F69 55%, #6D1220 100%); display: flex; align-items: flex-end; padding: 18px 22px"><div style="font-family: Outfit, sans-serif; font-weight: 600; font-size: 20px; letter-spacing: 3px; color: #FFFFFF; opacity: 0.9">FOTO DO SEU ESPAÇO</div></div>'
      '<div style="padding: 20px 24px; display: flex; flex-direction: column; gap: 8px">'
      '<div style="font-family: Outfit, sans-serif; font-weight: 700; font-size: 30px; line-height: 1.15; color: #080C14">Studio Aurora · Unhas e sobrancelhas</div>'
      '<div style="font-size: 24px; line-height: 1.35; color: #3A3C44">Agende online em 1 minuto, de segunda a sábado.</div>'
      '<div style="font-size: 22px; color: #5A5C66">studioaurora.com.br</div></div></div>')
vs=(f'<div style="display: flex; flex-direction: column; gap: 52px"><h2 style="margin: 0; font-family: Outfit, sans-serif; font-weight: 700; font-size: 84px; line-height: 1.04; letter-spacing: -2.5px; text-wrap: balance">A mesma indicação, duas {A_("impressões.","white")}</h2>'
    f'<div style="display: flex; gap: 32px; align-items: flex-start">{bubble("SEM PREPARO",False,bad)}{bubble("PREPARADO",True,good)}</div>'
    f'<div style="font-size: 24px; color: #5A5C66">Exemplo fictício.</div></div>')
custom("S8a2","Seg · slide 2","white",T,"2/7",vs)
numbered("S8a3","Seg · slide 3","white",T,"3/7","01",f"Um título que diz {A_('quem','white')} você é.","Nome do negócio e o que você faz. O WhatsApp mostra no máximo 2 linhas, em negrito. “Home” ou “Página inicial” não contam nada.")
numbered("S8a4","Seg · slide 4","white",T,"4/7","02",f"Uma frase que dá {A_('vontade','white')} de abrir.","A descrição aparece logo abaixo. Uma linha basta: o que você resolve e para quem.")
numbered("S8a5","Seg · slide 5","white",T,"5/7","03",f"Uma imagem {A_('pensada','white')} para isso.","Foto real do seu espaço ou do seu trabalho, leve (menos de 600 KB, pela orientação do WhatsApp) e sem texto miúdo, que some na miniatura.")
numbered("S8a6","Seg · slide 6","white",T,"6/7","04",f"Teste {A_('antes','white')} de divulgar.","Mande o link para você mesmo. Apareceu só o endereço ou uma imagem cortada? Dá para ajustar: essas informações ficam no código do site, nas chamadas tags Open Graph.")
cta("S8a7","Seg · slide 7","bordo",T,"7/7",f"Cada link compartilhado é uma {A_('vitrine.','bordo')}","Testou e não gostou do que apareceu? Comente LINK que a gente te explica como ajustar. E salve este post para conferir com calma.","Comente LINK")

# QUARTA · Publicações no Perfil da Empresa no Google
T="GOOGLE · NEGÓCIO LOCAL"
cover("S8c1","Qua · slide 1","bordo",T,"1/7",f"Seu perfil no Google também tem {A_('posts.','bordo')} Você usa?","Recesso, promoção de fim de ano, horário diferente: dá para avisar onde o cliente já está procurando você.")
numbered("S8c2","Qua · slide 2","white",T,"2/7","0",f"{A_('seguidores','white')} necessários.","As publicações aparecem no seu Perfil da Empresa, na Pesquisa e no Maps, para quem procura o seu nome ou o seu serviço. Você publica pelo próprio perfil, de graça.")
numbered("S8c3","Qua · slide 3","white",T,"3/7","01",f"{A_('Novidades','white')}: o recado do mês.","Texto, foto ou vídeo e um botão com link. Bom para avisar o recesso de fim de ano ou um serviço novo.")
numbered("S8c4","Qua · slide 4","white",T,"4/7","02",f"{A_('Ofertas','white')} com data para acabar.","Título, período de validade e, se quiser, um código de cupom. O Google coloca sozinho um botão para ver a oferta.")
numbered("S8c5","Qua · slide 5","white",T,"5/7","03",f"{A_('Eventos','white')} com dia e hora.","Aula aberta, inauguração, um sábado de atendimento especial. O evento mostra as datas e pode ter um botão.")
numbered("S8c6","Qua · slide 6","white",T,"6/7","04",f"Mantenha o perfil {A_('vivo.','white')}","Publicações com mais de 6 meses vão para o arquivo, a não ser que tenham um período definido. Uma por mês já mostra que tem gente cuidando dali.")
cta("S8c7","Qua · slide 7","bordo",T,"7/7",f"O botão do post leva para onde? Para o seu {A_('site.','bordo')}","O Google orienta que o botão leve a uma página onde o cliente conclui a ação: agendar, comprar, pedir orçamento. É essa página que a MBDev cria. Comente POST que a gente te responde.","Comente POST")

# SEXTA · A análise gratuita por dentro (site fictício)
T="ANÁLISE GRATUITA · EXEMPLO"
cover("S8e1","Sex · slide 1","bordo",T,"1/6",f"Você manda o link. O que volta {A_('para você?','bordo')}","Um exemplo de análise gratuita, feita sobre um site fictício.")
def item(name,title,_,n,area,h2,body):
    t=TH["white"]
    inner=head(t,T,n)+(f'<div style="display: flex; flex-direction: column; gap: 36px">'
        f'<div style="align-self: flex-start; font-family: Outfit, sans-serif; font-weight: 600; font-size: 26px; letter-spacing: 5px; color: #6D1220; background: #F5EFED; border: 2px solid #D9C9C4; border-radius: 999px; padding: 14px 28px">{area}</div>'
        f'<h2 style="margin: 0; font-family: Outfit, sans-serif; font-weight: 700; font-size: 88px; line-height: 1.04; letter-spacing: -2.5px; text-wrap: balance">{h2}</h2>'
        f'<div style="display: flex; gap: 24px; align-items: flex-start; border-top: 3px solid #D9C9C4; padding-top: 36px"><div style="flex: none; font-family: Outfit, sans-serif; font-weight: 700; font-size: 30px; color: #FFFFFF; background: #6D1220; border-radius: 12px; padding: 8px 16px">SUGESTÃO</div><p style="margin: 0; font-size: 34px; line-height: 1.45; color: #3A3C44">{body}</p></div></div>')
    (G/f"{name}.dc.html").write_text(wrap(title,t,inner,swipe(t)))
item("S8e2","Sex · slide 2",None,"2/6","01 · VELOCIDADE",f"A foto do topo pesa {A_('4 MB.','white')}","Reduzir e converter a imagem. O visual continua igual e a página abre mais rápido no 4G.")
item("S8e3","Sex · slide 3",None,"3/6","02 · CELULAR",f"O WhatsApp está {A_('escondido','white')} no rodapé.","Botão fixo no canto da tela, sempre à vista, sem o cliente precisar rolar até o fim.")
item("S8e4","Sex · slide 4",None,"4/6","03 · GOOGLE",f"O título da página diz só “{A_('Home','white')}”.","Nome do negócio e o que ele faz. É esse texto que aparece em destaque no resultado da busca.")
item("S8e5","Sex · slide 5",None,"5/6","04 · CONTATO",f"O formulário não {A_('avisa','white')} que chegou.","Mensagem de confirmação na tela e aviso no seu e-mail. Assim nenhum pedido fica sem resposta.")
cta("S8e6","Sex · slide 6","bordo",T,"6/6",f"Quer a análise do seu {A_('site?','bordo')}","Mande o link pelo WhatsApp e receba de graça de 3 a 5 melhorias como essas. Ainda não tem site? A gente analisa como você aparece hoje na busca.","Link na bio · WhatsApp")

# QUARTA (troca pedida pelo usuário em 03/12) · Quem paga o domínio? Domínio e hospedagem
T="COMO FUNCIONA"
cover("S8f1","Qua · domínio · slide 1","bordo",T,"1/6",f"Quem paga o domínio do seu site? {A_('Você.','bordo')} E isso é bom.","Domínio, hospedagem e o que fica no seu nome, sem letra miúda.")
numbered("S8f2","Qua · domínio · slide 2","white",T,"2/6","01",f"O endereço é {A_('seu.','white')}","O domínio (o seunegocio.com.br) é registrado no seu nome, com o seu CPF ou CNPJ. Se um dia você mudar de agência, ele continua com você.")
numbered("S8f3","Qua · domínio · slide 3","white",T,"3/6","02",f"Você paga o {A_('registro.','white')}","A compra é feita por você, direto no site de registro, e a renovação também fica com você. Sem intermediário e sem surpresa no orçamento.")
numbered("S8f4","Qua · domínio · slide 4","white",T,"4/6","03",f"E a {A_('hospedagem?','white')}","É o espaço onde o site fica guardado e funcionando. Você pode hospedar com a MBDev ou ter a sua própria: nesse caso, você contrata e paga à parte.")
numbered("S8f5","Qua · domínio · slide 5","white",T,"5/6","04",f"Você não faz {A_('sozinho.','white')}","A gente te manda um vídeo com o passo a passo da compra ou faz uma ligação rápida guiando você, clique a clique.")
cta("S8f6","Qua · domínio · slide 6","bordo",T,"6/6",f"Transparência desde o {A_('orçamento.','bordo')}","Ficou com dúvida sobre o que entra no seu orçamento? Comente DOMÍNIO que a gente te explica.","Comente DOMÍNIO")
