import tkinter as tk
from tkinter import ttk, messagebox
from gestor_clientes import GestorClientes
from tipos_clientes import ClienteRegular, ClientePremium, ClienteCorporativo

class AppBancaria(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Gestión de Clientes")
        self.geometry("950x600")
        self.configure(bg="#f0f2f5")  # Color de fondo suave para la ventana principal
        
        self.gestor = GestorClientes()
        self.configurar_estilos()  # 🎨 Aquí aplicamos los colores
        self.crear_tabs()

    def configurar_estilos(self):
        style = ttk.Style()
        style.theme_use('clam') 

        # --- Colores de la Tabla ---
        style.configure("Treeview", 
                        background="white",
                        fieldbackground="white",
                        foreground="black",
                        rowheight=30,
                        font=('Helvetica', 10))
        
        style.configure("Treeview.Heading", 
                        background="#4a90e2",  # Azul moderno
                        font=('Helvetica', 10, 'bold'))
        
        style.map("Treeview", background=[('selected', '#34495e')]) 

        # --- Botón de Acción Principal ---
        style.configure("BotonGuardar.TButton",
                        background="#2ecc71",  
                        foreground="white",
                        font=('Helvetica', 10, 'bold'),
                        padding=10)
        style.map("BotonGuardar.TButton", background=[('active', '#27ae60')]) 

        # --- Botón de Eliminar  ---
        style.configure("BotonEliminar.TButton",
                        background="#e74c3c",  
                        foreground="white",
                        font=('Helvetica', 10, 'bold'),
                        padding=6)
        style.map("BotonEliminar.TButton", background=[('active', '#c0392b')]) 

        # --- Etiquetas y Frames ---
        style.configure("TLabel", background="#f0f2f5", font=('Helvetica', 11))
        style.configure("TFrame", background="#f0f2f5")
        style.configure("TLabelframe", background="#f0f2f5", font=('Helvetica', 10, 'bold'))
        style.configure("TLabelframe.Label", background="#f0f2f5")

    def crear_tabs(self):
        # Estilo para las pestañas
        style = ttk.Style()
        style.configure("TNotebook", background="#f0f2f5")
        style.configure("TNotebook.Tab", padding=[12, 4], font=('Helvetica', 10))

        tab_control = ttk.Notebook(self)
        
        self.tab_lista = ttk.Frame(tab_control)
        self.tab_registro = ttk.Frame(tab_control)
        
        tab_control.add(self.tab_lista, text='📋 Listado de Clientes')
        tab_control.add(self.tab_registro, text='➕ Registrar Nuevo')
        
        tab_control.pack(expand=1, fill="both", padx=10, pady=10)
        
        self.construir_tab_lista()
        self.construir_tab_registro()

    def construir_tab_lista(self):
        # Frame contenedor
        frame_main = ttk.Frame(self.tab_lista)
        frame_main.pack(fill="both", expand=True, padx=10, pady=10)

        # Botonera superior
        frame_botones = ttk.Frame(frame_main)
        frame_botones.pack(fill="x", pady=(0, 10))
        
        # Botón Eliminar con estilo ROJO
        btn_eliminar = ttk.Button(frame_botones, text="🗑 Eliminar Cliente Seleccionado", 
                                style="BotonEliminar.TButton",
                                command=self.eliminar_cliente)
        btn_eliminar.pack(side="right")

        # Tabla (Treeview)
        columns = ("ID", "Nombre", "Email", "Categoria", "Membresia/Ptos/Empresa", "Descuento")
        self.tree = ttk.Treeview(frame_main, columns=columns, show='headings')
        
        anchos = [50, 200, 200, 100, 150, 80]
        for col, ancho in zip(columns, anchos):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=ancho, anchor="center")

        # Scrollbar para la tabla
        scrollbar = ttk.Scrollbar(frame_main, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side="left", expand=True, fill='both')
        scrollbar.pack(side="right", fill="y")

        self.actualizar_tabla()

    def construir_tab_registro(self):
        # Frame centrado para el formulario
        frame_centro = ttk.Frame(self.tab_registro)
        frame_centro.pack(expand=True)

        # Contenedor con borde y título
        labelframe = ttk.LabelFrame(frame_centro, text=" Datos del Nuevo Cliente ", padding=20)
        labelframe.pack(fill="both", expand=True)

        # -- Fila 1: ID --
        ttk.Label(labelframe, text="ID Cliente:").grid(row=0, column=0, sticky="w", pady=10)
        self.entry_id = ttk.Entry(labelframe, width=30)
        self.entry_id.grid(row=0, column=1, padx=10)

        # -- Fila 2: Nombre --
        ttk.Label(labelframe, text="Nombre:").grid(row=1, column=0, sticky="w", pady=10)
        self.entry_nombre = ttk.Entry(labelframe, width=30)
        self.entry_nombre.grid(row=1, column=1, padx=10)

        # -- Fila 3: Email --
        ttk.Label(labelframe, text="Email:").grid(row=2, column=0, sticky="w", pady=10)
        self.entry_email = ttk.Entry(labelframe, width=30)
        self.entry_email.grid(row=2, column=1, padx=10)

        # -- Fila 4: Tipo --
        ttk.Label(labelframe, text="Tipo Cliente:").grid(row=3, column=0, sticky="w", pady=10)
        self.tipo_var = tk.StringVar(value="Regular")
        combo_tipo = ttk.Combobox(labelframe, textvariable=self.tipo_var, state="readonly", width=28)
        combo_tipo['values'] = ("Regular", "Premium", "Corporativo")
        combo_tipo.grid(row=3, column=1, padx=10)
        combo_tipo.bind("<<ComboboxSelected>>", self.actualizar_campo_extra)

        # -- Fila 5: Dato Extra (Dinámico) --
        self.lbl_extra = ttk.Label(labelframe, text="Puntos Iniciales:")
        self.lbl_extra.grid(row=4, column=0, sticky="w", pady=10)
        
        self.entry_extra = ttk.Entry(labelframe, width=30)
        self.entry_extra.grid(row=4, column=1, padx=10)
        
        # -- Botón Guardar (Verde) --
        btn_guardar = ttk.Button(labelframe, text="💾 GUARDAR CLIENTE", 
                                style="BotonGuardar.TButton",
                                command=self.guardar_cliente)
        btn_guardar.grid(row=5, column=0, columnspan=2, pady=25, sticky="ew")

    def actualizar_campo_extra(self, event=None):
        tipo = self.tipo_var.get()
        # Limpiar campo extra al cambiar tipo para evitar confusiones
        self.entry_extra.delete(0, 'end') 
        
        if tipo == "Regular":
            self.lbl_extra.config(text="Puntos Iniciales (Núm):")
        elif tipo == "Premium":
            self.lbl_extra.config(text="Membresía (Gold/Platinum):")
        elif tipo == "Corporativo":
            self.lbl_extra.config(text="Nombre Empresa:")

    def guardar_cliente(self):
        try:
            id_c = self.entry_id.get()
            nom = self.entry_nombre.get()
            mail = self.entry_email.get()
            extra = self.entry_extra.get()
            tipo = self.tipo_var.get()

            # Validación rápida de campos vacíos
            if not id_c or not nom or not mail or not extra:
                messagebox.showwarning("Faltan datos", "Por favor completa todos los campos.")
                return

            cliente = None  

            if tipo == "Regular":
                    cliente = ClienteRegular(int(id_c), nom, mail, extra)
            elif tipo == "Premium":
                    cliente = ClientePremium(int(id_c), nom, mail, extra)
            elif tipo == "Corporativo":
                    cliente = ClienteCorporativo(int(id_c), nom, mail, extra)
            else:
                messagebox.showerror("Error", "Tipo de cliente no válido")
                return 

            self.gestor.agregar_cliente(cliente)
            messagebox.showinfo("Éxito", (f"Cliente {nom} guardado correctamente ✅"))
            self.limpiar_formulario()
            self.actualizar_tabla()
            
            # Volver a la pestaña de lista automáticamente
            self.tab_lista.focus_set()
            
        except ValueError as e:
            messagebox.showerror("Error de Validación ❌", str(e))
        except Exception as e:
            messagebox.showerror("Error ❌", (f"Ocurrió un error inesperado: {e}"))

    def actualizar_tabla(self):
        # Limpiar tabla actual
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Llenar con datos
        clientes = self.gestor.obtener_todos()
        for cliente in clientes:
            dato_extra = ""
            tipo_str = ""
            
            if isinstance(cliente, ClienteRegular):
                dato_extra = f"{cliente.to_dict()['puntos']} pts"
                tipo_str = "Regular"
            elif isinstance(cliente, ClientePremium):
                dato_extra = cliente.to_dict()['membresia']
                tipo_str = "Premium"
            elif isinstance(cliente, ClienteCorporativo):
                dato_extra = cliente.to_dict()['empresa']
                tipo_str = "Corporativo"

            descuento = (f"{cliente.calcular_descuento() * 100:.0f}%")
            
            # Insertar fila
            self.tree.insert("", "end", values=(cliente.id, cliente.nombre, cliente.email, tipo_str, dato_extra, descuento))

    def eliminar_cliente(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Atención", "Selecciona un cliente de la lista para eliminar.")
            return
        
        item = self.tree.item(selected[0])
        id_cliente = item['values'][0]
        nombre_cliente = item['values'][1]
        
        confirm = messagebox.askyesno("Confirmar Eliminación", (f"¿Estás seguro de eliminar a {nombre_cliente} (ID: {id_cliente})?\nEsta acción no se puede deshacer."))
        if confirm:
            try:
                self.gestor.eliminar_cliente(id_cliente)
                self.actualizar_tabla()
                messagebox.showinfo("Eliminado", "Cliente eliminado exitosamente 🗑️")
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def limpiar_formulario(self):
        self.entry_id.delete(0, 'end')
        self.entry_nombre.delete(0, 'end')
        self.entry_email.delete(0, 'end')
        self.entry_extra.delete(0, 'end')
        self.entry_id.focus()

if __name__ == "__main__":
    app = AppBancaria()
    app.mainloop()