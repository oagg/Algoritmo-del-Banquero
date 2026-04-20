FROM python:3.11-slim

# Establecer directorio de trabajo
WORKDIR /app

# Copiar los archivos de la aplicación
COPY banker_algorithm.py .
COPY example_input.txt .
COPY README.md .

# Establecer la entrada por defecto
ENTRYPOINT ["python", "banker_algorithm.py"]

# Por defecto ejecutar en modo interactivo
CMD []
