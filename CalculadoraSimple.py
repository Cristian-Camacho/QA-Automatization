def sumar( a , b):
    return a + b

def restar( a , b):
    return a - b

def multiplicar( a , b):
    return a * b

def dividir( a , b):
    if b == 0:
        raise ValueError("Error dividir por 0")
    return a / b

#    try:
#        return a / b
#    except ZeroDivisionError as e:
#        return(f"Error en el divisor: {e}")



def calculadora( operacion, a , b):
    if operacion == "SUMAR":
        return sumar(a,b)
    elif operacion == "RESTAR":
        return restar(a,b)
    elif operacion == "MULTIPLICAR":
        return multiplicar(a,b)
    elif operacion == "DIVIDIR":
        return dividir(a,b)
    else:
        return(f"Operacion {operacion} ingresada invalida")
     

#oper = input("Ingrese que operacion quiere realizar, entre 'Sumar', 'Restar', 'Multiplicar', 'Dividir' ").upper()

#x = False
#while x == False:
#    try:
#        x = int(input("Ingrese el primer valor de la operacion "))
#    except ValueError as e:
#        x = False
#        print(f"Error en valor ingresado: {e}")
#y = False
#while y == False:
#    try:
#        y = int(input("Ingrese el segundo valor de la operacion "))
#    except ValueError as e:
#        y = False
#        print(f"Error en valor ingresado: {e}")


#print(calculadora(oper,x,y))