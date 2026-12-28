# Censo de funções — Padaria Sol Nascente (fictício)

Fonte: `funcoes.sql` (inventado para o exemplo).

| Função | Tipo | Papel |
|---|---|---|
| `registrar_venda()` | ato | Grava a venda e os itens |
| `inserir_pagamento()` | ato | Grava o pagamento e calcula o troco pelo valor entregue |
| `registrar_sangria()` | ato | Grava a retirada, exigindo motivo da lista |
| `registrar_contagem_cega()` | ato | Grava a contagem sem revelar o esperado |
| `revelar_contagem()` | leitura | Revela o esperado e a diferença |
| `travar_dia()` | ato | Trava o dia depois da conferência; dia travado não aceita lançamento |
