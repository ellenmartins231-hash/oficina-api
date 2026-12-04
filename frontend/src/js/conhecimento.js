export function ativarInteracoesConhecimento() {
  const campoBusca = document.querySelector('#busca-conhecimento');
  const cards = document.querySelectorAll('.sistema-card');
  const secoes = document.querySelectorAll('.conteudo-sistema');
  const mensagem = document.querySelector('#filtro-sem-resultados');
  const duvidas = document.querySelectorAll('.duvidas-lista details');

  if (!campoBusca) return;

  function normalizar(texto) {
    return texto
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .toLowerCase();
  }

  function filtrarConteudo() {
    const termo = normalizar(campoBusca.value.trim());
    let encontrados = 0;

    cards.forEach((card) => {
      const corresponde = normalizar(card.textContent).includes(termo);
      card.hidden = !corresponde;
    });

    secoes.forEach((secao) => {
      const corresponde = normalizar(secao.textContent).includes(termo);
      secao.hidden = !corresponde;

      if (corresponde) encontrados++;
    });

    if (mensagem) {
      mensagem.hidden = encontrados > 0;
    }
  }

  campoBusca.addEventListener('input', filtrarConteudo);

  function controlarDuvidas(evento) {
    const detalhe = evento.currentTarget;

    if (detalhe.open) {
      duvidas.forEach((outro) => {
        if (outro !== detalhe) outro.open = false;
      });
    }
  }

  duvidas.forEach((duvida) => {
    duvida.addEventListener('toggle', controlarDuvidas);
  });

  return () => {
    campoBusca.removeEventListener('input', filtrarConteudo);

    duvidas.forEach((duvida) => {
      duvida.removeEventListener('toggle', controlarDuvidas);
    });
  };
}
