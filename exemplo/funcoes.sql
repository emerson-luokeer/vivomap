-- funcoes.sql — Funções do AgentLedger (projeto FICTÍCIO de exemplo).
-- Arquivo inventado, só para demonstrar o formato do Vivomap: é a fonte
-- que o censo de funções lê e para onde as evidências do mapa apontam.
-- O papel de cada função está no comentário acima da definição dela.

-- criar_chave() — cria uma chave de API para o workspace.
create function criar_chave(p_workspace int) returns void as $$
begin
  insert into chaves_api (workspace) values (p_workspace);
end;
$$ language plpgsql;

-- revogar_chave() — revoga a chave e dispara o webhook key.revoked.
create function revogar_chave(p_chave int) returns void as $$
begin
  update chaves_api set revogada_em = now() where id = p_chave;
  insert into entregas_webhook (evento, chave) values ('key.revoked', p_chave);
end;
$$ language plpgsql;

-- iniciar_execucao() — inicia a execução; recusa se a chave estiver revogada.
create function iniciar_execucao(p_chave int) returns void as $$
begin
  if exists (select 1 from chaves_api where id = p_chave and revogada_em is not null) then
    raise exception 'execução recusada: chave revogada';
  end if;
  insert into execucoes (chave) values (p_chave);
end;
$$ language plpgsql;

-- registrar_uso() — registra os tokens da execução e debita do orçamento da chave.
create function registrar_uso(p_execucao int) returns void as $$
begin
  update chaves_api c set orcamento_usado = orcamento_usado + e.tokens
    from execucoes e where e.id = p_execucao and c.id = e.chave;
end;
$$ language plpgsql;

-- finalizar_execucao() — finaliza a execução e fecha o custo em créditos.
create function finalizar_execucao(p_execucao int) returns void as $$
begin
  update execucoes set finalizada_em = now(), creditos = custo_tokens(tokens) where id = p_execucao;
end;
$$ language plpgsql;

-- reenviar_webhook() — reenvia um webhook que falhou na entrega.
create function reenviar_webhook(p_entrega int) returns void as $$
begin
  update entregas_webhook set tentativas = tentativas + 1 where id = p_entrega;
end;
$$ language plpgsql;
