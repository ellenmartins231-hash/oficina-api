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
  gap: 30px;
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

@media (max-width: 900px) {
  .header-container {
    flex-direction: column;
  }

  .main-navigation {
    justify-content: center;
  }
}

@media (max-width: 600px) {
  .main-navigation {
    gap: 15px;
  }
}
</style>
