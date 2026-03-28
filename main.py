#comentarios
print(35)

print("Hola Python")

#Practica clase 2- A

#Define variables para almacenar el nombre, edad y profesión del usuario.
#Solicita estos datos por teclado utilizando input().
#Imprime en pantalla un mensaje personalizado incluyendo todos estos datos.

nombre = input("Ingrese su nombre: ")
edad = input("Ingrese su edad: ")
profesion = input("Ingrese su profesión: ")

print("Hola, soy " + nombre + ", tengo " + edad + " años y trabajo como " + profesion)

#Practica clase 2- B

#Escribe un pequeño script que utilice un bucle para mostrar los primeros 10 números pares.
#Usa condicionales para validar y mostrar sólo los números pares.
print("Mostrar los primeros 10 numeros pares")
for i in range(0, 20):
    if i % 2 == 0:
        print(i)
#Refactorizacion de una calculadora con al menos 4 funciones
print("Calculadora")

def sumar(a, b):
    return a + b
def restar(a, b):
    return a - b
def multiplicar(a, b):
    return a * b
def dividir(a, b):
    if b == 0:
        return "Error: no se puede dividir por cero"
    return a / b
try:
    num1 = float(input("Primer numero: "))
    num2 = float(input("Segundo numero: "))
    print("1) Sumar 2) Restar 3) Multiplicar 4) Dividir")
    opcion = input("Seleccione una opcion (1-4): ")

    if opcion == '1':
        resultado = sumar(num1, num2)
    elif opcion == '2':
        resultado = restar(num1, num2)
    elif opcion == '3':
        resultado = multiplicar(num1, num2)
    elif opcion == '4':
        resultado = dividir(num1, num2)
    else:
        resultado = "Opcion invalida"

    print(f"Resultado: {resultado}")
except ValueError:
    print("Error: ingresá números válidos")