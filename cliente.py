import re
from abc import ABC, abstractmethod

class Cliente(ABC):# El método constructor que se llama al crear un objeto de una clase hija.
    def __init__(self, cliente_id, nombre, email):
        # --- Validaciones básicas de los datos de entrada ---
        if not isinstance(cliente_id, int):
            try:
                cliente_id = int(cliente_id)
            except ValueError:
                raise TypeError("El ID del cliente debe ser un número entero.")
        
        if cliente_id <= 0:
            raise ValueError("El ID debe ser positivo")
            
        if not nombre or not isinstance(nombre, str):
            raise ValueError("El nombre no puede estar vacío.")

        self.__validar_email(email)

        # --- Atributos privados (Encapsulamiento) ---
        # El guion bajo (_) indica que estos atributos son para uso interno de la clase.
        self.__cliente_id = cliente_id
        self.__nombre = nombre
        self.__email = email

    # Método privado para validar el formato del email usando expresiones regulares.
    def __validar_email(self, email):
        patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(patron, email):
            raise ValueError("El formato del email no es válido.")

    # --- Propiedades (Getters) para acceder a los atributos de forma controlada ---
    @property
    def id(self):
        return self.__cliente_id
    
    @property
    def nombre(self):
        return self.__nombre
    
    @property
    def email(self):
        return self.__email

    # Obliga a las clases hijas a implementar este método con su propia lógica.
    @abstractmethod
    def calcular_descuento(self):
        pass

    # Representación en string del objeto, útil para imprimirlo
    def __str__(self):
        return f"ID: {self.__cliente_id} | {self.__nombre} | {self.__email}"

    # Convierte el objeto a un diccionario, útil para guardar en JSON.
    def to_dict(self):
        return {
            "id": self.__cliente_id,
            "nombre": self.__nombre,
            "email": self.__email,
            "tipo": self.__class__.__name__ # Guarda el nombre de la clase hija (ej: "ClienteRegular")
        }