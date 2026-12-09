<template>
  <main class="pecas-page">
    <section class="catalogo-banner">
      <span>CATÁLOGO DE AUTOPEÇAS</span>
      <h1>Conheça as peças do seu Chevrolet</h1>
      <p>
        Descubra como cada componente funciona, qual sua importância
        e como contribui para o desempenho e a segurança do veículo.
      </p>
    </section>

    <section class="filtro-catalogo" aria-label="Pesquisa de peças">
      <label for="filtro-pecas">Encontre uma peça</label>
      <input
        id="filtro-pecas"
        type="search"
        placeholder="Digite o nome de uma peça..."
        autocomplete="off"
      >
      <p id="mensagem-filtro-pecas" class="mensagem-filtro-pecas" aria-live="polite" hidden>
        Nenhuma peça encontrada. Tente outro termo.
      </p>
    </section>

    <section
      v-if="veiculoSelecionado || anoSelecionado"
      id="resultado-busca"
      class="veiculo-selecionado"
    >
      <div>
        <span class="veiculo-selecionado-label">SUA BUSCA</span>
        <p>Veículo selecionado para consulta</p>
        <h2>{{ veiculoSelecionado }} {{ anoSelecionado }}</h2>
        <small>
          A aplicação das peças deve ser confirmada conforme o modelo,
          ano e motorização do veículo.
        </small>
      </div>
    </section>

    <section
      v-if="veiculoSelecionado && anoSelecionado"
      class="resultado-pecas"
    >
      <div class="resultado-pecas-intro">
        <span class="categoria-label">RESULTADO DA CONSULTA</span>
        <h2>Peças compatíveis com seu veículo</h2>
        <p>
          Consulte abaixo as peças que possuem compatibilidade cadastrada
          para {{ veiculoSelecionado }} {{ anoSelecionado }}.
        </p>
      </div>

      <p v-if="carregando" class="mensagem-consulta">
        Consultando peças...
      </p>

      <p v-else-if="erroConsulta" class="mensagem-consulta mensagem-erro">
        {{ erroConsulta }}
      </p>

      <div v-else-if="pecasCompativeis.length" class="pecas-grid">
        <article
          v-for="peca in pecasCompativeis"
          :key="peca.id"
          class="peca-card"
        >
          <div v-if="peca.imagem" class="peca-imagem">
            <img :src="peca.imagem" :alt="peca.nome">
          </div>

          <div class="peca-conteudo">
            <span class="peca-categoria">{{ peca.categoria }}</span>
            <h3>{{ peca.nome }}</h3>
            <p>{{ peca.descricao }}</p>
          </div>
        </article>
      </div>

      <p v-else class="mensagem-consulta">
        Nenhuma peça com compatibilidade cadastrada foi encontrada
        para este veículo e ano.
      </p>
    </section>

    <section class="catalogo-intro">
      <span class="categoria-label">CATEGORIA 01</span>
      <h2>Motor</h2>
      <p>
        O motor é um dos principais sistemas do veículo. Ele transforma
        a energia do combustível em movimento, utilizando diversos
        componentes que trabalham em conjunto.
      </p>
    </section>

    <section class="pecas-grid">
      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/motor/pistoes-aneis.jpg" alt="Pistões e anéis do motor">
        </div>
        <div class="peca-conteudo">
          <h3>Pistões e anéis</h3>
          <p><strong>O que são?</strong> Componentes instalados no interior dos cilindros do motor.</p>
          <p><strong>Função:</strong> Os pistões recebem a força da combustão e transmitem movimento às bielas. Os anéis ajudam a vedar os cilindros e controlar o óleo.</p>
          <p><strong>Importância:</strong> São fundamentais para o funcionamento e a eficiência do motor.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/motor/juntas-retentores.jpg" alt="Junta de motor">
        </div>
        <div class="peca-conteudo">
          <h3>Juntas e retentores</h3>
          <p><strong>O que são?</strong> Elementos de vedação utilizados em diferentes partes do motor.</p>
          <p><strong>Função:</strong> As juntas vedam uniões entre componentes, enquanto os retentores evitam vazamentos ao redor de eixos.</p>
          <p><strong>Importância:</strong> Ajudam a evitar vazamentos de óleo, líquido de arrefecimento e perda de compressão.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/motor/valvulas-guias.jpg" alt="Válvulas do motor">
        </div>
        <div class="peca-conteudo">
          <h3>Válvulas e guias</h3>
          <p><strong>O que são?</strong> Componentes instalados no cabeçote do motor.</p>
          <p><strong>Função:</strong> As válvulas controlam a entrada da mistura de ar e combustível e a saída dos gases. As guias orientam seu movimento.</p>
          <p><strong>Importância:</strong> São essenciais para o funcionamento correto dos ciclos do motor.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/motor/bielas-bronzinas.jpg" alt="Biela de motor">
        </div>
        <div class="peca-conteudo">
          <h3>Bielas e bronzinas</h3>
          <p><strong>O que são?</strong> Componentes que fazem parte do conjunto móvel interno do motor.</p>
          <p><strong>Função:</strong> As bielas conectam os pistões ao virabrequim. As bronzinas reduzem o atrito nas superfícies de contato.</p>
          <p><strong>Importância:</strong> Permitem a transmissão do movimento e ajudam a reduzir o desgaste interno.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/motor/virabrequim-comando.jpg" alt="Virabrequim">
        </div>
        <div class="peca-conteudo">
          <h3>Virabrequim e comando de válvulas</h3>
          <p><strong>O que são?</strong> Eixos responsáveis por movimentos importantes dentro do motor.</p>
          <p><strong>Função:</strong> O virabrequim transforma o movimento dos pistões em rotação. O comando de válvulas controla a abertura e o fechamento das válvulas.</p>
          <p><strong>Importância:</strong> Trabalham em sincronismo para que o motor funcione corretamente.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/motor/cabecote-bloco.jpg" alt="Bloco do motor">
        </div>
        <div class="peca-conteudo">
          <h3>Cabeçote e bloco do motor</h3>
          <p><strong>O que são?</strong> Estruturas principais que formam o conjunto do motor.</p>
          <p><strong>Função:</strong> O bloco abriga os cilindros e parte dos componentes internos. O cabeçote fecha a parte superior dos cilindros e abriga componentes como válvulas.</p>
          <p><strong>Importância:</strong> Sustentam e organizam diversos componentes necessários ao funcionamento do motor.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/motor/correias-tensores.jpg" alt="Correia e tensor do motor">
        </div>
        <div class="peca-conteudo">
          <h3>Correias e tensores</h3>
          <p><strong>O que são?</strong> Componentes utilizados para transmitir movimento e manter o tensionamento adequado.</p>
          <p><strong>Função:</strong> As correias acionam sistemas do motor. Os tensores mantêm a tensão adequada da correia.</p>
          <p><strong>Importância:</strong> O desgaste pode comprometer sistemas importantes. O tipo e o intervalo de manutenção dependem do veículo.</p>
        </div>
      </article>
    </section>



    <section class="catalogo-intro">
      <span class="categoria-label">CATEGORIA 02</span>
      <h2>Alimentação e Injeção</h2>
      <p>
        O sistema de alimentação e injeção é responsável por fornecer
        combustível ao motor na quantidade e pressão adequadas.
        Seus componentes trabalham em conjunto para garantir eficiência,
        desempenho e funcionamento adequado.
      </p>
    </section>

    <section class="pecas-grid">
      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/injecao/bomba-combustivel.jpg" alt="Bomba de combustível">
        </div>
        <div class="peca-conteudo">
          <h3>Bomba de combustível</h3>
          <p><strong>O que é?</strong> Um componente elétrico ou mecânico responsável pelo fornecimento de combustível.</p>
          <p><strong>Função:</strong> Transporta o combustível do tanque até o sistema de alimentação do motor, mantendo a pressão necessária.</p>
          <p><strong>Importância:</strong> Uma bomba com defeito pode provocar dificuldade na partida, falhas e perda de desempenho.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/injecao/bicos-injetores.jpg" alt="Bico injetor de combustível">
        </div>
        <div class="peca-conteudo">
          <h3>Bicos injetores</h3>
          <p><strong>O que são?</strong> Componentes responsáveis pela pulverização do combustível.</p>
          <p><strong>Função:</strong> Controlam a quantidade de combustível enviada ao motor, conforme os comandos do sistema de injeção.</p>
          <p><strong>Importância:</strong> Seu funcionamento adequado contribui para uma combustão eficiente e um bom desempenho.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/injecao/corpo-borboleta.jpg" alt="Corpo de borboleta">
        </div>
        <div class="peca-conteudo">
          <h3>Corpo de borboleta</h3>
          <p><strong>O que é?</strong> Uma peça instalada no sistema de admissão de ar do motor.</p>
          <p><strong>Função:</strong> Controla a quantidade de ar que entra no motor, de acordo com a aceleração solicitada pelo motorista.</p>
          <p><strong>Importância:</strong> Influencia diretamente a resposta do acelerador e o funcionamento do motor.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/injecao/flauta-combustivel.jpg" alt="Flauta de combustível">
        </div>
        <div class="peca-conteudo">
          <h3>Flauta de combustível</h3>
          <p><strong>O que é?</strong> Também conhecida como tubo distribuidor de combustível.</p>
          <p><strong>Função:</strong> Distribui o combustível pressurizado entre os bicos injetores do motor.</p>
          <p><strong>Importância:</strong> Ajuda a manter o fornecimento de combustível organizado e adequado aos injetores.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/injecao/regulador-pressao.png" alt="Ilustração técnica de regulador de pressão">
        </div>
        <div class="peca-conteudo">
          <h3>Regulador de pressão</h3>
          <p><strong>O que é?</strong> Um componente responsável pelo controle da pressão do combustível no sistema.</p>
          <p><strong>Função:</strong> Mantém a pressão dentro dos parâmetros previstos pelo projeto do sistema de alimentação.</p>
          <p><strong>Importância:</strong> A pressão inadequada pode prejudicar a alimentação do motor e seu funcionamento.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/injecao/sensor-nivel.jpg" alt="Sensor de nível de combustível">
        </div>
        <div class="peca-conteudo">
          <h3>Sensor de nível de combustível</h3>
          <p><strong>O que é?</strong> Um dispositivo instalado no conjunto localizado no tanque de combustível.</p>
          <p><strong>Função:</strong> Mede a quantidade de combustível no tanque e envia essa informação ao indicador do painel.</p>
          <p><strong>Importância:</strong> Permite ao motorista acompanhar o nível de combustível e planejar o abastecimento.</p>
        </div>
      </article>
    </section>


    <!-- CATEGORIA 03 - IGNIÇÃO -->
    <section class="catalogo-intro">
      <span class="categoria-label">CATEGORIA 03</span>
      <h2>Ignição</h2>
      <p>
        O sistema de ignição é responsável por gerar a centelha que inicia
        a combustão nos motores a gasolina e etanol. Seus componentes
        trabalham em conjunto para garantir o funcionamento do motor.
      </p>
    </section>

    <section class="pecas-grid">
      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/ignicao/velas-ignicao.jpg" alt="Velas de ignição">
        </div>
        <div class="peca-conteudo">
          <h3>Velas de ignição</h3>
          <p>Produzem a centelha elétrica responsável por iniciar a combustão da mistura de ar e combustível dentro dos cilindros.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/ignicao/bobina-ignicao.jpg" alt="Bobina de ignição">
        </div>
        <div class="peca-conteudo">
          <h3>Bobina de ignição</h3>
          <p>Transforma a baixa tensão da bateria em uma tensão elevada, necessária para produzir a centelha nas velas.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/ignicao/cabos-vela.jpg" alt="Cabos de vela">
        </div>
        <div class="peca-conteudo">
          <h3>Cabos de vela</h3>
          <p>Conduzem a alta tensão da bobina até as velas de ignição, nos sistemas que utilizam esse tipo de conexão.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/ignicao/modulo-ignicao.jpg" alt="Módulo de ignição">
        </div>
        <div class="peca-conteudo">
          <h3>Módulo de ignição</h3>
          <p>Controla ou auxilia o acionamento do sistema de ignição, conforme a arquitetura eletrônica do veículo.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/ignicao/sensor-rotacao.png" alt="Sensor de rotação">
        </div>
        <div class="peca-conteudo">
          <h3>Sensor de rotação</h3>
          <p>Informa à central eletrônica a velocidade e a posição de rotação do motor, ajudando a sincronizar a injeção e a ignição.</p>
        </div>
      </article>
    </section>


    <!-- CATEGORIA 04 - ARREFECIMENTO -->
    <section class="catalogo-intro">
      <span class="categoria-label">CATEGORIA 04</span>
      <h2>Arrefecimento</h2>
      <p>
        O sistema de arrefecimento controla a temperatura de funcionamento
        do motor. Seus componentes ajudam a dissipar o calor e evitam o
        superaquecimento durante o funcionamento do veículo.
      </p>
    </section>

    <section class="pecas-grid">
      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/arrefecimento/radiador.jpg" alt="Radiador automotivo">
        </div>
        <div class="peca-conteudo">
          <h3>Radiador</h3>
          <p>Resfria o líquido que circula pelo motor, transferindo o calor para o ar que passa por suas aletas.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/arrefecimento/bomba-dagua.jpg" alt="Bomba d'água automotiva">
        </div>
        <div class="peca-conteudo">
          <h3>Bomba d'água</h3>
          <p>Faz o líquido de arrefecimento circular pelo motor e pelo radiador, ajudando a manter a temperatura adequada.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/arrefecimento/valvula-termostatica.jpg" alt="Válvula termostática">
        </div>
        <div class="peca-conteudo">
          <h3>Válvula termostática</h3>
          <p>Controla a passagem do líquido para o radiador conforme a temperatura do motor, ajudando a atingir e manter a temperatura ideal.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/arrefecimento/ventoinha.jpg" alt="Ventoinha do sistema de arrefecimento">
        </div>
        <div class="peca-conteudo">
          <h3>Ventoinha</h3>
          <p>Auxilia a passagem de ar pelo radiador, principalmente quando o veículo está parado ou em baixa velocidade.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/arrefecimento/reservatorio-expansao.jpg" alt="Reservatório de expansão">
        </div>
        <div class="peca-conteudo">
          <h3>Reservatório de expansão</h3>
          <p>Armazena o excesso de líquido de arrefecimento e permite compensar as variações de volume causadas pela temperatura.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/arrefecimento/mangueiras.jpg" alt="Mangueiras do sistema de arrefecimento">
        </div>
        <div class="peca-conteudo">
          <h3>Mangueiras</h3>
          <p>Conduzem o líquido de arrefecimento entre o motor, o radiador e os demais componentes do sistema.</p>
        </div>
      </article>
    </section>


    <!-- CATEGORIA 05 - TRANSMISSÃO -->
    <section class="catalogo-intro">
      <span class="categoria-label">CATEGORIA 05</span>
      <h2>Transmissão</h2>
      <p>
        O sistema de transmissão é responsável por levar a força gerada pelo
        motor até as rodas. Seus componentes permitem controlar a transferência
        de torque e adaptar a velocidade do veículo às condições de condução.
      </p>
    </section>

    <section class="pecas-grid">
      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/transmissao/kit-embreagem.jpg" alt="Kit de embreagem">
        </div>
        <div class="peca-conteudo">
          <h3>Kit de embreagem</h3>
          <p>Reúne componentes responsáveis por conectar e desconectar o motor da transmissão, permitindo trocas de marcha e saídas suaves.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/transmissao/disco-embreagem.jpg" alt="Disco de embreagem">
        </div>
        <div class="peca-conteudo">
          <h3>Disco de embreagem</h3>
          <p>Faz a ligação por atrito entre o motor e a transmissão quando a embreagem está acoplada, transmitindo o torque.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/transmissao/plato.jpg" alt="Platô de embreagem">
        </div>
        <div class="peca-conteudo">
          <h3>Platô de embreagem</h3>
          <p>Aplica pressão sobre o disco de embreagem para manter a transmissão de força entre o motor e o câmbio.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/transmissao/rolamento-embreagem.jpg" alt="Rolamento de embreagem">
        </div>
        <div class="peca-conteudo">
          <h3>Rolamento de embreagem</h3>
          <p>Transmite o movimento do sistema de acionamento ao conjunto da embreagem, permitindo o desacoplamento do motor.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/transmissao/cambio.jpg" alt="Câmbio manual">
        </div>
        <div class="peca-conteudo">
          <h3>Câmbio</h3>
          <p>Altera as relações de transmissão para adequar torque e velocidade às diferentes situações de condução.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/transmissao/semieixo.jpg" alt="Semieixo e junta homocinética">
        </div>
        <div class="peca-conteudo">
          <h3>Semieixo</h3>
          <p>Transmite o torque do diferencial até as rodas motrizes. Em muitos veículos, utiliza juntas homocinéticas para acompanhar os movimentos da suspensão e da direção.</p>
        </div>
      </article>
    </section>

    
    <!-- CATEGORIA 06 — FREIOS -->
    <section class="catalogo-intro">
      <h2>Sistema de freios</h2>
      <p>
        Conheça os principais componentes responsáveis por reduzir a velocidade
        e garantir a segurança durante a frenagem do veículo.
      </p>
    </section>

    <section class="pecas-grid">
      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/freios/disco-freio.jpg" alt="Disco de freio">
        </div>
        <div class="peca-conteudo">
          <h3>Disco de freio</h3>
          <p>Componente que gira junto com a roda e recebe o atrito das pastilhas para reduzir a velocidade do veículo.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/freios/pastilhas-freio.jpg" alt="Pastilhas de freio">
        </div>
        <div class="peca-conteudo">
          <h3>Pastilhas de freio</h3>
          <p>Peças com material de atrito que pressionam o disco durante a frenagem.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/freios/pinca-freio.jpg" alt="Pinça de freio">
        </div>
        <div class="peca-conteudo">
          <h3>Pinça de freio</h3>
          <p>Abriga os pistões e mantém as pastilhas posicionadas, pressionando-as contra o disco.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/freios/tambor-freio.jpg" alt="Tambor de freio">
        </div>
        <div class="peca-conteudo">
          <h3>Tambor de freio</h3>
          <p>Componente que gira com a roda e recebe o atrito das sapatas em sistemas de freio a tambor.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/freios/sapatas-freio.jpg" alt="Sapatas de freio">
        </div>
        <div class="peca-conteudo">
          <h3>Sapatas de freio</h3>
          <p>Peças que pressionam a parte interna do tambor, gerando atrito para diminuir a rotação da roda.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/freios/cilindro-mestre.jpg" alt="Cilindro mestre de freio">
        </div>
        <div class="peca-conteudo">
          <h3>Cilindro mestre</h3>
          <p>Transforma a força aplicada no pedal em pressão hidráulica, que é transmitida pelo sistema de freios.</p>
        </div>
      </article>
    </section>


    <!-- CATEGORIA 07 — SUSPENSÃO E DIREÇÃO -->
    <section class="catalogo-intro">
      <span class="categoria-numero">CATEGORIA 07</span>
      <h2>Suspensão e direção</h2>
      <p>
        Conheça os principais componentes que ajudam a manter a estabilidade,
        o conforto e o controle do veículo durante a condução.
      </p>
    </section>

    <section class="pecas-grid">
      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/suspensao/amortecedor.jpg" alt="Amortecedor">
        </div>
        <div class="peca-conteudo">
          <h3>Amortecedor</h3>
          <p>Controla as oscilações das molas e ajuda a manter os pneus em contato com o solo, contribuindo para a estabilidade do veículo.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/suspensao/mola.jpg" alt="Mola de suspensão">
        </div>
        <div class="peca-conteudo">
          <h3>Mola</h3>
          <p>Absorve impactos e irregularidades do solo, além de sustentar o peso do veículo.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/suspensao/bandeja.jpg" alt="Bandeja de suspensão">
        </div>
        <div class="peca-conteudo">
          <h3>Bandeja de suspensão</h3>
          <p>Conecta o conjunto da roda à estrutura do veículo e orienta os movimentos da suspensão.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/suspensao/pivo.jpg" alt="Pivô de suspensão">
        </div>
        <div class="peca-conteudo">
          <h3>Pivô</h3>
          <p>Articulação que conecta componentes da suspensão à manga de eixo, permitindo os movimentos da direção e da suspensão.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/suspensao/terminal-direcao.jpg" alt="Terminal de direção">
        </div>
        <div class="peca-conteudo">
          <h3>Terminal de direção</h3>
          <p>Transmite o movimento do sistema de direção para as rodas, permitindo mudar a trajetória do veículo.</p>
        </div>
      </article>

      <article class="peca-card">
        <div class="peca-imagem">
          <img src="../assets/pecas/suspensao/barra-estabilizadora.jpg" alt="Barra estabilizadora">
        </div>
        <div class="peca-conteudo">
          <h3>Barra estabilizadora</h3>
          <p>Ajuda a reduzir a inclinação da carroceria nas curvas, conectando os lados da suspensão.</p>
        </div>
      </article>
    </section>


