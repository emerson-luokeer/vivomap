# Vivomap

**O mapa vivo do seu projeto: decisões × superfícies × funções, ligadas.**

## Em linguagem simples

Na prática, o Vivomap serve para a IA parar de trabalhar no escuro e parar de quebrar coisas sem avisar. Ele se divide em duas partes bem simples:

### 1. O Índice do projeto

Em vez de a IA ter que ler um documento gigante toda vez (o que gasta crédito e faz ela se perder), ela anota o resumo do seu sistema em listas curtas, com **uma linha por item**:

- **Decisões:** o que você decidiu (ex.: "uma execução só começa com uma chave de API ativa").
- **Superfícies:** onde isso aparece na tela (ex.: "Botão Iniciar execução na Tela de Execuções").
- **Funções:** o que o código executa por trás (ex.: a função que recusa o início quando a chave está revogada).
- **Ligações:** qual linha se conecta com qual — e em qual arquivo exatamente aquilo está escrito.

E a régua que sustenta tudo: **o índice é tirado da fonte, nunca da memória da IA**. Cada linha aponta para um arquivo que foi aberto e conferido — índice de memória é chute com formato bonito.

### 2. A Trava de Segurança

O resto são regras que obrigam a IA a fazer duas checagens rápidas:

- **Antes de mexer no código:** ela responde em 3 linhas qual regra autoriza a mudança, qual tela muda e qual função vai ser alterada. Se alguma resposta for "não sei", ela busca no mapa e nas decisões — e para antes de codar se continuar sem resposta.
- **No final do lote:** ela confere se não deixou nada solto — uma regra decidida que não virou botão, um botão na tela que não faz nada, uma função que nenhuma decisão justifica — e devolve um resumo curto dizendo **APROVADO** ou **TRAVADO**, com o motivo.

É isso. O restante do método — os censos que levantam o índice, o formato dos dados, a página gerada e o ritual de fechamento — é a forma completa dessas duas partes — e está na [`SKILL.md`](SKILL.md) deste repositório, resumido nas seções abaixo.

O coração não é nenhuma camada: são as **ligações**. Cada decisão aponta para as funções que a executam e para o ponto da tela onde ela aparece; cada função aponta de volta para a decisão que a justifica. Com isso, duas perguntas que hoje custam horas passam a custar uma passada:

- *"Vou mudar esta regra — o que ela toca?"*
- *"Esta função existe por quê — e o que quebra se eu mexer nela?"*

## Por que "vivo"?

Porque mapa parado é mapa morto — e mapa morto é pior que nenhum, porque ele mente com confiança. O Vivomap tem um **ritual de manutenção**: a cada fechamento de área, lote ou etapa, os censos são refeitos **só no escopo do lote que está fechando** (Delta-Only: relêem-se as fontes dos arquivos daquele lote, nunca o projeto inteiro), o diff é aplicado aos dados do mapa e a página é republicada. As perguntas de impacto e a varredura de órfãos, essas sim, rodam sobre o **mapa inteiro** — consultar o mapa é barato. Fechamento sem o passo do mapa é fechamento incompleto.

## Como instalar

O Vivomap é uma skill no formato `SKILL.md`. Copie o arquivo [`SKILL.md`](SKILL.md) deste repositório para a pasta de skills do seu agente de IA (por exemplo, `~/.config/<seu-agente>/skills/vivomap/SKILL.md`, ou o caminho equivalente da sua ferramenta) e peça ao agente:

> "Constrói o mapa vivo deste projeto com o Vivomap."

## Como usar

1. **Os três censos.** O agente levanta, sempre da fonte (nunca de memória): as decisões dos documentos do projeto; as vistas e ações das telas; as funções da definição viva (banco, rotas, código).
2. **Os dados.** Tudo vira um único `mapa.json` com nós tipados (decisão, superfície, ação, função) e ligações tipadas (`executa`, `aparece-em`, `chama`, `registrada-em`, `parte-de`) — cada ligação com a **fonte** onde foi verificada e a **`evidencia`** apontável (arquivo:linha, rota ou commit) onde o fato se vê; ligação sem prova apontável entra marcada **PENDENTE_PROVA**, visível, nunca como fato silencioso. IDs estáveis permitem atualização incremental por diff.
3. **A página.** Do JSON sai uma **única página HTML autossuficiente** — zero CDN, zero dependência externa — que abre igual no computador e no celular, hoje e daqui a cinco anos: **busca textual instantânea**, as três camadas listadas e, por decisão, a cadeia completa em **três blocos lado a lado** (decisão ↔ tela/botão ↔ função), com **cor por módulo** e os selos de efeito (escrita/leitura) e de evidência em cada ligação.
4. **O ritual.** A cada fechamento: refazer os censos no escopo do lote (Delta-Only), aplicar o diff, calcular os órfãos nas três classes (decisão órfã, função fantasma, botão morto) e fechar a conta de cada um, regenerar a página e registrar tudo no relatório do fechamento — que abre com o bloco do dono e termina com a linha de veredito, **APROVADO** ou **TRAVADO**. Órfão sem justificativa trava o fechamento: é o cadeado.

## Réguas de honestidade

- Só entra no mapa o que foi **verificado na fonte**. Ligação "provável" não entra.
- **Prova apontável ou pendência visível**: ligação sem `evidencia` (arquivo:linha) entra como PENDENTE_PROVA, à vista de todos — nunca como fato silencioso, nunca com evidência inventada para "completar o campo".
- Decisão decidida e ainda não construída entra **marcada** — nunca disfarçada de vigente.
- **Órfão se declara, não se maquia**: órfão justificado entra com o porquê escrito; órfão sem justificativa é desvio declarado — nunca se inventa uma ligação para a lista ficar vazia.
- Nome de função, tela e documento é **o da fonte**. O mapa não renomeia o projeto.
- Se o mapa e a fonte divergirem, a fonte está certa e o mapa está errado: corrige-se o mapa e registra-se a divergência.

## Exemplo

A pasta [`exemplo/`](exemplo/) traz um projeto fictício mínimo (o AgentLedger — um console inventado de controle de uso para equipes que rodam agentes de IA: chaves de API, orçamentos, webhooks) com as fontes fictícias (`telas.js`, `funcoes.sql`), os documentos de decisão, os três censos e o mapa gerado — dados (`mapa.json`), página (`mapa.html`) e o relatório de fechamento (`fechamento.md`) — para você ver o formato e o ritual sem tocar em projeto real.

## Licença

MIT — ver [`LICENSE`](LICENSE). Use, copie, adapte; só mantenha o aviso de licença.

Criado por **Emerson Luokeer**.

---

## In English (short)

**Vivomap** is an agent skill that builds and *keeps alive* a three-layer map of a project — **decisions/documents × surfaces (screens & actions) × data/functions** — where every decision links to the functions that enforce it and to the screen where it shows up, and every function links back to the decision that justifies it. The map lives in a single JSON file (typed nodes and edges, each edge carrying pointable evidence — file:line — or a visible PENDENTE_PROVA mark) and renders to one self-contained HTML page (no CDN, no external dependencies) with instant search, three-block chains and one colour per module. A closing ritual — re-read only the closing lot's files (Delta-Only), apply the diff, audit the orphans, republish — keeps it alive; an unjustified orphan locks the closing (APROVADO / TRAVADO). Only source-verified links enter the map; decided-but-not-built decisions are marked, never disguised. MIT licensed.

Created by **Emerson Luokeer**.

