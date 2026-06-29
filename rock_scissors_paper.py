import random

def pedra_papel_tesoura():
    attempts = int(input('Digite o número de tentaivas:'))
    com_wins = 0
    user_wins = 0
    while attempts != 0:
        escolha = ['pedra', 'papel', 'tesoura']
        for x in escolha:
            print(f'{x}')
        u = input('Escolha entre pedra, papel e tesoura:')
        while u not in escolha:
            u = input('Digite novamente:')
        choises = random.choice(escolha)
        print(f'Escolha da máquina: {choises}')
        if choises != u:
            if u == 'pedra':
                if choises == 'tesoura':
                    user_wins+=1
                    print ('Você ganhou!')
                else:
                    com_wins+=1
                    print ('O computador ganhou!')
            elif u == 'papel':
                if choises == 'pedra':
                    user_wins+=1
                    print('Você ganhou!')
                else:
                    com_wins+=1
                    print('O computador ganhou!')
            #if u == 'tesoura'    
            else:
                if choises == 'papel':
                    user_wins+=1
                    print('Você ganhou!')
                else:
                    com_wins+=1
                    print('O computador ganhou!')
        else:
            print('Deu um empate!')
        attempts-=1
        print()
    print()
    if com_wins != user_wins:
        if com_wins > user_wins:
            return 'A máquina ganhou!' 
        else:
            return 'Parabéns, você ganhou!'
    else:
        return 'Ambos ficaram empatados'  
print(pedra_papel_tesoura())

#Um sistema de validação mais eficiente seria o ideal!