# 1. Definición de variables de precios
VALOR_CITA = 50000         # Costo base por consulta
PRECIO_LIMPIEZA = 80000    # Costo del servicio de limpieza
PRECIO_CALZAS = 60000      # Costo unitario por calza (resina)
PRECIO_EXTRACCION = 90000  # Costo por cada extracción
PRECIO_DIAGNOSTICO = 40000 # Costo del diagnóstico inicial

2. Arreglos (listas) paralelos para almacenar la información de los registros
cedulas = []          
nombres = []          
atenciones = []       
totales_pagar = []    

print("--- REGISTRO DE CLIENTES ODONTOLÓGICOS ---")

# Inicio del ciclo principal de captura de datos
while True: 
    # Captura la cédula, elimina espacios y verifica que sean dígitos con longitud mínima
    cedula = input("\nIngrese Cédula: ").strip()
    if not cedula.isdigit() or len(cedula) < 5:
        print("Error: La cédula debe ser numérica y tener al menos 5 dígitos.")
        continue # Reinicia el ciclo si la validación falla

#Alerta de error: Validación de Caracteres Especiales en Nombre
#El sistema acepta cualquier dato(Letras, numeros, caracteres especiales, siempre que no quede vacio)

    # Captura datos básicos y normaliza el texto (Título para nombres, Capitalize para tipos)
    nombre = input("Ingrese Nombre: ").strip().title()
    telefono = input("Ingrese Teléfono: ").strip()
    tipo_cliente = input("Tipo de Cliente (Particular, EPS, Prepagada): ").strip().capitalize()
 
 #Alerta de error: No valida el tipo de cliente
 #No se restringe la entrada a valores diferentes
 
 
 #Alerta de error: Se ingresa el telefono
 #No se valida que sea númerico ni que cumpla con la máxima longitud standar (15 caracteres)
 
    
    # Muestra opciones y normaliza la entrada para asegurar coincidencia con la lista de servicios
    print("Opciones: Limpieza, Calzas, Extracción, Diagnóstico")
    atencion_input = input("Tipo de Atención: ").strip().capitalize()

    # Verifica si el servicio ingresado existe en la lista permitida
    servicios_validos = ["Limpieza", "Calzas", "Extracción", "Diagnóstico"]
    if atencion_input not in servicios_validos:
        print("Error: Servicio no reconocido. Intente nuevamente.")
        continue

    # Manejo de excepciones para capturar errores de entrada numérica
    try:
        # Algunos servicios son únicos (cantidad 1), otros requieren especificar cantidad
        if atencion_input == "Limpieza" or atencion_input == "Diagnóstico":
            cantidad = 1
        else:
            cantidad = int(input(f"Ingrese cantidad para {atencion_input}: "))
            # Evita que se ingresen números negativos o cero
            if cantidad <= 0:
                print("Error: La cantidad debe ser mayor a cero.")
                continue
    except ValueError:
        # Se ejecuta si el usuario ingresa letras o símbolos en lugar de números
        print("Error: Debe ingresar un número entero válido para la cantidad.")
        continue

    # Captura datos de la cita
    prioridad = input("Prioridad (Normal, Urgente): ").strip().capitalize()
    fecha = input("Fecha de la cita (DD/MM/AAAA): ").strip()

#Alerta de error: No valida el tipo de prioridad
 #No se restringe la entrada a valores diferentes


#Alerta de erro: Formato de fecha
#Se ingresa como texto simple pero no se valida el formato 


    # Lógica de asignación de precios basada en la selección del usuario
    valor_atencion_unidad = 0
    if atencion_input == "Limpieza":
        valor_atencion_unidad = PRECIO_LIMPIEZA
    elif atencion_input == "Calzas":
        valor_atencion_unidad = PRECIO_CALZAS
    elif atencion_input == "Extracción":
        valor_atencion_unidad = PRECIO_EXTRACCION
    elif atencion_input == "Diagnóstico":
        valor_atencion_unidad = PRECIO_DIAGNOSTICO

    # Cálculo del monto total a pagar por el paciente
    pago_final = VALOR_CITA + (valor_atencion_unidad * cantidad)

    # Agrega los datos validados a las listas
    cedulas.append(cedula)
    nombres.append(nombre)
    atenciones.append(atencion_input)
    totales_pagar.append(pago_final)

    # Pregunta de control continuar en el bucle
    continuar = input("¿Desea registrar otro cliente? (s/n): ").lower()
    if continuar != "s":
        break

# 3. Procesamiento de datos 
total_clientes = len(nombres)
ingresos_totales = sum(totales_pagar) 
contador_extracciones = 0 

# Recorre la lista en busqueda
for i in range(total_clientes):
    if atenciones[i] == "Extracción":
        contador_extracciones += 1

print("\n--- RESULTADOS GENERALES ---")
print(f"Total Clientes: {total_clientes}")
print(f"Ingresos Totales Recibidos: ${ingresos_totales}")
print(f"Clientes para Extracción de dientes: {contador_extracciones}")

# 4. Implementación de Ordenamiento
for i in range(total_clientes):
    for j in range(0, total_clientes - i - 1):
        
        # Compara el valor pagado actual con el siguiente
        if totales_pagar[j] < totales_pagar[j+1]:
            
            # Realiza el intercambio (swap) sincronizado en todas las listas para no perder la relación de los datos
            totales_pagar[j], totales_pagar[j+1] = totales_pagar[j+1], totales_pagar[j]
            nombres[j], nombres[j+1] = nombres[j+1], nombres[j]
            cedulas[j], cedulas[j+1] = cedulas[j+1], cedulas[j]
            atenciones[j], atenciones[j+1] = atenciones[j+1], atenciones[j]

print("\n--- LISTA ORDENADA POR VALOR (MAYOR A MENOR) ---")
for i in range(total_clientes):
    print(f"Cédula: {cedulas[i]} | Nombre: {nombres[i]} | Servicio: {atenciones[i]} | Total: ${totales_pagar[i]}")


#Alerta de error: Vulnerabilidad de Cédulas Duplicadas:
#El sistema no verifica si una cedula ya existe lo que puede generar inconsistencias

# 5. Implementación de Búsqueda Lineal
buscar_ced = input("\nIngrese la cédula del cliente a buscar: ").strip()
encontrado = False

# Recorre la lista de cédulas comparando una a una
for i in range(total_clientes):
    if cedulas[i] == buscar_ced:
        print("\n--- Cliente Encontrado ---")
        print(f"Nombre: {nombres[i]}")
        print(f"Servicio: {atenciones[i]}")
        print(f"Valor Pagado: ${totales_pagar[i]}")
        encontrado = True
        break 

if not encontrado:
    print("El cliente con esa cédula no existe en el sistema.")