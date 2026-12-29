// telas.js — Telas do AgentLedger (projeto FICTÍCIO de exemplo).
// Arquivo inventado, só para demonstrar o formato do Vivomap: é a fonte
// que o censo de superfícies lê e para onde as evidências do mapa apontam.
// Os botões carregam data-vivomap-id (acelerador opcional da skill, §3.4).

function chavesHTML() {
  return `
    <section id="chaves">
      <h2>Chaves de API</h2>
      <button data-vivomap-id="acao-criar-chave">Criar chave</button>
      <button data-vivomap-id="acao-revogar-chave">Revogar chave</button>
      <button data-vivomap-id="acao-reenviar-webhook">Reenviar webhook</button>
    </section>`;
}

function execucoesHTML() {
  return `
    <section id="execucoes">
      <h2>Execuções</h2>
      <button data-vivomap-id="acao-iniciar-execucao">Iniciar execução</button>
      <button data-vivomap-id="acao-registrar-uso">Registrar uso</button>
      <button data-vivomap-id="acao-finalizar-execucao">Finalizar execução</button>
    </section>`;
}

// Ligações ação → função: cada ação chama exatamente uma função do banco.
const acoes = {
  'acao-criar-chave':       () => rpc('criar_chave'),
  'acao-revogar-chave':     () => rpc('revogar_chave'),
  'acao-reenviar-webhook':  () => rpc('reenviar_webhook'),
  'acao-iniciar-execucao':  () => rpc('iniciar_execucao'),
  'acao-registrar-uso':     () => rpc('registrar_uso'),
  'acao-finalizar-execucao': () => rpc('finalizar_execucao'),
};
