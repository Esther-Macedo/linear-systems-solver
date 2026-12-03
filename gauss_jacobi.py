from Sistema import Sistema
from es import preencher_iteracao_precisão, imprimir_solucao


def iterar(sistema: Sistema, max_iter: int, precisao: float):
    '''soluciona sistema por Gauss-Jacobi'''
    
    max_iter,precisao = preencher_iteracao_precisão()
    tam = sistema.tam()
    #inicializa vetores x(i) com valores da  hipotese inicial
    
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


    

def gauss_jacobi(sistema:Sistema):
    max_iter,precisao = preencher_iteracao_precisão()
    iteracoes,precisao = iterar(sistema, max_iter, precisao)
    imprimir_solucao(sistema)
    print('numero de iterações')
    print(iteracoes)
    print('precisao')
    print(f'{precisao:.2f}')
    
    