# Oscar Peças Serviços

## Descrição do projeto

O **Oscar Peças Serviços** é um portal de autopeças especializado em veículos da linha Chevrolet (GM).

O objetivo do projeto é apresentar a empresa e organizar informações sobre veículos, modelos, anos e categorias de peças, facilitando a consulta dos clientes e o contato para solicitar informações e orçamentos.

O projeto foi iniciado durante a disciplina de **Desenvolvimento Web 1**, com foco na construção da estrutura das páginas, organização do conteúdo, identidade visual e responsividade utilizando HTML5 e CSS3.

Posteriormente, o desenvolvimento teve continuidade na disciplina de **Desenvolvimento Web 2**, quando o portal passou por uma ampliação. A estrutura inicial foi aproveitada e integrada a novas tecnologias, como Vue.js, JavaScript, Python, FastAPI e banco de dados SQLite, permitindo implementar funcionalidades mais dinâmicas e aproximar o projeto de uma aplicação web completa.

Dessa forma, o portal reúne os conhecimentos trabalhados nas duas disciplinas, acompanhando a evolução do projeto desde sua primeira versão até a implementação de funcionalidades com integração entre frontend e backend.

## Justificativa

A escolha do tema foi baseada em uma empresa real, a Oscar Bosch Car Service, que também atua como Oscar Peças Serviços e trabalha com peças para veículos Chevrolet.

Como o catálogo envolve diferentes veículos, modelos, anos e categorias de peças, o portal busca apresentar essas informações de maneira organizada e visual. A proposta é facilitar a navegação dos clientes e oferecer um caminho para entrar em contato com a empresa e solicitar um orçamento.

O projeto também permite aplicar, de forma prática, os conteúdos estudados nas disciplinas de Desenvolvimento Web 1 e Desenvolvimento Web 2, envolvendo estruturação de páginas, estilização, responsividade, programação JavaScript, componentes Vue, criação de APIs e integração com banco de dados.

## Objetivos

- Apresentar a empresa e sua área de atuação;
- Organizar informações sobre veículos Chevrolet;
- Apresentar categorias de peças automotivas;
- Facilitar a navegação e a localização das informações;
- Disponibilizar páginas para contato e avaliação dos serviços;
- Desenvolver funcionalidades interativas para melhorar a experiência do usuário;
- Integrar o frontend com uma API e um banco de dados;
- Construir uma interface adaptável a computadores, tablets e smartphones.

## Público-alvo

O portal é destinado principalmente a:

- Proprietários de veículos Chevrolet;
- Pessoas que procuram peças para manutenção ou reposição;
- Clientes que já sabem qual peça estão procurando;
- Pessoas que precisam identificar peças para determinado modelo e ano;
- Clientes interessados em consultar informações ou solicitar orçamentos.

## Evolução do projeto

O desenvolvimento foi dividido em duas etapas, acompanhando os conteúdos trabalhados nas disciplinas.

### Desenvolvimento Web 1 — Primeira versão

Na primeira etapa, o foco foi construir a estrutura visual do portal e organizar suas páginas.

Foram trabalhados:

- Estruturação das páginas com HTML5;
- Estilização com CSS3;
- Organização dos elementos utilizando Flexbox;
- Responsividade com media queries;
- Identidade visual baseada nas cores da empresa;
- Navegação entre as páginas;
- Organização inicial do catálogo de veículos e peças.

Essa etapa estabeleceu a base visual e estrutural que foi aproveitada na continuidade do projeto.

### Desenvolvimento Web 2 — Ampliação e integração

Na segunda etapa, o projeto deixou de ser apenas um portal com páginas estáticas e passou a incorporar funcionalidades dinâmicas e integração com o backend.

A estrutura foi reorganizada utilizando Vue.js no frontend e FastAPI no backend, com Python. Também foi implementado um banco de dados SQLite para armazenar informações utilizadas pela aplicação.

Entre as melhorias realizadas estão:

- Criação de uma API para disponibilizar e manipular dados;
- Integração entre frontend e backend;
- Organização das páginas em componentes Vue;
- Implementação de consultas de veículos e catálogo de peças;
- Organização de categorias e informações sobre peças;
- Cadastro e visualização de produtos;
- Cadastro e consulta de feedbacks;
- Implementação de pesquisa de conteúdo com JavaScript;
- Validação de formulário com mensagens apresentadas na própria página.

A continuidade permitiu aproveitar o trabalho desenvolvido anteriormente e acrescentar novos recursos sem perder a identidade visual e a proposta original do portal.

## Mapa do portal

