# 📘 Teste técnico  
## 🚀 Visão Geral  
Este projeto é uma aplicação desenvolvida em Python e Docker, criada como resposta ao teste técnico proposto pela C2S.  
A aplicação permite interações em linguagem natural para busca de veículos com base em características específicas  

---

### 🛠️ Tecnologias Utilizadas

- Python 3.11+
- Docker
- SQLAlchemy
- SQLite
- Pytest (para testes)

---

### 📦 Instalação e Execução

1. Clone o repositório

~~~ bash
git clone https://github.com/lecaprara/desafiotecnicoC2S.git
cd desafiotecnicoC2S
~~~

2. Build do ambiente com Docker
~~~ bash
docker-compose build
~~~

💡 Observação: É necessário estar em uma máquina Linux ou ter o Docker Desktop instalado e em execução caso esteja em uma máquina Windows.

3. Rodando o container
~~~ bash
docker-compose up
~~~

---

### ⚙️ Preparação do Banco de Dado
Antes de iniciar a aplicação, alimente a base com dados fictícios de veículos rodando o cars_fake.py
~~~ bash
docker-compose exec carfinder python app/cars_fake.py
~~~

---

### 🧠 Interagindo com o Agente
Após popular o banco, execute o agente para começar a interação:  
~~~ bash
docker-compose exec carfinder python app/agent.py  
~~~
Você pode fazer perguntas como:  

- Quero um sedan elétrico branco barato  
- Quero um hatch manual diesel azul recente

O agente irá interpretar sua solicitação e buscar os veículos correspondentes.

---

### 🧪 Executando os Testes
Para rodar os testes automatizados:  
~~~ bash
docker-compose exec carfinder pytest
~~~
