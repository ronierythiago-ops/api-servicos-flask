# API de Serviços de Manutenção de Computadores

## 📌 Descrição

Esta aplicação é uma API REST desenvolvida em Python utilizando o framework Flask.
O objetivo é permitir o gerenciamento de serviços de manutenção de computadores, realizando operações básicas de cadastro, consulta, atualização e exclusão de dados (CRUD).

Os dados são armazenados em um arquivo JSON, funcionando como um banco de dados simples.

---

## 🚀 Tecnologias utilizadas

* Python 3
* Flask
* JSON (armazenamento de dados)

---

## ▶️ Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/api-servicos.git
cd api-servicos
```

### 2. Instalar dependências

```bash
pip install flask
```

### 3. Executar a aplicação

```bash
python app.py
```

### 4. Acessar a API

A aplicação estará disponível em:

```
http://127.0.0.1:5000
```

---

## 📂 Estrutura do projeto

```
api-servicos/
│
├── app.py
├── servicos.json
├── README.md
```

---

## 📌 Endpoints da API

### 🔹 1. Cadastrar serviço (CREATE)

* Método: POST
* URL: `/servicos`

#### Exemplo de requisição:

```json
{
  "cliente": "João",
  "data": "2026-03-25",
  "descricao": "Formatação de computador",
  "valor": 150
}
```

---

### 🔹 2. Listar serviços (READ)

* Método: GET
* URL: `/servicos`

---

### 🔹 3. Atualizar serviço (UPDATE)

* Método: PUT
* URL: `/servicos/{id}`

#### Exemplo:

```
/servicos/1
```

---

### 🔹 4. Excluir serviço (DELETE)

* Método: DELETE
* URL: `/servicos/{id}`

#### Exemplo:

```
/servicos/1
```

---

## 🧪 Testes da API

Os testes podem ser realizados utilizando ferramentas como:

* Postman
* Thunder Client (VS Code)

---

## 📌 Observações

* A aplicação não possui interface gráfica (front-end)
* O foco é apenas o back-end
* Os dados são armazenados localmente no arquivo `servicos.json`

---

## 👨‍💻 Autor

Desenvolvido por: **Roniery Thiago - polo Natividade**