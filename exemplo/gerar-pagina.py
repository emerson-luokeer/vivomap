#!/usr/bin/env python3
"""Gerador da página do Vivomap — transforma um mapa.json em UMA página HTML
autossuficiente.

Uso:
    python3 gerar-pagina.py mapa.json mapa.html

A página não tem nenhuma dependência externa: o CSS e o (pequeno) script de
busca vão embutidos no próprio arquivo. Ela abre igual no computador, no
celular e daqui a cinco anos. Lista as três camadas; cada decisão aparece
como uma cadeia em três blocos — [Decisão] ↔ [Tela/Botão] ↔ [Função] —,
cada função mostra o caminho de volta às decisões que executa, os cartões
carregam a cor do seu módulo quando o mapa declara `modulo`, e um campo de
busca no topo filtra os cartões enquanto você digita.

O gerador também calcula os órfãos do mapa nas três classes do método
(Decisão Órfã, Função Fantasma, Botão Morto) e os imprime, com o estado de
justificativa, depois de gerar — é essa lista que alimenta o relatório de
diff do fechamento. As ligações carregam a sua evidência apontável
(`evidencia`: arquivo:linha, rota ou hash de commit), mostrada ao lado da
ligação; uma ligação marcada `pendente_prova` aparece com o selo visível
PENDENTE_PROVA — pendência é um estado na página, nunca um buraco
silencioso.

Licença: MIT (a mesma do repositório). O método Vivomap é da SKILL.md.
"""
import json
import sys
from html import escape

ROTULOS_ESTADO = {
    "vigente": "vigente",
    "decidida-nao-construida": "decidida — não construída",
    "substituida": "substituída",
    "removida": "removida",
}
ROTULOS_TIPO = {
    "ato": "ato (escreve)",
    "leitura": "leitura",
    "nucleo": "núcleo",
    "dado": "dado (fato/tabela)",
}
ROTULOS_EFEITO = {"escrita": "ESCRITA — crítico", "leitura": "só leitura"}
EFEITOS = {"leitura", "escrita"}

# Paleta determinística de módulos: os módulos, em ordem alfabética,
# recebem as cores nesta ordem, ciclando se houver mais módulos que cores.
PALETA_MODULOS = [
    "#1d6fb8", "#c2570b", "#1e7d46", "#7b3fb8",
    "#b81d5a", "#0f766e", "#8a6d00", "#4d5bb8",
]

CSS = """
body{font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;margin:0;background:#f6f6f4;color:#1c1c1a;line-height:1.45}
header{background:#17351f;color:#fff;padding:20px 16px}
header h1{margin:0 0 4px;font-size:22px} header p{margin:2px 0;opacity:.85;font-size:14px}
main{max-width:1060px;margin:0 auto;padding:8px 12px 40px}
h2{margin:26px 0 8px;font-size:18px;border-bottom:2px solid #17351f;padding-bottom:4px}
.card{background:#fff;border:1px solid #ddd;border-left:6px solid #bbb;border-radius:8px;padding:12px 14px;margin:10px 0}
.card:target{border-color:#17351f;box-shadow:0 0 0 2px #17351f33}
.card h3{margin:0 0 4px;font-size:16px}
.badge{display:inline-block;font-size:11px;padding:1px 8px;border-radius:99px;background:#e7e7e2;color:#444;vertical-align:middle}
.badge.vigente{background:#dcefe0;color:#14532d} .badge.decidida-nao-construida{background:#fdeec9;color:#7a5200}
.badge.substituida,.badge.removida{background:#f3d9d9;color:#7a1f1f}
.badge.efeito-escrita{background:#f3d9d9;color:#7a1f1f;font-weight:700}
.badge.efeito-leitura{background:#e7e7e2;color:#444}
.badge.pendente{background:#b91c1c;color:#fff;font-weight:700}
.evid{font-size:11px;color:#999}
.badge.modulo{color:#fff;font-weight:600}
.fonte{font-size:12px;color:#777;word-break:break-all} .vazio{color:#999}
.rotulo{font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:#666;margin:8px 0 2px}
ul{margin:2px 0 6px;padding-left:20px} a{color:#14532d}
.totais{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.totais span{background:#ffffff22;border:1px solid #ffffff44;border-radius:8px;padding:4px 10px;font-size:13px}
.legenda{display:flex;gap:10px;flex-wrap:wrap;margin-top:10px;font-size:13px}
.legenda span{display:inline-flex;align-items:center;gap:6px}
.ponto{width:12px;height:12px;border-radius:3px;display:inline-block}
.busca{margin:14px 0 2px;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.busca input{flex:1;min-width:220px;font-size:16px;padding:9px 12px;border:1px solid #bbb;border-radius:8px}
.busca .contagem{font-size:13px;color:#eee}
.cadeia{display:grid;grid-template-columns:1fr auto 1fr auto 1fr;gap:10px;margin-top:6px;align-items:start}
.bloco{border:1px solid #e2e2dc;border-radius:8px;padding:10px 12px;background:#fbfbfa}
.bloco .rotulo{margin-top:0}
.seta{align-self:center;text-align:center;color:#999;font-size:18px}
@media (max-width:760px){.cadeia{grid-template-columns:1fr}.seta{transform:rotate(90deg)}}
""".strip()

