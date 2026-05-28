# Programa sencillo que suma tres números ingresados por el usuario

try:
    numero1 = int(input('Ingresa el primer número: '))
    numero2 = int(input('Ingresa el segundo número: '))
    numero3 = int(input('Ingresa el tercer número: '))

    suma = numero1 + numero2 + numero3
    print(f'La suma de los tres números es: {suma}')
except ValueError:
    print('Por favor, ingresa solo valores numéricos.')
