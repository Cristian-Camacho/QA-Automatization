#

edad = 15
nombre = "carlos"
altura = 1.66
esMayorEdad = True

# Entrada y Salida de Datos

#print(nombre)

#input("Ingresa tu comida favorita: ")

#Convertir Tipos de Datos

#edadIngresada = int(input("Ingresa tu edad: "))
#print (type(edadIngresada))

suma = 6+9
potencia = 2**2
divisionConDecimales = 8/4
divisionEntero = 8//4
resto = 8/3

booleano = 5 != 2
edad = 20
licencia=True

#print(not(edad >= 18 and licencia))

#puntuacion = int(input("Ingrese su nota (entre 1 - 10): "))

#if puntuacion >= 9:
#    print("Excelente")
#elif puntuacion >= 7:
#    print ("bien")
#else:
#    print("desaprobado")


#range(stop)
#range(start, stop)
#range(start, stop, step)

#for i in range (2, 21, 2):
#    print(i)


#Clase 3

#listas []

mi_lista = ["arg", 500, False]

#mi_lista.append(200)
#mi_lista.insert(1, "Shit")
#mi_lista.remove("Shit")

#tuplas ()

mi_tupla = ("Celeste", 200, "Rojo")
#INMUTABLES

#diccionario {}

persona = {
    "nombre" : "Jaime",
    "apellido" : "Desconocido",
    "edad" : 33
}

#for i in persona:
#    print(persona[i])


#Funciones

def Saludo(nombre):
    return f"Hello there {nombre}"


print(Saludo("cacho"))