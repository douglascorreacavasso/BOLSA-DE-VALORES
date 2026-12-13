# BOLSA DE VALORES

## Contexto e histórico (06/12/2026)

*Escrito pelo Claude em 06/12/2026 (pedido do doug, 06/12 16:36: começar um programa/agente multimodal para bolsa de valores). Infraestrutura minha, não aprendizado do Nerael.*

- **Item da lista de domingo:** novo (seção acrescentada no documento em 06/12; ver o histórico abaixo).
- **Estado:** pesquisa + lista + protótipo de tela + decisão **escritos**. **Nenhum programa construído ainda.**
- **Decisão recomendada:** 5 programas pequenos (BV_MESA, BV_DADOS, BV_LEITOR, BV_LAB, BV_GUARDA) ligados por API local; aguarda o aval do doug.
- **Relatórios:** `C:\Users\Douglas\Downloads\RELATORIOS_SAIDA_CLAUDE_douglas.cavasso\06DEZ_bolsa_de_valores\`
- **Aval do doug:** página em `Downloads\Feedbacks - Bolsa de Valores PREGÃO (ajustes aplicados 07.12)` (4 itens: pedido inicial, 5 programas sem redundância, nomes novos, marcador "confiante demais"); fonte: `Feedbacks\_montar\entregasjustesolsa.json`. Aguarda o feedback dele.

### Histórico (mais novo em cima)
- 13/12: pesquisa cruzada complementar de plataformas, motores, dispositivos, fontes oficiais e critérios de aceitação registrada em `PESQUISA/PESQUISA_PROFUNDA.md`, seção 10 (commit fa12428). Somente documentação; nenhum motor novo implementado ou homologado.
- 07/12: decisões do doug aplicadas: 5 programas confirmados, nomes novos (PREGÃO = Plenário 47950, Atalaia 47951, Lente 47952, Provador 47953, Sentinela 47954), fichas dos 5 (`DECISAO\FICHAS_DOS_5_PROGRAMAS.md`), quadro de redundâncias, marcador visual "confiante/confiante demais" no protótipo (32/32), seção 42 parte 2 no documento de domingo (backup `E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_bolsa_parte2_07dez.docx`), página de Feedbacks refeita no formato novo.
- 06/12 (fim): seção **42** acrescentada no documento de domingo (backup em `E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_bolsa_06dez.docx`); correções do Pesquisador conferidas numa instância nova (rodada 3); R10 e pesquisa de tela acrescentados.
- 06/12: pesquisa online (17 buscas + 12 consultas no Pesquisador V4), lista do agente (13 papéis), protótipo HTML (10 telas, passo a passo de 17 balões, 32 conferências passaram), decisão de 5 programas, grafo GEP de estrutura (`E:\NERAEL_GEP\bolsa.gep.sqlite`, validador PASSOU) e página de avaliação em Feedbacks. Dei experiência ao Pesquisador e corrigi 4 erros dele (ver `PESQUISA\RELATORIO_DO_PESQUISADOR.md`).

## Regras do projeto
- Nenhum dinheiro real, nenhuma ordem a corretora, nenhum "compre/venda".
- Um processo pesado por vez (`FORJA\TRAVA_PROCESSO_PESADO.json`); Leitor e Laboratório pedem a vaga.
- Dados sempre com origem, licença e data de chegada.

Quem mexer neste projeto: acrescente uma linha no histórico acima (data + o que fez + onde ficou).
