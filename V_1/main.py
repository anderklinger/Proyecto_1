# 1. Definición de variables de precios
VALOR_CITA = 50000        
PRECIO_LIMPIEZA = 80000   
PRECIO_CALZAS = 60000     
PRECIO_EXTRACCION = 90000 
PRECIO_DIAGNOSTICO = 40000 

# 2. Arreglos (listas) para almacenar los datos en memoria de forma dinámica
cedulas = []        
nombres = []        
atenciones = []     
totales_pagar = []  

print("--- REGISTRO DE CLIENTES ODONTOLÓGICOS ---")

# Ciclo infinito para registrar múltiples clientes hasta que el usuario decida parar
while True: 
    # Captura de datos básicos del cliente mediante entrada por teclado
    cedula = input("\nIngrese Cédula: ")         
    nombre = input("Ingrese Nombre: ")           
    telefono = input("Ingrese Teléfono: ")       
    tipo_cliente = input("Tipo de Cliente (Particular, EPS, Prepagada): ") 
    atencion = input("Tipo de Atención (Limpieza, Calzas, Extracción, Diagnóstico): ") 

#Alerta de Error 1: Sensibilidad a Mayúsculas/Minúsculas 
#No se valida longitud ni tipo de dato


#Alerta de Error 2: Sensibilidad a Mayúsculas/Minúsculas 
# Se puede generar error al ingresar limpieza en lugar de Limpieza
    
        # Lógica de cantidad: Limpieza y Diagnóstico siempre valen por 1 unidad
    if atencion == "Limpieza" or atencion == "Diagnóstico":
        cantidad = 1
    else:
        # Para Calzas o Extracción, solicita al usuario la cantidad específica
        cantidad = int(input(f"Ingrese cantidad para {atencion}: "))

#Alerta de error 3: Error de Entrada de Datos (Crash por Tipado): 
# En la línea cantidad = int(input(...)), si el usuario ingresa una letra o 
# deja el espacio vacío, el programa se detendrá inmediatamente. 


#Alerta de Error 4: No valida numeros negativos o cero

    prioridad = input("Prioridad (Normal, Urgente): ") 
    fecha = input("Fecha de la cita: ")               

    # Estructura condicional para asignar el precio unitario según el servicio elegido
    valor_atencion_unidad = 0
    if atencion == "Limpieza":
        valor_atencion_unidad = PRECIO_LIMPIEZA
    elif atencion == "Calzas":
        valor_atencion_unidad = PRECIO_CALZAS
    elif atencion == "Extracción":
        valor_atencion_unidad = PRECIO_EXTRACCION
    elif atencion == "Diagnóstico":
        valor_atencion_unidad = PRECIO_DIAGNOSTICO

    # Cálculo del valor total: Costo base de cita + (Precio del servicio * Cantidad)
    pago_final = VALOR_CITA + (valor_atencion_unidad * cantidad)

    # Agrega los datos capturados y calculados al final de sus respectivas listas
    cedulas.append(cedula)
    nombres.append(nombre)
    atenciones.append(atencion)
    totales_pagar.append(pago_final)

    # Pregunta si se desea continuar; si la respuesta no es 's', rompe el ciclo while
    continuar = input("¿Desea registrar otro cliente? (s/n): ")
    if continuar.lower() != "s":
        break

# 3. Cálculos sobre los datos recolectados
total_clientes = len(nombres)           # Obtiene la cantidad total de registros en la lista
ingresos_totales = sum(totales_pagar)   # Suma todos los valores de la lista de pagos
contador_extracciones = 0               # Inicializa contador para el servicio de extracción

# Recorre los registros para contar cuántas extracciones se realizaron
for i in range(total_clientes):
    if atenciones[i] == "Extracción":
        contador_extracciones = contador_extracciones + 1

# Muestra en pantalla el resumen de las estadísticas
print("\n--- RESULTADOS GENERALES ---")
print("Total Clientes:", total_clientes)
print("Ingresos Totales Recibidos:", ingresos_totales)
print("Clientes para Extracción de dientes:", contador_extracciones)

# 4. Ordenamiento de Mayor a Menor (Método Burbuja)

for i in range(total_clientes):
    for j in range(0, total_clientes - i - 1):
        # Condición: si el elemento actual es menor que el siguiente, se intercambian (descendente)
        if totales_pagar[j] < totales_pagar[j+1]:
            
            # Intercambio del valor a pagar en la lista totales_pagar
            aux_pago = totales_pagar[j]
            totales_pagar[j] = totales_pagar[j+1]
            totales_pagar[j+1] = aux_pago
            
            # Intercambio sincronizado del nombre para no perder la relación de los datos
            aux_nom = nombres[j]
            nombres[j] = nombres[j+1]
            nombres[j+1] = aux_nom

            # Intercambio sincronizado de la cédula para mantener la integridad del registro
            aux_ced = cedulas[j]
            cedulas[j] = cedulas[j+1]
            cedulas[j+1] = aux_ced

# Muestra la lista ya organizada de mayor a menor según el monto pagado
print("\n--- LISTA ORDENADA POR VALOR (MAYOR A MENOR) ---")
for i in range(total_clientes):
    print(f"Cédula: {cedulas[i]} | Nombre: {nombres[i]} | Total: ${totales_pagar[i]}")

# 5. Búsqueda Lineal por Cédula específica
buscar_ced = input("\nIngrese la cédula del cliente a buscar: ") # Valor a buscar
encontrado = False # Bandera para saber si se halló el registro

# Recorre la lista de cédulas comparando cada una con el valor buscado
for i in range(total_clientes):
    if cedulas[i] == buscar_ced:
        # Si coincide, imprime los datos correspondientes a ese índice
        print("--- Cliente Encontrado ---")
        print("Nombre:", nombres[i])
        print("Valor Pagado:", totales_pagar[i])
        encontrado = True # Cambia el estado de la bandera
        break 

# Si después de recorrer todo el ciclo la bandera sigue en False, informa al usuario
if encontrado == False:
    print("El cliente con esa cédula no existe en el sistema.")