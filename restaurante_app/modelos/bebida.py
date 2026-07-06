# Clase hija Bebida que hereda de Producto
# Representa una bebida disponible en el restaurante

from .producto import Producto


class Bebida(Producto):
    """
    Clase que representa una bebida del restaurante.
    Hereda de Producto y añade el atributo volumen_ml.
    """
    
    def __init__(self, nombre, precio, volumen_ml, disponibilidad=True):
        """
        Constructor de la clase Bebida.
        
        Args:
            nombre (str): nombre de la bebida
            precio (float): precio de la bebida
            volumen_ml (int): volumen de la bebida en mililitros
            disponibilidad (bool): estado de disponibilidad, por defecto True
        """
        # Reutiliza el constructor de la clase padre usando super()
        super().__init__(nombre, precio, disponibilidad)
        self.__volumen_ml = volumen_ml
    
    def obtener_volumen(self):
        """Retorna el volumen de la bebida en mililitros."""
        return self.__volumen_ml
    
    def cambiar_volumen(self, nuevo_volumen):
        """Cambia el volumen de la bebida."""
        self.__volumen_ml = nuevo_volumen
    
    def mostrar_informacion(self):
        """
        Sobrescribe el método de la clase padre.
        Demuestra polimorfismo al mostrar información específica de la bebida.
        """
        print("\n" + "="*50)
        print("BEBIDA")
        print("="*50)
        super().mostrar_informacion()
        print(f"Volumen: {self.__volumen_ml} ml")
        print("="*50)