<!-- CATEGORIA 08 — SISTEMA ELÉTRICO -->
<section class="catalogo-intro">
  <span class="categoria-numero">CATEGORIA 08</span>
  <h2>Sistema elétrico</h2>
  <p>
    O sistema elétrico é responsável pela alimentação dos componentes
    eletrônicos e pelo funcionamento da partida e do carregamento da bateria.
    Confira algumas de suas principais peças.
  </p>
</section>

<section class="pecas-grid">
  <article class="peca-card">
    <div class="peca-imagem">
      <img src="../assets/pecas/eletrica/alternador.jpg" alt="Alternador automotivo">
    </div>
    <div class="peca-conteudo">
      <h3>Alternador</h3>
      <p>Transforma a energia mecânica do motor em energia elétrica, mantendo a bateria carregada enquanto o veículo está ligado.</p>
    </div>
  </article>

  <article class="peca-card">
    <div class="peca-imagem">
      <img src="../assets/pecas/eletrica/motor-partida.jpg" alt="Motor de partida automotivo">
    </div>
    <div class="peca-conteudo">
      <h3>Motor de partida</h3>
      <p>Utiliza a energia da bateria para girar o motor e iniciar seu funcionamento.</p>
    </div>
  </article>

  <article class="peca-card">
    <div class="peca-imagem">
      <img src="../assets/pecas/eletrica/bateria.jpg" alt="Bateria automotiva">
    </div>
    <div class="peca-conteudo">
      <h3>Bateria</h3>
      <p>Armazena energia elétrica e fornece alimentação para a partida e outros sistemas do veículo.</p>
    </div>
  </article>

  <article class="peca-card">
    <div class="peca-imagem">
      <img src="../assets/pecas/eletrica/fusiveis.jpg" alt="Fusíveis automotivos">
    </div>
    <div class="peca-conteudo">
      <h3>Fusíveis</h3>
      <p>Protegem os circuitos elétricos, interrompendo a passagem de corrente quando ocorre uma sobrecarga.</p>
    </div>
  </article>

  <article class="peca-card">
    <div class="peca-imagem">
      <img src="../assets/pecas/eletrica/rele.jpg" alt="Relé automotivo">
    </div>
    <div class="peca-conteudo">
      <h3>Relé automotivo</h3>
      <p>Funciona como um interruptor elétrico, permitindo controlar circuitos de maior corrente.</p>
    </div>
  </article>

  <article class="peca-card">
    <div class="peca-imagem">
      <img src="../assets/pecas/eletrica/regulador-voltagem.jpg" alt="Regulador de voltagem do alternador">
    </div>
    <div class="peca-conteudo">
      <h3>Regulador de voltagem</h3>
      <p>Controla a tensão produzida pelo alternador, ajudando a manter o sistema de carregamento dentro dos níveis adequados.</p>
    </div>
  </article>