JS = """
(function(){
  var input=document.getElementById('busca-input');
  var contagem=document.getElementById('busca-contagem');
  var cards=Array.prototype.slice.call(document.querySelectorAll('.card'));
  var secoes=Array.prototype.slice.call(document.querySelectorAll('section.camadas'));
  var total=cards.length;
  function aplicar(){
    var termo=(input.value||'').toLowerCase().trim();
    var visiveis=0;
    cards.forEach(function(c){
      var ok=!termo||(c.getAttribute('data-busca')||'').indexOf(termo)>=0;
      c.style.display=ok?'':'none';
      if(ok)visiveis++;
    });
    secoes.forEach(function(s){
      var algum=s.querySelector('.card:not([style*="none"])');
      s.style.display=algum?'':'none';
    });
    contagem.textContent=termo?(visiveis+' de '+total+' cartões'):(total+' cartões');
  }
  input.addEventListener('input',aplicar);
  aplicar();
})();
""".strip()

CAMPOS_OBRIGATORIOS = {
    "decisao": ["id", "camada", "titulo", "resumo", "estado", "fonte"],
    "superficie": ["id", "camada", "titulo", "fonte"],
    "acao": ["id", "camada", "titulo", "fonte"],
    "funcao": ["id", "camada", "titulo", "papel", "tipo", "fonte"],
    "documento": ["id", "camada", "titulo", "fonte"],
}
TIPOS_LIGACAO = {"executa", "aparece-em", "chama", "registrada-em", "parte-de"}


