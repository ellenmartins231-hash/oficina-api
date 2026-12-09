export function inicializarFiltroPecas() {
  const campo = document.querySelector('#filtro-pecas')
  const mensagem = document.querySelector('#mensagem-filtro-pecas')
  const pagina = document.querySelector('.pecas-page')

  if (!campo || !mensagem || !pagina) return () => {}

  function filtrarPecas() {
    const termo = campo.value.trim().toLocaleLowerCase('pt-BR')
    const cards = pagina.querySelectorAll('.peca-card')
    let encontrados = 0

    cards.forEach((card) => {
      const conteudo = card.textContent.toLocaleLowerCase('pt-BR')
      const corresponde = termo === '' || conteudo.includes(termo)

      card.style.display = corresponde ? '' : 'none'

      if (corresponde && termo !== '') encontrados++
    })

    const categorias = pagina.querySelectorAll('.catalogo-intro')

    categorias.forEach((categoria) => {
      const grade = categoria.nextElementSibling

      if (!grade || !grade.classList.contains('pecas-grid')) return

      const possuiResultado = [...grade.querySelectorAll('.peca-card')]
        .some((card) => card.style.display !== 'none')

      categoria.style.display =
        termo === '' || possuiResultado ? '' : 'none'

      grade.style.display =
        termo === '' || possuiResultado ? '' : 'none'
    })

    mensagem.hidden = termo === '' || encontrados > 0
  }

  campo.addEventListener('input', filtrarPecas)

  const observador = new MutationObserver(filtrarPecas)
  observador.observe(pagina, { childList: true, subtree: true })

  return () => {
    campo.removeEventListener('input', filtrarPecas)
    observador.disconnect()
  }
}