</section>

<section class="conhecimento-section">
      <div class="conhecimento-intro">
        <span class="categoria-label">APRENDA MAIS</span>
        <h2>Conhecimento automotivo</h2>
        <p>
          Entenda melhor como funciona o motor do seu veículo e conheça
          alguns cuidados importantes para sua conservação.
        </p>
      </div>

      <div class="conhecimento-grid">
        <article class="conhecimento-card">
          <div class="conhecimento-icon">⚙️</div>
          <span class="conhecimento-tag">FUNCIONAMENTO</span>
          <h3>Como funciona um motor de combustão?</h3>
          <p>
            Conheça as etapas de admissão, compressão, combustão e escape,
            que permitem transformar a energia do combustível em movimento.
          </p>
          <a href="https://www.youtube.com/results?search_query=como+funciona+motor+de+combustao+interna"
             target="_blank" rel="noopener noreferrer">
            Assistir aos vídeos →
          </a>
        </article>

        <article class="conhecimento-card">
          <div class="conhecimento-icon">🔧</div>
          <span class="conhecimento-tag">MANUTENÇÃO</span>
          <h3>Correia dentada e correia de acessórios</h3>
          <p>
            Entenda a diferença entre esses componentes, suas funções
            e por que a manutenção preventiva é tão importante.
          </p>
          <a href="https://www.youtube.com/results?search_query=diferenca+correia+dentada+e+correia+de+acessorios"
             target="_blank" rel="noopener noreferrer">
            Assistir aos vídeos →
          </a>
        </article>

        <article class="conhecimento-card">
          <div class="conhecimento-icon">🛠️</div>
          <span class="conhecimento-tag">DIAGNÓSTICO</span>
          <h3>O que acontece quando o motor perde compressão?</h3>
          <p>
            Descubra como a perda de compressão pode afetar o desempenho
            do veículo e quais componentes podem estar envolvidos.
          </p>
          <a href="https://www.youtube.com/results?search_query=perda+de+compressao+do+motor+causas"
             target="_blank" rel="noopener noreferrer">
            Assistir aos vídeos →
          </a>
        </article>
      </div>
    </section>

    <section class="catalogo-aviso">
      <h2>Precisa encontrar uma peça?</h2>
      <p>
        A identificação correta depende do modelo, ano e motorização
        do veículo. Consulte nossa equipe para verificar a aplicação.
      </p>
      <RouterLink to="/contato" class="botao-contato">
        Falar com a equipe
      </RouterLink>
    </section>
  </main>
