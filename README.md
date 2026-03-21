# Inventario de Productos

## Descripción
Este programa en Python permite gestionar un inventario de productos desde la consola.  
El usuario puede agregar productos, visualizar el inventario y calcular estadísticas básicas.

## Funcionalidades
- Agregar productos con nombre, precio y cantidad
- Mostrar todos los productos almacenados
- Calcular:
  - Valor total del inventario
  - Cantidad total de productos

## Requisitos
- Python 3.x

## Uso
Ejecuta el archivo con el siguiente comando:

```bash
python INVENTARIO2.py



```markdown
## Diagrama de flujo

```mermaid
flowchart TD

A[Inicio] --> B[Mostrar menú]

B --> C{Opción seleccionada}

C -->|1| D[Agregar producto]
C -->|2| E[Mostrar inventario]
C -->|3| F[Calcular estadísticas]
C -->|4| G[Salir]
C -->|Otra| H[Opción inválida]

H --> B

%% AGREGAR PRODUCTO
D --> D1[Ingresar nombre]
D1 --> D2[Ingresar precio]
D2 --> D3{Precio válido?}

D3 -->|No| D2
D3 -->|Sí| D4[Ingresar cantidad]

D4 --> D5{Cantidad válida?}
D5 -->|No| D4
D5 -->|Sí| D6[Guardar producto]

D6 --> D7{¿Agregar otro?}
D7 -->|Sí| D1
D7 -->|No| B

%% MOSTRAR INVENTARIO
E --> E1{¿Inventario vacío?}
E1 -->|Sí| E2[Mostrar mensaje vacío]
E1 -->|No| E3[Mostrar productos]

E2 --> B
E3 --> B

%% ESTADÍSTICAS
F --> F1{¿Inventario vacío?}
F1 -->|Sí| F2[Mostrar mensaje]
F1 -->|No| F3[Calcular totales]

F3 --> F4[Mostrar resultados]
F2 --> B
F4 --> B

%% SALIR
G --> I[Fin]
>>>>>>> c0fc8f5 (Reemplazar README.txt por README.md con diagrama Mermaid):README.md
