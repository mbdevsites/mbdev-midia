"""Semana 11 (28/12/2026 a 01/01/2027): carrossel de segunda (aviso "Não seguro" e HTTPS), carrossel de quarta
(como responder avaliações no Google) e post único de sexta 01/01 (2027 + análise gratuita).
Fontes: blog.google "A milestone for Chrome security: marking HTTP as not secure" (Chrome 68, 24/07/2018);
support.google.com/business/answer/3474122 (dicas de resposta) e answer/3474050 (resposta pública, cliente é avisado).
Uso: python3 semana11.py <pasta_saida>"""
import carrossel, pathlib, sys
from carrossel import *
carrossel.G=pathlib.Path(sys.argv[1]); carrossel.G.mkdir(parents=True,exist_ok=True)
def A_(w,th): return acc(w,TH[th]["acc"])

# SEGUNDA · "Não seguro"
T="SEGURANÇA"
cover("S11a1","Seg · slide 1","light",T,"1/6",f"Aparece “Não seguro” ao lado do seu {A_('site?','light')}","Desde 2018, o Chrome mostra esse aviso em sites sem HTTPS. E o cliente vê o aviso antes de ver o seu trabalho.")
numbered("S11a2","Seg · slide 2","white",T,"2/6","01",f"O que é {A_('HTTPS?','white')}","É a versão protegida do endereço do site. O que o cliente digita, como nome e telefone, viaja embaralhado, e ninguém no caminho consegue ler.")
numbered("S11a3","Seg · slide 3","white",T,"3/6","02",f"O {A_('cadeado','white')} vem de um certificado.","Ele se chama certificado SSL e fica instalado na hospedagem, o computador onde o seu site mora. Muitas hospedagens já oferecem um gratuito.")
numbered("S11a4","Seg · slide 4","white",T,"4/6","03",f"Teste {A_('agora.','white')}","Abra o seu site no celular e toque no ícone à esquerda do endereço. Se aparecer “Não seguro”, falta o certificado ou ele venceu.")
numbered("S11a5","Seg · slide 5","white",T,"5/6","04",f"Ele também {A_('vence.','white')}","O certificado precisa ser renovado. Na maioria das hospedagens é automático, mas vale conferir de tempos em tempos.")
cta("S11a6","Seg · slide 6","bordo",T,"6/6",f"Seu site está {A_('seguro?','bordo')}","Ficou na dúvida depois do teste? Comente CADEADO que a gente te ajuda a conferir. E salve este post para testar com calma.","Comente CADEADO")

# QUARTA · Responder avaliações
T="GOOGLE · AVALIAÇÕES"
cover("S11c1","Qua · slide 1","light",T,"1/6",f"Avaliação ruim no Google? Responda {A_('assim.','light')}","A sua resposta fica pública, embaixo da avaliação. Quem mais lê é o seu próximo cliente.")
numbered("S11c2","Qua · slide 2","white",T,"2/6","01",f"Responda {A_('logo.','white')}","Uma resposta rápida mostra que você se importa. O próprio Google recomenda não deixar a avaliação esperando.")
numbered("S11c3","Qua · slide 3","white",T,"3/6","02",f"Chame pelo {A_('nome.','white')}","Use o nome da pessoa e assine com o seu. Nada de copiar o mesmo “obrigado” para todo mundo.")
numbered("S11c4","Qua · slide 4","white",T,"4/6","03",f"Reconheça, sem {A_('brigar.','white')}","Se errou, peça desculpas de verdade. Se não foi culpa sua, explique com calma. Curto e simples.")
numbered("S11c5","Qua · slide 5","white",T,"5/6","04",f"Leve para o {A_('privado.','white')}","Nunca exponha dados do cliente. Para resolver o problema, convide a pessoa a falar com você por telefone ou WhatsApp.")
cta("S11c6","Qua · slide 6","bordo",T,"6/6",f"Uma boa resposta também {A_('conquista.','bordo')}","Quer ajuda para cuidar do seu Perfil da Empresa no Google? Comente AVALIAÇÃO que a gente te responde. E salve para a próxima.","Comente AVALIAÇÃO")

# SEXTA 01/01 · Post único
cta("S11e","Sex · post único","bordo","FELIZ 2027","01/01",f"2027 chegou. Seu site está {A_('pronto?','bordo')}","Receba uma análise gratuita com 3 a 5 melhorias: velocidade, uso no celular, Google e contato. Ainda não tem site? A gente olha como você aparece na busca.","Comente 2027")