</template>

<script setup>
import { computed, ref, watch, onMounted, onBeforeUnmount } from 'vue'
import { useRoute } from 'vue-router'
import API_URL from '../js/api.js'
import { inicializarFiltroPecas } from '../js/filtro.js'
import { inicializarBotoesInteresse } from '../js/interesse.js'

const route = useRoute()

let removerFiltroPecas

let removerBotoesInteresse

onMounted(() => {
  removerFiltroPecas = inicializarFiltroPecas()
  removerBotoesInteresse = inicializarBotoesInteresse()
})

onBeforeUnmount(() => {
  removerFiltroPecas?.()
  removerBotoesInteresse?.()
})

const nomesVeiculos = {
  onix: 'Onix',
  celta: 'Celta',
  corsa: 'Corsa',
  classic: 'Classic',
  prisma: 'Prisma',
  astra: 'Astra',
  vectra: 'Vectra',
  cruze: 'Cruze',
  s10: 'S10',
  montana: 'Montana',
  tracker: 'Tracker',
  spin: 'Spin'
}

const veiculoSelecionado = computed(() => {
  const modelo = String(route.query.veiculo || '').toLowerCase()
  return nomesVeiculos[modelo] || modelo
})

const anoSelecionado = computed(() => String(route.query.ano || ''))

