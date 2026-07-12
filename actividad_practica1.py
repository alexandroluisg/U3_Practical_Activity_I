# Constantes del menú
OPCION_POTENCIA = 1
OPCION_SUMA = 2
OPCION_FACTORIAL = 3
OPCION_REPORTE = 4
OPCION_SALIR = 5
OPCION_SUMA_DIGITOS = 6

# Lista para guardar las operaciones realizadas
historial = []

def mostrar_menu():
    """Muestra las opciones del menú principal."""

    print("\n===== MENÚ PRINCIPAL =====")
    print("1. Calcular potencia")
    print("2. Calcular suma acumulada")
    print("3. Calcular factorial")
    print("4. Ver reporte de la sesión")
    print("5. Salir")
    print("6. Calcular suma de dígitos")

#Función que calcula la potencia usando recursividad
def calcular_potencia(base, exponente):
    """
    Calcula la potencia de un número usando recursividad.

    Parámetros:
    base: número que se va a elevar.
    exponente: número de veces que se multiplica la base.

    Regresa:
    El resultado de la potencia.
    """

    if exponente == 0:
        return 1
    else:
        return base * calcular_potencia(base, exponente - 1)
    
#Función que calcula la suma acumulada usando recursividad    
def calcular_suma(numero):
    """
    Calcula la suma acumulada desde 1 hasta un número usando recursividad.

    Parámetros:
    numero: número entero positivo.

    Regresa:
    La suma acumulada.
    """

    if numero == 1:
        return 1
    else:
        return numero + calcular_suma(numero - 1)
    
#Función que calcula el factorial usando recursividad
def calcular_factorial(numero):
    """
    Calcula el factorial de un número usando recursividad.

    Parámetros:
    numero: número entero mayor o igual a cero.

    Regresa:
    El factorial del número.
    """

    if numero == 0:
        return 1
    else:
        return numero * calcular_factorial(numero - 1)
    
# Función que calcula la suma de los dígitos usando recursividad
def calcular_suma_digitos(numero):
    """
    Calcula la suma de los dígitos de un número usando recursividad.

    Parámetros:
    numero: número entero positivo.

    Regresa:
    La suma de sus dígitos.
    """

    if numero < 10:
        return numero
    else:
        return (numero % 10) + calcular_suma_digitos(numero // 10)

# Procedimiento para mostrar el reporte de la sesión
def mostrar_reporte(historial):
    """
    Muestra el historial de las operaciones realizadas.

    Parámetros:
    historial: lista con las operaciones realizadas.

    Regresa:
    No regresa ningún valor.
    """

    if len(historial) == 0:
        print("\nNo hay operaciones registradas aún.")
    else:
        print("\n===== REPORTE DE LA SESIÓN =====")
        print("No.  Tipo  Datos  Resultado")

        for operacion in historial:
            print(
                operacion["numero"],
                operacion["tipo"],
                operacion["datos"],
                operacion["resultado"]
            )

#Aqui van los contadores
        potencia = 0
        suma = 0
        factorial = 0
        suma_digitos = 0

        for operacion in historial:

            if operacion["tipo"] == "Potencia":
                potencia += 1

            elif operacion["tipo"] == "Suma acumulada":
                suma += 1

            elif operacion["tipo"] == "Factorial":
                factorial += 1

            elif operacion["tipo"] == "Suma de dígitos":
                suma_digitos += 1

        print("\nCantidad de operaciones realizadas:")
        print("Potencia:", potencia)
        print("Suma acumulada:", suma)
        print("Factorial:", factorial)
        print("Suma de dígitos:", suma_digitos)

numero_operacion = 1

while True:

    mostrar_menu()

    opcion = int(input("\nSeleccione una opción: "))

    if opcion == OPCION_POTENCIA:

        base = int(input("Ingrese la base: "))

        exponente = int(input("Ingrese el exponente: "))

        while exponente < 0:
            print("Error. El exponente no puede ser negativo.")
            exponente = int(input("Ingrese nuevamente el exponente: "))

        resultado = calcular_potencia(base, exponente)

        print("Resultado:", resultado)

        historial.append({
            "numero": numero_operacion,
            "tipo": "Potencia",
            "datos": "Base: " + str(base) + ", Exponente: " + str(exponente),
            "resultado": resultado
        })

        numero_operacion += 1

    elif opcion == OPCION_SUMA:

        numero = int(input("Ingrese un número entero positivo: "))

        while numero <= 0:
            print("Error. Debe ingresar un número mayor que cero.")
            numero = int(input("Ingrese nuevamente el número: "))

        resultado = calcular_suma(numero)

        print("Resultado:", resultado)

        historial.append({
            "numero": numero_operacion,
            "tipo": "Suma acumulada",
            "datos": "Número: " + str(numero),
            "resultado": resultado
        })

        numero_operacion += 1

    elif opcion == OPCION_FACTORIAL:

        numero = int(input("Ingrese un número entero mayor o igual a cero: "))

        while numero < 0:
            print("Error. Debe ingresar un número mayor o igual a cero.")
            numero = int(input("Ingrese nuevamente el número: "))

        resultado = calcular_factorial(numero)

        print("Resultado:", resultado)

        historial.append({
            "numero": numero_operacion,
            "tipo": "Factorial",
            "datos": "Número: " + str(numero),
            "resultado": resultado
        })

        numero_operacion += 1

    elif opcion == OPCION_REPORTE:

        mostrar_reporte(historial)

    elif opcion == OPCION_SUMA_DIGITOS:

        numero = int(input("Ingrese un número entero positivo: "))

        while numero <= 0:
            print("Error. Debe ingresar un número mayor que cero.")
            numero = int(input("Ingrese nuevamente el número: "))

        resultado = calcular_suma_digitos(numero)

        print("Resultado:", resultado)

        historial.append({
            "numero": numero_operacion,
            "tipo": "Suma de dígitos",
            "datos": "Número: " + str(numero),
            "resultado": resultado
        })

        numero_operacion += 1

    elif opcion == OPCION_SALIR:

        print("\nGracias por utilizar el programa.")
        break

    else:

        print("Error. Opción no válida.")