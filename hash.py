import hashlib

with open('nomes.txt','rb') as arq:
  conteudo = arq.read()
hash_atual =(hashlib.sha256(conteudo).hexdigest())

hash_original = '1ddb7f5f66b0d210cd2633b314bdba8ee7e257d4e2900d94238b76b3ded679f6'

if hash_atual == hash_original:
  print('Arquivo íntegro')
else:
  print('ARQUIVO ALTERADO!')