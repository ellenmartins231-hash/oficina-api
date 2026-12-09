<template>
  <div class="conhecimento-page">

    <!-- BANNER -->
    <section class="conhecimento-banner">
      <div class="banner-conteudo">
        <span>INFORMAÇÃO PARA CUIDAR MELHOR</span>
        <h1>Conheça seu veículo. Cuide melhor dele.</h1>
        <p>
          Aprenda como funcionam os principais sistemas do seu Chevrolet,
          conheça seus componentes e descubra a importância da manutenção preventiva.
        </p>
        <a href="#" @click.prevent="irParaSecao('sistemas')" class="botao-banner">Explorar conteúdos</a>
      </div>
      <div class="banner-detalhe">⚙</div>
    </section>

    <!-- INTRODUÇÃO -->
    <section class="conhecimento-intro">
      <span class="secao-label">CONHECIMENTO AUTOMOTIVO</span>
      <h2>Entender o veículo faz diferença</h2>
      <p>
        Um veículo é formado por diferentes sistemas que trabalham em conjunto.
        Conhecer suas funções ajuda a identificar sinais de desgaste, compreender
        a necessidade de manutenção e tomar decisões mais conscientes.
      </p>
    </section>

    <!-- NAVEGAÇÃO DOS CONTEÚDOS -->
    <section id="sistemas" class="sistemas-section">
      <div class="titulo-secao">
        <span class="secao-label">APRENDA POR CATEGORIA</span>
        <h2>Conheça os sistemas do veículo</h2>
        <p>Selecione um assunto para conhecer seus principais componentes.</p>
      </div>

      <div class="sistemas-grid">
        <a href="#" @click.prevent="irParaSecao('motor')" class="sistema-card">
          <span class="sistema-icon">⚙️</span>
          <h3>Motor</h3>
          <p>Funcionamento, componentes e cuidados.</p>
          <span class="sistema-link">Conhecer conteúdo →</span>
        </a>

        <a href="#" @click.prevent="irParaSecao('freios')" class="sistema-card">
          <span class="sistema-icon">🛞</span>
          <h3>Freios</h3>
          <p>Segurança, frenagem e desgaste.</p>
          <span class="sistema-link">Conhecer conteúdo →</span>
        </a>

        <a href="#" @click.prevent="irParaSecao('suspensao')" class="sistema-card">
          <span class="sistema-icon">🚗</span>
          <h3>Suspensão e direção</h3>
          <p>Estabilidade, conforto e controle.</p>
          <span class="sistema-link">Conhecer conteúdo →</span>
        </a>

        <a href="#" @click.prevent="irParaSecao('arrefecimento')" class="sistema-card">
          <span class="sistema-icon">🌡️</span>
          <h3>Arrefecimento</h3>
          <p>Controle da temperatura do motor.</p>
          <span class="sistema-link">Conhecer conteúdo →</span>
        </a>

        <a href="#" @click.prevent="irParaSecao('eletrico')" class="sistema-card">
          <span class="sistema-icon">🔋</span>
          <h3>Sistema elétrico</h3>
          <p>Bateria, partida e componentes elétricos.</p>
          <span class="sistema-link">Conhecer conteúdo →</span>
        </a>

        <a href="#" @click.prevent="irParaSecao('transmissao')" class="sistema-card">
          <span class="sistema-icon">🔧</span>
          <h3>Transmissão</h3>
          <p>Como a força do motor chega às rodas.</p>
          <span class="sistema-link">Conhecer conteúdo →</span>
        </a>
      </div>
    </section>

    <!-- MOTOR -->
    <section id="motor" class="conteudo-sistema">
      <div class="sistema-cabecalho">
        <span class="numero-categoria">01</span>
        <div>
          <span class="secao-label">SISTEMA PRINCIPAL</span>
          <h2>Motor</h2>
          <p>
            O motor transforma a energia do combustível em energia mecânica,
            produzindo a força necessária para movimentar o veículo.
          </p>
        </div>
      </div>

      <div class="conteudo-colunas">
        <article class="conteudo-bloco">
          <h3>Principais componentes</h3>
          <ul>
            <li><strong>Pistões:</strong> movimentam-se dentro dos cilindros e recebem a força da combustão.</li>
            <li><strong>Bielas:</strong> conectam os pistões ao virabrequim.</li>
            <li><strong>Virabrequim:</strong> transforma o movimento dos pistões em rotação.</li>
            <li><strong>Válvulas:</strong> controlam a entrada de ar e combustível e a saída dos gases.</li>
            <li><strong>Velas:</strong> produzem a centelha que inicia a combustão nos motores que utilizam ignição por centelha.</li>
          </ul>
        </article>

        <article class="conteudo-bloco destaque-bloco">
          <h3>Sinais que merecem atenção</h3>
          <ul>
            <li>Ruídos diferentes durante o funcionamento.</li>
            <li>Perda de potência ou falhas na aceleração.</li>
            <li>Dificuldade para dar partida.</li>
            <li>Fumaça fora do padrão pelo escapamento.</li>
            <li>Consumo de óleo ou combustível acima do habitual.</li>
          </ul>
        </article>
      </div>

      <div class="dica-manutencao">
        <strong>Cuidados importantes:</strong>
        acompanhe o nível e a condição do óleo, respeite as recomendações
        do manual do veículo e fique atento a ruídos, vazamentos e alterações
        no funcionamento do motor.
      </div>
    </section>

    <!-- FREIOS -->
    <section id="freios" class="conteudo-sistema">
      <div class="sistema-cabecalho">
        <span class="numero-categoria">02</span>
        <div>
          <span class="secao-label">SEGURANÇA</span>
          <h2>Sistema de freios</h2>
          <p>
            O sistema de freios reduz a velocidade e permite parar o veículo
            de maneira controlada. Seu funcionamento adequado é essencial
            para a segurança.
          </p>
        </div>
      </div>

      <div class="conteudo-colunas">
        <article class="conteudo-bloco">
          <h3>Principais componentes</h3>
          <ul>
            <li><strong>Pastilhas:</strong> produzem atrito contra os discos para reduzir a velocidade.</li>
            <li><strong>Discos:</strong> giram com as rodas e recebem o atrito das pastilhas.</li>
            <li><strong>Pinças:</strong> posicionam e pressionam as pastilhas contra os discos.</li>
            <li><strong>Tambor e sapatas:</strong> formam um conjunto de frenagem utilizado em determinados veículos.</li>
            <li><strong>Cilindro mestre:</strong> gera pressão hidráulica quando o pedal é acionado.</li>
          </ul>
        </article>

        <article class="conteudo-bloco destaque-bloco">
          <h3>Sinais de desgaste</h3>
          <ul>
            <li>Chiados ou ruídos metálicos ao frear.</li>
            <li>Pedal muito baixo, duro ou com comportamento diferente.</li>
            <li>Vibração durante a frenagem.</li>
            <li>Veículo puxando para um dos lados.</li>
            <li>Aumento da distância necessária para parar.</li>
          </ul>
        </article>
      </div>

      <div class="dica-manutencao alerta">
        <strong>Atenção:</strong>
        alterações na frenagem devem ser avaliadas por um profissional.
        Não adie a verificação de problemas nesse sistema.
      </div>
    </section>

    <!-- SUSPENSÃO E DIREÇÃO -->
    <section id="suspensao" class="conteudo-sistema">
      <div class="sistema-cabecalho">
        <span class="numero-categoria">03</span>
        <div>
          <span class="secao-label">ESTABILIDADE E CONFORTO</span>
          <h2>Suspensão e direção</h2>
          <p>
            Esses sistemas ajudam a manter o contato dos pneus com o solo,
            absorver irregularidades e permitir que o motorista controle
            a trajetória do veículo.
          </p>
        </div>
      </div>

      <div class="conteudo-colunas">
        <article class="conteudo-bloco">
          <h3>Principais componentes</h3>
          <ul>
            <li><strong>Amortecedores:</strong> controlam as oscilações das molas.</li>
            <li><strong>Molas:</strong> absorvem impactos e sustentam o veículo.</li>
            <li><strong>Bandejas:</strong> conectam partes da suspensão à estrutura do veículo.</li>
            <li><strong>Pivôs:</strong> permitem a articulação entre componentes.</li>
            <li><strong>Terminais de direção:</strong> transmitem os movimentos do sistema de direção às rodas.</li>
          </ul>
        </article>

        <article class="conteudo-bloco destaque-bloco">
          <h3>Sinais que merecem atenção</h3>
          <ul>
            <li>Batidas ou estalos ao passar por irregularidades.</li>
            <li>Veículo balançando excessivamente.</li>
            <li>Volante puxando para um dos lados.</li>
            <li>Desgaste irregular dos pneus.</li>
            <li>Dificuldade ou folga ao movimentar o volante.</li>
          </ul>
        </article>
      </div>

      <div class="dica-manutencao">
        <strong>Cuidados importantes:</strong>
        verifique periodicamente as condições dos pneus, faça alinhamento
        e balanceamento quando necessário e procure avaliação ao perceber
        ruídos ou alterações na estabilidade.
      </div>
    </section>

    <!-- ARREFECIMENTO -->
    <section id="arrefecimento" class="conteudo-sistema">
      <div class="sistema-cabecalho">
        <span class="numero-categoria">04</span>
        <div>
          <span class="secao-label">CONTROLE DE TEMPERATURA</span>
          <h2>Sistema de arrefecimento</h2>
          <p>
            O sistema controla a temperatura do motor, retirando o excesso
            de calor e mantendo as condições adequadas de funcionamento.
          </p>
        </div>
      </div>

      <div class="conteudo-colunas">
        <article class="conteudo-bloco">
          <h3>Principais componentes</h3>
          <ul>
            <li><strong>Radiador:</strong> transfere o calor do líquido para o ar.</li>
            <li><strong>Bomba d'água:</strong> promove a circulação do líquido de arrefecimento.</li>
            <li><strong>Válvula termostática:</strong> controla a circulação do líquido conforme a temperatura.</li>
            <li><strong>Ventoinha:</strong> auxilia a passagem de ar pelo radiador.</li>
            <li><strong>Mangueiras:</strong> conduzem o líquido entre os componentes.</li>
          </ul>
        </article>

        <article class="conteudo-bloco destaque-bloco">
          <h3>Sinais de possíveis problemas</h3>
          <ul>
            <li>Temperatura do motor acima do normal.</li>
            <li>Vazamentos de líquido de arrefecimento.</li>
            <li>Queda frequente do nível no reservatório.</li>
            <li>Alerta de temperatura no painel.</li>
            <li>Cheiro diferente ou vapor vindo do compartimento do motor.</li>
          </ul>
        </article>
      </div>

      <div class="dica-manutencao alerta">
        <strong>Importante:</strong>
        nunca abra a tampa do reservatório com o motor quente.
        O sistema pode estar pressurizado e causar queimaduras.
        Utilize o líquido indicado pelo fabricante do veículo.
      </div>
    </section>

    <!-- SISTEMA ELÉTRICO -->
    <section id="eletrico" class="conteudo-sistema">
      <div class="sistema-cabecalho">
        <span class="numero-categoria">05</span>
        <div>
          <span class="secao-label">ENERGIA E FUNCIONAMENTO</span>
          <h2>Sistema elétrico</h2>
          <p>
            O sistema elétrico fornece energia para a partida do motor,
            iluminação, equipamentos e diversos componentes eletrônicos.
          </p>
        </div>
      </div>

      <div class="conteudo-colunas">
        <article class="conteudo-bloco">
          <h3>Principais componentes</h3>
          <ul>
            <li><strong>Bateria:</strong> armazena energia elétrica para alimentar os sistemas do veículo.</li>
            <li><strong>Alternador:</strong> gera energia elétrica com o motor em funcionamento.</li>
            <li><strong>Motor de partida:</strong> realiza o giro inicial do motor.</li>
            <li><strong>Fusíveis:</strong> protegem os circuitos contra sobrecorrentes.</li>
            <li><strong>Relés:</strong> permitem controlar circuitos elétricos.</li>
          </ul>
        </article>

        <article class="conteudo-bloco destaque-bloco">
          <h3>Sinais de possíveis falhas</h3>
          <ul>
            <li>Partida lenta ou ausência de partida.</li>
            <li>Faróis com iluminação fraca ou oscilante.</li>
            <li>Luz de advertência da bateria acesa.</li>
            <li>Equipamentos elétricos funcionando de forma irregular.</li>
            <li>Fusíveis queimando repetidamente.</li>
          </ul>
        </article>
      </div>

      <div class="dica-manutencao">
        <strong>Cuidados importantes:</strong>
        mantenha os terminais da bateria em boas condições e procure
        avaliação quando houver dificuldade na partida ou alertas
        relacionados ao sistema de carregamento.
      </div>
    </section>

    <!-- TRANSMISSÃO -->
    <section id="transmissao" class="conteudo-sistema">
      <div class="sistema-cabecalho">
        <span class="numero-categoria">06</span>
        <div>
          <span class="secao-label">MOVIMENTO DO VEÍCULO</span>
          <h2>Sistema de transmissão</h2>
          <p>
            A transmissão conduz a força produzida pelo motor até as rodas,
            permitindo adaptar a velocidade e o torque às condições de condução.
          </p>
        </div>
      </div>

      <div class="conteudo-colunas">
        <article class="conteudo-bloco">
          <h3>Principais componentes</h3>
          <ul>
            <li><strong>Embreagem:</strong> conecta e desconecta o motor da transmissão nos sistemas que a utilizam.</li>
            <li><strong>Câmbio:</strong> altera as relações de transmissão.</li>
            <li><strong>Platô e disco:</strong> fazem parte do conjunto de embreagem.</li>
            <li><strong>Rolamento:</strong> auxilia no acionamento da embreagem.</li>
            <li><strong>Semieixos:</strong> transmitem torque até as rodas motrizes.</li>
          </ul>
        </article>

        <article class="conteudo-bloco destaque-bloco">
          <h3>Sinais que merecem atenção</h3>
          <ul>
            <li>Dificuldade para engatar as marchas.</li>
            <li>Ruídos durante as trocas de marcha.</li>
            <li>Vibrações incomuns ao acelerar.</li>
            <li>Embreagem patinando ou com acionamento diferente.</li>
            <li>Vazamentos na região da transmissão.</li>
          </ul>
        </article>
      </div>

      <div class="dica-manutencao">
        <strong>Cuidados importantes:</strong>
        respeite as recomendações de manutenção da transmissão e não ignore
        ruídos, trancos ou dificuldades durante as trocas de marcha.
      </div>
    </section>

    <!-- PAINEL -->
    <section id="painel" class="painel-section">
      <div class="titulo-secao">
        <span class="secao-label">FIQUE ATENTO</span>
        <h2>O que significam as luzes do painel?</h2>
        <p>
          As luzes indicadoras ajudam a informar o motorista sobre as
          condições e possíveis falhas dos sistemas do veículo.
        </p>
      </div>

      <div class="alertas-grid">
        <article class="alerta-card">
          <span class="alerta-icone vermelho">!</span>
          <div>
            <h3>Óleo do motor</h3>
            <p>
              Pode indicar baixa pressão do óleo. Pare o veículo em local seguro
              e desligue o motor. Procure assistência antes de continuar.
            </p>
          </div>
        </article>

        <article class="alerta-card">
          <span class="alerta-icone vermelho">🌡</span>
          <div>
            <h3>Temperatura</h3>
            <p>
              Pode indicar superaquecimento. Pare em segurança e aguarde
              o resfriamento. Não abra o reservatório quente.
            </p>
          </div>
        </article>

        <article class="alerta-card">
          <span class="alerta-icone vermelho">🔋</span>
          <div>
            <h3>Bateria</h3>
            <p>
              Pode indicar falha no sistema de carregamento, como alternador
              ou circuito elétrico.
            </p>
          </div>
        </article>

        <article class="alerta-card">
          <span class="alerta-icone amarelo">⚠</span>
          <div>
            <h3>Injeção eletrônica</h3>
            <p>
              Indica que o sistema de gerenciamento do motor identificou
              uma anormalidade que precisa ser verificada.
            </p>
          </div>
        </article>

        <article class="alerta-card">
          <span class="alerta-icone amarelo">ABS</span>
          <div>
            <h3>Sistema ABS</h3>
            <p>
              Pode indicar falha no sistema antitravamento dos freios.
              A frenagem convencional pode continuar disponível, mas
              o sistema precisa de avaliação.
            </p>
          </div>
        </article>

        <article class="alerta-card">
          <span class="alerta-icone amarelo">TP</span>
          <div>
            <h3>Pressão dos pneus</h3>
            <p>
              Nos veículos equipados com monitoramento, pode indicar
              pressão inadequada em um ou mais pneus.
            </p>
          </div>
        </article>
      </div>

      <p class="observacao-painel">
        A representação e o significado dos indicadores podem variar conforme
        o modelo e o ano do veículo. Consulte sempre o manual do proprietário.
      </p>
    </section>

    <!-- MANUTENÇÃO PREVENTIVA -->
    <section class="manutencao-section">
      <div class="titulo-secao">
        <span class="secao-label">CUIDE DO SEU VEÍCULO</span>
        <h2>Hábitos que ajudam na conservação</h2>
        <p>
          A manutenção preventiva contribui para a segurança, a conservação
          dos componentes e a redução de problemas inesperados.
        </p>
      </div>

      <div class="manutencao-grid">
        <article>
          <span>01</span>
          <h3>Confira o óleo</h3>
          <p>Verifique o nível conforme as orientações do manual e utilize o óleo especificado para o veículo.</p>
        </article>

        <article>
          <span>02</span>
          <h3>Observe os pneus</h3>
          <p>Acompanhe a pressão, o estado de conservação e possíveis desgastes irregulares.</p>
        </article>

        <article>
          <span>03</span>
          <h3>Acompanhe os freios</h3>
          <p>Fique atento a ruídos, vibrações e mudanças no comportamento do pedal.</p>
        </article>

        <article>
          <span>04</span>
          <h3>Verifique os fluidos</h3>
          <p>Observe os níveis e possíveis vazamentos, seguindo as recomendações do fabricante.</p>
        </article>

        <article>
          <span>05</span>
          <h3>Respeite as revisões</h3>
          <p>Siga os intervalos de manutenção indicados no manual do proprietário.</p>
        </article>

        <article>
          <span>06</span>
          <h3>Não ignore alertas</h3>
          <p>Investigue luzes de advertência e alterações no funcionamento do veículo.</p>
        </article>
      </div>
    </section>

    <!-- PERGUNTAS FREQUENTES -->
    <section class="duvidas-section">
      <div class="titulo-secao">
        <span class="secao-label">DÚVIDAS FREQUENTES</span>
        <h2>O que você precisa saber</h2>
        <p>Algumas respostas para dúvidas comuns sobre peças e manutenção.</p>
      </div>

      <div class="duvidas-lista">
        <details>
          <summary>Como saber qual peça serve no meu Chevrolet?</summary>
          <p>
            É necessário considerar o modelo, o ano, a motorização e, em alguns
            casos, outras características do veículo. A confirmação deve ser
            feita antes da compra.
          </p>
        </details>

        <details>
          <summary>Quando devo trocar uma peça?</summary>
          <p>
            O momento da substituição depende do tipo de componente, das
            condições de uso, das recomendações do fabricante e da avaliação
            de seu estado de conservação.
          </p>
        </details>

        <details>
          <summary>Qual é a diferença entre manutenção preventiva e corretiva?</summary>
          <p>
            A preventiva é realizada para reduzir a possibilidade de falhas
            e manter o veículo em boas condições. A corretiva acontece quando
            um problema já foi identificado e precisa ser reparado.
          </p>
        </details>

        <details>
          <summary>Posso continuar dirigindo com uma luz de alerta acesa?</summary>
          <p>
            Depende do indicador. Algumas situações exigem parada imediata,
            enquanto outras precisam de avaliação o quanto antes. Consulte
            o manual do veículo e não ignore alertas vermelhos.
          </p>
        </details>

        <details>
          <summary>Por que é importante utilizar a peça correta?</summary>
          <p>
            A aplicação adequada ajuda a garantir o funcionamento esperado,
            o encaixe correto e a segurança dos sistemas do veículo.
          </p>
        </details>

        <details>
          <summary>Onde posso consultar as peças disponíveis?</summary>
          <p>
            Você pode acessar nosso catálogo de peças, selecionar seu veículo
            e entrar em contato com a equipe para consultar aplicação,
            disponibilidade e orçamento.
          </p>
        </details>
      </div>
    </section>

    <!-- CTA FINAL -->
    <section class="conhecimento-final">
      <span>OSCAR PEÇAS SERVIÇOS</span>
      <h2>Precisa de ajuda para encontrar uma peça?</h2>
      <p>
        Informe o modelo e o ano do seu Chevrolet. Nossa equipe pode ajudar
        na consulta da aplicação e da disponibilidade.
      </p>
      <div class="botoes-final">
        <RouterLink to="/pecas" class="botao-principal">Consultar catálogo</RouterLink>
        <RouterLink to="/contato" class="botao-secundario">Falar com a equipe</RouterLink>
      </div>
    </section>

  </div>
