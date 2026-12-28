---
name: vivomap
description: "Método para construir e MANTER o mapa vivo de um projeto em três camadas ligadas — decisões/documentos, superfícies (telas e ações) e dados/funções — onde cada decisão aponta para as funções que a executam e para o ponto da superfície onde ela aparece, e cada função aponta de volta para a decisão que a justifica. Inclui os censos das três camadas, o formato de dados com atualização incremental por diff, a página HTML autossuficiente gerada dos dados e o ritual de manutenção a cada fechamento. Use ao mapear um projeto pela primeira vez, ao atualizar o mapa num fechamento de área/lote, ou ao responder 'o que esta decisão toca?' e 'por que esta função existe?'."
license: MIT
---

# Vivomap — o mapa vivo do projeto

_Um mapa vivo é um retrato ligado do projeto: o que foi **decidido**, onde isso **aparece** para quem usa, e o que **executa** a decisão por baixo. Ele só é "vivo" enquanto for atualizado a cada fechamento — mapa sem atualização é mapa morto, e mapa morto é pior que nenhum: ele mente com confiança._

_A ideia em uma frase: quando uma decisão muda, o mapa responde numa passada só **o que ela toca** — quais funções, quais telas, quais documentos — e quando uma função muda, o mapa responde **qual decisão ela pode ter quebrado**._

## 1. Quando usar

- Ao **adotar** um projeto (novo ou herdado) e precisar enxergar como decisão, tela e código se ligam.
- A cada **fechamento de área, lote ou etapa**: o mapa é um passo fixo do fechamento, não um favor.
- Antes de **mudar uma regra**: consultar o mapa para listar tudo o que a mudança toca, antes de tocar.
- Ao **receber uma pergunta de impacto** ("se eu mudar X, o que quebra?") — a resposta sai do mapa, não da memória.
- Ao **entregar o bastão** (outra pessoa, outra IA, você daqui a seis meses): o mapa é a explicação que não depende de quem construiu.

Não use para: substituir a leitura da fonte (o mapa aponta, a fonte decide), nem como documentação de uso do produto (isso é ajuda/manual, outra coisa).

## 2. As três camadas

| Camada | O que é | Exemplos de nó |
|---|---|---|
| **1 · Decisões/Documentos** | O que foi decidido, por quem, quando — e onde está escrito | regra de negócio, decisão de desenho, restrição legal, convenção da casa |
| **2 · Superfícies** | Onde o usuário encontra a decisão: telas, vistas, painéis e as ações dentro delas | vista, aba, formulário, botão/ação, relatório |
| **3 · Dados/Funções** | O que executa a decisão: funções de banco, serviços, endpoints, rotinas | função pública (ato/leitura), função interna (núcleo), endpoint, job |

O coração do Vivomap não é nenhuma camada: são as **ligações** entre elas.

### Tipos de ligação

- `executa` — decisão → função: esta função é quem faz a decisão valer.
- `aparece-em` — decisão → superfície: é aqui que o usuário vê/esbarra na decisão.
- `chama` — superfície → função: esta ação da tela invoca esta função.
- `registrada-em` — decisão → documento: onde a decisão está escrita (arquivo e, se der, seção).

Com os quatro tipos, toda pergunta de impacto é uma caminhada no grafo: decisão → funções que a executam → superfícies que as chamam; e função → decisões que ela executa → o que mais essas decisões tocam.

## 3. As entradas: os três censos

O mapa nasce de três levantamentos. Cada censo é uma lista simples, levantada da fonte, nunca de memória.

### 3.1 Censo de decisões

Leia os documentos do projeto (documento-mestre, atas, documentos de decisão e de lote) e extraia cada decisão como um nó:

- `id` curto e estável (ex.: `dec-troco-pelo-recebido`);
- título na língua do projeto;
- resumo de uma ou duas frases;
- **estado**: `vigente` (construída e valendo), `decidida-nao-construida` (decidida, aguardando construção) ou `substituida` (valeu, foi trocada — fica no mapa como histórico, marcada);
- fonte: arquivo (e seção, quando houver).

Decisão que não está escrita em documento nenhum **não entra** — ela é conversa, não decisão. Se ela deveria valer, primeiro escreva o documento; depois o mapa a recebe.

### 3.2 Censo de superfícies

Percorra o produto (código das telas, rotas, menus) e liste vistas e ações:

- cada vista/aba/painel vira um nó `superficie`;
- cada ação relevante dentro dela (botão, gesto, envio de formulário) vira um nó `acao`, ligado à sua vista por `parte-de`;
- a fonte de cada nó é o arquivo (e o construtor/handler, quando houver).

### 3.3 Censo de funções

Liste as funções/serviços/endpoints a partir da definição viva (catálogo do banco, rotas do servidor, índice do código):

- nome exato, como está na fonte (nunca traduzido nem "melhorado");
- papel de uma frase (o que ela faz — lido da definição ou do comentário dela, não inventado);
- tipo: `ato` (escreve), `leitura` (só lê) ou `nucleo` (interna, chamada por outras).

## 4. O formato dos dados

