# Implementación del Algoritmo del Banquero para detectar estados seguros en la asignación de recursos en sistemas operativos.

class BankerAlgorithm:    
    
    def __init__(self, num_processes, num_resources, total_resources, 
                 max_need, allocated):
        
        self.num_processes = num_processes #numero de procesos
        self.num_resources = num_resources #numero de tipos de recursos
        self.total_resources = total_resources.copy() #instancias totales de cada recurso
        self.max_need = [row.copy() for row in max_need] #matriz de máxima necesidad de cada proceso
        self.allocated = [row.copy() for row in allocated] #matriz de recursos ya asignados a cada proceso
        
        # Calcular recursos disponibles
        self.available = self._calculate_available()
        
        # Matriz de necesidad futura
        self.need = self._calculate_need()
    
    #Calcula los recursos disponibles no asignados
    def _calculate_available(self):
        available = self.total_resources.copy()
        for i in range(self.num_processes):
            for j in range(self.num_resources):
                available[j] -= self.allocated[i][j]
        return available
    
    # Calcula la matriz de necesidad futura (Max - Allocated)
    def _calculate_need(self):
        need = []
        for i in range(self.num_processes):
            process_need = []
            for j in range(self.num_resources):
                process_need.append(self.max_need[i][j] - self.allocated[i][j])
            need.append(process_need)
        return need
   
    #Determina si el sistema está en un estado seguro, implementa el algoritmo de detección de estado seguro.
    def is_safe(self):
         
        # Copias de trabajo
        available = self.available.copy()
        allocated = [row.copy() for row in self.allocated]
        need = [row.copy() for row in self.need]
        
        # Vector de procesos completados
        finished = [False] * self.num_processes
        safe_sequence = []
        
        # Intentar encontrar una secuencia segura
        for _ in range(self.num_processes):
            found = False
            
            for process in range(self.num_processes):
                if finished[process]:
                    continue
                
                # Verificar si el proceso puede ser satisfecho
                can_allocate = True
                for resource in range(self.num_resources):
                    if need[process][resource] > available[resource]:
                        can_allocate = False
                        break
                
                if can_allocate:
                    # Asignar recursos al proceso
                    for resource in range(self.num_resources):
                        available[resource] += allocated[process][resource]
                    
                    finished[process] = True
                    safe_sequence.append(process)
                    found = True
                    break
            
            if not found:
                # No se pudo encontrar un proceso que pueda completarse
                return False, []
        
        return True, safe_sequence
    

    # Simula una solicitud de recursos por parte de un proceso. Verifica si la solicitud puede ser otorgada sin causar estado inseguro.
    def request_resources(self, process_id, request):
        #process_id (int): ID del proceso que solicita recursos
        #request (list): Vector de recursos solicitados
        
        # Validaciones
        if process_id < 0 or process_id >= self.num_processes:
            return False, f"ID de proceso inválido: {process_id}"
        
        if len(request) != self.num_resources:
            return False, f"Número de recursos incorrecto"
        
        # Verificar si la solicitud no excede la necesidad futura
        for i in range(self.num_resources):
            if request[i] > self.need[process_id][i]:
                return False, f"La solicitud excede la necesidad máxima del proceso"
            if request[i] > self.available[i]:
                return False, f"Recursos disponibles insuficientes"
        
        # Simular asignación temporal
        old_available = self.available.copy()
        old_allocated = [row.copy() for row in self.allocated]
        old_need = [row.copy() for row in self.need]
        
        # Realizar asignación temporal
        for i in range(self.num_resources):
            self.available[i] -= request[i]
            self.allocated[process_id][i] += request[i]
            self.need[process_id][i] -= request[i]
        
        # Verificar si sigue siendo seguro
        is_safe, _ = self.is_safe()
        
        if is_safe:
            return True, "Solicitud aprobada - Sistema sigue siendo seguro"
        else:
            # Revertir cambios
            self.available = old_available
            self.allocated = old_allocated
            self.need = old_need
            return False, "Solicitud denegada - Causaría estado inseguro"
    
    #Imprime el estado actual del sistema
    def print_state(self):
        print("\n" + "="*60)
        print("ESTADO ACTUAL DEL SISTEMA")
        print("="*60)
        
        print("\nMatriz de Asignación:")
        print("Proceso | ", end="")
        for r in range(self.num_resources):
            print(f"R{r} ", end="")
        print()
        print("-" * (10 + self.num_resources * 3))
        for p in range(self.num_processes):
            print(f"P{p:5d}   | ", end="")
            for r in range(self.num_resources):
                print(f"{self.allocated[p][r]:2d} ", end="")
            print()
        
        print("\nMatriz de Máxima Necesidad:")
        print("Proceso | ", end="")
        for r in range(self.num_resources):
            print(f"R{r} ", end="")
        print()
        print("-" * (10 + self.num_resources * 3))
        for p in range(self.num_processes):
            print(f"P{p:5d}   | ", end="")
            for r in range(self.num_resources):
                print(f"{self.max_need[p][r]:2d} ", end="")
            print()
        
        print("\nMatriz de Necesidad Futura:")
        print("Proceso | ", end="")
        for r in range(self.num_resources):
            print(f"R{r} ", end="")
        print()
        print("-" * (10 + self.num_resources * 3))
        for p in range(self.num_processes):
            print(f"P{p:5d}   | ", end="")
            for r in range(self.num_resources):
                print(f"{self.need[p][r]:2d} ", end="")
            print()
        
        print("\nRecursos Disponibles:", self.available)
        print("="*60 + "\n")
    
    def print_result(self, is_safe, safe_sequence):
        """Imprime el resultado del análisis de seguridad."""
        print("="*60)
        print("RESULTADO DEL ANÁLISIS")
        print("="*60)
        if is_safe:
            print("El sistema está en ESTADO SEGURO")
            print(f"Secuencia segura encontrada: {['P' + str(p) for p in safe_sequence]}")
        else:
            print("El sistema está en ESTADO INSEGURO (DEADLOCK)")
            print("No existe una secuencia segura de ejecución")
        print("="*60 + "\n")


