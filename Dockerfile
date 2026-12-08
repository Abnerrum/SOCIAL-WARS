FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY server.py index.html ./
ENV PRIME_DATA_DIR=/data
EXPOSE 5055
VOLUME ["/data"]
CMD ["waitress-serve", "--listen=0.0.0.0:5055", "server:app"]
