import pickle
from tkinter import E

with open('estoque_inicial.pkl', 'rb') as arq:
    estoquei = pickle.load(arq)
log_erro = open('log_de_erros.txt', 'w')
transacoes = open('transacoes.txt', 'r', encoding='utf-8')
c = 0
for linha in transacoes:
    c += 1
    palavras = linha.split(',')
    if len(palavras) != 3 or any(p.strip() == '' for p in palavras):
        log_erro.write(f'ERRO: Campo faltando na linha {c}\n')
    else:
        if palavras[0] == 'SAIDA':
            if palavras[1] not in estoquei:
                log_erro.write(f'ERRO: Tentativa de venda de {palavras[1]}')
            elif int(palavras[2]) > estoquei[palavras[1]]:
                log_erro.write(f'ERRO: Venda de {palavras[1]} falhou, Estoque: {estoquei[palavras[1]]}, Pedido: {palavras[2]}')
            elif int(palavras[2]) <= estoquei[palavras[1]]:
                estoquei[palavras[1]] -= int(palavras[2])
        elif palavras[0] == 'ENTRADA':
            if palavras[1] not in estoquei:
                estoquei[palavras[1]] = int(palavras[2])
            elif palavras[1] in estoquei:
                estoquei[palavras[1]] += int(palavras[2])
with open('estoque_final.pkl', 'wb') as f:
    pickle.dump(estoquei, f)
transacoes.close()
log_erro.close()