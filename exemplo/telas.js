// telas.js — Telas da Padaria Sol Nascente (projeto FICTÍCIO de exemplo).
// Arquivo inventado, só para demonstrar o formato do Vivomap: é a fonte
// que o censo de superfícies lê e para onde as evidências do mapa apontam.
// Os botões carregam data-vivomap-id (acelerador opcional da skill, §3.4).

function vendasHTML() {
  return `
    <section id="vendas">
      <h2>Vendas</h2>
      <button data-vivomap-id="acao-registrar-venda">Registrar venda</button>
      <button data-vivomap-id="acao-receber-pagamento">Receber pagamento</button>
      <button data-vivomap-id="acao-sangria">Sangria</button>
    </section>`;
}

function fechamentoHTML() {
  return `
    <section id="fechamento">
      <h2>Fechamento</h2>
      <button data-vivomap-id="acao-contar-cego">Contar cego</button>
      <button data-vivomap-id="acao-revelar-conferir">Revelar e conferir</button>
      <button data-vivomap-id="acao-travar-dia">Travar o dia</button>
    </section>`;
}

// Ligações ação → função: cada ação chama exatamente uma função do banco.
const acoes = {
  'acao-registrar-venda':   () => rpc('registrar_venda'),
  'acao-receber-pagamento': () => rpc('inserir_pagamento'),
  'acao-sangria':           () => rpc('registrar_sangria'),
  'acao-contar-cego':       () => rpc('registrar_contagem_cega'),
  'acao-revelar-conferir':  () => rpc('revelar_contagem'),
  'acao-travar-dia':        () => rpc('travar_dia'),
};