const pecasCompativeis = ref([])
const carregando = ref(false)
const erroConsulta = ref('')

async function buscarPecasCompativeis() {
  if (!veiculoSelecionado.value || !anoSelecionado.value) {
    pecasCompativeis.value = []
    erroConsulta.value = ''
    return
  }

  carregando.value = true
  erroConsulta.value = ''

  try {
    const parametros = new URLSearchParams({
      modelo: veiculoSelecionado.value,
      ano: anoSelecionado.value
    })

    const resposta = await fetch(
      `${API_URL}/pecas/?${parametros.toString()}`
    )

    if (!resposta.ok) {
      throw new Error('Não foi possível consultar as peças.')
    }

    pecasCompativeis.value = await resposta.json()
  } catch (erro) {
    pecasCompativeis.value = []
    erroConsulta.value =
      'Não foi possível conectar ao catálogo de peças. Tente novamente.'
    console.error(erro)
  } finally {
    carregando.value = false
  }
}

watch(
  () => [route.query.veiculo, route.query.ano],
  buscarPecasCompativeis,
  { immediate: true }
)
</script>

<style scoped>
.filtro-catalogo {
  max-width: 1050px;
  margin: 35px auto;
  padding: 0 25px;
}

.filtro-catalogo label {
  display: block;
  margin-bottom: 10px;
  color: #102b68;
  font-size: 1.15rem;
  font-weight: 700;
}

