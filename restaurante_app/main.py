# Archivo principal - main.py
# Punto de entrada de la aplicación restaurante_app
# Demuestra la creación de objetos, herencia, encapsulación y polimorfismo

from restaurante_app.modelos.platillo import Platillo
from restaurante_app.modelos.bebida import Bebida
from restaurante_app.servicios.restaurante import Restaurante


def main():
    """
    Función principal que orquesta la ejecución del programa.
    Crea objetos, los agrega al restaurante y demuestra polimorfismo.
    """
    
    print("\n" + "="*60)
    print("BIENVENIDO A RESTAURANTE_APP - SISTEMA POO SEMANA 6")
    print("="*60)
    
    # Crear una instancia del restaurante
    restaurante = Restaurante("Mi Restaurante Favorito")
    
    # Crear objetos Platillo (2 platillos)
    print("\n1. Creando platillos...")
    platillo1 = Platillo(
        nombre="Pasta a la Carbonara",
        precio=12.50,
        tiempo_preparacion=15
    )
    
    platillo2 = Platillo(
        nombre="Hamburguesa Gourmet",
        precio=14.99,
        tiempo_preparacion=20
    )
    
    # Crear objetos Bebida (2 bebidas)
    print("\n2. Creando bebidas...")
    bebida1 = Bebida(
        nombre="Refresco de Cola",
        precio=2.50,
        volumen_ml=350
    )
    
    bebida2 = Bebida(
        nombre="Agua Natural",
        precio=1.50,
        volumen_ml=500
    )
    
    # Agregar productos al restaurante
    print("\n3. Agregando productos al restaurante...")
    restaurante.agregar_producto(platillo1)
    restaurante.agregar_producto(platillo2)
    restaurante.agregar_producto(bebida1)
    restaurante.agregar_producto(bebida2)
    
    # Mostrar el menú completo (demuestra polimorfismo)
    print("\n4. Mostrando menú completo (demostrando POLIMORFISMO)...")
    restaurante.mostrar_menu_completo()
    
    # Demostrar encapsulación: intentar cambiar precio
    print("\n5. Demostrando ENCAPSULACIÓN...")
    print(f"\nPrecio actual de '{platillo1.obtener_nombre()}': ${platillo1.obtener_precio():.2f}")
    
    try:
        print("Intentando cambiar el precio a $11.99...")
        platillo1.cambiar_precio(11.99)
        print(f"[OK] Nuevo precio: ${platillo1.obtener_precio():.2f}")
    except ValueError as e:
        print(f"[ERROR] {e}")
    
    # Intentar precio inválido
    print("\nIntentando cambiar el precio a -5.00 (inválido)...")
    try:
        platillo1.cambiar_precio(-5.00)
    except ValueError as e:
        print(f"[ERROR capturado] {e}")
    
    # Demostrar cambio de disponibilidad
    print("\n6. Cambiando disponibilidad de bebida1...")
    bebida1.cambiar_disponibilidad(False)
    print(f"Disponibilidad: {'Sí' if bebida1.obtener_disponibilidad() else 'No'}")
    
    # Listar todos los productos
    print("\n7. Listando todos los productos...")
    restaurante.listar_productos()
    
    # Mensaje de finalización
    print("\n" + "="*60)
    print("FIN DE LA DEMOSTRACIÓN - GRACIAS POR USAR RESTAURANTE_APP")
    print("="*60)
    print("\nConceptos POO demostrados:")
    print("[OK] Herencia: Platillo y Bebida heredan de Producto")
    print("[OK] Encapsulación: Atributos privados (precio) con getters/setters")
    print("[OK] Polimorfismo: mostrar_informacion() se comporta diferente según el tipo")
    print("[OK] Modularidad: Código organizado en carpetas modelos/ y servicios/")
    print("[OK] Reutilización: super() permite reutilizar código de la clase padre")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