```text
Oscar Peças Serviços
│
├── Início
│   ├── Apresentação da empresa
│   ├── Destaques
│   └── Acesso às principais áreas
│
├── Veículos
│   └── Modelos Chevrolet e respectivos anos
│
├── Peças
│   └── Categorias de peças automotivas
│
├── Produtos
│   └── Catálogo de produtos
│
├── Conhecimento
│   ├── Informações sobre sistemas automotivos
│   ├── Pesquisa de conteúdo
│   └── Dúvidas frequentes
│
├── Contato
│   └── Formulário de contato
│
└── Feedbacks
    └── Cadastro e visualização de avaliações
```

## Páginas do projeto

### Início

Apresenta a Oscar Peças Serviços, sua área de atuação e os principais caminhos de navegação pelo portal. Também oferece acesso às áreas de veículos, peças e produtos.

### Veículos

Organiza a apresentação dos veículos da linha Chevrolet, permitindo consultar modelos e anos disponíveis no catálogo.

### Peças

Apresenta um catálogo organizado por categorias, facilitando a consulta de peças automotivas.

Entre as categorias abordadas estão:

- Motor;
- Alimentação e injeção;
- Ignição;
- Lubrificação;
- Arrefecimento;
- Freios;
- Suspensão e direção;
- Transmissão;
- Sistema elétrico;
- Outras categorias de componentes automotivos.

As categorias apresentadas são uma forma de organizar visualmente o catálogo. A disponibilidade, o código e a aplicação de cada peça deverão ser confirmados com a empresa.

### Produtos

Apresenta produtos automotivos disponíveis no catálogo, com informações e imagens para facilitar a identificação pelos clientes.

### Conhecimento

Reúne informações sobre sistemas, componentes e funcionamento de diferentes partes dos veículos.

A página também possui uma pesquisa para localizar assuntos específicos e uma seção de dúvidas frequentes.

### Contato

Disponibiliza um formulário para que os clientes possam preencher seus dados e descrever suas dúvidas ou solicitações.

O formulário conta com validação dos campos utilizando JavaScript, apresentando mensagens de orientação quando as informações estão incorretas ou incompletas.

### Feedbacks

Permite cadastrar e visualizar avaliações dos usuários, registrando nome, nota e comentário.

As informações são enviadas para a API e armazenadas no banco de dados.

## Funcionalidades com JavaScript

Como parte das atividades de Desenvolvimento Web 2, foram implementadas funcionalidades interativas utilizando JavaScript, organizadas em arquivos externos dentro da pasta `frontend/src/js/`.

### Pesquisa de conteúdo

**Arquivo:** `conhecimento.js`

Na página Conhecimento, foi implementado um campo de pesquisa que filtra os conteúdos apresentados de acordo com o termo digitado pelo usuário.

- Utiliza o evento `input`;
- Compara o texto digitado com o conteúdo das seções;
- Não diferencia letras maiúsculas, minúsculas ou acentos;
- Oculta os conteúdos que não correspondem à pesquisa;
- Apresenta uma mensagem quando nenhum resultado é encontrado.

### Interação nas dúvidas frequentes

**Arquivo:** `conhecimento.js`

As dúvidas frequentes permitem expandir e recolher as respostas. Ao abrir uma pergunta, as demais são fechadas automaticamente.

- Utiliza o evento `toggle`;
- Manipula os elementos `<details>` da página;
- Organiza a visualização das respostas.

### Validação do formulário de contato

**Arquivo:** `validacao.js`

Foi implementada uma validação para verificar os dados preenchidos antes de apresentar a confirmação do formulário.

São verificados:

- Nome com pelo menos três caracteres;
- E-mail com formato válido;
- Mensagem com pelo menos dez caracteres.

Quando existem erros, as mensagens são apresentadas próximas aos respectivos campos. Quando todos os dados estão corretos, uma confirmação é exibida na página.

Essa funcionalidade realiza a validação no navegador e não representa o envio efetivo de uma mensagem para a empresa.

## Tecnologias utilizadas

### Frontend

- **Vue.js:** criação e organização das páginas em componentes;
- **JavaScript:** implementação das interações, filtros e validações;
- **HTML5:** estruturação do conteúdo;
- **CSS3:** estilização e identidade visual;
- **Flexbox e Media Queries:** organização e adaptação do layout.

### Backend

- **Python:** linguagem utilizada no desenvolvimento do backend;
- **FastAPI:** criação das rotas e serviços da API;
- **SQLite:** banco de dados utilizado para armazenar informações;
- **SQLAlchemy:** integração entre a aplicação Python e o banco de dados.

### Ferramentas

- **Git:** controle de versão;
- **GitHub:** armazenamento e gerenciamento do código-fonte;
- **Vite:** ferramenta utilizada no desenvolvimento e na compilação do frontend.

