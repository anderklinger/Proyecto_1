import tkinter as tk
from tkinter import messagebox, ttk
import re

# --- LÓGICA DE NEGOCIO ---
VALOR_CITA = 50000
SERVICIOS = {
    "Limpieza": 80000,
    "Calzas": 60000,
    "Extracción": 90000,
    "Diagnóstico": 40000
}

class OdontoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión Odontológica")
        self.root.geometry("800x650")
        self.registros = []
        
        self.setup_ui()

    def setup_ui(self):
        # Contenedor Principal
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(main_frame, text="REGISTRO DE PACIENTES", font=('Helvetica', 16, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

        # --- FORMULARIO ---
        fields = [
            ("Cédula:", "cedula"),
            ("Nombre Completo:", "nombre"),
            ("Teléfono:", "telefono"),
            ("Fecha (DD/MM/AAAA):", "fecha")
        ]
        
        self.entries = {}
        for i, (label, key) in enumerate(fields):
            ttk.Label(main_frame, text=label).grid(row=i+1, column=0, sticky=tk.W, pady=5)
            entry = ttk.Entry(main_frame, width=30)
            entry.grid(row=i+1, column=1, pady=5, padx=5)
            self.entries[key] = entry

        # Combobox para Tipo Cliente
        ttk.Label(main_frame, text="Tipo de Cliente:").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.tipo_cliente = ttk.Combobox(main_frame, values=["Particular", "Eps", "Prepagada"], state="readonly", width=27)
        self.tipo_cliente.grid(row=5, column=1, pady=5)
        self.tipo_cliente.current(0)

        # Combobox para Servicio
        ttk.Label(main_frame, text="Servicio:").grid(row=6, column=0, sticky=tk.W, pady=5)
        self.servicio = ttk.Combobox(main_frame, values=list(SERVICIOS.keys()), state="readonly", width=27)
        self.servicio.grid(row=6, column=1, pady=5)
        self.servicio.current(0)

        # Cantidad
        ttk.Label(main_frame, text="Cantidad:").grid(row=7, column=0, sticky=tk.W, pady=5)
        self.cantidad = ttk.Spinbox(main_frame, from_=1, to=10, width=28)
        self.cantidad.set(1)
        self.cantidad.grid(row=7, column=1, pady=5)

        # Botones de Acción
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=8, column=0, columnspan=2, pady=15)
        
        ttk.Button(btn_frame, text="Registrar Cliente", command=self.registrar_cliente).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Buscar por Cédula", command=self.buscar_cliente).pack(side=tk.LEFT, padx=5)

        # --- TABLA DE RESULTADOS ---
        columns = ("cedula", "nombre", "servicio", "pago")
        self.tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=8)
        
        self.tree.heading("cedula", text="Cédula")
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("servicio", text="Servicio")
        self.tree.heading("pago", text="Total Pagado")
        
        self.tree.column("pago", anchor=tk.E)
        self.tree.grid(row=9, column=0, columnspan=2, sticky='nsew', pady=10)

        # --- RESUMEN ---
        self.lbl_resumen = ttk.Label(main_frame, text="Total Clientes: 0 | Ingresos: $0", font=('Helvetica', 10, 'italic'))
        self.lbl_resumen.grid(row=10, column=0, columnspan=2, pady=5)

    def validar_datos(self):
        # QA: Validación rigurosa de entradas
        cedula = self.entries['cedula'].get().strip()
        nombre = self.entries['nombre'].get().strip()
        telefono = self.entries['telefono'].get().strip()
        fecha = self.entries['fecha'].get().strip()
        
        if not (cedula.isdigit() and len(cedula) >= 5):
            return "Cédula inválida (mínimo 5 dígitos)."
        
        if any(r['cedula'] == cedula for r in self.registros):
            return "La cédula ya existe en el sistema."
            
        if not nombre.replace(" ", "").isalpha() or len(nombre) < 3:
            return "Nombre inválido (solo letras)."
            
        if not re.match(r"^\d{2}/\d{4}$", "/".join(fecha.split("/")[1:])): # Simplificación de regex
             if not re.match(r"^\d{2}/\d{2}/\d{4}$", fecha):
                return "Formato de fecha incorrecto (DD/MM/AAAA)."

        return None

    def registrar_cliente(self):
        error = self.validar_datos()
        if error:
            messagebox.showerror("Error de Validación", error)
            return

        # Cálculos
        serv = self.servicio.get()
        cant = int(self.cantidad.get())
        pago_final = VALOR_CITA + (SERVICIOS[serv] * cant)

        # Guardar Registro
        nuevo = {
            "cedula": self.entries['cedula'].get(),
            "nombre": self.entries['nombre'].get().title(),
            "servicio": serv,
            "pago": pago_final
        }
        self.registros.append(nuevo)
        
        # Ordenar por pago (Descendente) - Optimización: Sort nativo Timsort
        self.registros.sort(key=lambda x: x['pago'], reverse=True)
        
        self.actualizar_tabla()
        self.limpiar_campos()
        messagebox.showinfo("Éxito", "Cliente registrado correctamente.")

    def actualizar_tabla(self):
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Llenar tabla y calcular totales
        total_ingresos = 0
        for r in self.registros:
            self.tree.insert("", tk.END, values=(r['cedula'], r['nombre'], r['servicio'], f"${r['pago']}"))
            total_ingresos += r['pago']
            
        self.lbl_resumen.config(
            text=f"Total Clientes: {len(self.registros)} | Ingresos Totales: ${total_ingresos}"
        )

    def buscar_cliente(self):
        busqueda = self.entries['cedula'].get().strip()
        if not busqueda:
            messagebox.showwarning("Atención", "Ingrese una cédula para buscar.")
            return
            
        # QA: Búsqueda eficiente
        cliente = next((r for r in self.registros if r['cedula'] == busqueda), None)
        
        if cliente:
            messagebox.showinfo("Cliente Encontrado", 
                f"Nombre: {cliente['nombre']}\nServicio: {cliente['servicio']}\nTotal Pagado: ${cliente['pago']}")
        else:
            messagebox.showerror("Error", "Cédula no encontrada.")

    def limpiar_campos(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.cantidad.set(1)

if __name__ == "__main__":
    root = tk.Tk()
    app = OdontoApp(root)
    root.mainloop()