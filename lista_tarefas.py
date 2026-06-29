n = 1
while n != 0:
    x = 1
    list_tarefas = {}
    while x != 0:
        func = ['Adicionar Tarefas', 'Remover Tarefas', 'Visualizar Tarefas', 'Editar Tarefas', 'Sair do Programa']
        for i in range(len(func)):
            print(f'{i} - {func[i]}')
        opc = int(input('Informe a função a ser escolhida:'))
        match opc:
            case 0:
                task = input(f'Informe a {x}º tarefa a ser inserida:')    
                print()
                list_tarefas[x] = task
                x+=1        
            case 1:
                task = input('Informe a tarefa a ser removida:')
                for chave, x in list(list_tarefas.items()):
                    if list_tarefas[chave] == task:  
                        list_tarefas.pop(chave, 'Tarefa não encontrada!')
                print()                                        
            case 2:
                print()
                print('TAREFAS:')
                for chave, valor in list_tarefas.items():
                    print(f'{chave} - {valor}')      
                print()                          
            case 3:
                task = input('Informe a tarefa a ser alterada:')
                for chave, x in list_tarefas.items():
                    if list_tarefas[chave] == task:  
                        new_task = input('Informe a nova tarefa:')
                        list_tarefas[chave] = new_task                          
                print()            
            case 4:
                x = 0
                n-=1                
            case _:
                print('Você digitou errado! Digite novamente!')    

#Adicionar funcionalidades relacionadas ao tempo de cada tarefa e NÃO poder colocar duas tarefas no mesmo horário
    