from cliente import Cliente

# --- Clase Hija que hereda de Cliente --
class ClienteRegular(Cliente):
    def __init__(self, cliente_id, nombre, email, puntos):
        super().__init__(cliente_id, nombre, email) # Llama al constructor de la clase padre (Cliente)
        try:
            self.__puntos = float(puntos)
        except ValueError:
            raise ValueError("Los puntos deben ser numéricos.")
        
        if self.__puntos < 0:
            raise ValueError("Los puntos no pueden ser negativos.")

# Implementación específica del método abstracto para este tipo de cliente.
    def calcular_descuento(self):
        return self.__puntos * 0.0 # Ejemplo: Sin descuento para clientes regulares.

# Sobrescribe el método to_dict para añadir el atributo específico 'puntos'.
    def to_dict(self):
        data = super().to_dict()
        data["puntos"] = self.__puntos
        return data
    
    def __str__(self):
        return super().__str__() + (f" | Puntos: {self.__puntos}")

class ClientePremium(Cliente):
    def __init__(self, cliente_id, nombre, email, membresia):
        super().__init__(cliente_id, nombre, email)
        validas = ["Gold", "Platinum", "Diamond"]
        if membresia not in validas:
            raise ValueError(f"Membresía inválida. Opciones: {', '.join(validas)}")
        self.__membresia = membresia

# Implementación polimórfica de calcular_descuento.
    def calcular_descuento(self):
        tabla = {"Gold": 0.15, "Platinum": 0.20, "Diamond": 0.25}
        return tabla.get(self.__membresia, 0.0)

# Añade el atributo 'membresia' al diccionario.
    def to_dict(self):
        data = super().to_dict()
        data["membresia"] = self.__membresia
        return data

    def __str__(self):
        return super().__str__() + (f" | Membresía: {self.__membresia}")

class ClienteCorporativo(Cliente):
    def __init__(self, cliente_id, nombre, email, empresa):
        super().__init__(cliente_id, nombre, email)
        if not empresa:
            raise ValueError("El nombre de la empresa es obligatorio.")
        self.__empresa = empresa


    # Descuento fijo para clientes corporativos.
    def calcular_descuento(self):
        return 0.30 

    def to_dict(self):
        data = super().to_dict()
        data["empresa"] = self.__empresa
        return data

    def __str__(self):
        return super().__str__() + (f" | Empresa: {self.__empresa}")