.filtro-catalogo input {
  width: 100%;
  padding: 14px 16px;
  border: 1px solid #cbd2df;
  border-radius: 7px;
  font: inherit;
  outline-color: #102b68;
}

.mensagem-filtro-pecas {
  margin-top: 12px;
  color: #d71935;
  font-weight: 600;
}

.pecas-page {
  color: #102b68;
}

.catalogo-banner {
  background: linear-gradient(120deg, #09133d, #102b68);
  color: white;
  padding: 75px 8%;
}

.catalogo-banner span,
.categoria-label {
  color: #d71935;
  font-weight: 800;
  letter-spacing: 2px;
  font-size: 0.8rem;
}

.catalogo-banner h1 {
  max-width: 700px;
  font-size: clamp(2rem, 5vw, 3.3rem);
  margin: 15px 0;
}

.catalogo-banner p {
  max-width: 650px;
  line-height: 1.7;
  color: #e1e6f2;
}

.veiculo-selecionado {
  max-width: 1050px;
  margin: 35px auto 0;
  padding: 0 25px;
}

.veiculo-selecionado > div {
  padding: 25px 30px;
  background: #f5f6f8;
  border-left: 5px solid #d71935;
  border-radius: 8px;
}

.veiculo-selecionado-label {
  color: #d71935;
  font-size: 0.75rem;
  font-weight: 800;
  letter-spacing: 1.5px;
}

.veiculo-selecionado p {
  margin: 8px 0 4px;
  color: #555;
}

.veiculo-selecionado h2 {
  margin: 0 0 8px;
  color: #102b68;
  font-size: 1.6rem;
}

.veiculo-selecionado small {
  color: #666;
  line-height: 1.5;
}

.resultado-pecas {
  max-width: 1100px;
  margin: 45px auto 60px;
  padding: 0 25px;
}

.resultado-pecas-intro {
  margin-bottom: 25px;
}

.resultado-pecas-intro h2 {
  color: #102b68;
  font-size: 2rem;
  margin: 10px 0;
}

.resultado-pecas-intro p {
  color: #555;
  line-height: 1.7;
}

.mensagem-consulta {
  padding: 22px;
  background: #f5f6f8;
  border-radius: 8px;
  color: #555;
  line-height: 1.6;
}

.mensagem-erro {
  border-left: 5px solid #d71935;
}

.peca-categoria {
  display: inline-block;
  margin-bottom: 10px;
  color: #d71935;
  font-size: 0.75rem;
  font-weight: 800;
  text-transform: uppercase;
}

.catalogo-intro {
  max-width: 1100px;
  margin: 60px auto 35px;
  padding: 0 25px;
}

.catalogo-intro h2 {
  font-size: 2.3rem;
  margin: 10px 0;
}

.catalogo-intro p {
  max-width: 750px;
  color: #555;
  line-height: 1.7;
}

.pecas-grid {
  max-width: 1100px;
  margin: 0 auto 70px;
  padding: 0 25px;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 25px;
}

.peca-card {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  border: 1px solid #e5e8ef;
  box-shadow: 0 5px 18px rgba(9, 19, 61, 0.07);
  transition: transform 0.2s, box-shadow 0.2s;
}

.peca-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 25px rgba(9, 19, 61, 0.13);
}

