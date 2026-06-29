#Tratamento de erros posterior seria bem útil

def soma_numero ():
    soma = 0
    i = 1
    m = 1
    while m != 0:
        ns = int(input(f'Digite o {i}º a ser somado (digite 0 para sair):'))
        if ns == 0:
            soma+=ns
            break
        soma+=ns
        i+=1
    print(f'A adição total é: {soma}')
    print()
    
def subtrai_numero():
    m = 1
    while m != 0:
        nsub = int(input(f'Digite o total de termos a serem subtraídos:'))
        i = 0
        sub = 0
        while nsub < 2:
            print('Quantidade insuficiente!')
            nsub = int(input('Digite a quantidade novamente:'))
        while i < nsub:
            i+=1
            n = int(input('Digite o termo:'))
            if i == 1:
                sub+=n
            else:
                sub-=n
        print(f'A subtração dos termos é: {sub}')    
        m = 0
    print()

def multiplicacao_numero():
    i = 1
    m = 1
    mult = 1
    while m != 0:
        mul = int(input(f'Digite o {i}º número a ser multiplicado (digite 0 para sair):'))
        if mul == 0:
            break
        mult = mult*mul
        i+=1
    print(f'A multiplicação é: {mult}')
    print()

def divisao_numero():
    n = int(input('Digite o divisor:'))
    m = int(input('Digite o dividendo :'))
    print(f'A divisão inteira desse dois é: {n//m}')
    print()