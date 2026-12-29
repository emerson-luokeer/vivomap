# Censo de decisões — AgentLedger (fictício)

Fonte: `docs/decisoes.md` (inventado para o exemplo). Resumo de uma linha por decisão — o detalhe mora no documento.

| id | Decisão | Estado | Módulo | Resumo |
|---|---|---|---|---|
| `dec-execucao-so-com-chave-ativa` | D1 — Uma execução só começa com uma chave de API ativa | vigente | chaves | Execução só começa com chave existente e não revogada; iniciar com chave revogada é recusado |
| `dec-uso-debita-orcamento-da-chave` | D2 — Cada execução debita seus tokens do orçamento da própria chave | vigente | execucoes | Os tokens da execução são debitados do orçamento mensal da própria chave ao finalizar |
| `dec-revogacao-dispara-webhook` | D3 — Revogar uma chave dispara o webhook key.revoked | vigente | chaves | Revogar vale na hora para execuções novas e dispara o webhook key.revoked para o endpoint do workspace |
| `dec-alerta-80-orcamento` | D4 — A equipe é alertada quando uma chave cruza 80% do orçamento mensal | decidida-nao-construida | cobranca | Ao cruzar 80% do orçamento mensal de uma chave, o workspace recebe um alerta |
