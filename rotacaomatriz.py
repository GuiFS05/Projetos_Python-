#A ideia é pegar uma matriz aleatória e fazer com que ela rotacione no sentido horário
def rotaciona_matriz(m,n):
    mat= []
    for i in range(m):
        col = []
        for x in range(n):
            col.append(int(input(f'{i+1}ºLinha e {x+1}ºColuna:')))
        mat.append(col)
    tam = len(mat)  

    #Matriz rotacionada
    for i in range(tam):
        if i == 0:
            for j in range(1):
                temp = mat[j][i+1]
                mat[j][i-1] = mat[j][i]   
    for j in range(1,tam):
        if j == 1:
            for i in range(1):
                temp_m = mat[j][i]
                mat[j][i] = mat[j][i+1]
                mat[j][i+1] = temp
    for i in range(tam-1):
        if i == 0:
            for j in range(1):
                mat[j][i] = temp_m

    print('A matriz rotacionada é:')
    for j in mat:
        for i in j:
            print(i, end=' ')
        print()    

m = int(input('Digite o número de linhas:'))
n = int(input('Digite o número de colunas:'))
print(rotaciona_matriz(m,n))

#Objetivo parcialmente concluído :)
#Refazer isso amanhã de manhã