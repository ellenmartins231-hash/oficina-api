export function ativarValidacaoContato() {
  const formulario = document.querySelector('#form-contato');

  if (!formulario) return;

  const nome = formulario.querySelector('#nome');
  const email = formulario.querySelector('#email');
  const mensagem = formulario.querySelector('#mensagem');
  const retorno = formulario.querySelector('#retorno-formulario');

  function validarFormulario(evento) {
    evento.preventDefault();

    let valido = true;

    formulario.querySelectorAll('.erro-campo').forEach((erro) => {
      erro.textContent = '';
    });

    retorno.textContent = '';
    retorno.className = '';

    if (nome.value.trim().length < 3) {
      formulario.querySelector('#erro-nome').textContent =
        'Informe seu nome completo.';
      valido = false;
    }

    const formatoEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!formatoEmail.test(email.value.trim())) {
      formulario.querySelector('#erro-email').textContent =
        'Informe um e-mail válido.';
      valido = false;
    }

    if (mensagem.value.trim().length < 10) {
      formulario.querySelector('#erro-mensagem').textContent =
        'A mensagem precisa ter pelo menos 10 caracteres.';
      valido = false;
    }

    if (valido) {
      retorno.textContent = 'Formulário preenchido corretamente!';
      retorno.className = 'sucesso-formulario';
      formulario.reset();
    }
  }

  formulario.addEventListener('submit', validarFormulario);

  return () => {
    formulario.removeEventListener('submit', validarFormulario);
  };
}
