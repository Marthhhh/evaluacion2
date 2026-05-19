#!/bin/bash

echo "Generando Dockerfile..."
# Generamos el Dockerfile dinámicamente como lo exige la rúbrica
cat <<EOF > Dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
CMD ["python", "app.py"]
EOF

echo "Construyendo la imagen Docker..."
docker build -t app-seguridad .

echo "Ejecutando el contenedor..."
# Usamos -e para inyectar la variable de entorno desde Windows al contenedor de forma segura.
# Nombramos el contenedor "samplerunning" de forma obligatoria para que el pipeline de Jenkins funcione después.
docker run --name samplerunning -e SHODAN_API_KEY=$SHODAN_API_KEY app-seguridad