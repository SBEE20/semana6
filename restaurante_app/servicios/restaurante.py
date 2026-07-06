# Clase de servicio Restaurante
# Administra la lista de productos del restaurante

class Restaurante:
    """
    Clase de servicio que administra los productos del restaurante.
    Permite agregar productos, listar y mostrar el menú completo.
    """
    
    def __init__(self, nombre):
        """
        Constructor de la clase Restaurante.
        
        Args:
            nombre (str): nombre del restaurante
        """
        self.__nombre = nombre
        self.__productos = []  # Lista para almacenar los productos
    
    def obtener_nombre(self):
        """Retorna el nombre del restaurante."""
        return self.__nombre
    
    def agregar_producto(self, producto):
        """
        Agrega un producto a la lista de productos del restaurante.
        
        Args:
            producto: objeto de tipo Producto, Platillo o Bebida
        """
        self.__productos.append(producto)
        print(f"[OK] Producto '{producto.obtener_nombre()}' agregado al restaurante.")
    
    def obtener_productos(self):
        """Retorna la lista de productos del restaurante."""
        return self.__productos
    
    def listar_productos(self):
        """Muestra la lista de todos los productos del restaurante."""
        print(f"\n{'='*60}")
        print(f"PRODUCTOS DEL RESTAURANTE: {self.__nombre}")
        print(f"{'='*60}")
        
        if not self.__productos:
            print("No hay productos registrados.")
        else:
            print(f"Total de productos: {len(self.__productos)}\n")
            for i, producto in enumerate(self.__productos, 1):
                print(f"Producto #{i}:")
                producto.mostrar_informacion()
    
    def mostrar_menu_completo(self):
        """
        Demuestra polimorfismo recorriendo todos los productos
        y ejecutando mostrar_informacion() según su tipo.
        """
        print(f"\n{'='*60}")
        print(f"MENÚ COMPLETO - {self.__nombre}")
        print(f"{'='*60}")
        
        if not self.__productos:
            print("El menú está vacío.")
            return
        
        for producto in self.__productos:
            # Aquí se demuestra polimorfismo:
            # mostrar_informacion() se comporta diferente según el tipo
            producto.mostrar_informacion()
