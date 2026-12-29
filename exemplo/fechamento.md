# Relatório de fechamento do Vivomap — Passada profissional do exemplo público

**Projeto:** Padaria Sol Nascente (exemplo fictício) · **Data do fechamento:** 2026-12-29 · **Mapa anterior:** 2026-12-28 (formato de 28/12, sem `evidencia` nem `modulo`) · **Casa do mapa:** `exemplo/` deste repositório

*Todo relatório **abre** com o bloco do dono — o resumo de formato fixo abaixo, antes de qualquer detalhe. O GATE dele e a linha de veredito que **fecha** este relatório dizem o mesmo veredito: o bloco é o resumo de abertura; a linha final é o carimbo.*

```text
[VIVOMAP — FECHAMENTO]
Lote: Passada profissional — exemplo regenerado no formato atual | Módulo: vendas · fechamento
Mudanças: +1 decisões | ~2 superfícies | ~6 funções
Auditoria:
- Decisões órfãs: 0 não justificadas (1 justificada)
- Funções fantasmas: 0 não justificadas (1 justificada)
- Botões mortos: 0 não justificadas (0 justificadas)
- Ligações pendentes de prova: 0
- Cruzamentos de módulo: 0 (checagem dupla: feita — nenhum cruzamento nos nós tocados)
GATE: APROVADO
```

*Este relatório é o **Delta** deste fechamento: só o que mudou desde o fechamento anterior. Ele se funde ao mapa (o **Core**) quando o fechamento é validado. Forma curta: **+1 decisões · ~6 funções alteradas · órfãos: 1 decisão órfã, 1 função fantasma, 0 botões mortos (0 sem justificativa)**.*

## Totais

|  | Anterior | Agora | Δ |
|---|---|---|---|
| Decisões | 3 | 4 | +1 |
| Superfícies | 2 | 2 | 0 |
| Ações | 6 | 6 | 0 |
| Funções | 6 | 6 | 0 |
| Documentos | 0 | 1 | +1 |
| **Nós** | **17** | **19** | **+2** |
| Ligações — `executa` | 5 | 5 | 0 |
| Ligações — `aparece-em` | 5 | 5 | 0 |
| Ligações — `chama` | 6 | 6 | 0 |
| Ligações — `parte-de` | 6 | 6 | 0 |
| Ligações — `registrada-em` | 0 | 4 | +4 |
| **Ligações** | **22** | **26** | **+4** |

## Nós que entraram

| id | Camada | Título | Fonte |
|---|---|---|---|
| `dec-vale-pao-fidelidade` | decisão | Vale-pão de fidelidade: o 11º pão é cortesia | `docs/decisoes.md#d4` |
| `doc-decisoes` | documento | Documento de decisões | `docs/decisoes.md` |

## Nós alterados

| id | O que mudou | Por quê / fonte |
|---|---|---|
| `dec-troco-pelo-entregue`, `dec-sangria-motivo-lista`, `dec-trava-apos-conferencia-cega` | ganharam `modulo` (`vendas`, `vendas`, `fechamento`) | classificação por módulo do formato atual; `docs/decisoes.md` |
| `sup-vendas`, `sup-fechamento`, `acao-registrar-venda`, `acao-receber-pagamento`, `acao-sangria`, `acao-contar-cego`, `acao-revelar-conferir`, `acao-travar-dia` | ganharam `modulo` (`vendas` ou `fechamento`, conforme a tela) | idem; `telas.js` |
| `fn-registrar-venda`, `fn-inserir-pagamento`, `fn-registrar-sangria`, `fn-registrar-contagem-cega`, `fn-revelar-contagem`, `fn-travar-dia` | ganharam `modulo` e `efeito` (`escrita`; `leitura` só em `fn-revelar-contagem`) | eixo do raio de explosão, derivado do tipo de cada função; `funcoes.sql` |
| (as fontes do exemplo) | `telas.js` e `funcoes.sql` passaram a existir de verdade na pasta | o mapa anterior apontava para esses arquivos sem que eles estivessem no repositório; agora as evidências apontam para linhas reais deles |

