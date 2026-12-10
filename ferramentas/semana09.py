"""Semana 9 (14 a 18/12/2026): carrosséis de segunda (o teste dos 5 segundos), quarta (horário de Natal e Ano-Novo
no Perfil da Empresa no Google) e sexta (análise gratuita antes de 2027).
Uso: python3 semana09.py <pasta_saida>"""
import carrossel, pathlib, sys
from carrossel import *
carrossel.G=pathlib.Path(sys.argv[1]); carrossel.G.mkdir(parents=True,exist_ok=True)
G=carrossel.G
def A_(w,th): return acc(w,TH[th]["acc"])
def custom(name,title,th,tag,page,inner,right=None):
    t=TH[th]; (G/f"{name}.dc.html").write_text(wrap(title,t,head(t,tag,page)+inner,right if right is not None else swipe(t)))

# SEGUNDA · O teste dos 5 segundos
T="PARA SALVAR"
cover("S9a1","Seg · slide 1","light",T,"1/6",f"Seu cliente abriu o seu site. Em 5 segundos, ele {A_('entende','light')} o quê?","Faça este teste com alguém que não conhece o seu negócio. Ele precisa achar 4 respostas sem rolar a tela.")
numbered("S9a2","Seg · slide 2","white",T,"2/6","01",f"O que você {A_('faz.','white')}","Uma frase no topo, sem enigma. “Soluções integradas” não diz nada. “Fisioterapia para dor nas costas” diz tudo.")
numbered("S9a3","Seg · slide 3","white",T,"3/6","02",f"Para {A_('quem','white')} é.","Seu cliente precisa se reconhecer logo de cara: atendimento online para todo o Brasil, consultório perto de casa, entrega no bairro.")
numbered("S9a4","Seg · slide 4","white",T,"4/6","03",f"Qual é o próximo {A_('passo.','white')}","Um botão que aparece sem rolar a tela: agendar, chamar no WhatsApp ou pedir orçamento. Um só em destaque.")
numbered("S9a5","Seg · slide 5","white",T,"5/6","04",f"Por que {A_('confiar','white')} em você.","Uma prova logo no começo: sua nota no Google, um depoimento curto, a foto real do seu espaço ou do seu trabalho.")
cta("S9a6","Seg · slide 6","bordo",T,"6/6",f"Faltou alguma {A_('resposta?','bordo')}","É ali que o visitante desiste e volta para a busca. Quer que a gente faça o teste no seu site? Comente TESTE. E salve este post para fazer com calma.","Comente TESTE")

# QUARTA · Horário de fim de ano no Google
T="GOOGLE · FIM DE ANO"
cover("S9c1","Qua · slide 1","light",T,"1/7",f"Natal e Ano-Novo: o seu horário no Google está {A_('certo?','light')}","Quem confia no horário do Google e encontra a porta fechada não esquece tão cedo.")
card=('<div style="background: #FFFFFF; border: 2px solid #D9C9C4; border-radius: 32px; padding: 44px 48px; display: flex; flex-direction: column; gap: 18px; box-shadow: 0 10px 30px rgba(8,12,20,0.06)">'
      '<div style="font-family: Outfit, sans-serif; font-weight: 700; font-size: 44px; color: #080C14">Padaria Trigo Bom</div>'
      '<div style="font-size: 28px; color: #5A5C66">Padaria · 4,8 ★ (312)</div>'
      '<div style="display: flex; gap: 14px; align-items: center; font-size: 30px"><span style="color: #1E7B45; font-weight: 600">Aberto</span><span style="color: #3A3C44">· Fecha às 20:00</span></div>'
      '<div style="display: flex; gap: 16px; align-items: flex-start; background: #FFF4D6; border-radius: 18px; padding: 22px 26px; margin-top: 6px">'
      '<svg width="34" height="34" viewBox="0 0 24 24" aria-hidden="true" style="flex: none; margin-top: 2px"><circle cx="12" cy="12" r="10" fill="none" stroke="#9A6B00" stroke-width="2"/><path d="M12 7v6M12 16.5v.5" stroke="#9A6B00" stroke-width="2.4" stroke-linecap="round"/></svg>'
      '<div style="font-size: 30px; line-height: 1.35; color: #5C4300">O horário de funcionamento pode ser diferente</div></div></div>')
