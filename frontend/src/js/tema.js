export function ativarTema() {
  const botao = document.querySelector('#botao-tema');

  if (!botao) return;

  const temaSalvo = localStorage.getItem('tema-oscar');

  if (temaSalvo === 'escuro') {
    document.documentElement.classList.add('tema-escuro');
  }

  function atualizarBotao() {
    const escuro = document.documentElement.classList.contains('tema-escuro');

    botao.textContent = escuro ? '☀️ Modo claro' : '🌙 Modo escuro';
    botao.setAttribute('aria-pressed', String(escuro));
  }

  function alternarTema() {
    const escuro = document.documentElement.classList.toggle('tema-escuro');

    localStorage.setItem('tema-oscar', escuro ? 'escuro' : 'claro');
    atualizarBotao();
  }

  botao.addEventListener('click', alternarTema);
  atualizarBotao();

  return () => {
    botao.removeEventListener('click', alternarTema);
  };
}
