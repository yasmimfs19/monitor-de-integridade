import hashlib

with open('nomes.txt','rb') as arq:
  conteudo = arq.read()
print(hashlib.sha256(conteudo).hexdigest())