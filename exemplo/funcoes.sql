-- funcoes.sql — Funções da Padaria Sol Nascente (projeto FICTÍCIO de exemplo).
-- Arquivo inventado, só para demonstrar o formato do Vivomap: é a fonte
-- que o censo de funções lê e para onde as evidências do mapa apontam.
-- O papel de cada função está no comentário acima da definição dela.

-- registrar_venda() — grava a venda e os itens.
create function registrar_venda(p_itens jsonb) returns void as $$
begin
  insert into vendas (itens) values (p_itens);
end;
$$ language plpgsql;

-- inserir_pagamento() — grava o pagamento e calcula o troco pelo valor entregue.
create function inserir_pagamento(p_venda int, p_valor_entregue numeric) returns numeric as $$
declare
  v_total numeric;
  v_troco numeric;
begin
  select total into v_total from vendas where id = p_venda;
  v_troco := p_valor_entregue - v_total;
  insert into pagamentos (venda, valor_entregue, troco) values (p_venda, p_valor_entregue, v_troco);
  return v_troco;
end;
$$ language plpgsql;

-- registrar_sangria() — grava a retirada exigindo motivo da lista.
create function registrar_sangria(p_motivo text, p_valor numeric) returns void as $$
begin
  if p_motivo not in ('fornecedor', 'recolhimento', 'despesa') then
    raise exception 'motivo fora da lista fechada';
  end if;
  insert into sangrias (motivo, valor) values (p_motivo, p_valor);
end;
$$ language plpgsql;

-- registrar_contagem_cega() — grava a contagem sem revelar o esperado.
create function registrar_contagem_cega(p_dia date, p_valor_contado numeric) returns void as $$
begin
  insert into contagens (dia, valor_contado) values (p_dia, p_valor_contado);
end;
$$ language plpgsql;

-- revelar_contagem() — revela o esperado e a diferença da contagem.
create function revelar_contagem(p_dia date) returns numeric as $$
declare
  v_esperado numeric;
  v_contado numeric;
  v_diferenca numeric;
begin
  select esperado into v_esperado from dias where dia = p_dia;
  select valor_contado into v_contado from contagens where dia = p_dia;
  v_diferenca := v_contado - v_esperado;
  update dias set conferido = true where dia = p_dia;
  return v_diferenca;
end;
$$ language plpgsql;

-- travar_dia() — trava o dia após a conferência; dia travado não aceita lançamento.
create function travar_dia(p_dia date) returns void as $$
begin
  update dias set travado = true where dia = p_dia and conferido = true;
  if not found then
    raise exception 'o dia só trava depois da conferência cega';
  end if;
end;
$$ language plpgsql;
