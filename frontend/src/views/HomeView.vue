<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const veiculo = ref('')
const ano = ref('')

const modelos = [
  { nome: 'Astra', valor: 'astra' },
  { nome: 'Celta', valor: 'celta' },
  { nome: 'Classic', valor: 'classic' },
  { nome: 'Corsa', valor: 'corsa' },
  { nome: 'Cruze', valor: 'cruze' },
  { nome: 'Montana', valor: 'montana' },
  { nome: 'Onix', valor: 'onix' },
  { nome: 'Prisma', valor: 'prisma' },
  { nome: 'S10', valor: 's10' },
  { nome: 'Spin', valor: 'spin' },
  { nome: 'Tracker', valor: 'tracker' },
  { nome: 'Vectra', valor: 'vectra' }
]

const anoAtual = new Date().getFullYear()

const anos = Array.from(
  { length: anoAtual - 1979 },
  (_, index) => anoAtual - index
)

function buscarPecas() {
  if (!veiculo.value || !ano.value) {
    return
  }

  router.push({
    path: '/pecas',
    query: {
      veiculo: veiculo.value,
      ano: ano.value
    },
    hash: '#resultado-busca'
  })
}
</script>

<template>
  <div class="home-page">

    <!-- BANNER PRINCIPAL -->
    <section id="banner-principal">
      <div>
        <p>OSCAR PEÇAS SERVIÇOS</p>

        <h2>Seu Chevrolet merece as peças certas.</h2>

        <p>
          Encontre peças, conheça nossos produtos e descubra conteúdos
          que ajudam você a cuidar melhor do seu veículo.
        </p>

        <RouterLink to="/pecas">Explorar peças</RouterLink>
        <RouterLink to="/contato">Solicitar orçamento</RouterLink>
      </div>
    </section>

    <!-- BUSCA DE PEÇAS POR VEÍCULO -->
    <section class="busca-veiculo">
      <div class="busca-cabecalho">
        <p class="section-label">ENCONTRE SUA PEÇA</p>

        <h2>Qual é o seu Chevrolet?</h2>

        <p>
          Selecione o modelo e o ano do seu veículo para iniciar
          sua consulta de peças.
        </p>
      </div>

      <form class="form-busca" @submit.prevent="buscarPecas">
        <div class="campo-busca">
          <label for="modelo-veiculo">Modelo do veículo</label>

          <select
            id="modelo-veiculo"
            v-model="veiculo"
            required
          >
            <option value="" disabled>Selecione o modelo</option>

            <option
              v-for="modelo in modelos"
              :key="modelo.valor"
              :value="modelo.valor"
            >
              {{ modelo.nome }}
            </option>
          </select>
        </div>

        <div class="campo-busca">
          <label for="ano-veiculo">Ano do veículo</label>

          <select
            id="ano-veiculo"
            v-model="ano"
            required
          >
            <option value="" disabled>Selecione o ano</option>

            <option
              v-for="anoDisponivel in anos"
              :key="anoDisponivel"
              :value="String(anoDisponivel)"
            >
              {{ anoDisponivel }}
            </option>
          </select>
        </div>

        <button type="submit" class="botao-busca">
          Buscar peças →
        </button>
      </form>
    </section>

    <!-- APRESENTAÇÃO DA EMPRESA -->
    <section id="sobre">
      <div>
        <p>QUEM SOMOS</p>

        <h2>Conheça a Oscar Peças Serviços</h2>

        <p>
          A Oscar Peças Serviços é voltada ao segmento de autopeças
          Chevrolet. Nosso objetivo é facilitar a busca por peças,
          oferecer informações úteis e aproximar os clientes das
          soluções que procuram para seus veículos.
        </p>

        <p>
          Aqui você pode explorar modelos Chevrolet, consultar categorias
          de peças, conhecer produtos e acessar conteúdos educativos
          sobre o universo automotivo.
        </p>

        <RouterLink to="/contato">Entre em contato</RouterLink>
      </div>
    </section>

    <!-- NAVEGAÇÃO -->
    <section id="como-funciona">
      <h2>Encontre o que procura</h2>

      <p>
        Explore nossas principais áreas e encontre as informações
        que precisa.
      </p>

      <div class="grade-categorias">
        <article>
          <h3>Modelos Chevrolet</h3>

          <p>
            Conheça os modelos Chevrolet disponíveis em nosso catálogo
            de veículos.
          </p>

          <RouterLink to="/veiculos">Explorar veículos →</RouterLink>
        </article>

        <article>
          <h3>Catálogo de peças</h3>

          <p>
            Explore categorias e encontre informações sobre peças
            para seu veículo.
          </p>

          <RouterLink to="/pecas">Consultar peças →</RouterLink>
        </article>

        <article>
          <h3>Produtos automotivos</h3>

          <p>
            Conheça óleos, produtos de limpeza e outros itens
            para cuidar do seu Chevrolet.
          </p>

          <RouterLink to="/produtos">Ver produtos →</RouterLink>
        </article>
      </div>
    </section>

    <!-- VEÍCULOS EM DESTAQUE -->
    <section class="veiculos-destaque">

      <div class="destaque-cabecalho">
        <p class="section-label">NOSSO CATÁLOGO</p>

        <h2>Conheça alguns modelos Chevrolet</h2>

        <p>
          Explore alguns dos modelos presentes em nosso catálogo
          e encontre informações sobre seu veículo.
        </p>
      </div>

      <div class="grade-veiculos">

        <article class="card-veiculo">
          <img src="../assets/astra.jpg" alt="Chevrolet Astra">

          <div class="card-veiculo-conteudo">
            <h3>Chevrolet Astra</h3>

            <p>
              Conheça mais sobre esse modelo e suas peças.
            </p>
          </div>
        </article>

        <article class="card-veiculo">
          <img src="../assets/celta.jpg" alt="Chevrolet Celta">

          <div class="card-veiculo-conteudo">
            <h3>Chevrolet Celta</h3>

            <p>
              Explore informações e opções para seu veículo.
            </p>
          </div>
        </article>

        <article class="card-veiculo">
          <img src="../assets/onix.jpg" alt="Chevrolet Onix">

          <div class="card-veiculo-conteudo">
            <h3>Chevrolet Onix</h3>

            <p>
              Encontre informações sobre esse modelo Chevrolet.
            </p>
          </div>
        </article>

        <article class="card-veiculo">
          <img src="../assets/s10.jpg" alt="Chevrolet S10">

          <div class="card-veiculo-conteudo">
            <h3>Chevrolet S10</h3>

            <p>
              Conheça mais sobre esse modelo e suas características.
            </p>
          </div>
        </article>

      </div>

      <RouterLink to="/veiculos" class="botao-catalogo">
        Ver catálogo completo →
      </RouterLink>

    </section>

    <!-- CONHECIMENTO AUTOMOTIVO -->
    <section class="home-conhecimento">
      <div>
        <p class="section-label">INFORMAÇÃO E CUIDADO</p>

        <h2>Aprenda mais sobre o universo automotivo</h2>

        <p>
          Acesse conteúdos educativos, conheça ferramentas,
          entenda suas aplicações e confira dicas para cuidar
          melhor do seu veículo.
        </p>

        <RouterLink to="/conhecimento">
          Explorar conteúdos →
        </RouterLink>
      </div>

      <div class="knowledge-icon" aria-hidden="true">
        🔧
      </div>
    </section>

    <!-- FEEDBACKS -->
    <section class="home-feedbacks">
      <p class="section-label">SUA OPINIÃO IMPORTA</p>

      <h2>Queremos ouvir você!</h2>

      <p>
        Sua experiência é importante para continuarmos melhorando
        nossos serviços e atendimento.
      </p>

      <RouterLink to="/feedbacks">
        Enviar feedback →
      </RouterLink>
    </section>

    <!-- ORÇAMENTO -->
    <section id="orcamento">
      <h2>Precisa de ajuda com sua consulta?</h2>

      <p>
        Entre em contato para esclarecer dúvidas e solicitar
        informações sobre a peça que procura.
      </p>

      <RouterLink to="/contato">
        Falar com a equipe
      </RouterLink>
    </section>

  </div>
