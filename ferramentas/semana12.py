"""Semana 12 (04 a 08/01/2027): carrossel de segunda (virou o ano: 5 detalhes para atualizar no site),
carrossel de quarta (categoria do Perfil da Empresa no Google) e carrossel de sexta (como funciona a análise gratuita).
Fonte da quarta: support.google.com/business/answer/7249669 (categoria principal que melhor descreve o negócio;
categorias afetam a classificação local; ser específico; não criar categoria para cada produto; não é possível criar categorias;
exemplo "Pizzaria" aparecendo para "Restaurantes", "Restaurante italiano" e "Pizza").
Uso: python3 semana12.py <pasta_saida>"""
import carrossel, pathlib, sys
from carrossel import *
carrossel.G=pathlib.Path(sys.argv[1]); carrossel.G.mkdir(parents=True,exist_ok=True)
def A_(w,th): return acc(w,TH[th]["acc"])

# SEGUNDA · Virou o ano
T="COMEÇO DE ANO"
cover("S12a1","Seg · slide 1","light",T,"1/7",f"Virou o ano. Seu site também {A_('virou?','light')}","5 detalhes que entregam um site esquecido. Dá para conferir em 10 minutos, pelo celular.")
numbered("S12a2","Seg · slide 2","white",T,"2/7","01",f"O ano no {A_('rodapé.','white')}","Se lá embaixo ainda aparece o ano passado, o cliente percebe que ninguém mexe no site há tempo.")
numbered("S12a3","Seg · slide 3","white",T,"3/7","02",f"Preços e {A_('serviços.','white')}","Mudou algum valor ou deixou de oferecer algo? Atualize antes que o cliente peça o que você não faz mais.")
numbered("S12a4","Seg · slide 4","white",T,"4/7","03",f"Datas que já {A_('passaram.','white')}","Promoção de Natal, “últimas vagas de dezembro”, horário de fim de ano: tire tudo o que já venceu.")
numbered("S12a5","Seg · slide 5","white",T,"5/7","04",f"Botões que {A_('funcionam.','white')}","Toque no WhatsApp, no telefone e no Instagram do seu site. Cada um precisa abrir no lugar certo.")
numbered("S12a6","Seg · slide 6","white",T,"6/7","05",f"Fotos de {A_('agora.','white')}","A equipe, o espaço ou os produtos mudaram? Fotos atuais mostram que o negócio está vivo.")
cta("S12a7","Seg · slide 7","bordo",T,"7/7",f"Achou algo para {A_('arrumar?','bordo')}","Comente ATUALIZAR que a gente te ajuda. E salve este post para repetir o teste no meio do ano.","Comente ATUALIZAR")

# QUARTA · Categoria no Google
T="GOOGLE · PERFIL DA EMPRESA"
cover("S12c1","Qua · slide 1","light",T,"1/6",f"Sua categoria no Google está {A_('certa?','light')}","É ela que diz ao Google em quais buscas o seu negócio pode aparecer.")
numbered("S12c2","Qua · slide 2","white",T,"2/6","01",f"A principal vem {A_('primeiro.','white')}","Ela descreve o seu negócio como um todo. O próprio Google diz que as categorias influenciam a sua posição nas buscas da região.")
numbered("S12c3","Qua · slide 3","white",T,"3/6","02",f"Seja {A_('específico.','white')}","Escolha “Pizzaria”, e não só “Restaurante”. Assim você aparece para quem busca pizza e também para quem busca restaurante.")
numbered("S12c4","Qua · slide 4","white",T,"4/6","03",f"Poucas e {A_('certeiras.','white')}","As categorias extras são para o que você também é. Não crie uma para cada produto ou serviço.")
numbered("S12c5","Qua · slide 5","white",T,"5/6","04",f"Não achou a sua? {A_('Aproxime.','white')}","Não dá para inventar uma categoria. Se não existir a exata, use a mais próxima que aparece na lista.")
cta("S12c6","Qua · slide 6","bordo",T,"6/6",f"Quer que a gente {A_('confira?','bordo')}","Comente CATEGORIA que a gente olha o seu perfil e te diz se dá para melhorar. E salve para revisar com calma.","Comente CATEGORIA")

# SEXTA · Análise gratuita
T="ANÁLISE GRATUITA"
cover("S12e1","Sex · slide 1","light",T,"1/5",f"Mande o link.<br>A gente devolve {A_('melhorias.','light')}","Uma análise gratuita do seu site, com retorno curto e direto. Sem compromisso.")
numbered("S12e2","Sex · slide 2","white",T,"2/5","01",f"Envie o {A_('link.','white')}","Pelo WhatsApp que está no link da bio. Só isso, sem formulário.")
numbered("S12e3","Sex · slide 3","white",T,"3/5","02",f"A gente olha 4 {A_('pontos.','white')}","Velocidade, uso no celular, como você aparece no Google e se é fácil falar com você.")
numbered("S12e4","Sex · slide 4","white",T,"4/5","03",f"Você recebe de 3 a 5 {A_('ajustes.','white')}","Em linguagem simples e por ordem de importância. Você decide o que fazer com eles.")
cta("S12e5","Sex · slide 5","bordo",T,"5/5",f"Ainda não tem {A_('site?','bordo')}","Também vale: a gente olha como você aparece hoje na busca do Google. Comente ANÁLISE ou chame pelo link da bio.","Comente ANÁLISE")