inner=(f'<div style="display: flex; flex-direction: column; gap: 48px"><h2 style="margin: 0; font-family: Outfit, sans-serif; font-weight: 700; font-size: 84px; line-height: 1.04; letter-spacing: -2.5px; text-wrap: balance">Se você não mexer, o cliente fica na {A_("dúvida.","white")}</h2>'
       f'{card}<p style="margin: 0; font-size: 32px; line-height: 1.45; color: #3A3C44">Nos feriados, o Google pode mostrar um aviso como esse no seu perfil. Na dúvida, muita gente escolhe outro lugar.</p>'
       f'<div style="font-size: 24px; color: #5A5C66">Exemplo ilustrativo, empresa fictícia.</div></div>')
custom("S9c2","Qua · slide 2","white",T,"2/7",inner)
numbered("S9c3","Qua · slide 3","white",T,"3/7","01",f"Abra o perfil e vá em {A_('Horário.','white')}","No seu Perfil da Empresa, toque em “Editar perfil” e procure “Horário de funcionamento especial”.")
numbered("S9c4","Qua · slide 4","white",T,"4/7","02",f"Escolha a data e {A_('ajuste.','white')}","Vai abrir mais tarde, fechar mais cedo ou não abrir? Para o dia inteiro, deixe marcada a opção “Fechada” e salve.")
numbered("S9c5","Qua · slide 5","white",T,"5/7","03",f"Sem mudança? Confirme {A_('mesmo assim.','white')}","O próprio Google recomenda confirmar o horário nos feriados, mesmo que nada mude. Assim o cliente vê que a informação está certa.")
numbered("S9c6","Qua · slide 6","white",T,"6/7","04",f"Recesso de uma {A_('semana?','white')}","O horário especial vale para até 6 dias seguidos. Vai fechar por 7 dias ou mais? Aí o certo é marcar a empresa como temporariamente fechada.")
cta("S9c7","Qua · slide 7","bordo",T,"7/7",f"Um ajuste rápido hoje evita uma porta {A_('fechada.','bordo')}","Não achou onde fica? Comente HORÁRIO que a gente te ajuda. E salve o post: ele vale para o Carnaval também.","Comente HORÁRIO")

# SEXTA · Análise gratuita antes de 2027
T="ANÁLISE GRATUITA"
cover("S9e1","Sex · slide 1","bordo",T,"1/5",f"Antes de 2027 começar, deixa a gente olhar o seu {A_('site?','bordo')}","Uma análise gratuita e sem compromisso, para negócios de qualquer lugar do Brasil.")
numbered("S9e2","Sex · slide 2","light",T,"2/5","01",f"Você manda o {A_('link.','light')}","Pelo WhatsApp, do link da bio. Só isso: sem formulário e sem reunião.")
numbered("S9e3","Sex · slide 3","light",T,"3/5","02",f"A gente devolve de 3 a 5 {A_('melhorias.','light')}","Velocidade, uso no celular, como você aparece no Google e o caminho até o contato. Tudo em linguagem simples.")
numbered("S9e4","Sex · slide 4","light",T,"4/5","03",f"Ainda não tem {A_('site?','light')}","Também vale. A gente olha como o seu negócio aparece hoje quando alguém pesquisa por ele, e mostra o que dá para melhorar.")
cta("S9e5","Sex · slide 5","bordo",T,"5/5",f"Comece 2027 sabendo o que {A_('ajustar.','bordo')}","Comente ANÁLISE ou chame a gente pelo link da bio. Você recebe o retorno direto no WhatsApp.","Comente ANÁLISE")