def validar(dados):
    """Devolve a lista de problemas legíveis (lista vazia = válido)."""
    problemas = []
    for chave in ("vivomap", "projeto", "gerado_em", "nos", "ligacoes"):
        if chave not in dados:
            problemas.append(f"chave de topo ausente: '{chave}'")
    if problemas:
        return problemas
    extras = dados.get("tipos_extras") or {}
    ids = set()
    for n in dados["nos"]:
        nid = n.get("id", "<sem id>")
        if nid in ids:
            problemas.append(f"id de nó duplicado: '{nid}'")
        ids.add(nid)
        camada = n.get("camada")
        obrigatorios = CAMPOS_OBRIGATORIOS.get(camada)
        if obrigatorios is None:
            problemas.append(
                f"nó '{nid}': camada '{camada}' não é uma de "
                "decisao / superficie / acao / funcao / documento"
            )
            continue
        if camada == "documento" and "camada_documento" not in extras:
            problemas.append(
                f"nó '{nid}': camada 'documento' exige o registro em "
                "'tipos_extras' (chave 'camada_documento')"
            )
        for campo in obrigatorios:
            if campo not in n:
                problemas.append(f"nó '{nid}': campo obrigatório ausente: '{campo}'")
        eff = n.get("efeito")
        if eff is not None and eff not in EFEITOS:
            problemas.append(f"nó '{nid}': efeito '{eff}' não é leitura / escrita")
    for l in dados["ligacoes"]:
        for ponta in ("de", "para"):
            if l.get(ponta) not in ids:
                problemas.append(
                    f"ligação {l.get('de')} -[{l.get('tipo')}]-> {l.get('para')}: "
                    f"'{ponta}' aponta para um id de nó que não existe"
                )
        if l.get("tipo") not in TIPOS_LIGACAO:
            problemas.append(
                f"ligação {l.get('de')} -> {l.get('para')}: tipo '{l.get('tipo')}' "
                "não está no conjunto fechado do formato"
            )
        if not l.get("fonte"):
            problemas.append(
                f"ligação {l.get('de')} -[{l.get('tipo')}]-> {l.get('para')}: "
                "fonte vazia — toda ligação precisa da sua fonte de verificação"
            )
        evid = l.get("evidencia")
        if evid is not None and not str(evid).strip():
            problemas.append(
                f"ligação {l.get('de')} -[{l.get('tipo')}]-> {l.get('para')}: "
                "evidencia presente mas vazia — ou a prova apontável "
                "(arquivo:linha, rota, commit), ou campo nenhum"
            )
        if l.get("pendente_prova") and evid:
            problemas.append(
                f"ligação {l.get('de')} -[{l.get('tipo')}]-> {l.get('para')}: "
                "marcada pendente_prova E com evidencia — uma ligação ou é "
                "provada (evidencia) ou é pendente, nunca as duas"
            )
    justificados = dados.get("orfaos_justificados") or []
    vistos = set()
    for entrada in justificados:
        nid = entrada.get("no")
        if nid not in ids:
            problemas.append(f"orfaos_justificados: '{nid}' não é id de nó deste mapa")
        if nid in vistos:
            problemas.append(f"orfaos_justificados: entrada duplicada para '{nid}'")
        vistos.add(nid)
        if not (entrada.get("justificativa") or "").strip():
            problemas.append(
                f"orfaos_justificados: '{nid}' com justificativa vazia — "
                "a justificativa é o porquê, lido da fonte"
            )
    return problemas


def calcular_orfaos(dados):
    """As três classes de órfãos, calculadas das ligações (nunca gravadas).

    Devolve {chave_da_classe: [ids]} com as chaves
    'decisao_orfa' / 'funcao_fantasma' / 'botao_morto'.
    """
    ligacoes = dados["ligacoes"]
    executa_de = {l["de"] for l in ligacoes if l["tipo"] == "executa"}
    executa_para = {l["para"] for l in ligacoes if l["tipo"] == "executa"}
    aparece_de = {l["de"] for l in ligacoes if l["tipo"] == "aparece-em"}
    chama_de = {l["de"] for l in ligacoes if l["tipo"] == "chama"}
    orfaos = {"decisao_orfa": [], "funcao_fantasma": [], "botao_morto": []}
    for n in dados["nos"]:
        if n["camada"] == "decisao" and n["id"] not in executa_de and n["id"] not in aparece_de:
            orfaos["decisao_orfa"].append(n["id"])
        elif n["camada"] == "funcao" and n["id"] not in executa_para:
            orfaos["funcao_fantasma"].append(n["id"])
        elif n["camada"] == "acao" and n["id"] not in chama_de:
            orfaos["botao_morto"].append(n["id"])
    return orfaos


def calcular_cruzamentos(dados):
    """Ligações cujas pontas têm `modulo` declarado e diferente."""
    por_id = {n["id"]: n for n in dados["nos"]}
    cruzamentos = []
    for l in dados["ligacoes"]:
        ma = (por_id.get(l["de"]) or {}).get("modulo")
        mb = (por_id.get(l["para"]) or {}).get("modulo")
        if ma and mb and ma != mb:
            cruzamentos.append((l, ma, mb))
    return cruzamentos


