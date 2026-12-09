<template>
  <main class="contato-page">
    <section class="contato-banner">
      <span>OSCAR PEÇAS SERVIÇOS</span>
      <h1>Entre em contato</h1>
      <p>Tem dúvidas sobre uma peça ou precisa de ajuda? Envie uma mensagem para nossa equipe.</p>
    </section>

    <section class="contato-conteudo">
      <div class="contato-info">
        <span class="secao-label">FALE CONOSCO</span>
        <h2>Como podemos ajudar?</h2>
        <p>
          Preencha o formulário ao lado com seus dados e sua dúvida.
          Nossa equipe poderá ajudar na consulta de peças e aplicações
          para seu Chevrolet.
        </p>
      </div>

      <form id="form-contato" class="form-contato" novalidate>
        <div class="campo">
          <label for="nome">Nome</label>
          <input id="nome" name="nome" type="text" placeholder="Seu nome">
          <small id="erro-nome" class="erro-campo"></small>
        </div>

        <div class="campo">
          <label for="email">E-mail</label>
          <input id="email" name="email" type="email" placeholder="seuemail@exemplo.com">
          <small id="erro-email" class="erro-campo"></small>
        </div>

        <div class="campo">
          <label for="mensagem">Mensagem</label>
          <textarea id="mensagem" name="mensagem" rows="5" placeholder="Como podemos ajudar?"></textarea>
          <small id="erro-mensagem" class="erro-campo"></small>
        </div>

        <button type="submit">Enviar mensagem</button>
        <p id="retorno-formulario" aria-live="polite"></p>
      </form>
    </section>
  </main>
</template>

<script setup>
import { onMounted, onBeforeUnmount } from 'vue';
import { useRoute } from 'vue-router';
import { ativarValidacaoContato } from '../js/validacao.js';

const route = useRoute();

let limparValidacao;

onMounted(() => {
  limparValidacao = ativarValidacaoContato();

  const nomePeca = route.query.peca;
  const nomeProduto = route.query.produto;
  const campoMensagem = document.querySelector('#mensagem');

  if (campoMensagem && nomePeca) {
    campoMensagem.value =
      `Olá! Tenho interesse na peça ${nomePeca}. Gostaria de saber mais informações.`;
  } else if (campoMensagem && nomeProduto) {
    campoMensagem.value =
      `Olá! Tenho interesse no produto ${nomeProduto}. Gostaria de saber mais informações.`;
  }
});

onBeforeUnmount(() => {
  if (limparValidacao) limparValidacao();
});
</script>

<style scoped>
.contato-page {
  background: #f5f6f8;
  color: #202938;
  min-height: 70vh;
}

.contato-banner {
  padding: 65px 8%;
  color: white;
  background: linear-gradient(115deg, #09133d, #102b68);
}

.contato-banner span,
.secao-label {
  color: #ff9cab;
  font-size: 0.8rem;
  font-weight: 800;
  letter-spacing: 1.8px;
}

.contato-banner h1 {
  margin: 12px 0;
  font-size: clamp(2rem, 5vw, 3rem);
}

.contato-banner p {
  max-width: 650px;
  color: #e1e7f4;
  line-height: 1.7;
}

.contato-conteudo {
  max-width: 1100px;
  margin: 0 auto;
  padding: 65px 25px;
  display: grid;
  grid-template-columns: 1fr 1.2fr;
  gap: 50px;
}

.contato-info h2 {
  color: #102b68;
  font-size: 2rem;
  margin: 12px 0;
}

.contato-info p {
  color: #697386;
  line-height: 1.8;
}

.form-contato {
  padding: 30px;
  background: white;
  border: 1px solid #e0e4eb;
  border-radius: 10px;
  box-shadow: 0 5px 18px rgba(9, 19, 61, 0.05);
}

.campo {
  margin-bottom: 20px;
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
  box-shadow: 0 0 0 3px rgba(16, 43, 104, 0.1);
}

.campo textarea {
  resize: vertical;
}

.erro-campo {
  display: block;
  margin-top: 5px;
  color: #d71935;
}

.form-contato button {
  width: 100%;
  padding: 14px;
  color: white;
  background: #d71935;
  border: none;
  border-radius: 6px;
  font-size: 1rem;
  font-weight: 700;
  cursor: pointer;
}

.form-contato button:hover {
  background: #ad1028;
}

.sucesso-formulario {
  margin-top: 15px;
  color: #16723b;
  font-weight: 700;
}

@media (max-width: 750px) {
  .contato-conteudo {
    grid-template-columns: 1fr;
    gap: 25px;
  }

  .form-contato {
    padding: 22px;
  }
}
</style>
