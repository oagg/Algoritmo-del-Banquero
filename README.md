# Algoritmo del Banquero - Implementación en Python

## Información del Proyecto

**Curso:** Sistemas Operativos  
**Semestre:** 202520 - Segundo Semestre 2025/2026  
**Tarea:** Deber-4 - Implementación del Algoritmo del Banquero  
**Autor:** Omar Andres Gordillo
**Fecha:** 2026

## Objetivo

Implementar el Algoritmo del Banquero en Python para determinar si un sistema operativo se encuentra en un estado seguro (deadlock-free), dada una asignación actual de recursos y los posibles pedidos máximos de cada proceso.

El algoritmo del banquero es un mecanismo fundamental de prevención de deadlocks que verifica si otorgar una solicitud de recursos mantendría el sistema en un estado seguro.

## Concepto del Algoritmo del Banquero

El Algoritmo del Banquero funciona como lo hace un banquero con dinero:

- **Procesos** = Clientes
- **Recursos** = Dinero
- **Estado Seguro** = El banquero puede satisfacer a todos los clientes
- **Estado Inseguro** = El banquero corre riesgo de no poder satisfacer a algún cliente

### Componentes Principales

1. **Matriz de Asignación (Allocated):** Recursos ya asignados a cada proceso
2. **Matriz de Máxima Necesidad (Max):** Máximo de recursos que podría necesitar cada proceso
3. **Matriz de Necesidad Futura (Need):** Need[i,j] = Max[i,j] - Allocated[i,j]
4. **Vector Disponible (Available):** Recursos no asignados del sistema

## Características de la Implementación

**Detección de Estado Seguro:** Implementa el algoritmo completo de búsqueda de secuencia segura  
**Simulación de Solicitudes:** Verifica si una solicitud de recursos es segura  
**Modo Interactivo:** Interfaz amigable para usar el algoritmo  
**Modo Archivo:** Carga configuración desde archivos  
**Validaciones:** Verificación de entrada y límites  
**Visualización Clara:** Matrices y resultados bien formateados  
**Containerizado:** Docker para facilidad de distribución  


## Requisitos

### Localmente
- Python 3.11 o superior
- Solo usa librerías estándar

### Con Docker
- Docker instalado y funcionando


## Instalación y Uso

### Opción 1: Ejecución Local

#### Instalación
Clonar o descargar el repositorio. No requiere instalación de dependencias (solo Python estándar)

```bash
cd banker-algorithm
```

#### Uso - Modo Interactivo
```bash
python banker_algorithm.py
```

El programa solicitará:
1. Número de procesos
2. Número de tipos de recursos
3. Instancias totales de cada recurso
4. Matriz de máxima necesidad (por cada proceso)
5. Matriz de asignación actual (por cada proceso)

#### Uso - Modo Archivo
```bash
python banker_algorithm.py example_input.txt
```

### Opción 2: Ejecución con Docker
El contenedor puede ejecutarse en dos modos:

- **Modo interactivo:** sin argumentos
- **Modo archivo:** pasando el nombre del archivo como argumento

Nota: El argumento final corresponde al archivo de entrada que será procesado por el programa dentro del contenedor.

#### Construcción de la Imagen
```bash
docker build -t oagg08/banker_algorithm:1.0 .
```

#### Ejecución - Modo Interactivo
```bash
docker run -it oagg08/banker_algorithm:1.0
```

#### Ejecución - Modo Archivo
```bash
docker run -it oagg08/banker_algorithm:1.0 example_input.txt
```

#### Con archivo personalizado
Crear archivo local: datos.txt
```bash
docker run -it -v $(pwd)/datos.txt:/app/datos.txt oagg08/banker_algorithm:1.0 datos.txt
```

#### Sin construir la imagen localmente
Si no se desea construir la imagen localmente, se puede usar directamente desde Docker Hub:
```bash
docker pull oagg08/banker_algorithm:1.0
```

## Comandos de Ejecución

### Ejecutar en modo archivo (caso seguro)
```bash
python banker_algorithm.py example_input.txt
```

### Ejecutar en modo archivo (caso inseguro)
```bash
python banker_algorithm.py unsafe_example.txt
```

### Ejecutar pruebas automáticas
```bash
bash test.sh
```
### Ejecutar en modo interactivo
```bash
python banker_algorithm.py
```


## Formato de Entrada

### Archivo de Entrada (example_input.txt)
```
5              # Número de procesos (P0 a P4)
3              # Número de recursos (R0, R1, R2)
10 5 7         # Recursos totales del sistema
7 5 3          # Máxima necesidad del proceso 0
3 2 2          # Máxima necesidad del proceso 1
9 0 2          # Máxima necesidad del proceso 2
2 2 2          # Máxima necesidad del proceso 3
4 3 3          # Máxima necesidad del proceso 4
0 1 0          # Recursos asignados al proceso 0
0 0 2          # Recursos asignados al proceso 1
3 0 2          # Recursos asignados al proceso 2
2 1 1          # Recursos asignados al proceso 3
1 0 0          # Recursos asignados al proceso 4
```

