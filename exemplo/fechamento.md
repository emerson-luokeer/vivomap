# Relatório de fechamento do Vivomap — Primeiro mapa do exemplo público

**Projeto:** AgentLedger (exemplo fictício) · **Data do fechamento:** 2026-12-29 · **Mapa anterior:** — (primeiro mapa deste exemplo) · **Casa do mapa:** `exemplo/` deste repositório

*Todo relatório **abre** com o bloco do dono — o resumo de formato fixo abaixo, antes de qualquer detalhe. O GATE dele e a linha de veredito que **fecha** este relatório dizem o mesmo veredito: o bloco é o resumo de abertura; a linha final é o carimbo.*

```text
[VIVOMAP — FECHAMENTO]
Lote: Primeiro mapa — exemplo construído no formato atual | Módulo: chaves · execucoes · cobranca
Mudanças: +4 decisões | ~2 superfícies | ~6 funções
Auditoria:
- Decisões órfãs: 0 não justificadas (1 justificada)
- Funções fantasmas: 0 não justificadas (1 justificada)
- Botões mortos: 0 não justificadas (0 justificadas)
- Ligações pendentes de prova: 0
- Cruzamentos de módulo: 2 (checagem dupla: feita)
GATE: APROVADO
```

*Este relatório é o **Delta** deste fechamento: o primeiro mapa do exemplo, nascido inteiro nele. Ele se funde ao mapa (o **Core**) quando o fechamento é validado. Forma curta: **+4 decisões · +6 funções · órfãos: 1 decisão órfã, 1 função fantasma, 0 botões mortos (0 sem justificativa)**.*

## Totais

|  | Anterior | Agora | Δ |
|---|---|---|---|
| Decisões | 0 | 4 | +4 |
| Superfícies | 0 | 2 | +2 |
| Ações | 0 | 6 | +6 |
| Funções | 0 | 6 | +6 |
| Documentos | 0 | 1 | +1 |
| **Nós** | **0** | **19** | **+19** |
| Ligações — `executa` | 0 | 5 | +5 |
| Ligações — `aparece-em` | 0 | 5 | +5 |
| Ligações — `chama` | 0 | 6 | +6 |
| Ligações — `parte-de` | 0 | 6 | +6 |
| Ligações — `registrada-em` | 0 | 4 | +4 |
| **Ligações** | **0** | **26** | **+26** |

## Nós que entraram

Todos os 19 nós nasceram neste fechamento, dos três censos (`censo-decisoes.md`, `censo-superficies.md`, `censo-funcoes.md`): 4 decisões, 1 documento, 2 superfícies, 6 ações e 6 funções — cada um com a fonte aberta nesta passada.

## Nós marcados como removidos (mantidos por um ciclo, nunca apagados em silêncio)

Nenhum.

## Ligações que entraram / saíram

- **Entraram: 26** — todas as do mapa, cada uma com `evidencia` apontável conferida na fonte (ver a conferência abaixo).
- **Saíram: 0.**

## Órfãos (calculados das ligações — as três classes)

**Decisões Órfãs** (sem `executa` e sem `aparece-em`):

| id | Estado | Justificativa / o que resolve |
|---|---|---|
| `dec-alerta-80-orcamento` | justificada | Decidida (D4) e ainda não construída: nenhuma função dispara o alerta e nenhuma tela o mostra — o alerta de orçamento ainda não existe. As ligações que faltam são o achado; elas entram no fechamento que construir a regra. |

**Funções Fantasmas** (sem `executa` chegando):

| id | Estado | Justificativa / o que resolve |
|---|---|---|
| `fn-reenviar-webhook` | justificada | Função de apoio: reenvia o webhook que falhou na entrega. A decisão escrita (D3) governa o disparo do webhook na revogação — o reenvio manual é conveniência de operação, e nenhuma decisão o governa diretamente. |

**Botões Mortos** (sem `chama` saindo):

Nenhum.

## Cruzamentos de módulo (derivados do `modulo` das pontas — nunca de uma flag gravada)

Dois cruzamentos, os dois da D1 — a regra mora em **chaves** e o seu efeito aparece em **execucoes**:

| Ligação | Módulos | Checagem dupla (quem produz × quem consome) | Resultado |
|---|---|---|---|
| `dec-execucao-so-com-chave-ativa` → `fn-iniciar-execucao` (`executa`) | chaves ↔ execucoes | Quem produz: a Tela de Chaves registra a revogação (`revogada_em`). Quem consome: `iniciar_execucao()` lê esse registro e recusa a execução — conferido no corpo da função (`funcoes.sql:25`). | conferido — o contrato se mantém |
| `dec-execucao-so-com-chave-ativa` → `acao-iniciar-execucao` (`aparece-em`) | chaves ↔ execucoes | Quem produz: a regra da chave ativa (D1). Quem consome: o botão Iniciar execução, na Tela de Execuções (`telas.js:20`) — é onde a recusa alcança o usuário. | conferido — o contrato se mantém |

## Ausências declaradas (a seção honesta)

- As fontes fictícias (`telas.js`, `funcoes.sql`) são esboços didáticos, não um produto executável: o exemplo demonstra o formato e o ritual, não um sistema real.
- O nó `doc-decisoes` usa a camada `documento`, registrada no próprio `mapa.json` em `tipos_extras` — é ela que recebe as ligações `registrada-em`.
- Todas as `evidencia` deste mapa são caminhos relativos à pasta `exemplo/` (ex.: `funcoes.sql:25` é a linha 25 de `exemplo/funcoes.sql`).

## Veredito do cadeado

- [x] Relatório de diff anexado a este fechamento
- [x] Órfãos sem justificativa: **0** — se fosse > 0, este fechamento estaria **TRAVADO** (incompleto) até cada um ser justificado ou corrigido
- [x] Cruzamentos de módulo sem a checagem dupla: **0** — se fosse > 0, **TRAVADO** da mesma forma
- [x] Fechamento liberado

## Verificação

- [x] Página regenerada (`python3 gerar-pagina.py mapa.json mapa.html`); a data do cabeçalho (2026-12-29) e os totais (19 nós, 26 ligações) batem com este relatório.
- [x] Evidências conferidas linha a linha: as 26 ligações foram abertas na linha apontada e o fato está lá (26/26).
- [x] Duas perguntas de impacto respondidas só do mapa e conferidas na fonte:
  - *"Se a regra da chave ativa (D1) mudar, o que ela toca?"* — `fn-criar-chave` e `fn-iniciar-execucao` (executa), `acao-criar-chave` e `acao-iniciar-execucao` (aparece-em). Conferido: `funcoes.sql:25` é a recusa dentro de `iniciar_execucao()`; `telas.js:20` é o botão Iniciar execução.
  - *"Por que `reenviar_webhook()` existe?"* — é chamada por `acao-reenviar-webhook` (`telas.js:30`), mas nenhuma decisão a governa: é a função fantasma justificada declarada acima, não uma ligação inventada.

## Veredito

**APROVADO**
