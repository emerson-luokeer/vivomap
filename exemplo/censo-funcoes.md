# Censo de funções — Padaria Sol Nascente (fictício)

Fonte: `funcoes.sql` (inventado para o exemplo). O papel de cada função é lido do comentário acima da definição dela.

| Função | Tipo | Efeito | Módulo | Papel |
|---|---|---|---|---|
| `registrar_venda()` | ato | escrita | vendas | Grava a venda e os itens |
| `inserir_pagamento()` | ato | escrita | vendas | Grava o pagamento e calcula o troco pelo valor entregue |
| `registrar_sangria()` | ato | escrita | vendas | Grava a retirada, exigindo motivo da lista |
| `registrar_contagem_cega()` | ato | escrita | fechamento | Grava a contagem sem revelar o esperado |
| `revelar_contagem()` | leitura | leitura | fechamento | Revela o esperado e a diferença |
| `travar_dia()` | ato | escrita | fechamento | Trava o dia depois da conferência; dia travado não aceita lançamento |
