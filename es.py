from Sistema import Sistema

#funções que lidam com entrada e saida 

def preencher_coeficientes (sistema: Sistema):
        '''captura entrada de coeficientes do usuário'''
        sistema.a = []
        sistema.a_copia=[]
        n = int(input())
        for i in range(n):
            linha = list(map(float, input().split()))
            sistema.a.append(linha)
            sistema.a_copia.append(linha.copy())
       

def preencher_constantes (sistema: Sistema):
    '''captura entrada de constantes do usuário'''
    if sistema.a and len(sistema.a)>0:
        sistema.c = []
        sistema.c_copia = []
        n = sistema.tam()
        for i in range (n):
            constante = float(input())
            sistema.c.append(constante)
            sistema.c_copia.append(constante)

def sinal(n: float, first:bool = False)-> str: 
    '''Extrai sinal de um numero e retorna sinal e numero como string, omitindo o sinal de positivo ou o espaço entre o sinal negativo e numero a depender da posição'''
    if n<0 and first:
        return f'-{abs(n):.2f}'
    elif n<0 and not first :
        return f'- {abs(n):.2f}'
    elif n>=0 and not first:
      return f'+ {abs(n):.2f}'  
    return f'{abs(n):.2f}'


def imprimir_sistema(sistema: Sistema):
    '''imprime sistema com os dados imputados pelo comando a e c'''
    if sistema.c_copia and sistema.a_copia:
        n= sistema.tam()
        for i in range (n):
            linha=f'{sinal(sistema.a_copia[i][0],True)} x{1}'
            for j in range(1,n):
                linha+=f' {sinal(sistema.a_copia[i][j])} x{j+1}'
            
            
            linha+=f' = { sinal(sistema.c_copia[i],True)}'
            print(linha)

def imprimir_solucao(sistema: Sistema):
    '''imprime vetor x do sistema'''
    if sistema.x and len(sistema.x)>0:
        for i in range(len(sistema.x)):
            print(f'x{i+1}: {sistema.x[i]: .2f}')


def imprimir_matriz(lista: list, label:str = None):
    '''imprime uma matriz e sua label'''
    if label:
        print(label)
    for linha in lista:
        print(" ".join(f'{n:.2f}' for n in linha ))


def preencher_iteracao_precisão():
    '''entrada de iteração máxima e precisão para o comando g'''
    it_max = int(input())
    precisao = float(input())

    return it_max, precisao






