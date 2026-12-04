<script setup>
import { onMounted, onBeforeUnmount } from 'vue';
import { ativarTema } from './js/tema.js';

let limparTema;

onMounted(() => {
  limparTema = ativarTema();
});

onBeforeUnmount(() => {
  if (limparTema) limparTema();
});
</script>

<template>
  <div class="site-wrapper">
    <header class="site-header">
      <div class="header-container">
        <RouterLink to="/" class="logo">
          <img src="./assets/logo-oscar.png" alt="Oscar Peças Serviços">
        </RouterLink>

        <nav class="main-navigation">
          <RouterLink to="/">Início</RouterLink>
          <RouterLink to="/veiculos">Veículos</RouterLink>
          <RouterLink to="/pecas">Peças</RouterLink>
          <RouterLink to="/produtos">Produtos</RouterLink>
          <RouterLink to="/conhecimento">Conhecimento</RouterLink>
          <RouterLink to="/feedbacks">Feedbacks</RouterLink>
          <RouterLink to="/contato" class="contact-link">Contato</RouterLink>
        </nav>

        <button id="botao-tema" type="button" aria-label="Alternar tema">
          🌙 Modo escuro
        </button>
      </div>
    </header>

    <main class="main-content">
      <RouterView />
    </main>

    <footer class="site-footer">
      <div class="footer-container">
        <p>© {{ new Date().getFullYear() }} Oscar Peças Serviços.</p>
        <p>Qualidade, confiança e cuidado com seu veículo.</p>
      </div>
    </footer>
  </div>
</template>

<style>
.site-wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.site-header {
  background: #102b68;
  padding: 15px 5%;
  border-bottom: 4px solid #d71935;
}

.header-container {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
}

.logo img {
  width: 150px;
  display: block;
}

.main-navigation {
  display: flex;
  align-items: center;
  gap: 22px;
  flex-wrap: wrap;
}

.main-navigation a {
  color: #ffffff;
  text-decoration: none;
  font-weight: 600;
  font-size: 14px;
  transition: color 0.2s;
}

.main-navigation a:hover,
.main-navigation a.router-link-active {
  color: #ff5268;
}

.main-navigation .contact-link {
  background: #d71935;
  padding: 10px 18px;
  border-radius: 5px;
}

.main-navigation .contact-link:hover {
  background: #ffffff;
  color: #d71935;
}

#botao-tema {
  flex-shrink: 0;
  padding: 10px 14px;
  color: #ffffff;
  background: transparent;
  border: 1px solid rgba(255, 255, 255, 0.65);
  border-radius: 6px;
  font-size: 13px;
  font-weight: bold;
  cursor: pointer;
  transition: background 0.2s, transform 0.2s;
}

#botao-tema:hover {
  background: rgba(255, 255, 255, 0.15);
  transform: translateY(-2px);
}

.main-content {
  flex: 1;
}

.site-footer {
  background: #09133d;
  color: #ffffff;
  padding: 25px 5%;
  text-align: center;
}

.footer-container p {
  margin: 5px 0;
}

@media (max-width: 1100px) {
  .header-container {
    flex-direction: column;
  }

  .main-navigation {
    justify-content: center;
  }
}

@media (max-width: 600px) {
  .main-navigation {
    gap: 12px;
  }

  #botao-tema {
    margin-top: 5px;
  }
}
</style>