</template>

<script setup>
function irParaSecao(id) {
  document.getElementById(id)?.scrollIntoView({
    behavior: 'smooth',
    block: 'start'
  })
}
</script>

<style scoped>
.conhecimento-page {
  color: #202938;
  background: #f5f6f8;
}

.conhecimento-page section {
  scroll-margin-top: 25px;
}

.conhecimento-banner {
  position: relative;
  min-height: 390px;
  padding: 75px 8%;
  overflow: hidden;
  display: flex;
  align-items: center;
  background: linear-gradient(115deg, #09133d, #102b68 70%, #17488a);
  color: #fff;
}

.banner-conteudo {
  position: relative;
  z-index: 1;
  max-width: 750px;
}

.banner-conteudo > span,
.conhecimento-final > span {
  color: #ff9cab;
  font-size: 0.8rem;
  font-weight: 800;
  letter-spacing: 2px;
}

.banner-conteudo h1 {
  max-width: 720px;
  margin: 15px 0;
  font-size: clamp(2.2rem, 5vw, 3.7rem);
  line-height: 1.1;
}

.banner-conteudo p {
  max-width: 620px;
  color: #e1e7f4;
  line-height: 1.8;
}

.banner-detalhe {
  position: absolute;
  right: 9%;
  top: 50%;
  transform: translateY(-50%);
  color: rgba(255,255,255,0.07);
  font-size: clamp(9rem, 22vw, 19rem);
}

.botao-banner {
  display: inline-block;
  margin-top: 18px;
  padding: 13px 23px;
  color: white;
  background: #d71935;
  border-radius: 6px;
  text-decoration: none;
  font-weight: 700;
}

.botao-banner:hover {
  background: #ad1028;
}

.conhecimento-intro,
.titulo-secao {
  max-width: 1100px;
  margin: 0 auto;
}

.conhecimento-intro {
  padding: 65px 25px 25px;
}

.secao-label {
  color: #d71935;
  font-size: 0.76rem;
  font-weight: 800;
  letter-spacing: 1.8px;
}

.conhecimento-intro h2,
.titulo-secao h2 {
  margin: 10px 0;
  color: #102b68;
  font-size: clamp(1.7rem, 3vw, 2.3rem);
}

.conhecimento-intro p,
.titulo-secao > p {
  max-width: 760px;
  color: #697386;
  line-height: 1.8;
}

.sistemas-section,
.painel-section,
.manutencao-section,
.duvidas-section {
  padding: 55px 25px 70px;
}

.sistemas-section,
.manutencao-section {
  background: #fff;
}

.titulo-secao {
  margin-bottom: 30px;
}

.sistemas-grid {
  max-width: 1100px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 20px;
}

.sistema-card {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  min-height: 210px;
  padding: 25px;
  background: #fff;
  border: 1px solid #e0e4eb;
  border-radius: 10px;
  text-decoration: none;
  box-shadow: 0 5px 18px rgba(9,19,61,0.05);
  transition: 0.2s ease;
}

.sistema-card:hover {
  transform: translateY(-4px);
  border-color: #aabce5;
  box-shadow: 0 12px 28px rgba(9,19,61,0.1);
}

.sistema-icon {
  font-size: 2rem;
  margin-bottom: 13px;
}

.sistema-card h3 {
  margin: 0 0 7px;
  color: #102b68;
  font-size: 1.12rem;
}

.sistema-card p {
  margin: 0 0 17px;
  color: #697386;
  font-size: 0.92rem;
  line-height: 1.6;
}

.sistema-link {
  margin-top: auto;
  color: #d71935;
  font-size: 0.9rem;
  font-weight: 700;
}

.conteudo-sistema {
  max-width: 1100px;
  margin: 0 auto;
  padding: 65px 25px;
}

.conteudo-sistema:nth-of-type(even) {
  background: #fff;
}

.sistema-cabecalho {
  display: flex;
  align-items: flex-start;
  gap: 22px;
  margin-bottom: 30px;
}

.numero-categoria {
  flex-shrink: 0;
  width: 58px;
  height: 58px;
  display: grid;
  place-items: center;
  color: white;
  background: #102b68;
  border-radius: 10px;
  font-size: 1.3rem;
  font-weight: 800;
}

.sistema-cabecalho h2 {
  margin: 6px 0 8px;
  color: #102b68;
  font-size: 2rem;
}

.sistema-cabecalho p {
  max-width: 760px;
  margin: 0;
  color: #697386;
  line-height: 1.7;
}

.conteudo-colunas {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 22px;
}

.conteudo-bloco {
  padding: 25px;
  background: #fff;
  border: 1px solid #e0e4eb;
  border-radius: 10px;
}

.conteudo-bloco h3 {
  margin: 0 0 17px;
  color: #102b68;
  font-size: 1.15rem;
}

.conteudo-bloco ul {
  margin: 0;
  padding-left: 20px;
}

.conteudo-bloco li {
  margin-bottom: 12px;
  color: #596273;
  font-size: 0.94rem;
  line-height: 1.65;
}

.conteudo-bloco li:last-child {
  margin-bottom: 0;
}

.conteudo-bloco strong {
  color: #102b68;
}

.destaque-bloco {
  border-top: 4px solid #d71935;
}

.dica-manutencao {
  margin-top: 22px;
  padding: 20px 23px;
  color: #34415a;
  background: #eaf0fc;
  border-left: 5px solid #102b68;
  border-radius: 7px;
  line-height: 1.7;
}

.dica-manutencao strong {
  color: #102b68;
}

.dica-manutencao.alerta {
  background: #fff0f1;
  border-left-color: #d71935;
}

.dica-manutencao.alerta strong {
  color: #b5122b;
}

.alertas-grid {
  max-width: 1100px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 17px;
}

.alerta-card {
  display: flex;
  align-items: flex-start;
  gap: 16px;
  padding: 22px;
  background: #fff;
  border: 1px solid #e0e4eb;
  border-radius: 9px;
}

.alerta-icone {
  flex-shrink: 0;
  width: 46px;
  height: 46px;
  display: grid;
  place-items: center;
  border-radius: 50%;
  font-weight: 800;
}

.alerta-icone.vermelho {
  color: #b5122b;
  background: #ffe6e9;
}

.alerta-icone.amarelo {
  color: #8a5b00;
  background: #fff1c9;
}

.alerta-card h3 {
  margin: 0 0 7px;
  color: #102b68;
  font-size: 1.05rem;
}

.alerta-card p {
  margin: 0;
  color: #697386;
  font-size: 0.91rem;
  line-height: 1.65;
}

.observacao-painel {
  max-width: 1100px;
  margin: 22px auto 0;
  color: #697386;
  font-size: 0.88rem;
  line-height: 1.6;
}

.manutencao-grid {
  max-width: 1100px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 18px;
}

.manutencao-grid article {
  padding: 24px;
  background: #f5f6f8;
  border: 1px solid #e0e4eb;
  border-radius: 9px;
}

.manutencao-grid article > span {
  color: #d71935;
  font-size: 1.5rem;
  font-weight: 800;
}

.manutencao-grid h3 {
  margin: 12px 0 8px;
  color: #102b68;
  font-size: 1.08rem;
}

.manutencao-grid p {
  margin: 0;
  color: #697386;
  font-size: 0.92rem;
  line-height: 1.7;
}

.duvidas-lista {
  max-width: 900px;
  margin: 0 auto;
}

.duvidas-lista details {
  margin-bottom: 12px;
  padding: 19px 22px;
  background: #fff;
  border: 1px solid #e0e4eb;
  border-radius: 8px;
}

.duvidas-lista summary {
  color: #102b68;
  font-weight: 700;
  cursor: pointer;
  line-height: 1.5;
}

.duvidas-lista details[open] {
  border-left: 4px solid #d71935;
}

.duvidas-lista details p {
  margin: 14px 0 0;
  color: #697386;
  line-height: 1.7;
}

.conhecimento-final {
  padding: 65px 25px;
  color: #fff;
  background: linear-gradient(115deg, #09133d, #102b68);
  text-align: center;
}

.conhecimento-final h2 {
  max-width: 750px;
  margin: 12px auto;
  font-size: clamp(1.8rem, 3vw, 2.5rem);
}

.conhecimento-final > p {
  max-width: 650px;
  margin: 0 auto;
  color: #e1e7f4;
  line-height: 1.7;
}

.botoes-final {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 13px;
  margin-top: 25px;
}

.botao-principal,
.botao-secundario {
  display: inline-block;
  padding: 13px 22px;
  border: 2px solid #d71935;
  border-radius: 6px;
  text-decoration: none;
  font-weight: 700;
}

.botao-principal {
  color: #fff;
  background: #d71935;
}

.botao-principal:hover {
  background: #ad1028;
  border-color: #ad1028;
}

.botao-secundario {
  color: #fff;
  background: transparent;
  border-color: rgba(255,255,255,0.6);
}

.botao-secundario:hover {
  color: #102b68;
  background: #fff;
}

@media (max-width: 850px) {
  .sistemas-grid,
  .manutencao-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .conteudo-colunas,
  .alertas-grid {
    grid-template-columns: 1fr;
  }

  .banner-detalhe {
    right: 2%;
    opacity: 0.6;
  }
}

@media (max-width: 550px) {
  .conhecimento-banner {
    min-height: 350px;
    padding: 55px 25px;
  }

  .banner-detalhe {
    right: -35px;
    font-size: 9rem;
  }

  .conhecimento-intro {
    padding: 45px 22px 15px;
  }

  .sistemas-section,
  .painel-section,
  .manutencao-section,
  .duvidas-section {
    padding: 42px 20px;
  }

  .sistemas-grid,
  .manutencao-grid {
    grid-template-columns: 1fr;
  }

  .conteudo-sistema {
    padding: 45px 20px;
  }

  .sistema-cabecalho {
    gap: 14px;
  }

  .numero-categoria {
    width: 45px;
    height: 45px;
    font-size: 1rem;
  }

  .sistema-cabecalho h2 {
    font-size: 1.65rem;
  }

  .conteudo-bloco {
    padding: 20px;
  }

  .alerta-card {
    padding: 17px;
  }

  .botoes-final {
    flex-direction: column;
  }

  .botoes-final a {
    width: 100%;
  }
}
</style>
