# Bolsa de valores: pesquisa profunda (06/12/2026)

*Escrito pelo Claude a pedido do doug (06/12/2026). Infraestrutura minha, não aprendizado do Nerael.*
*Como foi feita: 17 buscas na web (resumos dos resultados, **sem abrir cada página inteira**) + 12 consultas no Pesquisador V4 (relatório em `RELATORIO_DO_PESQUISADOR.md`). Onde a busca não achou, está escrito "não confirmado". Nada aqui é recomendação de investimento.*

---

## 1. Resumo em dez linhas

1. O assunto tem **quatro camadas**: dados (preço, balanço, notícia), análise (técnica, fundamentalista, sentimento), decisão (estratégia, risco, carteira) e execução (corretora). Os produtos do mercado quase sempre fazem bem uma ou duas camadas.
2. Os agentes de IA de bolsa mais citados (TradingAgents, FinRobot, FinGPT) **simulam uma mesa de operações com vários agentes** (analistas, pesquisadores "touro" e "urso", risco, trader). É o desenho que vale copiar, mas **sem** copiar a promessa de lucro.
3. A parte mais fraca de todos é a **prova**: levantamentos de 2026 apontam vazamento de futuro (look-ahead), que também acontece pelo que o modelo já "leu" no treino, e excesso de ajuste (overfitting). A maioria dos agentes publicados não passa de linhas de base simples quando se passa a data de corte do modelo.
4. No Brasil, **não existe API pública e gratuita de cotação em tempo real da B3**: a B3 vende dados por vendors licenciados; o que é livre são arquivos (boletins diários, séries históricas), a CVM (balanços) e o Banco Central (Selic, IPCA). Há APIs de terceiros com plano grátis (brapi, HG Brasil).
5. **Multimodal** de verdade em finanças ainda é pouco avaliado: há benchmarks de 2026 (MultiFinBen, UniFinEval, VisFinEval) que misturam texto, imagem de gráfico, PDF escaneado e, em um deles, áudio, e mostram que os modelos ainda erram muito frente a especialistas.
6. Regras do Brasil que o programa precisa **saber e respeitar**: IR (15% swing, 20% day trade, isenção de R$ 20 mil/mês só em ações à vista, não em day trade), consultoria e robô de gestão são atividades reguladas pela CVM (Resolução CVM 179/23 para consultoria).
7. Para o doug, a decisão de produto é: **o agente analisa, simula e explica; não opera com dinheiro real**. Isso também o deixa fora da obrigação de registro de gestor/consultor, mas a conferência jurídica é do doug (eu não sou advogado).

---

## 2. Dados: de onde vêm (Brasil e fora)

