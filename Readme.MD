📘 Teste técnico
🚀 Visão Geral
Este projeto é uma aplicação desenvolvida em Python e Docker, criada como resposta ao teste técnico proposto pela C2S. A aplicação permite interações em linguagem natural para busca de veículos com base em características específicas

🛠️ Tecnologias Utilizadas

- Python 3.11+
- Docker
- SQLAlchemy
- SQLite
- Pytest (para testes)

📦 Instalação
Clone o repositório:
git clone https://github.com/lecaprara/desafiotecnicoC2S.git
cd desafiotecnicoC2S

Rode o build do Docker:
docker-compose build

\*Lembrando que será necessário rodar em uma máquina Linux ou ter o Docker Desktop instalado e rodando na máquina

Antes de rodar o projeto:

- Rode o cars_fake.py para alimentar a base com os carros fakes.
  docker-compose exec carfinder python app/cars_fake.py

Rodando o projeto:

- Depois disso, rode o agent e comece a interagir com ele.
  docker-compose exec carfinder python app/agent.py
  Diga coisas como:
  Quero um sedã elétrico branco
  Ou
  Quero um hatch manual diesel azul

Rodando os testes
docker-compose exec carfinder pytest
