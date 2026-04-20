#!/bin/bash

# Script de Prueba Automatizada
# Verifica la funcionalidad del Algoritmo del Banquero

echo "=========================================="
echo "Pruebas del Algoritmo del Banquero"
echo "=========================================="
echo ""

# Verificar que Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 no está instalado"
    exit 1
fi

echo "Python3 disponible: $(python3 --version)"
echo ""

# Prueba 1: Caso Seguro
echo "Prueba 1: Caso SEGURO (example_input.txt)"
echo "-------------------------------------------"
python3 banker_algorithm.py example_input.txt > test_output.txt 2>&1

if grep -q "ESTADO SEGURO" test_output.txt; then
    echo "Detectó correctamente estado SEGURO"
else
    echo "Error: No detectó estado seguro"
    cat test_output.txt
    exit 1
fi

# Prueba 2: Caso Inseguro
echo ""
echo "Prueba 2: Caso INSEGURO (unsafe_example.txt)"
echo "---------------------------------------------"
python3 banker_algorithm.py unsafe_example.txt > test_output.txt 2>&1

if grep -q "ESTADO INSEGURO" test_output.txt; then
    echo "Detectó correctamente estado INSEGURO"
else
    echo "Error: No detectó estado inseguro"
    cat test_output.txt
    exit 1
fi

# Limpieza
rm -f test_output.txt

echo ""
echo "=========================================="
echo "✓ ¡Todas las pruebas pasaron!"
echo "=========================================="
