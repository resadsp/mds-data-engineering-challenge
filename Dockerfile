# Koristi zvaničnu Python sliku
FROM python:3.9-slim

# Postavi radnu direktorijum
WORKDIR /app

# Kopiraj sadržaj projekta u Docker sliku
COPY . /app

# Instaliraj zavisnosti
RUN pip install --no-cache-dir -r requirements.txt

# Postavi PYTHONPATH za korišćenje src foldera
ENV PYTHONPATH=/app/src:$PYTHONPATH

# Ekspozicija porta za Flask
EXPOSE 5000

# Pokreni aplikaciju
CMD ["python", "src/main.py"]
