# Uma equipe de suporte técnico (Helpdesk) registra todos os atendimentos do 
# dia em uma planilha CSV (chamados.csv). 
# Ao final do expediente, o supervisor precisa de um resumo legível em arquivo de 
# texto (resumo_plantao.txt) contendo apenas os chamados críticos que ficaram
# pendentes, além do tempo total gasto nos atendimentos concluídos.


# O arquivo de entrada chamados.csv (delimitado por ; e codificado em UTF-8) 
# possui as colunas: protocolo, cliente, prioridade, tempo_minutos e status.

# O programa deve ler todos os registros usando csv.DictReader.

# Ao percorrer os chamados:
# 1. Some o tempo_minutos de todos os chamados cujo status seja "CONCLUIDO".
# 2. Filtre os chamados que possuem prioridade igual a "ALTA" e status igual a 
# "PENDENTE".

import csv

tempo_atendimento = 0
chamados_n_atendidos = []
total_chamados = 0
try:
    with open('chamados.csv', mode='r', encoding='utf-8') as arquivo:

        leitor = csv.DictReader(arquivo, delimiter=';')

        for chamado in leitor:

            total_chamados += 1

            if chamado['status'] == 'CONCLUIDO':
                tempo_atendimento += int(chamado['tempo_minutos'])

            if chamado['status'] == 'PENDENTE' and chamado['prioridade'] == 'ALTA':
                chamados_n_atendidos.append(chamado)

except FileNotFoundError:
    print('Arquivo não encontrado')

# Crie o arquivo resumo_plantao.txt utilizando with open(...) no modo 'w' e grave:
# 3. Um cabeçalho simples de resumo com o total de chamados analisados e o 
# tempo total (em minutos) investido nos chamados concluídos.
# 4. Uma lista formatada contendo o protocolo e o nome do cliente de cada 
# chamado de alta prioridade que ficou pendente.

with open('resumo_plantao.txt', mode='w', encoding='utf-8') as arq_saida:

    arq_saida.write('---- Resumo do Plantão ----\n')
    arq_saida.write(f'Total de chamados analisados: {total_chamados}\n')
    arq_saida.write(f'Tempo investido apenas nos chamados concluidos: {tempo_atendimento} minutos\n')

    arq_saida.write('--------------------------------------\n')

    for chamado in chamados_n_atendidos:
        arq_saida.write(f'Protocolo: {chamado['protocolo']}\t')
        arq_saida.write(f'Cliente: {chamado['cliente']}\n')

# 5. Envolva a leitura em um bloco try-except para tratar FileNotFoundError 
# caso o arquivo CSV não exista.