## Nós marcados como removidos (mantidos por um ciclo, nunca apagados em silêncio)

Nenhum.

## Ligações que entraram / saíram

- **Entraram: 4** — as quatro `registrada-em` (uma por decisão, todas para `doc-decisoes`), com `evidencia` na linha do título de cada decisão em `docs/decisoes.md` (linhas 5, 9, 13 e 17).
- **Alteradas: 22** — todas as ligações preexistentes ganharam `evidencia` apontável (migração do legado: elas valiam pela `fonte` registrada; agora cada uma aponta `arquivo:linha` conferido na fonte — ver a conferência abaixo).
- **Saíram: 0.**

## Órfãos (calculados das ligações — as três classes)

**Decisões Órfãs** (sem `executa` e sem `aparece-em`):

| id | Estado | Justificativa / o que resolve |
|---|---|---|
| `dec-vale-pao-fidelidade` | justificada | Decidida (D4) e ainda não construída: nenhuma função executa o vale-pão e nenhuma tela o mostra — o cadastro de clientes fiéis ainda não existe. As ligações que faltam são o achado; elas entram no fechamento que construir a regra. |

**Funções Fantasmas** (sem `executa` chegando):

| id | Estado | Justificativa / o que resolve |
|---|---|---|
| `fn-registrar-venda` | justificada | Função de apoio: grava a venda e os itens. As decisões escritas governam o troco no recebimento (D1), a sangria (D2) e o fechamento do dia (D3) — nenhuma governa o registro da venda em si, então nenhuma ligação `executa` chega a ela. |

**Botões Mortos** (sem `chama` saindo):

Nenhum.

## Cruzamentos de módulo (derivados do `modulo` das pontas — nunca de uma flag gravada)

Nenhum cruzamento de módulo nos nós tocados por este Delta. (O nó `doc-decisoes` não declara `modulo` — o documento cobre os dois módulos do exemplo; ligação com uma ponta sem módulo não é cruzamento.)

## Ausências declaradas (a seção honesta)

- As fontes fictícias (`telas.js`, `funcoes.sql`) são esboços didáticos, não um produto executável: o exemplo demonstra o formato e o ritual, não um sistema real.
- O nó `doc-decisoes` usa a camada `documento`, registrada no próprio `mapa.json` em `tipos_extras` — é ela que recebe as ligações `registrada-em`.
- Todas as `evidencia` deste mapa são caminhos relativos à pasta `exemplo/` (ex.: `funcoes.sql:20` é a linha 20 de `exemplo/funcoes.sql`).

## Veredito do cadeado

- [x] Relatório de diff anexado a este fechamento
- [x] Órfãos sem justificativa: **0** — se fosse > 0, este fechamento estaria **TRAVADO** (incompleto) até cada um ser justificado ou corrigido
- [x] Cruzamentos de módulo sem a checagem dupla: **0** — se fosse > 0, **TRAVADO** da mesma forma
- [x] Fechamento liberado

## Verificação

- [x] Página regenerada (`python3 gerar-pagina.py mapa.json mapa.html`); a data do cabeçalho (2026-12-29) e os totais (19 nós, 26 ligações) batem com este relatório.
- [x] Evidências conferidas linha a linha: as 26 ligações foram abertas na linha apontada e o fato está lá (26/26).
- [x] Duas perguntas de impacto respondidas só do mapa e conferidas na fonte:
  - *"Se a regra do troco (D1) mudar, o que ela toca?"* — `fn-inserir-pagamento` (executa), `acao-receber-pagamento` (aparece-em), na Tela de Vendas. Conferido: `funcoes.sql:20` calcula o troco; `telas.js:11` é o botão Receber pagamento.
  - *"Por que `registrar_contagem_cega()` existe?"* — executa a D3 (conferência cega) e é chamada por `acao-contar-cego`. Conferido: `funcoes.sql` a define gravando a contagem sem revelar o esperado; `telas.js:31` é a chamada.

## Veredito

**APROVADO**
