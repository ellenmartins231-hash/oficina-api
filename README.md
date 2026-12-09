# Oscar Peças Serviços

## Funcionalidades com JavaScript

# Oscar Peças Serviços

Projeto de desenvolvimento de um portal web para a empresa **Oscar Peças Serviços**, especializada em peças e produtos automotivos, com foco em veículos da Chevrolet.

O projeto foi iniciado durante a disciplina de **Desenvolvimento Web 1**, utilizando HTML, CSS e JavaScript para construir a estrutura visual do site e implementar suas primeiras funcionalidades interativas.

Posteriormente, durante a disciplina de **Desenvolvimento Web 2**, o projeto foi ampliado e passou a contar com uma API REST, banco de dados, backend em Python com FastAPI e frontend desenvolvido com Vue.js. Dessa forma, o portal deixou de ser apenas uma página de apresentação e passou a oferecer funcionalidades integradas a uma aplicação backend.

---

## Histórico e evolução do projeto

### Desenvolvimento Web 1 — Construção do portal

Na primeira etapa, o objetivo foi desenvolver o portal da Oscar Peças Serviços utilizando:

- **HTML:** estruturação das páginas e dos conteúdos.
- **CSS:** estilização, identidade visual, organização dos elementos e responsividade.
- **JavaScript:** implementação de funcionalidades interativas.

Foram desenvolvidas páginas para apresentar a empresa, seus veículos, peças, produtos, informações automotivas, formas de contato e feedbacks.

Também foram acrescentadas funcionalidades com JavaScript, como:

- Pesquisa de conteúdos na página de conhecimentos automotivos.
- Filtro de peças por texto, sem diferenciar letras maiúsculas e minúsculas.
- Mensagem informando quando nenhum resultado é encontrado.
- Validação dos campos do formulário de contato.
- Exibição de mensagens de erro próximas aos campos.
- Confirmação visual após o preenchimento válido do formulário.
- Botões de interesse em peças e produtos, direcionando o usuário para o contato com uma mensagem preenchida automaticamente.
- Navegação entre os conteúdos dos sistemas do veículo.

Essas funcionalidades permitiram aplicar conceitos de manipulação do DOM, eventos, funções e validação de formulários com JavaScript.

### Desenvolvimento Web 2 — Ampliação para uma aplicação web

Na segunda etapa, o projeto evoluiu com a implementação de uma estrutura backend e a integração com o frontend.

Foi desenvolvida uma API REST utilizando **Python e FastAPI**, responsável por processar as requisições, aplicar validações, executar regras de negócio e realizar operações no banco de dados.

O projeto também passou a utilizar **SQLAlchemy** para o mapeamento e a comunicação com o banco de dados.

As principais evoluções foram:

- Criação de uma API REST.
- Implementação de operações CRUD.
- Integração com banco de dados SQLite no ambiente local.
- Utilização do PostgreSQL hospedado no Neon no ambiente de produção.
- Desenvolvimento e integração do frontend com Vue.js.
- Implementação de autenticação com JWT.
- Proteção de endpoints que exigem autenticação.
- Criação de filtros, pesquisas, ordenação e paginação.
- Implementação de validações e regras de negócio no backend.
- Publicação do frontend e do backend para acesso pela internet.

---

## Funcionalidades do sistema

### Portal e navegação

- Página inicial com apresentação da empresa.
- Catálogo de veículos Chevrolet.
- Consulta de veículos por modelo e ano.
- Página de peças organizada por categorias.
- Catálogo de produtos automotivos.
- Página de contato.
- Página de feedbacks.
- Área de conhecimentos sobre sistemas e componentes automotivos.

### Funcionalidades JavaScript

- Pesquisa textual de conteúdos.
- Filtro de peças por nome ou descrição.
- Ocultação dos resultados que não correspondem à pesquisa.
- Mensagem para pesquisas sem resultados.
- Validação do formulário de contato.
- Preenchimento automático da mensagem de contato a partir dos botões de interesse.
- Navegação entre seções de conhecimentos automotivos com rolagem suave.

Os scripts JavaScript foram organizados em arquivos externos dentro de `frontend/src/js/`, separados de acordo com suas responsabilidades:

- `conhecimento.js`
- `filtro.js`
- `interesse.js`
- `validacao.js`

### API REST

A API permite trabalhar com os dados do sistema por meio de requisições HTTP e respostas em JSON.

Entre os recursos implementados estão:

- Clientes.
- Veículos.
- Ordens de serviço.
- Produtos.
- Peças.
- Catálogo de veículos.
- Compatibilidades.
- Feedbacks.
- Usuários e autenticação.

Foram implementadas operações de criação, consulta, atualização e exclusão de registros, incluindo consultas individuais.

### Banco de dados

O projeto utiliza SQLAlchemy para integrar a aplicação ao banco de dados.

- **SQLite:** utilizado no ambiente local de desenvolvimento.
- **PostgreSQL (Neon):** utilizado no ambiente de produção.

Os dados são persistidos no banco, permitindo que as informações cadastradas continuem disponíveis após o encerramento da aplicação.

### Validações e regras de negócio

Além das validações dos dados recebidos pela API, o sistema possui regras para garantir a consistência das informações.

Uma das regras implementadas está relacionada às ordens de serviço: um mesmo veículo não pode possuir duas ordens de serviço abertas simultaneamente.

Quando uma tentativa de cadastro ou atualização viola essa regra, a API retorna o status HTTP `409 Conflict`, acompanhado de uma mensagem explicativa.

### Filtros, pesquisas e paginação

