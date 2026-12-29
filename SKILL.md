---
name: vivomap
description: "Método para construir e MANTER o mapa vivo de um projeto em três camadas ligadas — decisões/documentos, superfícies (telas e ações) e dados/funções — onde cada decisão aponta para as funções que a executam e para o ponto da superfície onde ela aparece, e cada função aponta de volta para a decisão que a justifica. Inclui os censos das três camadas, o formato de dados com atualização incremental por diff, a página HTML autossuficiente gerada dos dados e o ritual de manutenção a cada fechamento. Use ao mapear um projeto pela primeira vez, ao atualizar o mapa num fechamento de área/lote, ou ao responder 'o que esta decisão toca?' e 'por que esta função existe?'."
license: MIT
---

# Vivomap — o mapa vivo do projeto

_Um mapa vivo é um retrato ligado do projeto: o que foi **decidido**, onde isso **aparece** para quem usa, e o que **executa** a decisão por baixo. Ele só é "vivo" enquanto for atualizado a cada fechamento — mapa sem atualização é mapa morto, e mapa morto é pior que nenhum: ele mente com confiança._

_A ideia em uma frase: quando uma decisão muda, o mapa responde numa passada só **o que ela toca** — quais funções, quais telas, quais documentos — e quando uma função muda, o mapa responde **qual decisão ela pode ter quebrado**._

## O Vivomap em linguagem simples

Na prática, ele serve para a IA parar de trabalhar no escuro e parar de quebrar coisas sem avisar. Ele se divide em duas partes bem simples:

**1. O Índice do projeto.** Em vez de a IA ter que ler um documento gigante toda vez (o que gasta contexto e faz ela se perder), ela mantém o resumo do sistema em listas curtas, **uma linha por item**:

- **Decisões** — o que foi decidido (ex.: "uma execução só começa com uma chave de API ativa");
- **Superfícies** — onde isso aparece na tela (ex.: "botão Iniciar execução, na Tela de Execuções");
- **Funções** — o que o código executa por trás (ex.: a função que recusa o início quando a chave está revogada);
- **Ligações** — qual linha se conecta com qual, **e em qual arquivo exatamente aquilo está escrito** (a `evidencia` de cada ligação: arquivo:linha, rota ou commit).

E a régua que sustenta tudo: **o índice é tirado da fonte, nunca da memória do agente** — cada linha aponta para um arquivo que foi aberto e conferido. Índice tirado de memória é chute com formato bonito.

**2. A Trava de Segurança.** O resto do método são regras que obrigam a IA a fazer duas checagens rápidas:

- **Antes de mexer no código:** ela responde em 3 linhas qual regra autoriza a mudança, qual tela muda e qual função vai ser alterada (o pré-voo da seção 1). Se alguma resposta for "não sei", ela busca no mapa e nas decisões — e para antes de codar se continuar sem resposta.
- **No final do lote:** ela confere se não deixou nada solto — regra decidida que não virou botão nem função, botão na tela que não dispara nada, função que nenhuma decisão justifica (os órfãos da seção 4) — e devolve o relatório de fechamento, que termina com a linha de veredito: **APROVADO** ou **TRAVADO**, com o motivo (o cadeado da seção 6).

O restante desta skill é a forma completa dessas duas partes: os censos que levantam o índice, o formato dos dados, a página gerada e o ritual que mantém tudo isso vivo.

## 1. Quando usar

- Ao **adotar** um projeto (novo ou herdado) e precisar enxergar como decisão, tela e código se ligam.
- A cada **fechamento de área, lote ou etapa**: o mapa é um passo fixo do fechamento, não um favor.
- Antes de **mudar uma regra**: consultar o mapa para listar tudo o que a mudança toca, antes de tocar.
- Ao **receber uma pergunta de impacto** ("se eu mudar X, o que quebra?") — a resposta sai do mapa, não da memória.
- Ao **entregar o bastão** (outra pessoa, outra IA, você daqui a seis meses): o mapa é a explicação que não depende de quem construiu.

Não use para substituir a leitura da fonte — o mapa aponta, a fonte decide — nem como documentação de uso do produto (ajuda/manual é outro artefato).

### Pré-voo — o Socratic Check (antes de construir regra nova)

