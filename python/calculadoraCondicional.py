print("===================================")
print("          MI CALCULADORA     ")
print("===================================")

while True:
    print("")
    print("¿Que operación deseas realizar?")
    print("1. sumar")
    print("2. restar")
    print("3. salir")
    print("==================================")

opción = input("Seleccionar una opción (1/2/3): ")

if opción == "1":
    num1 = input ("Ingresa el primer número: ")
    num1 = int(num1)
    num2 = input ("Ingresa elsegundo número: ")
    num2 = int(num2)
    print("el resultado de la suma es:", num1 + num2)

elif opción == "2":
    num1 = input("Ingresa el primer número: ")
    num1 = int(num1)
    num2 = input("Igresa el segundo número: ")
    num2 = int(num2)
    print("El resultado de la resta es:", num1 - num2)

elif opción == "3":
    print("Gracias por usar la calculadora!")
    break

else:
    print("Opción incorrecta. Intenta nuevamente.")

    #Aquí podemos agregar más operaciones, como multiplicación

    print("==================================")
    print("          HASTA PRONTO     ")
    print("==================================")
    
                       