### Explicación
- **Línea 1:** Número de procesos
- **Línea 2:** Número de tipos de recursos
- **Línea 3:** Vector de recursos totales disponibles en el sistema
- **Líneas 4 a 3+n:** Matriz Max (máxima necesidad de cada proceso)
- **Líneas 4+n a 3+2n:** Matriz Allocated (recursos ya asignados)

## Ejemplo Completo

### Entrada
```
3
3
10 5 7
7 5 3
3 2 2
9 0 2
0 1 0
0 0 2
3 0 2
```

### Salida Esperada
```
============================================================
ESTADO ACTUAL DEL SISTEMA
============================================================

Matriz de Asignación:
Proceso | R0 R1 R2 
-----------------------------------------------
P0      |  0  1  0 
P1      |  0  0  2 
P2      |  3  0  2 

Matriz de Máxima Necesidad:
Proceso | R0 R1 R2 
-----------------------------------------------
P0      |  7  5  3 
P1      |  3  2  2 
P2      |  9  0  2 

Matriz de Necesidad Futura:
Proceso | R0 R1 R2 
-----------------------------------------------
P0      |  7  4  3 
P1      |  3  2  0 
P2      |  6  0  0 

Recursos Disponibles: [7, 4, 3]
============================================================

============================================================
RESULTADO DEL ANÁLISIS
============================================================
✓ El sistema está en ESTADO SEGURO
Secuencia segura encontrada: ['P1', 'P0', 'P2']
============================================================
```

## Interfaz Interactiva

Después de analizar el estado inicial, el programa da opciones:

```
Opciones:
1. Solicitar recursos    - Simula una solicitud de un proceso
2. Ver estado actual     - Muestra las matrices y recursos disponibles
3. Salir               - Termina el programa
```

### Ejemplo de Solicitud de Recursos

```
Seleccione una opción: 1
ID del proceso: 0
Recursos solicitados (3 valores): 2 2 1

Solicitud aprobada - Sistema sigue siendo seguro
```

## Flujo del Algoritmo

1. Leer entrada (procesos, recursos, matrices)

2. Calcular Need = Max - Allocated
   
3. Calcular Available = Total - Σ(Allocated)
   
4. Buscar secuencia segura:
   - Para cada proceso:
     - Si Need[i] <= Available:
       - Simular asignación
       - Marcar proceso como finalizado
       - Actualizar Available
     - Si no hay avance → INSEGURO
   
5. Mostrar resultado


## Casos de Prueba

### Caso 1: Sistema Seguro (Incluido en example_input.txt)
```
Estados iniciales → Secuencia Segura: P1, P0, P2
```

### Caso 2: Sistema Inseguro
```
5 procesos
3 recursos
Total: [10, 5, 7]
Max: [[7,5,3], [3,2,2], [9,0,2], [2,2,2], [4,3,3]]
Allocated: [[0,1,0], [0,0,2], [3,0,2], [2,1,1], [0,0,1]]
Resultado: INSEGURO (DEADLOCK POTENCIAL)
```

## Complejidad

- **Tiempo:** O(n² × m) donde n = número de procesos, m = número de recursos
- **Espacio:** O(n × m) para las matrices
- **Justificación:** Búsqueda de secuencia segura en el peor caso



## Validaciones Implementadas

- Validación de dimensiones de matrices  
- Verificación de que los recursos asignados no excedan el máximo  
- Verificación de que los recursos disponibles sean no-negativos  
- Validación de IDs de proceso válidos  
- Verificación de solicitudes dentro de límites permitidos  



## Conceptos Teóricos Implementados

- **Estado Seguro**, es un estado es seguro si existe una secuencia de procesos tal que cada uno pueda completarse sin deadlock.

- **Matriz Need**, representa qué recursos más necesita cada proceso para completar.

- **Vector Available**, son los recursos que el sistema aún puede distribuir.

- **Secuencia Segura**, es una secuencia donde cada proceso puede obtener los recursos que necesita.


## Configuración Recomendada para Pruebas

### Ejemplo Simple (2 procesos, 2 recursos)
```
2
2
4 3
2 1
0 2
1 0
0 1
```

### Ejemplo Complejo (5 procesos, 3 recursos)
Usar example_input.txt

## Troubleshooting

### Error: "Input/output error in interactive mode"
**Solución:** En Docker, usar docker run -it para modo interactivo

### Error: "Archivo no encontrado"
**Solución:** Verificar que el archivo existe en el directorio actual

### Error: "Dimensiones incorrectas"
**Solución:** Verificar que el número de valores coincide con el de recursos


## Referencias

- Silberschatz, A., Galvin, P. B., & Gagne, G. (2018). Operating System Concepts (10th ed.)
- Dijkstra, E. W. (1965). Solution of a problem in concurrent programming control
- Havender, J. W. (1968). Avoiding Deadlock in Multitasking Systems