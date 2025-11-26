# Usamos una imagen ligera de Python
FROM python:3.9-slim

# Establecemos el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiamos el archivo de requerimientos y las dependencias
# (Hacemos esto primero para aprovechar la caché de Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el resto del código del proyecto
COPY . .

# Exponemos el puerto 5000 (el default de Flask)
EXPOSE 5000

# Comando para ejecutar la aplicación
# Asegúrate de que tu app.py tenga host='0.0.0.0'
CMD ["python", "app.py"]