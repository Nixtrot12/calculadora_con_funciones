def sumar(a,b):
    return a+b

def restar(a,b):
    return a-b

def multiplicar(a,b):
    return a*b

def dividir(a,b):
    if b==0:
        return "Error: No se puede dividir por cero."
    else:
        return a/b

num1=int(input("Ingresa el primer número: "))
num2=int(input("Ingresa el segundo número: "))

result_suma=sumar(num1,num2)
result_resta=restar(num1,num2)
result_multiplicar=multiplicar(num1,num2)
result_dividir=dividir(num1,num2)

print(f"La suma es: {result_suma}\nLa resta es: {result_resta}\nLa multiplicación es: {result_multiplicar}\nLa división es: {result_dividir}")


