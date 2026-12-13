# -*- coding: utf-8 -*-
r"""Acrescenta no documento de domingo a seção 42 (parte 2): decisões do doug, nomes novos, redundância e marcador (Claude, 07/12/2026).
Reaproveita doc_domingo_bolsa_06dez.py (trava, Word fechado, backup, --teste, sem duplicar)."""
import sys
import doc_domingo_bolsa_06dez as m

m.TITULO = '42 – PREGÃO (bolsa de valores), parte 2: decisões do doug, nomes novos, fronteiras entre os 5 programas e marcador "confiante demais" (07/12/2026)'
m.BACKUP = r'E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_bolsa_parte2_07dez.docx'


def montar(d):
    estilo = next((t.style.name for t in d.tables if t.style is not None), None)
    P = d.add_paragraph
    B = lambda t: d.add_paragraph(t, style='List Bullet')

    def tabela(cab, linhas):
        t = d.add_table(rows=1, cols=len(cab))
        if estilo:
            t.style = estilo
        for i, c in enumerate(cab):
            t.rows[0].cells[i].text = c
            for r in t.rows[0].cells[i].paragraphs[0].runs:
                r.bold = True
        for l in linhas:
            cel = t.add_row().cells
            for i, c in enumerate(l):
                cel[i].text = c
        d.add_paragraph('')

    d.add_heading(m.TITULO, 1)
    P('Escrito pelo Claude em 07/12/2026, conferido contra a seção 42 de 06/12 e contra as respostas do doug. Nada do agente foi construído; mudaram a decisão, os nomes e o protótipo. Infraestrutura minha, não aprendizado do Nerael.')
    d.add_heading('42.9 O que o doug decidiu (palavras dele, resumidas)', 2)
    for t in ['Cinco programas, "bem mastigadinho", cada um um especialista, com tarefas, processamento, regras e diretrizes próprias; cuidado com redundância; juntos devem dar a impressão de um programa só.',
              'Nome: "tanto faz por hora", mais adequado e sem repetir nenhum que já temos.',
              'Aviso de confiança do Nerael: não na Sentinela; só uma marcação visual pulsante com "confiante" ou "confiante demais".']:
        B(t)
    d.add_heading('42.10 Nomes novos', 2)
    tabela(['Antes', 'Agora', 'Função', 'Porta (proposta)'], [
        ['Bolsa', 'PREGÃO', 'janela única que reúne os cinco', '-'],
        ['BV_MESA', 'Plenário', 'mesa de análise, debate e parecer, carteira de papel', '47950'],
        ['BV_DADOS', 'Atalaia', 'coleta e guarda dados com origem, licença e data', '47951'],
        ['BV_LEITOR', 'Lente', 'lê PDF, gráfico e áudio', '47952'],
        ['BV_LAB', 'Provador', 'testa regras com prova honesta', '47953'],
        ['BV_GUARDA', 'Sentinela', 'veto, tabela de imposto e diário que não se apaga', '47954'],
    ])
    P('Conferi os nomes contra este documento, a memória e as pastas de E:\PROJETOS e FORJA. "Mesa" saiu por ser conceito do Nerael; Conselho, Fita e Ensaio já aparecem em outros programas.')
    d.add_heading('42.11 Um dono para cada tarefa (sem redundância)', 2)
    tabela(['Tarefa', 'Dono único'], [
        ['Buscar dado e notícia, medir qualidade da fonte', 'Atalaia (internet só pelo Pesquisador)'],
        ['Ler PDF, gráfico e áudio (OCR é do Ocrota)', 'Lente'],
        ['Risco, limites, tabela de imposto com vigência, diário', 'Sentinela'],
        ['Backtest, tentativas, prova fora da amostra', 'Provador (sem carteira própria)'],
        ['Debate, parecer e carteira de papel', 'Plenário'],
        ['Código comum (chamada local, hash, formatos)', 'uma biblioteca só, PREGAO_COMUM'],
    ])
    P('Fichas completas (tarefas, processamento, regras, diretrizes e o que NÃO faz de cada programa): E:\PROJETOS\BOLSA DE VALORES\DECISAO\FICHAS_DOS_5_PROGRAMAS.md. Para parecerem um programa só: um iniciador abre os cinco e o Plenário hospeda a janela com abas dos outros quatro.')
    pr = m.PRINTS
    m.PRINTS = r'E:\PROJETOS\BOLSA DE VALORES\PROTOTIPO\prints'
    d.add_picture(m.jpg('10_programas.png'), width=m.Cm(15))
    P().add_run('Print 1 – Programas ligados, com os nomes novos (Plenário no centro).').italic = True
    d.add_picture(m.jpg('01_inicio.png'), width=m.Cm(15))
    P().add_run('Print 2 – Início com o marcador "confiante demais" (pulsando) e "confiante".').italic = True
    d.add_heading('42.12 Marcador "confiante / confiante demais"', 2)
    for t in ['Só visual, não bloqueia nada: "confiante" = confiança alta com prova; "confiante demais" = alta sem prova.',
              'Cores: verde #6fbf8e (confiante) e âmbar #e0b862 (confiante demais), sempre com a palavra e o símbolo ● / ◉; pulsa devagar (1,3 s) e fica parado se o sistema pede menos animação. Fonte Segoe UI, 12,5 px, peso 600.',
              'Pesquisa: cor nunca sozinha (W3C WCAG 1.4.1, https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html); mostrar confiança da IA não garante uso certo (https://arxiv.org/pdf/2401.05612).',
              'Pendente: ligar o marcador à confiança real do Nerael (conversa com ele).']:
        B(t)
    m.PRINTS = pr


m.montar = montar
if __name__ == '__main__':
    sys.exit(m.main())
