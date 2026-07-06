# Clase padre Producto
# Representa un producto genérico del restaurante

class Producto:
    """
    Clase padre que define un producto genérico del restaurante.
    Utiliza encapsulación para proteger el atributo precio.
    """
    
    def __init__(self, nombre, precio, disponibilidad=True):
        """
        Constructor de la clase Producto.
        
        Args:
            nombre (str): nombre del producto
            precio (float): precio del producto (debe ser > 0)
            disponibilidad (bool): estado de disponibilidad, por defecto True
        """
        self.__nombre = nombre
        self.__precio = precio
        self.__disponibilidad = disponibilidad
    
    # Métodos de acceso (getters)
    def obtener_nombre(self):
        """Retorna el nombre del producto."""
        return self.__nombre
    
    def obtener_precio(self):
        """Retorna el precio del producto."""
        return self.__precio
    
    def obtener_disponibilidad(self):
        """Retorna la disponibilidad del producto."""
        return self.__disponibilidad
    
    # Métodos de modificación (setters) con validación
    def cambiar_nombre(self, nuevo_nombre):
        """Cambia el nombre del producto."""
        self.__nombre = nuevo_nombre
    
    def cambiar_precio(self, nuevo_precio):
        """
        Cambia el precio del producto con validación.
        El precio debe ser mayor a cero.
        
        Raises:
            ValueError: si el precio es menor o igual a cero
        """
        if nuevo_precio <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        self.__precio = nuevo_precio
    
    def cambiar_disponibilidad(self, disponibilidad):
        """Cambia la disponibilidad del producto."""
        self.__disponibilidad = disponibilidad
    
    def mostrar_informacion(self):
        """
        Método base para mostrar información del producto.
        Será sobrescrito en las clases hijas para demostrar polimorfismo.
        """
        estado = "Disponible" if self.__disponibilidad else "No disponible"
        print(f"Producto: {self.__nombre}")
        print(f"Precio: ${self.__precio:.2f}")
        print(f"Estado: {estado}")
