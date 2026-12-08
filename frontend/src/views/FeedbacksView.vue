

<template>
  <main class="feedbacks-page">
    <section class="feedbacks-banner">
      <span>OSCAR PEÇAS SERVIÇOS</span>
      <h1>O que nossos clientes dizem?</h1>
      <p>Sua opinião é muito importante para melhorarmos nossos serviços.</p>
    </section>

    <section class="feedbacks-conteudo">
      <div class="formulario-area">
        <span class="secao-label">SUA OPINIÃO</span>
        <h2>Deixe sua avaliação</h2>
        <p>Conte como foi sua experiência com a Oscar Peças.</p>

        <form @submit.prevent="enviarFeedback">
          <div class="campo">
            <label for="nome">Seu nome</label>
            <input
              id="nome"
              v-model.trim="form.nome"
              type="text"
              maxlength="100"
              placeholder="Digite seu nome"
              required
            >
          </div>

          <div class="campo">
            <label>Sua avaliação</label>
            <div class="estrelas">
              <button
                v-for="estrela in 5"
                :key="estrela"
                type="button"
                :class="{ selecionada: estrela <= form.nota }"
                @click="form.nota = estrela"
                :aria-label="`${estrela} estrelas`"
              >
                ★
              </button>
            </div>
          </div>

          <div class="campo">
            <label for="comentario">Seu comentário</label>
            <textarea
              id="comentario"
              v-model.trim="form.comentario"
              rows="5"
              maxlength="500"
              placeholder="Escreva sua experiência..."
              required
            ></textarea>
          </div>

          <button class="botao-enviar" type="submit" :disabled="enviando">
            {{ enviando ? 'Enviando...' : 'Enviar avaliação' }}
          </button>

          <p v-if="mensagem" :class="tipoMensagem" role="status">
            {{ mensagem }}
          </p>
        </form>
      </div>

      <div class="lista-area">
        <span class="secao-label">DEPOIMENTOS</span>
        <h2>Avaliações dos clientes</h2>

        <p v-if="carregando">Carregando avaliações...</p>

        <p v-else-if="feedbacks.length === 0">
          Ainda não temos avaliações. Seja o primeiro a compartilhar sua experiência!
        </p>

        <article
          v-for="feedback in feedbacks"
          :key="feedback.id"
          class="feedback-card"
        >
          <div class="estrelas-exibicao">
            {{ '★'.repeat(feedback.nota) }}{{ '☆'.repeat(5 - feedback.nota) }}
          </div>
          <p>{{ feedback.comentario }}</p>
          <strong>{{ feedback.nome }}</strong>
        </article>
      </div>
    </section>
  </main>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import API_URL from '../js/api.js';

const feedbacks = ref([]);
const carregando = ref(true);
const enviando = ref(false);
const mensagem = ref('');
const tipoMensagem = ref('');

const form = ref({
  nome: '',
  nota: 5,
  comentario: ''
});

async function carregarFeedbacks() {
  try {
    const resposta = await fetch(`${API_URL}/feedbacks/`);

    if (!resposta.ok) {
      throw new Error('Não foi possível carregar as avaliações.');
    }

    feedbacks.value = await resposta.json();
  } catch (erro) {
    mensagem.value = 'Não foi possível conectar à API de feedbacks.';
    tipoMensagem.value = 'erro-mensagem';
  } finally {
    carregando.value = false;
  }
}

async function enviarFeedback() {
  if (!form.value.nome || form.value.nome.length < 2) {
    mensagem.value = 'Informe seu nome com pelo menos 2 caracteres.';
    tipoMensagem.value = 'erro-mensagem';
    return;
  }

  if (form.value.nota < 1 || form.value.nota > 5) {
    mensagem.value = 'Selecione uma avaliação em estrelas.';
    tipoMensagem.value = 'erro-mensagem';
    return;
  }

  if (!form.value.comentario || form.value.comentario.length < 5) {
    mensagem.value = 'O comentário precisa ter pelo menos 5 caracteres.';
    tipoMensagem.value = 'erro-mensagem';
    return;
  }

  enviando.value = true;
  mensagem.value = '';

  try {
    const resposta = await fetch(`${API_URL}/feedbacks/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(form.value)
    });

    if (!resposta.ok) {
      throw new Error('Não foi possível enviar a avaliação.');
    }

    mensagem.value = 'Avaliação enviada com sucesso!';
    tipoMensagem.value = 'sucesso-mensagem';

    form.value = {
      nome: '',
      nota: 5,
      comentario: ''
    };

    await carregarFeedbacks();
  } catch (erro) {
    mensagem.value = 'Erro ao enviar. Verifique se a API está funcionando.';
    tipoMensagem.value = 'erro-mensagem';
  } finally {
    enviando.value = false;
  }
}

onMounted(carregarFeedbacks);
</script>

<style scoped>
.feedbacks-page {
  min-height: 70vh;
  background: #f5f6f8;
  color: #202938;
}

.feedbacks-banner {
  padding: 65px 8%;
  color: white;
  background: linear-gradient(115deg, #09133d, #102b68);
}

.feedbacks-banner span,
.secao-label {
  color: #d71935;
  font-size: 0.8rem;
  font-weight: 800;
  letter-spacing: 1.5px;
}

.feedbacks-banner span {
  color: #ff9cab;
}

.feedbacks-banner h1 {
  margin: 12px 0;
  font-size: clamp(2rem, 5vw, 3rem);
}

.feedbacks-banner p {
  color: #e1e7f4;
}

.feedbacks-conteudo {
  max-width: 1150px;
  margin: auto;
  padding: 60px 25px;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 45px;
}

.formulario-area h2,
.lista-area h2 {
  color: #102b68;
  font-size: 1.8rem;
  margin: 12px 0;
}

.formulario-area > p,
.lista-area > p {
  color: #697386;
  line-height: 1.6;
}

.campo {
  margin-top: 20px;
}

.campo label {
  display: block;
  margin-bottom: 8px;
  color: #102b68;
  font-weight: 700;
}

.campo input,
.campo textarea {
  width: 100%;
  padding: 13px;
  border: 1px solid #d5dbe5;
  border-radius: 6px;
  font: inherit;
  box-sizing: border-box;
}

.campo input:focus,
.campo textarea:focus {
  outline: none;
  border-color: #102b68;
}

.campo textarea {
  resize: vertical;
}

.estrelas {
  display: flex;
  gap: 5px;
}

.estrelas button {
  padding: 0;
  border: none;
  background: none;
  color: #cbd0d8;
  font-size: 2rem;
  cursor: pointer;
}

.estrelas button.selecionada,
.estrelas-exibicao {
  color: #e5a000;
}

.botao-enviar {
  width: 100%;
  margin-top: 20px;
  padding: 14px;
  border: none;
  border-radius: 6px;
  background: #d71935;
  color: white;
  font-size: 1rem;
  font-weight: 700;
  cursor: pointer;
}

.botao-enviar:hover {
  background: #ad1028;
}

.botao-enviar:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.feedback-card {
  margin-top: 18px;
  padding: 22px;
  background: white;
  border: 1px solid #e0e4eb;
  border-radius: 8px;
}

.estrelas-exibicao {
  font-size: 1.3rem;
  letter-spacing: 3px;
}

.feedback-card p {
  color: #697386;
  line-height: 1.6;
}

.feedback-card strong {
  color: #102b68;
}

.sucesso-mensagem {
  color: #16723b;
  font-weight: 700;
}

.erro-mensagem {
  color: #d71935;
  font-weight: 700;
}

@media (max-width: 750px) {
  .feedbacks-conteudo {
    grid-template-columns: 1fr;
  }
}
</style>