</template>

<style scoped>
/* BUSCA DE VEÍCULOS */

.busca-veiculo {
  max-width: 1050px;
  margin: 45px auto;
  padding: 35px;
  background: var(--color-white);
  border: 1px solid var(--color-border);
  border-radius: 14px;
  box-shadow: var(--shadow-card);
}

.busca-cabecalho {
  text-align: center;
  margin-bottom: 25px;
}

.busca-cabecalho h2 {
  color: var(--color-primary);
  font-size: clamp(1.6rem, 3vw, 2.2rem);
  margin-bottom: 8px;
}

.busca-cabecalho > p:not(.section-label) {
  color: var(--color-muted);
}

.form-busca {
  display: grid;
  grid-template-columns: 1fr 1fr auto;
  align-items: end;
  gap: 18px;
}

.campo-busca {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.campo-busca label {
  color: var(--color-primary);
  font-weight: bold;
}

.campo-busca select {
  width: 100%;
  padding: 13px;
  border: 1px solid var(--color-border);
  border-radius: 6px;
  background: #ffffff;
  color: #333333;
  font-size: 1rem;
}

.campo-busca select:focus {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
}

.botao-busca {
  padding: 14px 22px;
  background: var(--color-secondary);
  color: #ffffff;
  border: none;
  border-radius: 6px;
  font-size: 1rem;
  font-weight: bold;
  cursor: pointer;
  transition: background 0.2s;
}

.botao-busca:hover {
  background: var(--color-primary-dark);
}

/* VEÍCULOS EM DESTAQUE */

.veiculos-destaque {
  padding: 50px 0;
  text-align: center;
}

.destaque-cabecalho {
  margin-bottom: 30px;
}

.destaque-cabecalho h2 {
  color: var(--color-primary);
  font-size: clamp(1.6rem, 3vw, 2.2rem);
}

.destaque-cabecalho > p:not(.section-label) {
  color: var(--color-muted);
}

.section-label {
  color: var(--color-secondary);
  font-size: 0.84rem;
  font-weight: bold;
  letter-spacing: 2px;
  margin-bottom: 10px;
}

.grade-veiculos {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 22px;
}

.card-veiculo {
  overflow: hidden;
  background: var(--color-white);
  border: 1px solid var(--color-border);
  border-radius: 12px;
  box-shadow: var(--shadow-card);
  text-align: left;
  transition: transform 0.2s, box-shadow 0.2s;
}

.card-veiculo:hover {
  transform: translateY(-5px);
  box-shadow: var(--shadow-hover);
}

.card-veiculo img {
  display: block;
  width: 100%;
  height: 180px;
  object-fit: cover;
}

.card-veiculo-conteudo {
  padding: 15px;
}

.card-veiculo h3 {
  color: var(--color-primary);
  margin-bottom: 8px;
}

.card-veiculo p {
  color: var(--color-muted);
  font-size: 0.95rem;
}

.botao-catalogo {
  display: inline-block;
  margin-top: 30px;
  padding: 12px 22px;
  background: var(--color-primary);
  color: white;
  border-radius: 6px;
  text-decoration: none;
  font-weight: bold;
  transition: background 0.2s;
}

.botao-catalogo:hover {
  background: var(--color-primary-dark);
}

/* CONHECIMENTO AUTOMOTIVO */

.home-conhecimento {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 35px;
  padding: clamp(28px, 5vw, 55px);
  background: linear-gradient(120deg, #102b68, #09133d);
  border-radius: 14px;
  color: #ffffff;
}

.home-conhecimento > div:first-child {
  max-width: 720px;
}

.home-conhecimento .section-label {
  color: #ff5268;
  font-size: 0.84rem;
  font-weight: bold;
  letter-spacing: 2px;
}

.home-conhecimento h2 {
  color: #ffffff;
  font-size: clamp(1.7rem, 3vw, 2.4rem);
}

.home-conhecimento p:not(.section-label) {
  color: #e2e9f8;
}

.home-conhecimento a {
  display: inline-block;
  margin-top: 12px;
  color: #ffffff;
  font-weight: bold;
  text-decoration: none;
}

.home-conhecimento a:hover {
  color: #ffbdc6;
}

.knowledge-icon {
  font-size: clamp(4rem, 8vw, 7rem);
}

/* FEEDBACKS */

.home-feedbacks {
  padding: 35px;
  text-align: center;
  background: #ffffff;
  border: 1px solid #e0e4eb;
  border-radius: 14px;
  box-shadow: var(--shadow-card);
}

.home-feedbacks .section-label {
  color: var(--color-secondary);
}

.home-feedbacks > p:not(.section-label) {
  max-width: 650px;
  margin: 0 auto;
  color: var(--color-muted);
}

.home-feedbacks a {
  display: inline-block;
  margin-top: 20px;
  padding: 12px 22px;
  color: #ffffff;
  background: #102b68;
  border-radius: 6px;
  font-weight: bold;
  text-decoration: none;
}

.home-feedbacks a:hover {
  background: #09133d;
}

/* RESPONSIVIDADE */

@media (max-width: 900px) {
  .grade-veiculos {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .form-busca {
    grid-template-columns: 1fr 1fr;
  }

  .botao-busca {
    grid-column: 1 / -1;
  }
}

@media (max-width: 600px) {
  .home-conhecimento {
    flex-direction: column;
    align-items: flex-start;
  }

  .knowledge-icon {
    align-self: center;
  }

  .home-feedbacks {
    padding: 25px 20px;
  }

  .busca-veiculo {
    margin: 30px 15px;
    padding: 25px 20px;
  }

  .form-busca {
    grid-template-columns: 1fr;
  }

  .botao-busca {
    grid-column: auto;
  }
}

@media (max-width: 500px) {
  .grade-veiculos {
    grid-template-columns: 1fr;
  }
}
</style>
