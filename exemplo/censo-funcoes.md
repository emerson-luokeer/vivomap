# Censo de funções — AgentLedger (fictício)

Fonte: `funcoes.sql` (inventado para o exemplo). O papel de cada função é lido do comentário acima da definição dela.

| id | Função | Tipo | Efeito | Módulo | Papel |
|---|---|---|---|---|---|
| `fn-criar-chave` | `criar_chave()` | ato | escrita | chaves | Cria uma chave de API para o workspace |
| `fn-revogar-chave` | `revogar_chave()` | ato | escrita | chaves | Revoga a chave e dispara o webhook key.revoked |
| `fn-reenviar-webhook` | `reenviar_webhook()` | ato | escrita | chaves | Reenvia um webhook que falhou na entrega |
| `fn-iniciar-execucao` | `iniciar_execucao()` | ato | escrita | execucoes | Inicia a execução; recusa se a chave estiver revogada |
| `fn-registrar-uso` | `registrar_uso()` | ato | escrita | execucoes | Registra os tokens da execução e debita do orçamento da chave |
| `fn-finalizar-execucao` | `finalizar_execucao()` | ato | escrita | execucoes | Finaliza a execução e fecha o custo em créditos |
