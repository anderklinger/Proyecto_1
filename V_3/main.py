import re # Para validación de nombres y fechas

# 1. Definición de variables de precios
VALOR_CITA = 50000
SERVICIOS = {
    "Limpieza": 80000,
    "Calzas": 60000,
    "Extracción": 90000,
    "Diagnóstico": 40000
}

# Lista única para almacenar diccionarios (Sustituye listas paralelas)
registros = []

print("--- REGISTRO DE CLIENTES ODONTOLÓGICOS ---")

while True:
    # --- VALIDACIÓN DE CÉDULA (Y DUPLICADOS) ---
    cedula = input("\nIngrese Cédula: ").strip()
    if not cedula.isdigit() or len(cedula) < 5:
        print("Error: La cédula debe ser numérica y tener al menos 5 dígitos.")
        continue
    
    # QA: Verificar si la cédula ya existe
    existe = any(r['cedula'] == cedula for r in registros)
    if existe:
        print("Error: Esta cédula ya se encuentra registrada.")
        continue

    # --- VALIDACIÓN DE NOMBRE (Solo letras) ---
    nombre = input("Ingrese Nombre: ").strip().title()
    if not nombre.replace(" ", "").isalpha() or len(nombre) < 3:
        print("Error: El nombre debe contener solo letras y ser válido.")
        continue

    # --- VALIDACIÓN DE TELÉFONO ---
    telefono = input("Ingrese Teléfono: ").strip()
    if not telefono.isdigit() or not (7 <= len(telefono) <= 15):
        print("Error: Teléfono inválido (debe tener entre 7 y 15 dígitos numéricos).")
        continue

    # --- VALIDACIÓN DE TIPO DE CLIENTE ---
    tipos_validos = ["Particular", "Eps", "Prepagada"]
    tipo_cliente = input("Tipo de Cliente (Particular, EPS, Prepagada): ").strip().capitalize()
    if tipo_cliente not in tipos_validos:
        print(f"Error: Tipo de cliente no válido. Use: {', '.join(tipos_validos)}")
        continue

    # --- VALIDACIÓN DE SERVICIO ---
    print(f"Opciones: {', '.join(SERVICIOS.keys())}")
    atencion_input = input("Tipo de Atención: ").strip().capitalize()
    if atencion_input not in SERVICIOS:
        print("Error: Servicio no reconocido.")
        continue

    # --- VALIDACIÓN DE CANTIDAD ---
    try:
        if atencion_input in ["Limpieza", "Diagnóstico"]:
            cantidad = 1
        else:
            cantidad = int(input(f"Ingrese cantidad para {atencion_input}: "))
            if cantidad <= 0:
                print("Error: La cantidad debe ser mayor a cero.")
                continue
    except ValueError:
        print("Error: Debe ingresar un número entero válido.")
        continue

    # --- VALIDACIÓN DE PRIORIDAD ---
    prioridades_validas = ["Normal", "Urgente"]
    prioridad = input("Prioridad (Normal, Urgente): ").strip().capitalize()
    if prioridad not in prioridades_validas:
        print("Error: Prioridad no válida.")
        continue

    # --- VALIDACIÓN DE FECHA (Formato DD/MM/AAAA) ---
    fecha = input("Fecha de la cita (DD/MM/AAAA): ").strip()
    formato_fecha = r"^\d{2}/\d{2}/\d{4}$"
    if not re.match(formato_fecha, fecha):
        print("Error: Formato de fecha incorrecto. Use DD/MM/AAAA.")
        continue

    # --- CÁLCULO Y ALMACENAMIENTO ---
    pago_final = VALOR_CITA + (SERVICIOS[atencion_input] * cantidad)
    
    # Creamos un diccionario para el cliente
    nuevo_registro = {
        "cedula": cedula,
        "nombre": nombre,
        "servicio": atencion_input,
        "pago": pago_final
    }
    registros.append(nuevo_registro)

    continuar = input("¿Desea registrar otro cliente? (s/n): ").lower()
    if continuar != "s":
        break

# 3. Procesamiento de datos
total_clientes = len(registros)
ingresos_totales = sum(r['pago'] for r in registros)
contador_extracciones = sum(1 for r in registros if r['servicio'] == "Extracción")

print("\n--- RESULTADOS GENERALES ---")
print(f"Total Clientes: {total_clientes}")
print(f"Ingresos Totales Recibidos: ${ingresos_totales}")
print(f"Clientes para Extracción: {contador_extracciones}")

# 4. Ordenamiento (Bubble Sort sobre lista de diccionarios)
for i in range(total_clientes):
    for j in range(0, total_clientes - i - 1):
        if registros[j]['pago'] < registros[j+1]['pago']:
            registros[j], registros[j+1] = registros[j+1], registros[j]

print("\n--- LISTA ORDENADA POR VALOR (MAYOR A MENOR) ---")
for r in registros:
    print(f"Cédula: {r['cedula']} | Nombre: {r['nombre']} | Servicio: {r['servicio']} | Total: ${r['pago']}")

# 5. Búsqueda Lineal
buscar_ced = input("\nIngrese la cédula del cliente a buscar: ").strip()
encontrado = False

for r in registros:
    if r['cedula'] == buscar_ced:
        print("\n--- Cliente Encontrado ---")
        print(f"Nombre: {r['nombre']} | Servicio: {r['servicio']} | Valor Pagado: ${r['pago']}")
        encontrado = True
        break

if not encontrado:
    print("El cliente con esa cédula no existe en el sistema.")