ROTULOS_ORFAOS = {
    "decisao_orfa": "Decisões órfãs",
    "funcao_fantasma": "Funções fantasmas",
    "botao_morto": "Botões mortos",
}


def lista_ligacoes(objs, por_id, com_efeito=False, lado="para"):
    """objs: lista de ligações -> <ul> de links âncora (ou 'vazio').

    `lado` diz qual ponta é renderizada: "para" nas listas para a frente
    (as funções de uma decisão), "de" no caminho de volta (as decisões de
    uma função). Cada item mostra a evidência apontável (`evidencia`)
    quando a ligação a carrega, e o selo visível PENDENTE_PROVA quando a
    ligação está marcada como pendente — pendência é estado na página,
    nunca silêncio.
    """
    if not objs:
        return '<p class="vazio">— nenhuma —</p>'
    itens = []
    for l in objs:
        i = l[lado]
        no = por_id[i]
        selo = ""
        if com_efeito:
            eff = no.get("efeito")
            if eff in ROTULOS_EFEITO:
                selo = (
                    f' <span class="badge efeito-{escape(eff)}">'
                    f"{escape(ROTULOS_EFEITO[eff])}</span>"
                )
            elif no.get("camada") == "funcao":
                selo = ' <span class="badge">efeito não classificado</span>'
        if l.get("pendente_prova"):
            selo += ' <span class="badge pendente">PENDENTE_PROVA — prova pendente</span>'
        elif l.get("evidencia"):
            selo += f' <span class="evid">{escape(str(l["evidencia"]))}</span>'
        itens.append(f'<li><a href="#{escape(i)}">{escape(no["titulo"])}</a>{selo}</li>')
    return "<ul>" + "".join(itens) + "</ul>"