Um único arquivo estruturado (JSON) é a fonte do mapa. A página é gerada dele; quem edita o JSON são os censos, nunca a página.

```json
{
  "vivomap": 1,
  "projeto": "Nome do projeto",
  "gerado_em": "AAAA-MM-DD",
  "nos": [
    { "id": "dec-exemplo", "camada": "decisao", "titulo": "…",
      "resumo": "…", "estado": "vigente",
      "fonte": "docs/decisoes.md#secao" },
    { "id": "sup-vista-x", "camada": "superficie", "titulo": "…",
      "fonte": "src/telas.js (sbVistaXHTML)" },
    { "id": "fn-exemplo", "camada": "funcao", "titulo": "exemplo()",
      "papel": "…", "tipo": "ato", "fonte": "banco/funcoes.sql" }
  ],
  "ligacoes": [
    { "de": "dec-exemplo", "para": "fn-exemplo", "tipo": "executa",
      "fonte": "docs/decisoes.md#secao" },
    { "de": "dec-exemplo", "para": "sup-vista-x", "tipo": "aparece-em",
      "fonte": "src/telas.js (sbVistaXHTML)" }
  ]
}
```

Réguas do formato:

- `id` é **estável para sempre**: mudar o título não muda o id. É o id que permite o diff entre uma geração e outra.
- Toda ligação carrega `fonte`: a evidência de onde a ligação foi verificada.
- Nada de texto livre onde cabe tipo: camada, tipo de ligação e estado são dos conjuntos fechados acima (novos tipos só entram com registro no próprio arquivo, em `"tipos_extras"`).

### Atualização incremental por diff

A cada manutenção, gere os três censos de novo e compare com o `mapa.json` anterior:

- nó novo no censo → entra no mapa;
- nó que sumiu da fonte → **não apague em silêncio**: marque `estado: "removida"` por um ciclo e registre o sumiço no relatório do fechamento (função apagada sem querer se descobre assim);
- ligação nova ou quebrada → entra/sai com a fonte da verificação;
- o relatório do fechamento lista o diff (quantos nós e ligações entraram, saíram, mudaram) — é ele que prova que o mapa foi mantido, não só regenerado.

## 5. A saída: a página do mapa

Do `mapa.json` gera-se **uma única página HTML autossuficiente**:

- **zero dependência externa**: nada de CDN, fonte web, biblioteca ou imagem remota — CSS e JS embutidos no próprio arquivo. A página abre igual no computador, no celular e daqui a cinco anos.
- legível no celular: texto grande o bastante, camadas em seções, toque em vez de hover.
- navegação mínima obrigatória: as três camadas listadas; **por decisão**, a cadeia completa (decisão → funções que a executam → onde aparece); **por função**, as decisões que ela executa (o caminho de volta).
- a página mostra a data de geração e os totais (nós e ligações por camada). Página sem data é página suspeita.

## 6. O ritual de manutenção (o que mantém o mapa vivo)

A cada fechamento de área/lote/etapa, na ordem:

1. Regenerar os três censos a partir das fontes **do estado que está sendo fechado** (o commit/versão do fechamento — mapear estado em movimento é retratar borrão).
2. Aplicar o diff ao `mapa.json` (seção 4), com fonte em cada mudança.
3. Regenerar a página e conferir: totais batem com o JSON, cadeias completas abrem, data é a do fechamento.
4. Publicar dados + página no lugar combinado do projeto e registrar no relatório do fechamento: o diff resumido e onde o mapa mora.

Fechamento sem o passo do mapa é fechamento incompleto. Se um fechamento passar sem mapa, o próximo começa **pelo** mapa, antes de qualquer construção nova.

## 7. Réguas de honestidade (inegociáveis)

1. **Só entra o que foi verificado na fonte**: documento lido, função existente na definição viva, handler existente no código. Ligação "provável" não entra — entra quando for provada.
2. **Decisão decidida e não construída entra marcada** (`decidida-nao-construida`), nunca disfarçada de vigente. O mapa que esconde o não-construído vira propaganda.
3. **O que não tem fonte fica fora** — e a ausência é declarada no relatório ("N decisões sem função ligada: ou não construídas, ou furo do mapa"), nunca preenchida por chute.
4. **Nome é o da fonte**: função, vista e documento entram com o nome exato que têm. O mapa não renomeia o projeto.
5. **Estado substituído/removido fica visível** como histórico marcado, não some: o próximo leitor precisa saber que aquilo já valeu e por que parou.
6. Se o mapa e a fonte divergirem, **a fonte está certa e o mapa está errado** — corrija o mapa e registre a divergência; ela é o sinal de que um fechamento pulou o ritual.

## 8. O relatório de entrega do mapa

Ao entregar um mapa (primeiro ou atualização), reporte:

- totais: nós por camada, ligações por tipo;
- 3 exemplos de cadeia completa (decisão → função → superfície) com as fontes;
- o que ficou de fora e por quê (decisões sem ligação, funções órfãs de decisão — função sem decisão que a justifique é achado, não vergonha: liste);
- limitações declaradas: o que os censos não alcançam (ex.: lógica dentro de um arquivo monolítico sem handlers nomeados) e como isso foi contornado.
