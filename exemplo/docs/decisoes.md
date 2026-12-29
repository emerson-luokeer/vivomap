# Decisões — Padaria Sol Nascente (projeto FICTÍCIO de exemplo)

> Projeto inventado, só para demonstrar o formato do Vivomap. Nenhum dado real.

## D1 — O troco é calculado pelo valor entregue

O troco de uma venda é sempre `valor entregue − total da venda`, calculado na hora do recebimento. O operador nunca digita o troco.

## D2 — Sangria só com motivo da lista

Toda retirada de dinheiro do caixa (sangria) exige um motivo escolhido de uma lista fechada (pagamento a fornecedor, recolhimento do dono, despesa urgente). Motivo digitado livre não existe.

## D3 — O dia só trava depois da conferência cega

No fechamento, o operador conta o dinheiro sem ver o esperado (contagem cega). Só depois de revelar e conferir é que o dia pode ser travado; dia travado não aceita lançamento novo.

## D4 — Vale-pão de fidelidade: o 11º pão é cortesia

Decidida e ainda NÃO construída: quando existir o cadastro de clientes fiéis, a cada 10 pães comprados o 11º sai como cortesia. Hoje nenhuma tela mostra esta regra e nenhuma função a executa — ela está no mapa marcada como decidida-não-construída, e a ausência das ligações é o achado (ver `fechamento.md`).
