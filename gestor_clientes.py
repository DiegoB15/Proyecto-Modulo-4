import json
import os
from tipos_clientes import ClienteRegular, ClientePremium, ClienteCorporativo

# Clase que gestiona la colección de clientes (Agregación).
class GestorClientes:
    def __init__(self, archivo_db='clientes_db.json'):
        self.__clientes = []  # Lista para almacenar los objetos Cliente.
        self.__archivo_db = archivo_db
        self.__cargar_datos() # Carga los clientes desde el archivo al iniciar.

# Agrega un nuevo cliente a la lista.
    def agregar_cliente(self, cliente):
        if self.buscar_cliente(cliente.id):
            raise ValueError(f"Ya existe un cliente con el ID {cliente.id}.")
        self.__clientes.append(cliente)
        self.__guardar_datos()
        
# Busca un cliente por su ID en la lista.
    def buscar_cliente(self, cliente_id):
        for cliente in self.__clientes:
            if cliente.id == cliente_id:
                return cliente
        return None

# Elimina un cliente de la lista.
    def eliminar_cliente(self, cliente_id):
        cliente = self.buscar_cliente(cliente_id)
        if not cliente:
            raise ValueError("Cliente no encontrado.")
        self.__clientes.remove(cliente)
        self.__guardar_datos()

# Devuelve la lista completa de clientes.
    def obtener_todos(self):
        return self.__clientes

# Guarda la lista actual de clientes en el archivo JSON.
    def __guardar_datos(self):
        try:
            lista_datos = [c.to_dict() for c in self.__clientes]
            with open(self.__archivo_db, 'w', encoding='utf-8') as f:
                json.dump(lista_datos, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Error crítico al guardar: {e}")

# Carga los clientes desde el archivo JSON y los reconstruye como objetos.
    def __cargar_datos(self):
        if not os.path.exists(self.__archivo_db):
            return
        try:
            with open(self.__archivo_db, 'r', encoding='utf-8') as f:
                lista_datos = json.load(f)
            
            for data in lista_datos:
                tipo = data.pop("tipo")
                if tipo == "ClienteRegular":
                    c = ClienteRegular(data["id"], data["nombre"], data["email"], data["puntos"])
                elif tipo == "ClientePremium":
                    c = ClientePremium(data["id"], data["nombre"], data["email"], data["membresia"])
                elif tipo == "ClienteCorporativo":
                    c = ClienteCorporativo(data["id"], data["nombre"], data["email"], data["empresa"])
                else:
                    continue
                self.__clientes.append(c)
        except Exception as e:
            print(f"Error al cargar base de datos: {e}")