# Carga la configuración desde un archivo de texto.
def load_from_file(filename):
    """
    Formato del archivo:
    - Línea 1: número de procesos
    - Línea 2: número de recursos
    - Línea 3: recursos totales (separados por espacio)
    - Líneas 4 a 4+num_processes-1: Máxima necesidad por proceso
    - Líneas siguientes: Recursos ya asignados por proceso
    """
    try:
        with open(filename, 'r') as f:
            lines = [line.strip() for line in f if line.strip()]
        
        num_processes = int(lines[0])
        num_resources = int(lines[1])
        total_resources = list(map(int, lines[2].split()))
        
        max_need = []
        for i in range(3, 3 + num_processes):
            max_need.append(list(map(int, lines[i].split())))
        
        allocated = []
        for i in range(3 + num_processes, 3 + 2 * num_processes):
            allocated.append(list(map(int, lines[i].split())))
        
        return num_processes, num_resources, total_resources, max_need, allocated
    
    except Exception as e:
        print(f"Error al cargar el archivo: {e}")
        return None

# Modo interactivo para usar el algoritmo del banquero
def interactive_mode():
    print("\n" + "="*60)
    print("ALGORITMO DEL BANQUERO - MODO INTERACTIVO")
    print("="*60 + "\n")
    
    #Entrada de parámetros
    try:
        num_processes = int(input("Ingrese el número de procesos: "))
        num_resources = int(input("Ingrese el número de tipos de recursos: "))
        
        print(f"\nIngrese {num_resources} valores para los recursos totales (separados por espacio):")
        total_resources = list(map(int, input(">>> ").split()))
        
        if len(total_resources) != num_resources:
            print("Error: Número de recursos incorrecto")
            return
        
        print(f"\nIngrese la matriz de máxima necesidad ({num_processes}x{num_resources}):")
        max_need = []
        for p in range(num_processes):
            row = list(map(int, input(f"Proceso {p}: ").split()))
            if len(row) != num_resources:
                print("Error: Número de recursos incorrecto")
                return
            max_need.append(row)
        
        print(f"\nIngrese la matriz de asignación actual ({num_processes}x{num_resources}):")
        allocated = []
        for p in range(num_processes):
            row = list(map(int, input(f"Proceso {p}: ").split()))
            if len(row) != num_resources:
                print("Error: Número de recursos incorrecto")
                return
            allocated.append(row)
        
        # Crear instancia del algoritmo
        banker = BankerAlgorithm(num_processes, num_resources, 
                                 total_resources, max_need, allocated)
        
        # Mostrar estado actual
        banker.print_state()
        
        # Análisis de seguridad
        is_safe, safe_sequence = banker.is_safe()
        banker.print_result(is_safe, safe_sequence)
        
        # Menú de opciones adicionales
        while True:
            print("\nOpciones:")
            print("1. Solicitar recursos")
            print("2. Ver estado actual")
            print("3. Salir")
            
            option = input("\nSeleccione una opción: ")
            
            if option == "1":
                try:
                    process_id = int(input("ID del proceso: "))
                    request = list(map(int, input(f"Recursos solicitados ({num_resources} valores): ").split()))
                    
                    approved, reason = banker.request_resources(process_id, request)
                    print(f"\n{'✓' if approved else '✗'} {reason}")
                    
                    if approved:
                        banker.print_state()
                except ValueError:
                    print("Entrada inválida")
            
            elif option == "2":
                banker.print_state()
            
            elif option == "3":
                print("\nHasta luego!")
                break
            
            else:
                print("Opción inválida")
    
    except ValueError:
        print("Error: Entrada inválida")
    except Exception as e:
        print(f"Error: {e}")


def main():
    import sys
    
    if len(sys.argv) > 1:
        # Modo archivo
        filename = sys.argv[1]
        result = load_from_file(filename)
        
        if result:
            num_processes, num_resources, total_resources, max_need, allocated = result
            banker = BankerAlgorithm(num_processes, num_resources, 
                                     total_resources, max_need, allocated)
            
            banker.print_state()
            is_safe, safe_sequence = banker.is_safe()
            banker.print_result(is_safe, safe_sequence)
    else:
        # Modo interactivo
        interactive_mode()


if __name__ == "__main__":
    main()
