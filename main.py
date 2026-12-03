from Sistema import Sistema
from gauss import gauss, gauss_parcial
from gauss_jacobi import gauss_jacobi
# from lu import lu

import es

def main():
    '''função principal do programa'''
    sistema = Sistema.__new__(Sistema)


    running = True


    while running:
        comando = input()

        match comando:
            case 'a':
                es.preencher_coeficientes(sistema)   
            case 'c':
                es.preencher_constantes(sistema)
            case 'p':
                es.imprimir_sistema(sistema)
            case 's':
                gauss(sistema)
            case 'r':
                gauss_parcial(sistema)
            case 'g':
                #lu(sistema)
                gauss_jacobi(sistema)

            case 'e':
                running = False
                break


if __name__ == '__main__':
    main()