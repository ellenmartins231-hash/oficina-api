<template>
  <div class="veiculos-page">

    <!-- BANNER PRINCIPAL -->
    <section id="banner-principal">
      <div class="container">
        <p>OSCAR PEÇAS SERVIÇOS</p>

        <h1>Peças para diferentes modelos Chevrolet</h1>

        <p>
          Encontre seu veículo e consulte as opções de peças.
          Se precisar, entre em contato para tirar suas dúvidas.
        </p>

        <div class="botoes-banner">
          <RouterLink to="/pecas" class="botao">
            Consultar peças
          </RouterLink>

          <RouterLink to="/contato" class="botao botao-secundario">
            Fale conosco
          </RouterLink>
        </div>
      </div>
    </section>

    <!-- CATÁLOGO DE VEÍCULOS -->
    <section id="lista-veiculos" class="container">

      <div class="titulo-secao">
        <h2>Encontre seu veículo</h2>

        <p>
          Selecione o modelo Chevrolet para consultar as peças disponíveis
          e verificar a compatibilidade com seu veículo.
        </p>
      </div>

      <div class="grade-veiculos">

        <!-- ONIX -->
        <article class="card-veiculo">
          <img src="../assets/onix.jpg" alt="Chevrolet Onix">

          <div class="conteudo-card">
            <h3>Chevrolet Onix</h3>
            <p>Consulte peças para o modelo Onix.</p>

            <RouterLink :to="{ path: '/pecas', query: { veiculo: 'onix' }, hash: '#resultado-busca' }">
              Consultar peças
            </RouterLink>
          </div>
        </article>

        <!-- CELTA -->
        <article class="card-veiculo">
          <img src="../assets/celta.jpg" alt="Chevrolet Celta">

          <div class="conteudo-card">
            <h3>Chevrolet Celta</h3>
            <p>Consulte peças para o modelo Celta.</p>

            <RouterLink :to="{ path: '/pecas', query: { veiculo: 'celta' }, hash: '#resultado-busca' }">
              Consultar peças
            </RouterLink>
          </div>
        </article>

        <!-- CORSA -->
        <article class="card-veiculo">
          <img src="../assets/corsa.jpg" alt="Chevrolet Corsa">

          <div class="conteudo-card">
            <h3>Chevrolet Corsa</h3>
            <p>Consulte peças para o modelo Corsa.</p>

            <RouterLink :to="{ path: '/pecas', query: { veiculo: 'corsa' }, hash: '#resultado-busca' }">
              Consultar peças
            </RouterLink>
          </div>
        </article>

        <!-- CLASSIC -->
        <article class="card-veiculo">
          <img src="../assets/classic.jpg" alt="Chevrolet Classic">

          <div class="conteudo-card">
            <h3>Chevrolet Classic</h3>
            <p>Consulte peças para o modelo Classic.</p>

            <RouterLink :to="{ path: '/pecas', query: { veiculo: 'classic' }, hash: '#resultado-busca' }">
              Consultar peças
            </RouterLink>
          </div>
        </article>

        <!-- PRISMA -->
        <article class="card-veiculo">
          <img src="../assets/prisma.jpg" alt="Chevrolet Prisma">

          <div class="conteudo-card">
            <h3>Chevrolet Prisma</h3>
            <p>Consulte peças para o modelo Prisma.</p>

            <RouterLink :to="{ path: '/pecas', query: { veiculo: 'prisma' }, hash: '#resultado-busca' }">
              Consultar peças
            </RouterLink>
          </div>
        </article>

        <!-- ASTRA -->
        <article class="card-veiculo">
          <img src="../assets/astra.jpg" alt="Chevrolet Astra">

          <div class="conteudo-card">
            <h3>Chevrolet Astra</h3>
            <p>Consulte peças para o modelo Astra.</p>

            <RouterLink :to="{ path: '/pecas', query: { veiculo: 'astra' }, hash: '#resultado-busca' }">
              Consultar peças
            </RouterLink>
          </div>
        </article>

        <!-- VECTRA -->
        <article class="card-veiculo">
          <img src="../assets/vectra.jpg" alt="Chevrolet Vectra">

          <div class="conteudo-card">
            <h3>Chevrolet Vectra</h3>
            <p>Consulte peças para o modelo Vectra.</p>

            <RouterLink :to="{ path: '/pecas', query: { veiculo: 'vectra' }, hash: '#resultado-busca' }">
              Consultar peças
            </RouterLink>
          </div>
        </article>

        <!-- CRUZE -->
        <article class="card-veiculo">
          <img src="../assets/cruze.jpg" alt="Chevrolet Cruze">

          <div class="conteudo-card">
            <h3>Chevrolet Cruze</h3>
            <p>Consulte peças para o modelo Cruze.</p>

            <RouterLink :to="{ path: '/pecas', query: { veiculo: 'cruze' }, hash: '#resultado-busca' }">
              Consultar peças
            </RouterLink>
          </div>
        </article>

        <!-- S10 -->
        <article class="card-veiculo">
          <img src="../assets/s10.jpg" alt="Chevrolet S10">

          <div class="conteudo-card">
            <h3>Chevrolet S10</h3>
            <p>Consulte peças para o modelo S10.</p>

            <RouterLink :to="{ path: '/pecas', query: { veiculo: 's10' }, hash: '#resultado-busca' }">
              Consultar peças
            </RouterLink>
          </div>
        </article>

        <!-- MONTANA -->
        <article class="card-veiculo">
          <img src="../assets/montana.jpg" alt="Chevrolet Montana">

          <div class="conteudo-card">
            <h3>Chevrolet Montana</h3>
            <p>Consulte peças para o modelo Montana.</p>

            <RouterLink :to="{ path: '/pecas', query: { veiculo: 'montana' }, hash: '#resultado-busca' }">
              Consultar peças
            </RouterLink>
          </div>
        </article>

        <!-- TRACKER -->
        <article class="card-veiculo">
          <img src="../assets/tracker.jpg" alt="Chevrolet Tracker">

          <div class="conteudo-card">
            <h3>Chevrolet Tracker</h3>
            <p>Consulte peças para o modelo Tracker.</p>

            <RouterLink :to="{ path: '/pecas', query: { veiculo: 'tracker' }, hash: '#resultado-busca' }">
              Consultar peças
            </RouterLink>
          </div>
        </article>

        <!-- SPIN -->
        <article class="card-veiculo">
          <img src="../assets/spin.jpg" alt="Chevrolet Spin">

          <div class="conteudo-card">
            <h3>Chevrolet Spin</h3>
            <p>Consulte peças para o modelo Spin.</p>

            <RouterLink :to="{ path: '/pecas', query: { veiculo: 'spin' }, hash: '#resultado-busca' }">
              Consultar peças
            </RouterLink>
          </div>
        </article>

      </div>
    </section>

    <!-- ORÇAMENTO -->
    <section id="orcamento" class="container">
      <div>
        <h2>Não encontrou seu veículo?</h2>

        <p>
          Entre em contato para consultar informações sobre o modelo
          e as peças de que você precisa.
        </p>

        <RouterLink to="/contato" class="botao">
          Entrar em contato
        </RouterLink>
      </div>
    </section>

  </div>
</template>