"""Semana 10 (21 a 25/12/2026): carrossel de segunda (site lento: 3 vilões e o teste no PageSpeed), carrossel de quarta
(que fotos colocar no Perfil da Empresa no Google) e post único de sexta (Feliz Natal + análise gratuita).
Uso: python3 semana10.py <pasta_saida>"""
import carrossel, pathlib, sys
from carrossel import *
carrossel.G=pathlib.Path(sys.argv[1]); carrossel.G.mkdir(parents=True,exist_ok=True)
G=carrossel.G
def A_(w,th): return acc(w,TH[th]["acc"])

# SEGUNDA · Site lento
T="VELOCIDADE"
cover("S10a1","Seg · slide 1","light",T,"1/6",f"Seu site demora para abrir? O cliente não {A_('espera.','light')}","Segundo o Google, 53% das visitas no celular tendem a ser abandonadas quando a página leva mais de 3 segundos para carregar.")
numbered("S10a2","Seg · slide 2","white",T,"2/6","01",f"Fotos {A_('pesadas.','white')}","Foto direto do celular costuma ter vários megas. Redimensionada e salva em WebP (um formato mais leve), ela fica bem menor sem perder qualidade visível.")
numbered("S10a3","Seg · slide 3","white",T,"3/6","02",f"Plugins {A_('demais.','white')}","No WordPress, cada plugin é um pedaço de código a mais para carregar. Os que você não usa, desative e remova.")
numbered("S10a4","Seg · slide 4","white",T,"4/6","03",f"Hospedagem {A_('fraca.','white')}","Hospedagem é o computador onde o seu site fica guardado. Se ela é lenta, o site inteiro espera, por mais bem-feito que seja.")
numbered("S10a5","Seg · slide 5","white",T,"5/6","04",f"Faça o teste {A_('agora.','white')}","Pesquise “PageSpeed Insights”, a ferramenta gratuita do Google. Cole o endereço do seu site e veja a nota para celular.")
cta("S10a6","Seg · slide 6","bordo",T,"6/6",f"Nota no {A_('vermelho?','bordo')}","Calma, dá para melhorar. Comente VELOCIDADE que a gente te explica o que a sua nota significa. E salve este post para testar com calma.","Comente VELOCIDADE")

# QUARTA · Fotos no Perfil da Empresa no Google
T="GOOGLE · FOTOS"
cover("S10c1","Qua · slide 1","light",T,"1/6",f"Que fotos colocar no seu perfil do {A_('Google?','light')}","Antes de ligar ou ir até você, o cliente olha as fotos. Veja o que o próprio Google recomenda.")
numbered("S10c2","Qua · slide 2","white",T,"2/6","01",f"A {A_('fachada.','white')}","Fotografe a entrada de cada lado por onde o cliente chega, em horários diferentes do dia. Assim ele reconhece o lugar quando chegar.")
numbered("S10c3","Qua · slide 3","white",T,"3/6","02",f"O lado de {A_('dentro.','white')}","Mostre como é estar aí como cliente: a recepção, a sala de atendimento, o salão. O clima do lugar também convence.")
numbered("S10c4","Qua · slide 4","white",T,"4/6","03",f"Você {A_('trabalhando.','white')}","A equipe atendendo e os produtos ou serviços mais procurados, com boa luz. Dá para mostrar só as mãos, se preferir não aparecer.")
numbered("S10c5","Qua · slide 5","white",T,"5/6","04",f"Real, sem {A_('filtro.','white')}","O Google pede fotos com foco, bem iluminadas e sem alterações exageradas. Formato JPG ou PNG, de 10 KB a 5 MB.")
cta("S10c6","Qua · slide 6","bordo",T,"6/6",f"Fotos boas fazem o cliente {A_('chegar.','bordo')}","Quer ajuda para deixar o seu Perfil da Empresa no Google completo? Comente FOTOS que a gente te responde. E salve para fazer com calma.","Comente FOTOS")

# SEXTA 25/12 · Post único de Natal
cta("S10e","Sex · post único","bordo","FELIZ NATAL","25/12",f"Feliz {A_('Natal.','bordo')}","Que bom ter você por aqui em 2026. Nosso presente: uma análise gratuita do seu site, com 3 a 5 melhorias para 2027 começar bem. Comente PRESENTE.","Comente PRESENTE")
