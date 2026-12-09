<template>
  <main>
    <section id="produtos-intro">
      <p class="destaque">OSCAR PEÇAS SERVIÇOS</p>
      <h2>Produtos automotivos</h2>
      <p>
        Confira nossa seleção de produtos para manutenção,
        conservação e cuidado automotivo.
      </p>
    </section>

    <section id="catalogo-produtos">
      <h2>Nosso catálogo</h2>

      <p v-if="carregando" class="mensagem">
        Carregando produtos...
      </p>

      <div v-else-if="erro" class="mensagem erro">
        {{ erro }}
        <button @click="buscarProdutos">Tentar novamente</button>
      </div>

      <p v-else-if="produtos.length === 0" class="mensagem">
        Nenhum produto cadastrado no momento.
      </p>

      <div v-else class="grade-produtos">
        <article
          v-for="produto in produtos"
          :key="produto.id"
          class="produto-card"
        >
          <img
            v-if="produto.imagem"
            :src="imagemProduto(produto.imagem)"
            :alt="produto.nome"
          />

          <div v-else class="imagem-indisponivel">
            Imagem não disponível
          </div>

          <div class="produto-conteudo">
            <span class="produto-categoria">
              {{ produto.categoria }}
            </span>

            <h3>{{ produto.nome }}</h3>

            <p>{{ produto.descricao }}</p>

            <button
              type="button"
              class="botao-interesse-produto"
              @click="irParaContato(produto)"
            >
              Tenho interesse
            </button>
          </div>
        </article>
      </div>
    </section>
  </main>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import API_URL from '../js/api.js'

const BASE_URL = import.meta.env.BASE_URL

function imagemProduto(caminho) {
  if (!caminho) return ''
  if (caminho.startsWith('http')) return caminho

  return `${BASE_URL}${caminho.replace(/^\/+/, '')}`
}

const produtos = ref([])
const carregando = ref(true)
const erro = ref('')

const router = useRouter()

function irParaContato(produto) {
  router.push({
    path: '/contato',
    query: { produto: produto.nome }
  })
}


async function buscarProdutos() {
  carregando.value = true
  erro.value = ''

  try {
    const resposta = await fetch(`${API_URL}/produtos/`)
    if (!resposta.ok) {
      throw new Error('Não foi possível carregar os produtos.')
    }

    const dados = await resposta.json()

    produtos.value = dados.filter(produto => produto.ativo)
  } catch (error) {
    erro.value = 'Não foi possível conectar à API. Verifique se o servidor está funcionando.'
  } finally {
    carregando.value = false
  }
}

onMounted(buscarProdutos)
</script>

<style scoped>
#produtos-intro {
  margin-top: 35px;
  padding: 45px;
  background: linear-gradient(115deg, #09133d, #102b68);
  border-radius: 12px;
  color: white;
}

#produtos-intro .destaque {
  color: #ffbdc6;
  font-size: 0.85rem;
  font-weight: bold;
  letter-spacing: 2px;
}

#produtos-intro h2 {
  color: white;
  font-size: 2.3rem;
  margin-bottom: 12px;
}

#produtos-intro p:last-child {
  max-width: 650px;
  color: #e2e9f8;
}

#catalogo-produtos > h2 {
  margin-bottom: 25px;
}

.grade-produtos {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 24px;
}

.produto-card {
  overflow: hidden;
  background: white;
  border: 1px solid #e0e4eb;
  border-radius: 10px;
  box-shadow: var(--shadow-card);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.produto-card:hover {
  transform: translateY(-5px);
  box-shadow: var(--shadow-hover);
}

.produto-card img,
.imagem-indisponivel {
  width: 100%;
  height: 210px;
  object-fit: contain;
  background: #f5f6f8;
}

.imagem-indisponivel {
  display: flex;
  align-items: center;
  justify-content: center;
  color: #697386;
  font-size: 0.9rem;
}

.produto-conteudo {
  padding: 20px;
}

.produto-categoria {
  color: #d71935;
  font-size: 0.8rem;
  font-weight: bold;
  text-transform: uppercase;
}

.produto-conteudo h3 {
  margin: 10px 0;
  color: #102b68;
}

.produto-conteudo p {
  color: #697386;
  font-size: 0.94rem;
}

.mensagem {
  padding: 25px;
  background: white;
  border: 1px solid #e0e4eb;
  border-radius: 8px;
  color: #697386;
}

.mensagem.erro {
  color: #d71935;
}

.mensagem button {
  display: block;
  margin-top: 15px;
  padding: 10px 18px;
  color: white;
  background: #102b68;
  border: 0;
  border-radius: 6px;
  cursor: pointer;
}

@media (max-width: 900px) {
  .grade-produtos {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 600px) {
  #produtos-intro {
    padding: 28px 22px;
  }

  #produtos-intro h2 {
    font-size: 1.8rem;
  }

  .grade-produtos {
    grid-template-columns: 1fr;
  }
}

.botao-interesse-produto {
  display: inline-block;
  margin-top: 15px;
  padding: 11px 18px;
  border: none;
  border-radius: 6px;
  background: #d71935;
  color: white;
  font-weight: 700;
  cursor: pointer;
}

.botao-interesse-produto:hover {
  background: #ad1028;
}

</style>