A API também disponibiliza recursos para facilitar a consulta dos registros:

- Pesquisa textual.
- Filtros por informações dos registros.
- Ordenação dos resultados.
- Paginação, com controle da página e da quantidade de registros retornados.

### Autenticação

Foi implementada autenticação utilizando JWT (JSON Web Token).

O sistema possui:

- Cadastro de usuários.
- Login.
- Geração de token de autenticação.
- Proteção de rotas que exigem autenticação.
- Identificação do usuário autenticado por meio do token enviado nas requisições.

---

## Tecnologias utilizadas

### Frontend

- HTML5
- CSS3
- JavaScript
- Vue.js 3
- Vite
- Vue Router

### Backend

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- JWT

### Banco de dados

- SQLite
- PostgreSQL (Neon)

### Ferramentas e publicação

- Git
- GitHub
- GitHub Pages
- Render
- Neon

---

## Estrutura do projeto

A estrutura principal está organizada da seguinte forma:

```text
oficina-api/
│
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── auth.py
│   │       ├── clientes.py
│   │       ├── veiculos.py
│   │       ├── ordens_servico.py
│   │       ├── produtos.py
│   │       ├── pecas.py
│   │       ├── veiculos_catalogo.py
│   │       ├── compatibilidades.py
│   │       └── feedbacks.py
│   │
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   └── main.py
│
├── frontend/
│   ├── public/
│   └── src/
│       ├── assets/
│       ├── components/
│       ├── js/
│       │   ├── conhecimento.js
│       │   ├── filtro.js
│       │   ├── interesse.js
│       │   └── validacao.js
│       ├── router/
│       └── views/
│
├── requirements.txt
├── README.md
└── ...
```

*Observação: a estrutura acima apresenta os principais diretórios e arquivos do projeto, não necessariamente todos os arquivos existentes.*

---

## Como executar o projeto localmente

### 1. Clonar o repositório

```bash
git clone https://github.com/ellenmartins231-hash/oficina-api.git
cd oficina-api
```

### 2. Configurar o backend

Criar e ativar um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate
```

Instalar as dependências:

```bash
pip install -r requirements.txt
```

Iniciar o servidor:

```bash
python -m uvicorn app.main:app --reload
```

O backend ficará disponível em:

```text
http://127.0.0.1:8000
```

### 3. Acessar a documentação da API

Com o backend em execução, acessar:

```text
http://127.0.0.1:8000/docs
```

A documentação interativa do FastAPI permite consultar os endpoints e testar as requisições disponíveis.

### 4. Configurar o frontend

Em outro terminal:

```bash
cd frontend
npm install
npm run dev
```

O Vite disponibilizará o endereço local do frontend, normalmente:

```text
http://localhost:5173/oficina-api/#/
```

Para gerar a versão de produção:

```bash
npm run build
```

---

## Publicação

O projeto está dividido em duas partes publicadas separadamente:

**Frontend — GitHub Pages**

[https://ellenmartins231-hash.github.io/oficina-api/](https://ellenmartins231-hash.github.io/oficina-api/)

**Backend — Render**

[https://oficina-api-nq9f.onrender.com](https://oficina-api-nq9f.onrender.com)

**Documentação da API — Swagger**

[https://oficina-api-nq9f.onrender.com/docs](https://oficina-api-nq9f.onrender.com/docs)

O frontend consome os dados disponibilizados pelo backend publicado, permitindo a integração entre a interface e a API.

---

## Considerações finais

O desenvolvimento da Oscar Peças Serviços representa a continuidade e a evolução de um mesmo projeto ao longo das disciplinas de Desenvolvimento Web 1 e Desenvolvimento Web 2. Cada etapa teve uma contribuição importante para a construção da aplicação que existe atualmente.

Em **Desenvolvimento Web 1**, foi construída a base do projeto. Através do HTML, CSS e JavaScript, foi possível estruturar as páginas, desenvolver a identidade visual, organizar os conteúdos e implementar as primeiras funcionalidades interativas. Essa etapa foi fundamental para definir a proposta do portal, compreender as necessidades da aplicação e construir uma interface com a qual o usuário pudesse interagir.

Já em **Desenvolvimento Web 2**, todo esse trabalho serviu como ponto de partida para uma nova etapa de desenvolvimento. Em vez de abandonar o que havia sido construído, a proposta foi aproveitar a estrutura existente e expandir suas possibilidades. O projeto passou a contar com uma API REST desenvolvida com FastAPI, integração com bancos de dados, operações CRUD, regras de negócio, autenticação, filtros e comunicação entre frontend e backend. O frontend também foi aprimorado com Vue.js, mantendo a proposta e a identidade visual que já vinham sendo desenvolvidas.

Essa continuidade demonstra a importância das duas disciplinas no resultado final. Os conhecimentos de Desenvolvimento Web 1 foram essenciais para que fosse possível avançar em Desenvolvimento Web 2, pois a aplicação já possuía uma estrutura, uma identidade e funcionalidades que puderam ser aprimoradas e integradas a novas tecnologias. Ao mesmo tempo, os conhecimentos de Desenvolvimento Web 2 permitiram transformar aquela primeira versão em uma aplicação mais completa, dinâmica e integrada.

Assim, o resultado não representa dois trabalhos separados, mas a evolução de um projeto construído por etapas, em que cada disciplina teve seu papel e sua contribuição. A experiência permitiu colocar em prática diferentes conceitos do desenvolvimento web, desde a criação de interfaces e interações com o usuário até a construção de serviços, persistência de dados, autenticação e integração entre sistemas.