def main():
    if len(sys.argv) != 3:
        sys.exit("uso: gerar-pagina.py <mapa.json> <mapa.html>")
    with open(sys.argv[1], encoding="utf-8") as f:
        dados = json.load(f)

    problemas = validar(dados)
    if problemas:
        print("O arquivo do mapa tem problemas — corrija o JSON, não a página:")
        for p in problemas:
            print(f"  - {p}")
        sys.exit(1)

    nos = dados["nos"]
    ligacoes = dados["ligacoes"]
    por_id = {n["id"]: n for n in nos}

    modulos = sorted({n["modulo"] for n in nos if n.get("modulo")})
    cor_modulo = {m: PALETA_MODULOS[i % len(PALETA_MODULOS)] for i, m in enumerate(modulos)}

    def alvos(no_id, tipo):
        return [l for l in ligacoes if l["de"] == no_id and l["tipo"] == tipo]

    def origens(no_id, tipo):
        return [l for l in ligacoes if l["para"] == no_id and l["tipo"] == tipo]

    def abrir_cartao(n):
        cor = cor_modulo.get(n.get("modulo") or "")
        estilo = f' style="border-left-color:{cor}"' if cor else ""
        busca = " ".join(
            str(n.get(k, "")) for k in ("id", "titulo", "resumo", "papel", "fonte", "modulo")
        ).lower()
        return (
            f'<div class="card" id="{escape(n["id"])}"{estilo} '
            f'data-busca="{escape(busca, quote=True)}">'
        )

    def selo_modulo(n):
        m = n.get("modulo")
        if not m:
            return ""
        return (
            f' <span class="badge modulo" style="background:{cor_modulo[m]}">'
            f"{escape(m)}</span>"
        )

    decisoes = [n for n in nos if n["camada"] == "decisao"]
    superficies = [n for n in nos if n["camada"] == "superficie"]
    acoes = [n for n in nos if n["camada"] == "acao"]
    funcoes = [n for n in nos if n["camada"] == "funcao"]
    documentos = [n for n in nos if n["camada"] == "documento"]

    out = []
    out.append("<!DOCTYPE html>")
    out.append('<html lang="pt-BR"><head><meta charset="utf-8">')
    out.append('<meta name="viewport" content="width=device-width, initial-scale=1">')
    out.append(f"<title>Vivomap — {escape(dados['projeto'])}</title>")
    out.append(f"<style>\n{CSS}\n</style></head><body>")
    out.append(f"<header><h1>Vivomap — {escape(dados['projeto'])}</h1>")
    out.append(
        "<p>Mapa vivo: decisões &times; superfícies &times; funções. "
        f"Gerada em {escape(dados['gerado_em'])}.</p>"
    )
    por_tipo = {}
    for l in ligacoes:
        por_tipo[l["tipo"]] = por_tipo.get(l["tipo"], 0) + 1
    detalhe_lig = " · ".join(f"{t}: {por_tipo[t]}" for t in sorted(por_tipo))
    out.append(
        '<div class="totais">'
        f"<span>{len(nos)} nós</span>"
        f"<span>{len(decisoes)} decisões</span>"
        f"<span>{len(superficies)} superfícies</span>"
        f"<span>{len(acoes)} ações</span>"
        f"<span>{len(funcoes)} funções</span>"
        f"<span>{len(documentos)} documento{'s' if len(documentos) != 1 else ''}</span>"
        f"<span>{len(ligacoes)} ligações ({escape(detalhe_lig)})</span></div>"
    )
    if modulos:
        legenda = "".join(
            f'<span><i class="ponto" style="background:{cor_modulo[m]}"></i>'
            f"{escape(m)}</span>"
            for m in modulos
        )
        out.append(f'<div class="legenda">Módulos: {legenda}</div>')
    out.append(
        '<div class="busca"><input id="busca-input" type="search" '
        'placeholder="Buscar no mapa — uma regra, um botão, uma função…" '
        'aria-label="Buscar no mapa">'
        '<span class="contagem" id="busca-contagem"></span></div>'
    )
    out.append("</header><main>")

    # Camada 1 — decisões, cada uma como uma cadeia em três blocos.
    out.append('<section class="camadas">')
    out.append("<h2>Camada 1 &middot; Decisões — a cadeia em três blocos</h2>")
    for n in decisoes:
        estado = n.get("estado", "")
        selo_estado = (
            f' <span class="badge {escape(estado)}">{escape(ROTULOS_ESTADO.get(estado, estado))}</span>'
            if estado
            else ""
        )
        out.append(abrir_cartao(n))
        out.append('<div class="cadeia">')
        # Bloco 1 — Decisão
        out.append('<div class="bloco">')
        out.append('<p class="rotulo">Decisão</p>')
        out.append(f"<h3>{escape(n['titulo'])}{selo_estado}{selo_modulo(n)}</h3>")
        if n.get("resumo"):
            out.append(f"<p>{escape(n['resumo'])}</p>")
        registradas = alvos(n["id"], "registrada-em")
        if registradas:
            out.append('<p class="rotulo">Registrada em</p>')
            out.append(lista_ligacoes(registradas, por_id))
        out.append(f'<p class="fonte">Fonte: {escape(n.get("fonte", ""))}</p>')
        out.append("</div>")
        out.append('<div class="seta">&harr;</div>')
        # Bloco 2 — Tela/Botão
        out.append('<div class="bloco">')
        out.append('<p class="rotulo">Tela / botão — aparece em</p>')
        out.append(lista_ligacoes(alvos(n["id"], "aparece-em"), por_id))
        out.append("</div>")
        out.append('<div class="seta">&harr;</div>')
        # Bloco 3 — Função
        out.append('<div class="bloco">')
        out.append('<p class="rotulo">Função — executada por</p>')
        out.append(lista_ligacoes(alvos(n["id"], "executa"), por_id, com_efeito=True))
        out.append("</div>")
        out.append("</div></div>")
    out.append("</section>")

    # Camada 2 — superfícies, cada uma com as suas ações e o que elas chamam.
    out.append('<section class="camadas">')
    out.append("<h2>Camada 2 &middot; Superfícies e ações</h2>")
    for n in superficies:
        out.append(abrir_cartao(n))
        out.append(f"<h3>{escape(n['titulo'])}{selo_modulo(n)}</h3>")
        suas_acoes = origens(n["id"], "parte-de")
        if suas_acoes:
            out.append('<p class="rotulo">Ações</p><ul>')
            for lig_parte in suas_acoes:
                a_id = lig_parte["de"]
                chamadas = alvos(a_id, "chama")
                txt_chamadas = ""
                if chamadas:
                    partes = []
                    for c in chamadas:
                        pend = (
                            ' <span class="badge pendente">PENDENTE_PROVA</span>'
                            if c.get("pendente_prova")
                            else ""
                        )
                        partes.append(
                            f'<a href="#{escape(c["para"])}">'
                            f'{escape(por_id[c["para"]]["titulo"])}</a>{pend}'
                        )
                    txt_chamadas = " — chama " + ", ".join(partes)
                selo_parte = ""
                if lig_parte.get("pendente_prova"):
                    selo_parte = ' <span class="badge pendente">PENDENTE_PROVA</span>'
                elif lig_parte.get("evidencia"):
                    selo_parte = (
                        f' <span class="evid">{escape(str(lig_parte["evidencia"]))}</span>'
                    )
                out.append(
                    f'<li><a href="#{escape(a_id)}">{escape(por_id[a_id]["titulo"])}</a>'
                    f"{selo_parte}{txt_chamadas}</li>"
                )
            out.append("</ul>")
        out.append(f'<p class="fonte">Fonte: {escape(n.get("fonte", ""))}</p></div>')
    for n in acoes:
        pai = alvos(n["id"], "parte-de")
        selo_pai = ""
        if pai:
            if pai[0].get("pendente_prova"):
                selo_pai = ' <span class="badge pendente">PENDENTE_PROVA</span>'
            elif pai[0].get("evidencia"):
                selo_pai = f' <span class="evid">{escape(str(pai[0]["evidencia"]))}</span>'
        txt_pai = (
            f'Parte de <a href="#{escape(pai[0]["para"])}">'
            f'{escape(por_id[pai[0]["para"]]["titulo"])}</a>{selo_pai}'
            if pai
            else "Parte de —"
        )
        out.append(abrir_cartao(n))
        out.append(f"<h3>{escape(n['titulo'])}{selo_modulo(n)}</h3>")
        out.append(f"<p>{txt_pai}</p>")
        out.append('<p class="rotulo">Chama</p>')
        out.append(lista_ligacoes(alvos(n["id"], "chama"), por_id, com_efeito=True))
        out.append('<p class="rotulo">Decisões que aparecem aqui</p>')
        out.append(lista_ligacoes(origens(n["id"], "aparece-em"), por_id, lado="de"))
        out.append(f'<p class="fonte">Fonte: {escape(n.get("fonte", ""))}</p></div>')
    out.append("</section>")

    # Camada 3 — funções, com o caminho de volta às decisões.
    out.append('<section class="camadas">')
    out.append("<h2>Camada 3 &middot; Dados e funções</h2>")
    for n in funcoes:
        tipo = n.get("tipo", "")
        selo_tipo = (
            f' <span class="badge">{escape(ROTULOS_TIPO.get(tipo, tipo))}</span>' if tipo else ""
        )
        eff = n.get("efeito")
        selo_efeito = (
            f' <span class="badge efeito-{escape(eff)}">{escape(ROTULOS_EFEITO[eff])}</span>'
            if eff in ROTULOS_EFEITO
            else ""
        )
        out.append(abrir_cartao(n))
        out.append(f"<h3>{escape(n['titulo'])}{selo_tipo}{selo_efeito}{selo_modulo(n)}</h3>")
        if n.get("papel"):
            out.append(f"<p>{escape(n['papel'])}</p>")
        out.append('<p class="rotulo">Executa as decisões</p>')
        out.append(lista_ligacoes(origens(n["id"], "executa"), por_id, lado="de"))
        out.append('<p class="rotulo">Chamada por</p>')
        out.append(lista_ligacoes(origens(n["id"], "chama"), por_id, lado="de"))
        out.append(f'<p class="fonte">Fonte: {escape(n.get("fonte", ""))}</p></div>')
    out.append("</section>")

    # Documentos — onde as decisões estão escritas.
    if documentos:
        out.append('<section class="camadas">')
        out.append("<h2>Documentos — onde as decisões estão escritas</h2>")
        for n in documentos:
            out.append(abrir_cartao(n))
            out.append(f"<h3>{escape(n['titulo'])}{selo_modulo(n)}</h3>")
            out.append('<p class="rotulo">Decisões registradas aqui</p>')
            out.append(lista_ligacoes(origens(n["id"], "registrada-em"), por_id, lado="de"))
            out.append(f'<p class="fonte">Fonte: {escape(n.get("fonte", ""))}</p></div>')
        out.append("</section>")

    out.append("</main>")
    out.append(f"<script>\n{JS}\n</script>")
    out.append("</body></html>")
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print(f"OK: {len(nos)} nós, {len(ligacoes)} ligações -> {sys.argv[2]}")

    # Órfãos — a lista que alimenta o relatório de diff do fechamento.
    orfaos = calcular_orfaos(dados)
    justificadas = {
        e.get("no"): (e.get("justificativa") or "").strip()
        for e in (dados.get("orfaos_justificados") or [])
    }
    print("Órfãos (calculados das ligações):")
    total_sem_just = 0
    for chave in ("decisao_orfa", "funcao_fantasma", "botao_morto"):
        ids = orfaos[chave]
        just = [i for i in ids if justificadas.get(i)]
        sem = [i for i in ids if not justificadas.get(i)]
        total_sem_just += len(sem)
        print(
            f"  {ROTULOS_ORFAOS[chave]}: {len(ids)} "
            f"({len(just)} justificadas, {len(sem)} sem justificativa)"
        )
        for i in ids:
            marca = "justificado" if justificadas.get(i) else "SEM JUSTIFICATIVA — desvio"
            print(f"    - {i} [{marca}]")
    ids_orfaos = {i for ids in orfaos.values() for i in ids}
    for j in [j for j in justificadas if j not in ids_orfaos]:
        print(
            f"  nota: '{j}' tem justificativa registrada mas não é órfão "
            "nesta geração — a justificativa está vencida; remova-a no "
            "próximo fechamento."
        )
    if total_sem_just:
        print(
            f"  CADEADO: {total_sem_just} órfão(s) sem justificativa — o "
            "fechamento não fecha até cada um ser justificado ou corrigido."
        )

    cruzamentos = calcular_cruzamentos(dados)
    print(f"Cruzamentos de módulo: {len(cruzamentos)}")
    for l, ma, mb in cruzamentos:
        print(f"    - {l['de']} ({ma}) -[{l['tipo']}]-> {l['para']} ({mb})")

    pendentes = [l for l in ligacoes if l.get("pendente_prova")]
    print(f"Ligações pendentes de prova (PENDENTE_PROVA): {len(pendentes)}")
    for l in pendentes:
        print(f"    - {l['de']} -[{l['tipo']}]-> {l['para']}")
    com_prova = [l for l in ligacoes if l.get("evidencia")]
    legado = [l for l in ligacoes if not l.get("pendente_prova") and not l.get("evidencia")]
    print(f"Ligações com evidência apontável (evidencia): {len(com_prova)}")
    if legado:
        print(
            f"Ligações SEM o campo evidencia (legado): {len(legado)} — valem "
            "pela fonte registrada e ganham evidencia na próxima regeneração; "
            "NÃO são contadas como provadas acima."
        )


if __name__ == "__main__":
    main()
