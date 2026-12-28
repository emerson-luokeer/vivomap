# Vivomap

**O mapa vivo do seu projeto: decisões × superfícies × funções, ligadas.**

Toda regra de um sistema mora em três lugares ao mesmo tempo: no **documento** onde ela foi decidida, na **tela** onde o usuário esbarra nela e na **função** que a executa. Quando um desses três muda e os outros dois não ficam sabendo, o projeto começa a mentir — e quem paga a conta é quem vai mexer nele depois.

O Vivomap é um método (uma *skill* para agentes de IA) que constrói e **mantém** esse mapa:

- **Camada 1 · Decisões/Documentos** — o que foi decidido, por quem, quando, e onde está escrito.
- **Camada 2 · Superfícies** — as telas, vistas e ações onde cada decisão aparece.
- **Camada 3 · Dados/Funções** — as funções, serviços e endpoints que executam cada decisão.

O coração não é nenhuma camada: são as **ligações**. Cada decisão aponta para as funções que a executam e para o ponto da tela onde ela aparece; cada função aponta de volta para a decisão que a justifica. Com isso, duas perguntas que hoje custam horas passam a custar uma passada:

- *"Vou mudar esta regra — o que ela toca?"*
- *"Esta função existe por quê — e o que quebra se eu mexer nela?"*

## Por que "vivo"?

Porque mapa parado é mapa morto — e mapa morto é pior que nenhum, porque ele mente com confiança. O Vivomap tem um **ritual de manutenção**: a cada fechamento de área, lote ou etapa, os três censos são regenerados da fonte, o diff é aplicado aos dados do mapa e a página é republicada. Fechamento sem o passo do mapa é fechamento incompleto.

## Como instalar

O Vivomap é uma skill no formato `SKILL.md`. Copie o arquivo [`SKILL.md`](SKILL.md) deste repositório para a pasta de skills do seu agente de IA (por exemplo, `~/.config/<seu-agente>/skills/vivomap/SKILL.md`, ou o caminho equivalente da sua ferramenta) e peça ao agente:

> "Constrói o mapa vivo deste projeto com o Vivomap."

## Como usar

1. **Os três censos.** O agente levanta, sempre da fonte (nunca de memória): as decisões dos documentos do projeto; as vistas e ações das telas; as funções da definição viva (banco, rotas, código).
2. **Os dados.** Tudo vira um único `mapa.json` com nós tipados (decisão, superfície, ação, função) e ligações tipadas (`executa`, `aparece-em`, `chama`, `registrada-em`) — cada ligação com a **fonte** onde foi verificada. IDs estáveis permitem atualização incremental por diff.
3. **A página.** Do JSON sai uma **única página HTML autossuficiente** — zero CDN, zero dependência externa — que abre igual no computador e no celular, hoje e daqui a cinco anos: as três camadas listadas e, por decisão, a cadeia completa (decisão → funções → onde aparece).
4. **O ritual.** A cada fechamento: regenerar censos, aplicar o diff, republicar, e registrar o diff no relatório do fechamento.

## Réguas de honestidade

- Só entra no mapa o que foi **verificado na fonte**. Ligação "provável" não entra.
- Decisão decidida e ainda não construída entra **marcada** — nunca disfarçada de vigente.
- Nome de função, tela e documento é **o da fonte**. O mapa não renomeia o projeto.
- Se o mapa e a fonte divergirem, a fonte está certa e o mapa está errado: corrige-se o mapa e registra-se a divergência.

## Exemplo

A pasta [`exemplo/`](exemplo/) traz um projeto fictício mínimo (uma padaria inventada) com os documentos de decisão, os censos e o mapa gerado — dados (`mapa.json`) e página (`mapa.html`) — para você ver o formato sem tocar em projeto real.

## Licença

MIT — ver [`LICENSE`](LICENSE). Use, copie, adapte; só mantenha o aviso de licença.

---

## In English (short)

**Vivomap** is an agent skill that builds and *keeps alive* a three-layer map of a project — **decisions/documents × surfaces (screens & actions) × data/functions** — where every decision links to the functions that enforce it and to the screen where it shows up, and every function links back to the decision that justifies it. The map lives in a single JSON file (typed nodes and edges, each edge carrying its verified source) and renders to one self-contained HTML page (no CDN, no external dependencies). A closing ritual — regenerate the three censuses, apply the diff, republish — keeps it alive. Only source-verified links enter the map; decided-but-not-built decisions are marked, never disguised. MIT licensed.
