#imagem oficial do python na última versão
FROM python:3.11.15-trixie

WORKDIR /app

#copia os requisitos e instala
#o psycopg2-binary conecta no Postgres
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#copia o código da API (main.py)
COPY . .

#cxpõe a porta que o FastAPI vai rodar
EXPOSE 8000

#comando para iniciar a aplicação
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]