## Estrutura do projeto

A estrutura atual está organizada entre backend e frontend:

```text
oficina-api/
│
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── clientes.py
│   │       ├── veiculos.py
│   │       ├── ordens_servico.py
│   │       ├── produtos.py
│   │       ├── pecas.py
│   │       ├── veiculos_catalogo.py
│   │       ├── compatibilidades.py
│   │       └── feedbacks.py
│   │
│   ├── db/
│   │   ├── database.py
│   │   └── models.py
│   │
│   ├── schemas/
│   └── main.py
│
├── frontend/
│   ├── public/
│   │   └── imagens/
│   └── src/
│       ├── assets/
│       ├── components/
│       ├── js/
│       │   ├── conhecimento.js
│       │   └── validacao.js
│       ├── views/
│       ├── router/
│       └── main.js
│
├── requirements.txt
├── README.md
└── venv/
```

A estrutura pode receber novos arquivos conforme a implementação de outras funcionalidades.

## Como executar o projeto

Para executar o portal localmente, é necessário iniciar o backend e o frontend separadamente.

### 1. Backend

Acesse a pasta principal do projeto e ative o ambiente virtual:

```bash
cd ~/oficina-api
source venv/bin/activate
```

Inicie a API:

```bash
python -m uvicorn app.main:app --reload
```

A API ficará disponível em:

`http://127.0.0.1:8000`

A documentação interativa das rotas pode ser acessada em:

`http://127.0.0.1:8000/docs`

### 2. Frontend

Em outro terminal, acesse a pasta do frontend:

```bash
cd ~/oficina-api/frontend
npm install
npm run dev
```

O portal ficará disponível em:

`http://localhost:5173/`

Os dois serviços precisam permanecer em execução para que as funcionalidades que dependem da API funcionem corretamente.

## Como testar as funcionalidades JavaScript

1. Acesse a página Conhecimento e digite uma palavra no campo de pesquisa.
2. Pesquise um termo que não exista para verificar a mensagem de nenhum resultado.
3. Abra uma pergunta frequente e depois outra para verificar o fechamento automático da primeira.
4. Acesse a página Contato e tente enviar o formulário vazio.
5. Preencha os campos com informações inválidas para verificar as mensagens de erro.
6. Preencha os campos corretamente e verifique a confirmação apresentada na página.

## Identidade visual

A identidade visual utiliza como referência as cores associadas à Oscar Peças Serviços:

- **Azul:** cor predominante da interface;
- **Branco:** utilizado para manter a leitura e a organização visual;
- **Vermelho:** aplicado em elementos de destaque e chamadas para ação.

A proposta é manter uma interface relacionada ao setor automotivo, com aparência organizada e navegação simples.

## Responsividade e acessibilidade

O portal é desenvolvido considerando diferentes tamanhos de tela:

- Computadores;
- Tablets;
- Smartphones.

Também são considerados aspectos de acessibilidade, como o uso de HTML semântico, textos alternativos nas imagens, identificação dos campos e mensagens visuais para orientar o usuário durante a navegação.

## Publicação

O código-fonte do projeto é mantido em um repositório no GitHub.

A publicação do frontend pode ser realizada em uma hospedagem de páginas estáticas, como o GitHub Pages. Entretanto, como o projeto utiliza uma API desenvolvida com FastAPI e um banco de dados SQLite, o backend precisa ser hospedado separadamente para que as funcionalidades que dependem dele funcionem na versão publicada.

## Status do projeto

**Projeto em desenvolvimento — continuidade entre Desenvolvimento Web 1 e Desenvolvimento Web 2.**

O projeto Oscar Peças Serviços foi iniciado durante a disciplina de **Desenvolvimento Web 1**, ministrada pelo professor **Christian**, na qual foram desenvolvidas a estrutura inicial do portal, as páginas, a identidade visual e a responsividade utilizando HTML5 e CSS3.

Posteriormente, o projeto teve continuidade na disciplina de **Desenvolvimento Web 2**, ministrada pelo professor **Marco André**. Nessa etapa, a proposta foi aproveitar a base construída anteriormente e ampliar o portal com novas tecnologias e funcionalidades.

Foram incorporados Vue.js e JavaScript no frontend, Python e FastAPI no backend, além do banco de dados SQLite, permitindo trabalhar com integração entre as partes da aplicação, consultas, cadastros e funcionalidades interativas.

Assim, o Oscar Peças Serviços representa a evolução de um mesmo projeto ao longo das duas disciplinas, reunindo os conhecimentos adquiridos em cada etapa e demonstrando a aplicação prática dos conteúdos estudados.
