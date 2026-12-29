# Decisões — AgentLedger (projeto FICTÍCIO de exemplo)

> Projeto inventado, só para demonstrar o formato do Vivomap. Nenhum dado real.

## D1 — Uma execução só começa com uma chave de API ativa

Nenhuma execução começa com uma chave inexistente ou revogada. A chave é emitida na Tela de Chaves; a revogação fica registrada com data e hora, e iniciar a execução com a chave revogada é recusado.

## D2 — Cada execução debita seus tokens do orçamento da própria chave

Ao finalizar, os tokens da execução viram créditos debitados do orçamento mensal da chave que a rodou — nunca de um saldo genérico do workspace. A tela de execuções mostra o débito por chave.

## D3 — Revogar uma chave dispara o webhook key.revoked

A revogação vale na hora para execuções novas. O endpoint do workspace recebe o evento `key.revoked`, para a equipe trocar a chave nos próprios sistemas; se a entrega do webhook falhar, o reenvio é manual, pela Tela de Chaves.

## D4 — A equipe é alertada quando uma chave cruza 80% do orçamento mensal

Decidida em 2026-11-20 e ainda NÃO construída: quando existir o alerta, ao cruzar 80% do orçamento mensal de uma chave o workspace recebe aviso (webhook e faixa no console) antes de o orçamento acabar. Hoje nenhuma tela mostra esse alerta e nenhuma função o dispara — ela está no mapa marcada como decidida-não-construída, e a ausência das ligações é o achado (ver `fechamento.md`).