O mapa não serve só no fechamento: ele é o **pré-voo** de qualquer construção. Antes de codar uma regra nova, o agente responde, **consultando o mapa**, em até 3 linhas:

1. **Qual decisão autoriza isto?** (a decisão escrita que manda fazer — id dela no mapa)
2. **Qual tela/botão muda?** (a superfície/ação onde a regra aparece)
3. **Qual função/tabela recebe o impacto direto?** (e o efeito dela: escrita ou leitura)

Resposta "não sei" **não** é chute liberado: primeiro busca-se no mapa e nos documentos de decisão. Continuando sem resposta, o agente **para antes de codar** e levanta o ponto — autorização de regra nova nunca se inventa. Pré-voo sem as três respostas é construção sem mapa: proibida.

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
- `parte-de` — ação → superfície: esta ação mora nesta vista.

Com os cinco tipos, toda pergunta de impacto é uma caminhada no grafo: decisão → funções que a executam → superfícies que as chamam; e função → decisões que ela executa → o que mais essas decisões tocam.

## 3. As entradas: os três censos

O mapa nasce de três levantamentos. Cada censo é uma lista simples, levantada da fonte, nunca de memória.

### 3.1 Censo de decisões

Leia os documentos do projeto (documento-mestre, atas, documentos de decisão e de lote) e extraia cada decisão como um nó:

- `id` curto e estável (ex.: `dec-execucao-so-com-chave-ativa`);
- título na língua do projeto;
- resumo de **uma linha** (uma frase curta — o detalhe fica no documento, ver a disciplina de uma linha na seção 4);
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
- tipo: `ato` (escreve), `leitura` (só lê) ou `nucleo` (interna, chamada por outras);
- **efeito** — o eixo do raio de explosão: `escrita` (muda estado/dados) ou `leitura` (só lê). Deriva do tipo (`ato` → `escrita`; `leitura` → `leitura`; `nucleo` → classifica pelo comportamento: escreve ou não escreve). É o efeito que dá o **peso** da pergunta de impacto: mexer numa regra cuja execução é de **escrita** é alerta crítico (muda dado, pode quebrar fato gravado); mexer numa regra só de **leitura** é impacto de exibição. Função sem `efeito` classificado entra como "não classificado" — nunca presumido.

### 3.4 Aceleradores opcionais de extração (nunca exigência)

O censo é **leitura da fonte** — é isso que mantém o método válido em qualquer linguagem e qualquer pilha. Um projeto **pode** adotar convenções de marcação para acelerar essa leitura; elas são convenção de aceleração, nunca pré-requisito, e o método não promete script por pilha:

- **Decisões:** tag estruturada nos documentos ou commits (ex.: `@DEC-014` ao lado da decisão) ou cabeçalho estruturado no documento de decisões — a tag aponta onde a decisão mora; o censo continua lendo o texto dela.
- **Superfícies:** atributo de identidade nos elementos da tela (ex.: `data-vivomap-id="acao-..."`) — a varredura encontra a ação pelo atributo em vez de caçar o handler.
- **Funções/Dados:** quando a própria plataforma expõe um **catálogo vivo** (o catálogo do banco, o índice de rotas do servidor), ele é fonte de extração direta da camada 3 — a definição viva já é a fonte; o catálogo só encurta o caminho até ela.