.peca-imagem {
  height: 190px;
  background: #f0f2f6;
  display: flex;
  justify-content: center;
  align-items: center;
  color: #7a8499;
  font-size: 0.9rem;
}

.peca-imagem img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  padding: 15px;
}

.peca-conteudo {
  padding: 22px;
}

.peca-conteudo h3 {
  color: #102b68;
  font-size: 1.15rem;
  margin-bottom: 15px;
}

.peca-conteudo p {
  color: #555;
  font-size: 0.9rem;
  line-height: 1.6;
  margin-bottom: 12px;
}

.peca-conteudo strong {
  color: #102b68;
}

.catalogo-aviso {
  background: #f5f6f8;
  text-align: center;
  padding: 55px 25px;
}

.catalogo-aviso h2 {
  margin-bottom: 12px;
}

.catalogo-aviso p {
  max-width: 650px;
  margin: 0 auto 25px;
  color: #555;
  line-height: 1.6;
}

.botao-contato {
  display: inline-block;
  background: #d71935;
  color: white;
  padding: 13px 25px;
  border-radius: 6px;
  text-decoration: none;
  font-weight: 700;
}

.botao-contato:hover {
  background: #b8122a;
}


.conhecimento-section {
  padding: 65px 25px;
  background: #fff;
}

.conhecimento-intro {
  max-width: 1100px;
  margin: 0 auto 35px;
}

