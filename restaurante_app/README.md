# Restaurante App - Sistema POO Semana 6

## Información del Proyecto

**Estudiante:** Samuel Elias Bonilla Erraez  
**Curso:** Programación Orientada a Objetos  
**Semana:** 6  
**Asignatura:** Desarrollo de Aplicaciones Python

---

## Descripción del Sistema

**restaurante_app** es una aplicación modular en Python que demuestra los principios fundamentales de la Programación Orientada a Objetos (POO). El sistema simula un restaurante que gestiona diferentes tipos de productos: platillos (comidas) y bebidas.

El objetivo principal es aplicar conceptos clave de POO como **herencia**, **encapsulación** y **polimorfismo** en una estructura modular y bien organizada.

---

## Estructura del Proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py      # Clase padre Producto
│   ├── platillo.py      # Clase hija Platillo
│   └── bebida.py        # Clase hija Bebida
├── servicios/
│   ├── __init__.py
│   └── restaurante.py   # Clase de servicio Restaurante
└── main.py              # Punto de entrada de la aplicación
```

### Responsabilidad de Cada Módulo

- **modelos/producto.py**: Define la clase padre `Producto` con atributos comunes (nombre, precio, disponibilidad) y métodos de acceso/modificación.

- **modelos/platillo.py**: Define la clase `Platillo` que hereda de `Producto` y añade el atributo específico `tiempo_preparacion`.

- **modelos/bebida.py**: Define la clase `Bebida` que hereda de `Producto` y añade el atributo específico `volumen_ml`.

- **servicios/restaurante.py**: Define la clase `Restaurante` que administra una lista de productos, permite agregar productos y mostrar el menú.

- **main.py**: Punto de entrada que demuestra el uso de todas las clases, creando objetos y ejecutando funcionalidades clave.

---

## Jerarquía de Herencia Aplicada

```
Producto (Clase Padre)
├── nombre (privado: __nombre)
├── precio (privado: __precio)
├── disponibilidad (privado: __disponibilidad)
└── mostrar_informacion()
    │
    ├── Platillo (Clase Hija)
    │   ├── tiempo_preparacion (privado)
    │   └── mostrar_informacion() [sobrescrita]
    │
    └── Bebida (Clase Hija)
        ├── volumen_ml (privado)
        └── mostrar_informacion() [sobrescrita]
```

### Justificación de la Herencia

- **Atributos en Clase Padre**: Los atributos `nombre`, `precio` y `disponibilidad` son comunes a todos los productos del restaurante, por lo que se definen en `Producto`.

- **Atributos en Clases Hijas**: 
  - `Platillo` agrega `tiempo_preparacion` ya que solo aplica a comidas.
  - `Bebida` agrega `volumen_ml` ya que solo aplica a bebidas.

- **Reutilización**: Ambas clases hijas utilizan `super()` para reutilizar el constructor de la clase padre, evitando duplicación de código.

---

## Encapsulación Aplicada

### Atributo Protegido: `__precio`

En la clase `Producto`, el precio es un atributo privado (`__precio`) para proteger la integridad de los datos.

```python
def cambiar_precio(self, nuevo_precio):
    """Cambia el precio con validación."""
    if nuevo_precio <= 0:
        raise ValueError("El precio debe ser mayor a cero.")
    self.__precio = nuevo_precio
```

### Métodos de Acceso y Modificación

- **Getter**: `obtener_precio()` - Permite lectura controlada del precio.
- **Setter**: `cambiar_precio(nuevo_precio)` - Permite modificación con validación.

### Validación

El método setter valida que el precio sea mayor a cero, garantizando la coherencia de los datos.

---

## Polimorfismo Demostrado

### Método Sobrescrito: `mostrar_informacion()`

Cada clase hija sobrescribe el método `mostrar_informacion()` de la clase padre para mostrar información específica de su tipo:

**En la clase `Platillo`:**
```python
def mostrar_informacion(self):
    print("PLATILLO")
    super().mostrar_informacion()  # Llama a método padre
    print(f"Tiempo de preparación: {self.__tiempo_preparacion} minutos")
