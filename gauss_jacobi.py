from Sistema import Sistema
from es import imprimir_solucao


def iterar(sistema: Sistema, max_iter: int, precisao: float):
    '''soluciona sistema por Gauss-Jacobi'''
    
    tam = sistema.tam()
    
    
    x_iter =[1]*tam
    x_anterior =[0]*tam

   

    iteracao= 0
    while iteracao < max_iter :

        x_anterior,x_iter=x_iter,x_anterior
        for i in range(tam):
            val = sistema.c[i]
            
            for j in range(tam):

                if i!=j:
                    val -= sistema.a[i][j]*x_anterior[j]

            val /=sistema.a[i][i]
            x_iter[i] = val

        erro = calcular_erro_relativo([x_anterior,x_iter])
            
        iteracao+=1
            
        if precisao > erro:
            precisao= erro                
            break

           
    sistema.x = x_iter
    
    return [x_anterior, x_iter], iteracao, precisao




def calcular_erro_relativo(valores_x:list) -> float:
    '''calcula erro relativo da iteração'''
    
    ultima_iter = valores_x[1]
    penultima_iter =[ abs(x) for x in valores_x[0] ]
    subs=[]

    for i in range(len(valores_x)):
        subs.append(abs(ultima_iter[i]-penultima_iter[i]))
        
    return max(subs)/max(ultima_iter)




def checar_linhas(sistema: Sistema):
    '''Checa regra das linhas'''

    tam = sistema.tam()


    for linha in range(tam):
        idx_maior = sistema.a[linha].index(max(sistema.a[linha]))
        
        if idx_maior != linha:
            sistema.trocar_linhas(linha,idx_maior)

        
    for linha in range(tam):
         
        if abs(sistema.a[linha][linha]) >= sum([abs(coeficiente) for coeficiente in sistema.a[linha]]) - abs(sistema.a[linha][linha]):
            return False
    
    return True

def checar_colunas(sistema: Sistema):
    '''Checa regra das colunas'''
    tam = sistema.tam()

    for coluna in range(tam):
        coef_coluna = [sistema.a[linha][coluna] for linha in range(tam)]
        idx_maior = coef_coluna.index(max(coef_coluna))

        if idx_maior != coluna:
            sistema.trocar_colunas(idx_maior, coluna)

    for coluna in range(tam):
        coef_coluna = [sistema.a[linha][coluna] for linha in range(tam)]

        if abs(coef_coluna[coluna]) >= sum([abs(coeficiente) for coeficiente in coef_coluna]) - abs(coef_coluna[coluna]):
            return False

    return True


def criterio_colunas(sistema: Sistema):
    converge = checar_colunas(sistema)
    complemento = 'garante convergencia' if converge else 'nao garante convergencia'
    print(f'criterio das colunas: {complemento}')

def criterio_linhas(sistema:Sistema):
    converge = checar_linhas(sistema)
    complemento = 'garante convergencia' if converge else 'nao garante convergencia'
    print(f'criterio das linhas: {complemento}')



def gauss_jacobi(sistema:Sistema, max_iter:int , precisao:float):
    iteracoes,precisao = iterar(sistema, max_iter, precisao)
    imprimir_solucao(sistema)
    print(f'numero de iterações: {iteracoes}')
    
    print(f'erro relativo: {precisao:.4f}')
    print(f'{precisao:.2f}')
    
    