.conhecimento-intro h2 {
  font-size: 2rem;
  margin: 10px 0;
}

.conhecimento-intro p {
  max-width: 700px;
  color: #555;
  line-height: 1.7;
}

.conhecimento-grid {
  max-width: 1100px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 25px;
}

.conhecimento-card {
  padding: 28px;
  border: 1px solid #e5e8ef;
  border-radius: 12px;
  box-shadow: 0 5px 18px rgba(9, 19, 61, 0.06);
}

.conhecimento-icon {
  font-size: 2rem;
  margin-bottom: 18px;
}

.conhecimento-tag {
  color: #d71935;
  font-size: 0.72rem;
  font-weight: 800;
  letter-spacing: 1.5px;
}

.conhecimento-card h3 {
  margin: 12px 0;
  color: #102b68;
  font-size: 1.15rem;
}

.conhecimento-card p {
  color: #555;
  line-height: 1.7;
  font-size: 0.9rem;
  margin-bottom: 20px;
}

.conhecimento-card a {
  color: #d71935;
  font-weight: 700;
  text-decoration: none;
}

.conhecimento-card a:hover {
  text-decoration: underline;
}

@media (max-width: 850px) {
  .conhecimento-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 550px) {
  .conhecimento-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 850px) {
  .pecas-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 550px) {
  .catalogo-banner {
    padding: 55px 25px;
  }

  .pecas-grid {
    grid-template-columns: 1fr;
  }
}
</style>