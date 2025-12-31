

def soma(primeiro,segundo):

    if primeiro >= 0 and segundo >= 0:
        return primeiro + segundo
    else:
        print('Não somamos números negativos.')
        return None
    
def diferenca(diminuindo,subtrativo):

    pass


def divisao(divisor,dividendo):

    pass

def mult(fact1,fact2):

    pass



while True:
    print('\nBen-vindo a nossa calculadora\n')
    print('===============================\n')
    print('1-Somar\n')
    print('2-sair\n')

    aux = int(input('Digite a opção: '))

    if aux == 1:
        try:
            primeiro = float(input('Digete o primeiro número: '))
            segundo = float(input('Digite o segundo número: '))
            var = soma(primeiro,segundo)
            if var is not None:
                print(f' o resultado é :{var}')

        except ValueError:
            print('Não é possivel fazer a soma de letras')

    elif aux == 2:
        print('Saindo...')
        break
    else:
        print('Temos apenas duas opções')


