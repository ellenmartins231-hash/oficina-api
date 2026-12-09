export function inicializarBotoesInteresse() {
  const pagina = document.querySelector('.pecas-page')

  if (!pagina) return () => {}

  const estilo = document.createElement('style')
  estilo.textContent = `
    .botao-interesse {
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

    .botao-interesse:hover {
      background: #ad1028;
    }
  `
  document.head.appendChild(estilo)

  function adicionarBotoes() {
    pagina.querySelectorAll('.peca-card').forEach((card) => {
      const conteudo = card.querySelector('.peca-conteudo')
      const titulo = card.querySelector('h3')

      if (!conteudo || !titulo || conteudo.querySelector('.botao-interesse')) return

      const botao = document.createElement('button')
      botao.type = 'button'
      botao.className = 'botao-interesse'
      botao.textContent = 'Tenho interesse'

      conteudo.appendChild(botao)
    })
  }

  function abrirContato(evento) {
    const botao = evento.target.closest('.botao-interesse')

    if (!botao) return

    const card = botao.closest('.peca-card')
    const nomePeca = card.querySelector('h3')?.textContent.trim()

    if (nomePeca) {
      window.location.hash = `/contato?peca=${encodeURIComponent(nomePeca)}`
    }
  }

  adicionarBotoes()

  const observador = new MutationObserver(adicionarBotoes)
  observador.observe(pagina, { childList: true, subtree: true })

  pagina.addEventListener('click', abrirContato)

  return () => {
    observador.disconnect()
    pagina.removeEventListener('click', abrirContato)
    estilo.remove()
  }
}
