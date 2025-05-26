# Temel imaj (resmi Python 3 sürümü)
FROM python:3.11-slim

# Çalışma dizinini oluştur
WORKDIR /app

# Sunucu dosyalarını konteynıra kopyala
COPY . /app

# 8080 portunu aç
EXPOSE 8080

# Sunucuyu başlat
CMD ["python", "server.py"]
