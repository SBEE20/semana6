# Clase hija Platillo que hereda de Producto
# Representa un platillo o comida del restaurante

from .producto import Producto


class Platillo(Producto):
    """
    Clase que representa un platillo (comida) del restaurante.
    Hereda de Producto y añade el atributo tiempo_preparacion.
    """
    
    def __init__(self, nombre, precio, tiempo_preparacion, disponibilidad=True):
        """
        Constructor de la clase Platillo.
        
        Args:
            nombre (str): nombre del platillo
            precio (float): precio del platillo
            tiempo_preparacion (int): tiempo de preparación en minutos
            disponibilidad (bool): estado de disponibilidad, por defecto True
        """
        # Reutiliza el constructor de la clase padre usando super()
        super().__init__(nombre, precio, disponibilidad)
        self.__tiempo_preparacion = tiempo_preparacion
    
    def obtener_tiempo_preparacion(self):
        """Retorna el tiempo de preparación del platillo en minutos."""
        return self.__tiempo_preparacion
    
    def cambiar_tiempo_preparacion(self, nuevo_tiempo):
        """Cambia el tiempo de preparación del platillo."""
        self.__tiempo_preparacion = nuevo_tiempo
    
    def mostrar_informacion(self):
        """
        Sobrescribe el método de la clase padre.
        Demuestra polimorfismo al mostrar información específica del platillo.
        """
        print("\n" + "="*50)
        print("PLATILLO")
        print("="*50)
        super().mostrar_informacion()
        print(f"Tiempo de preparación: {self.__tiempo_preparacion} minutos")
        print("="*50)
