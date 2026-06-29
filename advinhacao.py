import random

n = 1
while n != 0:
    print('=== 1 - Tentativas ilimitadas')
    print('=== 2 - Tentativas limitadas')
    user = int(input('Informe que tipo você vai jogar:'))
    match user:
        case 1:
            mach = random.randint(0,100)
            j = 1
            i = 0 
            while j != 0:
                unum = int(input('Informe o seu número:'))
                if unum != mach:
                    if unum < mach:
                        print('Maior que o número da máquina')    
                        unum = int(input('Informe o seu número:'))
                    else:   
                        print('Menor que o número da máquina')    
                        unum = int(input('Informe o seu número:')) 
                else:
                    j-=1
                i+=1
            print(f'Você acertou em {i} tentativas, parabéns!')
        case 2:
            mach = random.randint(0,100)
            m = 1
            tent = int(input('Informe a quantidade de tentativas:'))       
            while tent != 0 and m != 0:
                unum = int(input('Informe o seu número:'))
                if unum != mach:
                    if unum < mach:
                        print('Menor que o número da máquina')    
                    else:   
                        print('Maior que o número da máquina')    
                else:
                    m-=1
                tent-=1
            if tent == 0:
                print(f'O número da máquina era {mach}')
            else:
                print('Parabéns, você acertou!') 
        case 0:
            n-=1
        case _:
            print('Digite novamente:')                   
