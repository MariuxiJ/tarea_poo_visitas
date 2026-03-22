import tkinter as tk
from tkinter import ttk, messagebox

class AppTkinter:
    def __init__(self, root, servicio):
        # Inyección de dependencias: recibimos el servicio como parámetro
        self.root = root
        self.servicio = servicio
        self.root.title("Sistema CRUD de Visitantes")
        self.root.geometry("550x450")

        # --- SECCIÓN DE FORMULARIO ---
        frame_campos = tk.LabelFrame(self.root, text=" Registro de Nuevo Visitante ", padx=10, pady=10)
        frame_campos.pack(fill="x", padx=15, pady=10)

        # Campos de entrada
        tk.Label(frame_campos, text="Cédula:").grid(row=0, column=0, sticky="e")
        self.ent_cedula = tk.Entry(frame_campos)
        self.ent_cedula.grid(row=0, column=1, pady=5, padx=10)

        tk.Label(frame_campos, text="Nombre:").grid(row=1, column=0, sticky="e")
        self.ent_nombre = tk.Entry(frame_campos)
        self.ent_nombre.grid(row=1, column=1, pady=5, padx=10)

        tk.Label(frame_campos, text="Motivo:").grid(row=2, column=0, sticky="e")
        self.ent_motivo = tk.Entry(frame_campos)
        self.ent_motivo.grid(row=2, column=1, pady=5, padx=10)

        # --- BOTONES DE ACCIÓN ---
        frame_botones = tk.Frame(self.root)
        frame_botones.pack(pady=5)

        # Nota: El comando sigue siendo self.btn_registrar
        tk.Button(frame_botones, text="Registrar", command=self.btn_registrar, bg="#28a745", fg="white").pack(side="left", padx=5)
        tk.Button(frame_botones, text="Eliminar Seleccionado", command=self.btn_eliminar, bg="#dc3545", fg="white").pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar", command=self.limpiar_campos).pack(side="left", padx=5)

        # --- TABLA DE DATOS (TREEVIEW) ---
        self.tabla = ttk.Treeview(self.root, columns=("CI", "NOM", "MOT"), show='headings')
        self.tabla.heading("CI", text="Cédula")
        self.tabla.heading("NOM", text="Nombre")
        self.tabla.heading("MOT", text="Motivo")
        self.tabla.pack(fill="both", expand=True, padx=15, pady=10)

    def btn_registrar(self):
        """ Captura datos de la UI, valida y los envía al servicio. """
        c, n, m = self.ent_cedula.get(), self.ent_nombre.get(), self.ent_motivo.get()
        
        # 1. Validación de campos vacíos
        if not (c and n and m):
            messagebox.showwarning("Faltan datos", "Por favor complete todos los campos.")
            return

        # 2. NUEVA VALIDACIÓN: Solo números en cédula
        if not c.isdigit():
            messagebox.showerror("Error de Cédula", "La cédula debe contener solo números.")
            return

        # 3. Si todo está bien, registramos
        self.servicio.registrar(c, n, m)
        messagebox.showinfo("Éxito", f"Visitante {n} registrado.")
        self.limpiar_campos()
        self.actualizar_vista()

    def btn_eliminar(self):
        """ Obtiene el ID de la fila seleccionada y pide al servicio borrarlo. """
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Seleccione un registro para eliminar.")
            return

        item = self.tabla.item(seleccion)
        cedula_a_borrar = item['values'][0]
        
        if messagebox.askyesno("Confirmar", "¿Desea eliminar este registro?"):
            self.servicio.eliminar(str(cedula_a_borrar))
            self.actualizar_vista()

    def limpiar_campos(self):
        self.ent_cedula.delete(0, tk.END)
        self.ent_nombre.delete(0, tk.END)
        self.ent_motivo.delete(0, tk.END)

    def actualizar_vista(self):
        """ Refresca la tabla con los datos actuales del servicio. """
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        for v in self.servicio.listar_todos():
            self.tabla.insert("", "end", values=(v.cedula, v.nombre, v.motivo))