Regras dos aceleradores: sem eles, o censo é a leitura da fonte como sempre foi — nada muda. Com eles, a evidência continua sendo a fonte (a tag marca o lugar, não substitui a leitura). Adotar ou não é decisão de cada projeto, registrada no documento dele; o mapa não exige nenhum deles.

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
      "fonte": "telas.js (chavesHTML)" },
    { "id": "fn-exemplo", "camada": "funcao", "titulo": "exemplo()",
      "papel": "…", "tipo": "ato", "fonte": "funcoes.sql" }
  ],
  "ligacoes": [
    { "de": "dec-exemplo", "para": "fn-exemplo", "tipo": "executa",
      "fonte": "docs/decisoes.md#secao", "evidencia": "funcoes.sql:142" },
    { "de": "dec-exemplo", "para": "sup-vista-x", "tipo": "aparece-em",
      "fonte": "telas.js (chavesHTML)", "pendente_prova": true }
  ]
}
```

Réguas do formato:

- `id` é **estável para sempre**: mudar o título não muda o id. É o id que permite o diff entre uma geração e outra.
- Toda ligação carrega `fonte`: onde a ligação foi verificada.
- Toda ligação carrega **`evidencia`**: a prova **apontável** — `arquivo:linha`, nome da rota ou hash do commit onde o fato se vê. É a régua de honestidade virando dado auditável: qualquer um abre a evidência e confere a ligação em segundos.
- Ligação **sem evidência apontável não nasce como fato**: ela entra com `"pendente_prova": true` — visível na página como **PENDENTE_PROVA**, contada nos relatórios, nunca silenciosa. Pendente não é vergonha; pendente escondida é. (Ligações de mapas anteriores ao campo são legadas: valem pela `fonte` registrada e ganham `evidencia` na regeneração seguinte, pela regra de migração do fechamento.)
- **Disciplina de uma linha:** título de nó é **uma linha**; resumo de decisão é **uma linha**. O mapa é **índice**, não cópia dos documentos — o detalhe mora no documento-fonte, e o mapa aponta para ele pela `fonte`. Resumo que vira parágrafo é detalhe vazado para o mapa: encurte o resumo e deixe o resto na fonte.
- Nada de texto livre onde cabe tipo: camada, tipo de ligação e estado são dos conjuntos fechados acima (novos tipos só entram com registro no próprio arquivo, em `"tipos_extras"`).

**Campos opcionais (o formato cresce sem quebrar):**

- `modulo` (qualquer nó): a área/módulo do projeto a que o nó pertence (ex.: `chaves`, `execucoes`). É o que a página usa para a cor por módulo. Nó sem `modulo` é nó ainda não classificado — válido.
- `efeito` (nó `funcao`): `leitura` ou `escrita` — o eixo do raio de explosão da seção 3.3.
- `"orfaos_justificados"` (topo do arquivo): lista de `{ "no": "<id>", "justificativa": "…" }` — o registro dos órfãos que têm porquê declarado (ver a próxima seção). A classe do órfão **não** se grava: ela é calculada das ligações a cada geração; o que se grava é só a justificativa.

**Compatibilidade:** o formato continua `"vivomap": 1`. Todos os campos novos são opcionais — um mapa gerado antes deles continua válido e legível pelas ferramentas novas, e um mapa novo sem eles também. Classificar `modulo`/`efeito` e registrar justificativas é trabalho de regeneração, declarado no relatório do fechamento em que acontecer — nunca uma quebra silenciosa do arquivo.

### Órfãos: as três classes

A cada geração, o mapa calcula os nós desligados do resto — são os **órfãos**, e eles têm três classes nomeadas:

- **Decisão Órfã** — decisão sem ligação `executa` **e** sem ligação `aparece-em`: foi decidida, mas não tem função que a execute nem tela onde apareça.
- **Função Fantasma** — função sem nenhuma ligação `executa` chegando: existe na definição viva, mas nenhuma decisão a justifica.
- **Botão Morto** — ação sem ligação `chama` saindo: está na tela, mas não dispara função registrada nenhuma.

Órfão **justificado** é declaração: entra em `orfaos_justificados` com o porquê (decisão ainda não construída, função de apoio que cria objeto/lê estado/imprime, ação cujo handler o censo não alcança — cada um com a sua razão lida da fonte). Órfão **sem justificativa é desvio**: ou o mapa tem um furo, ou o projeto tem um furo — e o fechamento não fecha com desvio aberto (seção 6).

### Atualização incremental por diff

A cada manutenção, gere os três censos de novo e compare com o `mapa.json` anterior:

- nó novo no censo → entra no mapa;
- nó que sumiu da fonte → **não apague em silêncio**: marque `estado: "removida"` por um ciclo e registre o sumiço no relatório do fechamento (função apagada sem querer se descobre assim);
- ligação nova ou quebrada → entra/sai com a fonte da verificação;
- o relatório do fechamento lista o diff (quantos nós e ligações entraram, saíram, mudaram) — é ele que prova que o mapa foi mantido, não só regenerado.
- o relatório mostra o diff na forma curta: **+N decisões, ~N funções alteradas, órfãos por classe** (quantos de cada classe, quantos justificados, quantos sem justificativa);
- o relatório lista os **cruzamentos de módulo** do Delta (ligações cujas pontas têm `modulo` diferente) com o resultado da **checagem dupla de contrato** de cada um — quem produz × quem consome, conferidos dos dois lados.

### Lei × Estado: o Core e o Delta de cada fechamento

O mapa tem duas naturezas, e misturá-las é o que mata mapa:

- **Core (a lei)** — o mapa publicado e validado: decisões de arquitetura, contratos entre módulos, fundações. Muda pouco, e só muda por fechamento validado.
- **Delta (o estado em movimento)** — as mudanças do lote/fechamento atual: nós e ligações que entraram, saíram ou mudaram **naquele** fechamento. O Delta **é** o relatório de diff do fechamento — não é um segundo arquivo de mapa.

A fusão é o ato do fechamento: o Delta só entra no Core quando o lote é **validado** (a aprovação de quem decide pelo projeto). Antes da validação, o mapa publicado continua sendo o Core anterior — mapear trabalho não validado como se fosse lei é o mapa mentindo com confiança. Sem complicar o formato: um mapa só (o Core) + o relatório de diff de cada fechamento (o Delta daquele fechamento, guardado com o relatório).

## 5. A saída: a página do mapa

Do `mapa.json` gera-se **uma única página HTML autossuficiente**:

- **zero dependência externa**: nada de CDN, fonte web, biblioteca ou imagem remota — CSS e JS embutidos no próprio arquivo. A página abre igual no computador, no celular e daqui a cinco anos.
- legível no celular: texto grande o bastante, camadas em seções, toque em vez de hover.
- **busca textual instantânea**: um campo de busca no topo — digitar um termo (um nome de regra, de botão, de função) filtra os cartões na hora, sem recarregar. É JS embutido lendo o próprio arquivo; nenhuma chamada externa.
- navegação mínima obrigatória: as três camadas listadas; **por decisão**, a cadeia completa **em três blocos lado a lado** — **[Decisão/Data] ↔ [Tela/Botão] ↔ [Função/Tabela]**: o bloco da decisão (título, estado, fonte), o das superfícies/ações onde ela aparece e o das funções que a executam (com o selo do `efeito`: escrita em destaque de alerta, leitura neutro). No celular os três blocos empilham, na mesma ordem. **Por função**, as decisões que ela executa (o caminho de volta).
- **cor por módulo**: quando os nós têm `modulo`, cada cartão carrega a cor do seu módulo (filete/rótulo) e o topo da página traz a legenda dos módulos com as cores. A cor é por módulo/área; a identidade por camada continua sendo a seção onde o cartão mora. Nó sem `modulo` fica na cor neutra.
- **prova visível**: cada ligação mostrada carrega a sua `evidencia` (arquivo:linha, rota ou commit) ao lado do nome; ligação marcada PENDENTE_PROVA aparece com o selo **PENDENTE_PROVA** em destaque — pendência é estado visível da página, não rodapé.
- a página mostra a data de geração e os totais (nós e ligações por camada). Página sem data é página suspeita.

## 6. O ritual de manutenção (o que mantém o mapa vivo)

A cada fechamento de área/lote/etapa, na ordem:

1. Regenerar os três censos **no escopo do Delta**: reler as fontes **só dos arquivos do lote** que está fechando (a lista de arquivos do lote é a declaração de escopo; havendo controle de versão, o diff dele — ex.: `git diff --name-only` — é **uma** forma de obter a lista, nunca a única: o método é agnóstico de fluxo e há projeto sem git local). Os nós fora do Delta **não são relidos** — carregam do Core como estão. Mapear estado em movimento continua proibido: a fonte relida é a do estado que está sendo fechado.
2. Aplicar o diff ao `mapa.json` (seção 4), com fonte e `evidencia` em cada mudança.
3. Calcular os **órfãos nas três classes** (seção 4) e fechar a conta de cada um: justificativa registrada em `orfaos_justificados`, ou correção (a ligação que faltava, com a fonte; o nó que não devia existir).
4. **Checagem dupla de contrato nos cruzamentos de módulo:** se o Delta tocou um nó cujas ligações **cruzam a fronteira entre módulos** (o cruzamento se deriva dos `modulo` das duas pontas da ligação — nunca de uma flag gravada à mão, que seria verdade duplicada), o fechamento exige conferir **quem produz × quem consome** dos dois lados, e o relatório de diff lista cada cruzamento com o resultado da checagem. Sem essa checagem, o cadeado não abre.
5. Regenerar a página e conferir: totais batem com o JSON, cadeias completas abrem, data é a do fechamento.
6. Publicar dados + página no lugar combinado do projeto e registrar no relatório do fechamento: o diff resumido (o Delta, seção 4), a lista de órfãos por classe, os cruzamentos de módulo com o resultado da checagem dupla e onde o mapa mora.

**Fechamento com cadeado (regra binária):** sem o relatório de diff anexado ao fechamento, o fechamento está **incompleto** — não "atrasado", incompleto. E **órfão sem justificativa trava o fechamento**: ou ele ganha justificativa lida da fonte, ou é corrigido, ou o fechamento não fecha. Cruzamento de módulo sem a checagem dupla trava igual. Não existe terceira via silenciosa.

**A linha de veredito:** o relatório de diff **termina** com uma linha única — `APROVADO`, ou `TRAVADO — <motivo em uma linha>` (órfão sem justificativa, cruzamento sem a checagem dupla, ou o que mais travar). É a última linha do relatório: quem lê só ela sabe se o fechamento fechou.

**A guarda do escopo Delta:** economiza-se a **releitura das fontes**, nunca a consulta ao mapa. As perguntas de impacto e a varredura de órfãos rodam sobre o **mapa inteiro** a cada fechamento — consultar o mapa é barato, e é a consulta global que enxerga o cruzamento de módulo e o órfão que o Delta criou fora dele.

Fechamento sem o passo do mapa é fechamento incompleto. Se um fechamento passar sem mapa, o próximo começa **pelo** mapa, antes de qualquer construção nova.

## 7. Réguas de honestidade (inegociáveis)

1. **Só entra o que foi verificado na fonte**: documento lido, função existente na definição viva, handler existente no código. Ligação "provável" não entra — entra quando for provada.
2. **Decisão decidida e não construída entra marcada** (`decidida-nao-construida`), nunca disfarçada de vigente. O mapa que esconde o não-construído vira propaganda.
3. **O que não tem fonte fica fora** — e a ausência é declarada no relatório ("N decisões sem função ligada: ou não construídas, ou furo do mapa"), nunca preenchida por chute.
4. **Nome é o da fonte**: função, vista e documento entram com o nome exato que têm. O mapa não renomeia o projeto.
5. **Estado substituído/removido fica visível** como histórico marcado, não some: o próximo leitor precisa saber que aquilo já valeu e por que parou.
6. Se o mapa e a fonte divergirem, **a fonte está certa e o mapa está errado** — corrija o mapa e registre a divergência; ela é o sinal de que um fechamento pulou o ritual.
7. **Órfão se declara, não se maquia**: órfão justificado entra com o porquê escrito; órfão sem justificativa é desvio declarado — nunca se inventa uma ligação para a lista ficar vazia, nem se apaga o nó para a lista ficar bonita.
8. **Prova apontável ou pendência visível**: ligação nova sem `evidencia` apontável entra como PENDENTE_PROVA, à vista de todos — nunca como fato silencioso, nunca com evidência inventada para "completar o campo".

## 8. O relatório de entrega do mapa

Ao entregar um mapa (primeiro ou atualização), reporte:

- totais: nós por camada, ligações por tipo;
- 3 exemplos de cadeia completa (decisão → função → superfície) com as fontes;
- o que ficou de fora e por quê — na forma das **três classes de órfãos** (Decisão Órfã, Função Fantasma, Botão Morto), cada órfão com a sua justificativa ou marcado como desvio sem justificativa (órfão é achado, não vergonha: liste);
- limitações declaradas: o que os censos não alcançam (ex.: lógica dentro de um arquivo monolítico sem handlers nomeados) e como isso foi contornado.
