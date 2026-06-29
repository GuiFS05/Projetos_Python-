from funcoes_calc import soma_numero, subtrai_numero, multiplicacao_numero, divisao_numero

n = 1
while n != 0:
    print('=== 1 - Adição')
    print('=== 2 - Subtração')
    print('=== 3 - Multiplicação')
    print('=== 4 - Divisão')
    print('=== 0 - Sair do Programa')
    num = int(input('Digite a operação que você deseja realizar:'))
    match num:
        case 1:
            soma_numero()
        case 2:
            subtrai_numero()
        case 3:
            multiplicacao_numero()
        case 4:
            divisao_numero()
        case 0:
            n-=1
        case _:
            print('Digite alguma opção novamente!')                
print('Muito obrigado pelo uso do programa!')

#Próximos programas a serem realizados: Rotação de matrizes e Lista de Tarefas 