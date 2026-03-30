# ATV-01 Praticando Docker-Compose

Este projeto é uma API simples para gerenciamento de produtos, desenvolvida com **FastAPI** e **PostgreSQL**. O objetivo principal é demonstrar a orquestração de múltiplos serviços usando **Docker Compose**.

# Como Executar o Projeto

1. **Clone o repositório:**
   
   git clone (https://github.com/ChelyDev/Docker-Composer.git)
   `cd Docker-Composer`

    Suba o ambiente:
  
    `docker compose up --build`

    Acesse a API:
    A aplicação estará disponível em: (http://localhost:8000)

## Testando as Rotas (Documentação)

A API utiliza o Swagger para testes visuais. Acesse:

(http://localhost:8000/docs)

## Recursos Disponíveis:

    GET /health: Verifica se a API e o banco estão operacionais.

    POST /produtos: Cadastra um novo produto (envie nome e preco).

    GET /produtos: Lista todos os produtos salvos no banco de dados.

## Dicionário de Comandos usados na atividade para consultas pessoais:

**docker compose up --build**     
	Baixa as imagens, constrói o seu Dockerfile e inicia os serviços. O --build garante que qualquer mudança no código Python seja atualizada na imagem.

**docker compose down**	
          Para os containers e remove as redes virtuais criadas. É a forma de encerrar o projeto.

**docker compose down -v**
          Além de parar tudo, apaga os volumes (o banco de dados). Útil para limpar dados de teste e começar do zero.

**docker ps**
          Lista todos os containers que estão rodando no momento. Serve para conferir se a API e o DB estão "Up".

**pip install -r requirements.txt**          
          Comando interno do Dockerfile que lê a lista de bibliotecas (FastAPI, SQLAlchemy, etc) e as instala dentro do container.      

**Base.metadata.create_all(engine)**	
          Código no main.py que verifica se a tabela "produtos" existe no Postgres. Se não existir, ele a cria automaticamente.   

## Tecnologias

    Python 3.11.15-trixie (Imagem oficial)

    PostgreSQL 14.22-trixie (Imagem oficial)

    FastAPI + SQLAlchemy