```

**En la clase `Bebida`:**
```python
def mostrar_informacion(self):
    print("BEBIDA")
    super().mostrar_informacion()  # Llama a método padre
    print(f"Volumen: {self.__volumen_ml} ml")
```

### Demostración en main.py

En el archivo `main.py`, se recorre una lista de productos (que contiene tanto Platillos como Bebidas) y se ejecuta `mostrar_informacion()`. El programa muestra información diferenciada según el tipo:

```python
for producto in restaurante.obtener_productos():
    producto.mostrar_informacion()  # Polimorfismo en acción
```

---

## Uso del Programa

### Requisitos
- Python 3.7 o superior
- No requiere librerías externas

### Ejecución

Desde la carpeta `restaurante_app/`:

```bash
python main.py
```

### Salida Esperada

El programa ejecutará las siguientes demostraciones:

1. **Creación de objetos**: 2 Platillos y 2 Bebidas
2. **Agregación**: Agregar productos al restaurante
3. **Polimorfismo**: Mostrar menú con comportamientos diferenciados
4. **Encapsulación**: Cambiar precio con validación
5. **Error handling**: Intentar precios inválidos
6. **Disponibilidad**: Cambiar estado de productos

---

## Reflexión: Importancia de POO en Python

### ¿Por qué aplicar POO en proyectos modulares?

1. **Reutilización de Código**: Mediante la herencia, evitamos duplicar atributos y métodos comunes. La clase `Producto` define una única vez lo que comparten `Platillo` y `Bebida`.

2. **Mantenibilidad**: Cambios en la clase padre automáticamente se reflejan en las hijas. Si necesitamos modificar cómo se calcula el precio, lo hacemos en un solo lugar.

3. **Encapsulación y Seguridad**: Proteger atributos con `__` garantiza que no se modifiquen inadecuadamente. La validación en `cambiar_precio()` previene datos inconsistentes.

4. **Extensibilidad**: Agregar nuevos tipos de productos (ej: `Postre`, `Entrada`) es trivial: heredan de `Producto` y sobrescriben métodos necesarios.

5. **Polimorfismo y Flexibilidad**: No necesitamos saber el tipo exacto de cada producto para llamar a `mostrar_informacion()`. El programa se comporta correctamente sin if/else condicionales.

6. **Organización y Escalabilidad**: La estructura modular (carpetas modelos/ y servicios/) facilita el crecimiento del proyecto sin confusión o enredos de código.

### Conclusión

La POO es esencial en Python porque transforma código procedural en **estructuras lógicas, reutilizables y seguras**. En un restaurante real, tener una clase `Producto` genérica es mucho más práctico que duplicar código para cada tipo de comida. Los principios de herencia, encapsulación y polimorfismo no solo hacen el código más limpio, sino que también lo preparan para cambios futuros.

---

## Conceptos POO Demostrados

✅ **Herencia**: Platillo y Bebida heredan de Producto  
✅ **Encapsulación**: Atributos privados (`__precio`) con getters/setters  
✅ **Polimorfismo**: Método `mostrar_informacion()` sobrescrito en clases hijas  
✅ **Modularidad**: Código organizado en carpetas `modelos/` y `servicios/`  
✅ **Reutilización**: Uso de `super()` para reutilizar constructores  
✅ **Validación**: Métodos setter con validación de datos  

---

## Archivos del Proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py              # Inicialización del módulo modelos
│   ├── producto.py              # Clase padre Producto (59 líneas)
│   ├── platillo.py              # Clase hija Platillo (44 líneas)
│   └── bebida.py                # Clase hija Bebida (41 líneas)
├── servicios/
│   ├── __init__.py              # Inicialización del módulo servicios
│   └── restaurante.py           # Clase servicio Restaurante (64 líneas)
├── main.py                      # Punto de entrada (120 líneas)
└── README.md                    # Este archivo
```

---

## Notas Adicionales

- El código sigue convenciones PEP 8 de Python.
- Se utilizan nombres descriptivos para clases, métodos y variables.
- Se incluyen docstrings en todas las clases y métodos principales.
- La estructura permite agregar fácilmente nuevos tipos de productos sin modificar código existente (Open/Closed Principle).

---

**Fecha de Creación:** Julio 2026  

