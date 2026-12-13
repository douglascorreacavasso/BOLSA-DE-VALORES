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
