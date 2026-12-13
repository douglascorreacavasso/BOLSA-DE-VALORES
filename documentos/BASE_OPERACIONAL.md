# Base operacional inicial — PREGÃO

Idealização e desenvolvimento: Douglas Corrêa Cavasso, com apoio de IA.

Biblioteca JavaScript CommonJS sem dependências, escolha incremental para funções puras verificáveis. Não substitui motores dos ZIPs, ainda não extraídos. Nenhum serviço HTTP, instalador, coleta real, OCR, modelo de IA, tributação validada ou integração externa está entregue. Somente dados sintéticos no simulador. Não envia ordens.

| Programa | Implementado nesta etapa | Limite |
|---|---|---|
| Atalaia | OHLCV, origem/licença, revisões e consulta temporal conservadora (conhecido E coletado) | memória, sem persistência/feeds |
| Sentinela | drawdown, custo ilustrativo com vigência exclusiva, veto por padrão | não é auditoria independente; sem tributos/diário |
| Provador | média móvel, posição fictícia fracionária, sinal no fechamento e execução na abertura posterior, custo por evento, marcação a mercado | sem liquidação final, split/dividendo, slippage, holdout ou prova prospectiva; só sintético |
| Lente | contrato de evidência com página/confiança e revisão obrigatória | não lê arquivos |
| Plenário | resumo de estudo, status não homologado | não é mesa de agentes |

## Desenvolvimento / Development

Executar com Node.js: `node testes/core.test.cjs` (ferramenta de desenvolvimento, não instalador de usuário). Os testes são determinísticos e usam dados inventados. The initial pure functions are educational simulation only; no live orders or production approval. Run the same command to reproduce the checks.

Resultado nesta rodada:

```json
{
  "cycles": 100000,
  "checks": 300023,
  "fixed": 23,
  "random_checks": 300000,
  "failures": 0,
  "seed": 20261213,
  "scope": "funções puras; dados sintéticos; sem serviços, navegador ou dinheiro real"
}
```

Execução via JavaScript V8 das funções e do harness publicados; Node CLI, navegador, cinco processos, persistência, performance e multiplataforma NÃO TESTADOS. Próximos gates: inventário interno/licenças dos ZIPs, SQLite, integração Pesquisador e contrato de disponibilidade histórica, Sentinela independente, diário com hash, holdout e custos tributários versionados, UI real e instaladores. Preservar arquitetura original e protótipo.

## Evolução 2 — persistência e correção temporal (13/12/2026)

- Corrigido defeito: a versão revisada no fim do backtest podia mudar retroativamente preços de execução e patrimônio. Agora a série sintética exige versão contemporânea ao fechamento; rejeita lacunas. Não representa cotação observada na abertura real; execução continua em replay sintético, sem tributo ou slippage. Custos exigidos apenas quando há operação fictícia; proteção de faixa numérica.
- Atalaia: adaptador SQLite com chave composta, transações, idempotência, consulta temporal. Sentinela: diário append-only via API, transações, SHA-256 e checkpoint verificável, triggers contra UPDATE/DELETE. Usar arquivos de banco separados. Não é imutabilidade contra administrador do banco; checkpoint deve ser guardado fora do banco. Relógio regressivo recusa append. Verificação completa por append tem custo linear; ainda sem escala homologada.
- Node 22.13+ com node:sqlite é requisito de desenvolvimento do adaptador; ainda sem runtime empacotado. Teste de integração em disco criado, NÃO executado nesta rodada. Sem cinco serviços independentes, integração externa ou extração dos ZIPs.
- Resultados efetivos: regressão anterior 300023 verificações; nova bateria 100000 ciclos e 200009 verificações; zero falhas. Novo teste exercita cadeia com hash de teste NÃO criptográfico, não prova SHA-256 nem persistência. Reproduzir: node testes/core.test.cjs; node testes/journal.test.cjs; node testes/storage.test.cjs (este último ainda pendente de execução).

## Evolução 3 — serviços locais (13/12/2026)

Implementados pontos de entrada independentes para Plenário 47950, Atalaia 47951, Lente 47952, Provador 47953, Sentinela 47954. Contrato /v1, health autenticado, loopback IPv4, token compartilhado de 32 bytes hex, validação de Host/Origin, limites de corpo/resposta, timeout, sem CORS ou rotas de execução real. Token compartilhado não é autorização por papel; não expor na rede nem a processos não confiáveis. Lente aceita evidência textual, não OCR; Provador consome todas as revisões da Atalaia (não só snapshot) e custos ilustrativos da Sentinela, exige veto negativo; Plenário coordena estudo, sem agentes nem UI conectada. Diário disponível separadamente; estudo ainda não é gravado automaticamente. Limite de consulta 2000 registros aplicado após leitura; não é proteção completa contra bancos enormes. Não há instalador, launcher, coleta real nem homologação. 

Desenvolvimento: Node >=22.13, configurar PREGAO_TOKEN (64 hex aleatórios, não publicar) e PREGAO_DATA_DIR (diretório privado), executar em cinco terminais `node src/server.cjs sentinela`, `node src/server.cjs atalaia`, `node src/server.cjs plenario`, `node src/server.cjs provador`, `node src/server.cjs lente`. A mesma configuração deve ser usada em todos. Não executar em ambiente de produção.

Resultados: 100000 ciclos de roteamento puro, 200005 verificações, mais 500032 verificações de regressão. Sem falhas no escopo executado em V8; sockets, SQLite e processos não executados nesta rodada. Testes reproduzíveis: node testes/routes.test.cjs; node testes/http.test.cjs (integração ainda NÃO TESTADA). Próximo gate: execução real Node/SQLite e teste multiprocesso, UI e autenticação por papel.
