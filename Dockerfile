FROM python:3.11-slim

WORKDIR /app/src

# Copiamos requirements a la raíz para instalar
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copiamos todo el código fuente
COPY src/ /app/src/

# Exponemos puerto 8000 para uvicorn
EXPOSE 8000

# CMD para arrancar la app con reload para desarrollo
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