| Fonte | O que dá | Custo / limite | Observação honesta |
|---|---|---|---|
| **B3 for Developers / Market Data** ([b3.com.br](https://www.b3.com.br/pt_br/market-data-e-indices/servicos-de-dados/b3-for-developers/)) | dados oficiais, boletins diários, séries históricas por pregão | arquivos livres; tempo real só por vendor com contrato (política comercial 2026 v1.2 em vigor a partir de 01/11/2026) | a B3 **não** oferece API REST pública de cotação; um ofício de 12/11/2026 trata de nova política comercial das APIs da Área do Investidor (conteúdo não aparecido) |
| **brapi.dev** ([docs](https://brapi.dev/docs)) | cotação, histórico OHLCV, dividendos, fundamentos, FIIs; rotas `/api/v2/...` | grátis 15.000 req/mês; Startup 150.000; Pro 500.000; sem token só PETR4, VALE3, MGLU3, ITUB4 | histórico completo para backtest é do plano Pro; termos dizem "informativo e educacional"; **os preços exatos não apareceram** (página de 21/08/2026, conferir) |
| **HG Brasil Finance** ([hgbrasil.com](https://hgbrasil.com/docs/finance/stocks)) | ações, dividendos, moedas, Ibovespa, histórico | plano grátis e pagos (não confirmado) | terceiro, sem licença própria de B3 declarada |
| **Dados de Mercado** ([dadosdemercado.com.br](https://www.dadosdemercado.com.br/api/docs/bolsa)) | cotações, índices, fluxo de estrangeiros, dividendos | não confirmado | |
| **CVM dados abertos** ([dados.cvm.gov.br](https://dados.cvm.gov.br/)) | cadastro de companhias, DFP (anual), ITR (trimestral), FRE (formulário de referência), CSV por ano | grátis | "fatos relevantes" estruturados **não confirmado** (busca não achou o conjunto) |
| **Banco Central SGS** ([python-bcb](https://wilsonfreitas.github.io/python-bcb/sgs.html)) | Selic (série 11, diária), IPCA (433, mensal) etc. | grátis, sem chave | limite de 10 anos por consulta (desde 03/2025, segundo uma biblioteca); **uma fonte listou os códigos 432/433 de forma diferente: conferir no catálogo do SGS** |
| **yfinance** ([README](https://raw.githubusercontent.com/ranaroussi/yfinance/main/README.md)) | preço e fundamentos do Yahoo (inclui `.SA` da B3) | grátis | uso **pessoal e de pesquisa**; a licença Apache cobre o código, **não os dados**; o Yahoo pode mudar ou cortar a qualquer hora |
| **MetaTrader 5 (pacote Python)** ([PyPI](https://pypi.org/project/MetaTrader5)) | histórico e ordens da B3 (mini-índice, mini-dólar) via corretora | depende da corretora | uma página de 2022 cita XP, Clear, Rico; **conferir hoje**; só leitura de dados no nosso caso |
| **Alpaca** (paper trading) | simulação de ordens nos EUA | grátis | foco EUA, B3 improvável |
| **FRED / Alpha Vantage / Polymarket** | macro EUA, dados, mercados de previsão | vários | citados como fontes que o TradingAgents v0.3.x acrescentou |

**Ponto de projeto:** guardar tudo com **data de chegada** ("point-in-time"), porque o preço ajustado de hoje não é o que existia ontem. Isso é o que protege contra o vazamento de futuro (seção 5).

---

## 3. Aplicativos e plataformas (o que cada um faz)

### 3.1 No Brasil
| Produto | O que a busca confirmou | O que NÃO foi confirmado |
|---|---|---|
| **Status Invest** ([App Store](https://apps.apple.com/BR/app/id6444870587)) | acompanhamento de carteira, tendências, recomendações; forte em análise fundamentalista de ações brasileiras | recursos de IA |
| **Investidor10** ([guia](https://investidor10.com.br/conteudo/ferramentas-controle-de-investimento/)) | análise, gestor de carteira, patrimônio, ajuda no IR, conteúdo educativo; entre os mais lucrativos em Brasil (Sensor Tower) | |
| **B3 Bora Investir (assistente com IA)** ([Microsoft](https://news.microsoft.com/source/latam/features/ia-pt-br/brasil-b3-investimento-copilot/?lang=pt-br)) | assistente de **educação financeira**, grátis, Azure OpenAI + Azure AI Search; **não recomenda ações nem corretoras** | mudanças após 2025 |
| **B3 GPT** ([InvestNews](https://investnews.com.br/negocios/bolsa-anuncia-b3-gpt-conjunto-de-ferramentas-de-inteligencia-artificial)) | conjunto de ferramentas de IA da B3 (uso interno e educação) | detalhes |
| Fundamentus, Trademap, Clear, XP, Rico, Nubank, Warren, TradingView/Profit/Tryd | **a busca não trouxe informação** | tudo (fica para a próxima rodada, ver seção 8) |

Dado de mercado: a ANBIMA (julho/2026) diz que **9% dos investidores já usam assistentes de IA** como fonte de informação ([ANBIMA](https://international.anbima.com.br/news/ai-gains-ground-as-investment-information-source-in-brazil)).

### 3.2 No exterior
| Produto | O que a busca confirmou |
|---|---|
| **Bloomberg Terminal + ASKB** ([Bloomberg](https://professional.bloomberg.com/products/bloomberg-terminal/ai/)) | camada de IA conversacional (em beta, segundo a própria Bloomberg) que coordena vários agentes em paralelo sobre dados, notícias, pesquisa e análises dela |
| **AlphaSense** | pesquisa de documentos com IA (fonte é o site dela; promocional) |
| **Koyfin** | análise ao estilo Bloomberg a preço de varejo, fórmulas próprias e risco de carteira |
| **TradingView + Pine Script** | comunidade enorme e linguagem de indicadores; Pine é linguagem, não IA |
| Trade Ideas (Holly AI), Kensho | a busca **não confirmou** o que fazem |

---

## 4. Agentes de IA e bibliotecas (o que dá para aproveitar)

| Projeto | O que é | Para o nosso caso |
|---|---|---|
| **TradingAgents** ([arXiv 2412.20138](https://arxiv.org/pdf/2412.20138v6), [GitHub](https://github.com/TauricResearch/TradingAgents)) | mesa simulada em LangGraph: analistas (fundamentos, sentimento, notícias, técnico), pesquisadores touro/urso que debatem, trader, time de risco, gestor de portfólio aprova ou recusa; guarda log de decisões e memória | **o desenho de papéis é o modelo**. Nós trocamos o LLM de fora pelo grafo GEP e pelas peças do Nerael |
| **FinRobot** ([arXiv 2405.14767](https://arxiv.org/pdf/2405.14767)) | plataforma de agentes para análise financeira (documentos, previsão por ação) | análise de documento, não execução |
| **FinGPT** ([arXiv 2306.06031](https://arxiv.org/pdf/2306.06031)) | LLMs financeiros abertos, ajustados com instruções do domínio | **referência**; regra do doug: modelo de fora só como alvo de imitação |
| **FinBERT-PT-BR** ([HF](https://huggingface.co/turing-usp/FinBertPTBR)) | sentimento financeiro em português, treinado em 2,7 milhões de notícias de Valor, Exame e InfoMoney (2006–2021); o repositório original está marcado como descontinuado | modelo de fora: só como **gabarito** para o Nerael aprender a igualar |
| **vectorbt / backtrader / Qlib / LEAN** | backtest rápido (vectorbt), evento a evento (backtrader), pesquisa quantitativa com ML (Qlib, Microsoft), motor aberto da QuantConnect (LEAN) | **ideias de método**; o laboratório do doug terá o próprio motor |
| **Freqtrade** | robô de cripto com Telegram | **fora do escopo** (cripto, e opera de verdade) |
| **MultiFinBen** ([ACL 2026](https://aclanthology.org/2026.acl-long.770/)), **UniFinEval**, **VisFinEval** | benchmarks multimodais de finanças (texto, gráfico, PDF escaneado, áudio num deles) | **régua de teste** para o Leitor Multimodal |

---

## 5. Onde tudo isso quebra (o mais importante para o doug)

Fonte: buscas sobre viés de futuro em agentes de LLM (artigos de 2026 no arXiv: [Look-Ahead-Freedom](https://arxiv.org/pdf/2607.04958), [Summoning the Oracle](https://arxiv.org/pdf/2605.24564), [Agentic Trading](https://arxiv.org/pdf/2605.19337), [What survives honest evaluation?](https://arxiv.org/pdf/2608.27734)). *Li só os trechos devolvidos pela busca.*

1. **Vazamento por dados**: o teste usa informação que ainda não existia na data simulada.
2. **Vazamento por memória do modelo**: o LLM pode já ter "lido" o que está sendo previsto; parece previsão e é lembrança. Cuidar da entrada não resolve, está nos pesos.
3. **Excesso de tentativas**: quem testa 1.000 estratégias e mostra a melhor está mostrando sorte. Um artigo propõe **descontar o resultado pelo número de tentativas**.
4. **Não repete**: mesmo com temperatura zero a saída pode variar.
5. **Custo, taxa e deslizamento** (diferença entre o preço pedido e o executado) somem nos blogs e pesam na realidade.

**O que o programa faz a respeito (vira requisito):** dados com data de chegada; teste só no que o modelo não poderia ter visto (o grafo do Nerael é nosso, então a data de corte é conhecida); registro de cada decisão **antes** do resultado; contagem de tentativas que reduz a nota; custos e impostos do Brasil dentro do teste; **teste ao vivo em papel** (sem dinheiro) antes de qualquer confiança.

---

## 6. Regras do Brasil que entram no programa (conferir com contador e advogado)

- **IR em ações (pessoa física):** swing trade 15%; day trade 20%; isenção de R$ 20 mil de **vendas no mês** vale só para ações à vista fora do day trade (se passar, o lucro todo é tributado); opções e ETFs sem a isenção; prejuízo de day trade só compensa day trade; DARF; declaração obrigatória acima de R$ 40 mil em operações no ano. Fontes: [BB Investalk](https://investalk.bb.com.br/noticias/mercado/declarar-acoes-e-etfs), [Contábeis](https://www.contabeis.com.br/artigos/6931/tributacao-operacao-de-day-trade-e-swing-trade-bolsa-de-valores-na-pessoa-fisica/).
- **MP 1.303/2025** (alíquota única de 17,5% e fim da isenção): uma fonte diz **rejeitada pela Câmara**; outras tratam como risco. **O programa deve ter a regra de imposto como parâmetro editável com data**, não fixa.
- **CVM:** a consultoria de valores mobiliários é regida pela Resolução CVM 179/23 (revogou a Instrução 592); robôs são "consultores" (só recomendam) ou "de gestão" (investem sozinhos), e o registro depende da atividade ([Capital Aberto](https://capitalaberto.com.br/opiniao/artigos/2023/09/robos-de-investimento-podem-manipular-o-mercado)). Uma fonte cita "Resolução 19" para a mesma matéria: **conflito não resolvido**, ler o texto oficial. A CVM também estuda reduzir o escopo de consultores e criou uma divisão de tecnologia financeira (DITEC) em 2026.
- **Consequência de produto:** o agente é **ferramenta de estudo e simulação para uso pessoal do doug**. Se um dia for oferecido a terceiros, vira outro assunto (registro, suitability, aviso de risco).

---

## 7. O que a pesquisa muda no desenho

| Achado | Decisão |
|---|---|
| Mesa de papéis (TradingAgents) é o padrão | A **Mesa** tem papéis e debate touro × urso, mas cada papel é um programa/módulo com grafo próprio |
| Prova é o ponto fraco do setor | Um programa **Laboratório** separado, com prova honesta, e um **Guarda** que veta |
| Dados do Brasil são fragmentados e com licença | Um programa **Dados** que guarda a origem, a data e a licença de cada número |
| Benchmarks multimodais existem e os modelos erram | O **Leitor** lê PDF/gráfico/áudio e é medido contra o que um humano marca |
| IR e CVM mudam | Regras como tabela editável com data de vigência |
| 9% já usam IA e a B3 só educa | Espaço para um assistente que **explica o porquê** (explicabilidade pelo grafo) em vez de dar dica |

## 8. O que ficou sem pesquisar (honesto)

Fundamentus, Trademap, Clear, XP, Rico, Nubank, Warren, Profit, Tryd e TradingView por dentro; Kensho e Holly AI; Interactive Brokers e Nelogica; preços exatos de brapi; "fatos relevantes" da CVM em CSV; texto oficial da CVM sobre robôs. Há uma lista de tarefas para o Pesquisador em `RELATORIO_DO_PESQUISADOR.md`.

## 9. Pesquisa específica da tela (06/12, depois do protótipo)

- **Cor nunca sozinha** (WCAG 1.4.1, nível A): alta/baixa e estados precisam de sinal, ícone ou palavra além da cor. O protótipo já usa +/− e palavras. Fontes: [W3C – Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html), [MDN – Use of color](https://developer.mozilla.org/docs/Web/Accessibility/Understanding_WCAG/Perceivable/Use_of_color).
- **Mostrar confiança da IA não garante uso certo.** Estudo com simulador de negociação de ações (184 pessoas) mostra que a confiança muda quais informações a pessoa usa, com efeito dependente do cenário: [Tintarev et al., IUI 2023](https://iris.unica.it/retrieve/80537a46-14b7-4172-b3bf-6f5f6cd74fc5/IUI_2023.pdf). Outro estudo achou excesso de confiança na IA mesmo com a incerteza exibida; só a forma em frequência calibrada ajudou, e para novatos: [arXiv 2401.05612](https://arxiv.org/pdf/2401.05612). Confiança mal calibrada piora o uso certo e é difícil de notar: [arXiv 2402.07632](https://arxiv.org/html/2402.07632v4). Isto virou o risco **R10** da lista.
- Base escura sem preto puro: escolha de conforto visual do doug (regra da memória do projeto), não uma conclusão de estudo; não há fonte aqui.
