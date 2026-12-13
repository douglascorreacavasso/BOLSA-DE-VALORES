# -*- coding: utf-8 -*-
r"""Acrescenta no documento único da lista de domingo a seção "42 – BOLSA DE VALORES" (Claude, 06/12/2026).
Regra do doug: toda tela nova entra no documento com print, explicação, fontes e estilos usados, e pesquisa online.
- Só ACRESCENTA no fim; não mexe no que existe; não duplica.
- Trava FORJA\TRAVA_DOCUMENTO_DOMINGO.json (uma conversa por vez; abandonada após 20 min). Word aberto: sai sem mexer.
- Backup antes: E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_bolsa_06dez.docx.
- --teste: trabalha numa cópia."""
import json
import os
import shutil
import subprocess
import sys
import time

import docx
from docx.shared import Cm
from PIL import Image

DOC = r'C:\Users\Douglas\Downloads\LISTA DESENVOLVER DOMINGO 9.00 - DESENVOLVIMENTO.docx'
TRAVA = r'C:\Users\Douglas\Downloads\ARCH-NEURAL 3D-MNLS v3\FORJA\TRAVA_DOCUMENTO_DOMINGO.json'
BACKUP = r'E:\BACKUPS_CLAUDE\LISTA_DOMINGO_antes_bolsa_06dez.docx'
BASE = r'E:\PROJETOS\BOLSA DE VALORES'
PRINTS = BASE + r'\PROTOTIPO\prints'
EU = 'thread Bolsa de Valores (Claude)'
TITULO = '42 – BOLSA DE VALORES – agente multimodal do mercado de ações (novo, 06/12/2026): lista, decisão e protótipo de tela'


def jpg(nome, larg=900):
    src = os.path.join(PRINTS, nome)
    dst = os.path.join(PRINTS, os.path.splitext(nome)[0] + '_doc.jpg')
    im = Image.open(src).convert('RGB')
    if im.width > larg:
        im = im.resize((larg, int(im.height * larg / im.width)))
    im.save(dst, quality=82)
    return dst


def montar(d):
    estilo_tab = next((t.style.name for t in d.tables if t.style is not None), None)
    H1, H2 = (lambda t: d.add_heading(t, 1)), (lambda t: d.add_heading(t, 2))
    P = d.add_paragraph
    B = lambda t: d.add_paragraph(t, style='List Bullet')

    def tabela(cab, linhas):
        t = d.add_table(rows=1, cols=len(cab))
        if estilo_tab:
            t.style = estilo_tab
        for i, c in enumerate(cab):
            t.rows[0].cells[i].text = c
            for run in t.rows[0].cells[i].paragraphs[0].runs:
                run.bold = True
        for l in linhas:
            cel = t.add_row().cells
            for i, c in enumerate(l):
                cel[i].text = c
        d.add_paragraph('')

    def foto(nome, legenda, cm=15):
        d.add_picture(jpg(nome), width=Cm(cm))
        P().add_run(legenda).italic = True

    H1(TITULO)
    P('Escrito pelo Claude em 06/12/2026, a pedido do doug (16:36): começar um programa/agente multimodal do mercado de ações. '
      'Entregue só PESQUISA, LISTA, DECISÃO e PROTÓTIPO DE TELA; nada do agente foi construído ainda. '
      'Regra de ouro: NADA de operar com dinheiro real. Infraestrutura minha; nada disto é aprendizado autônomo do Nerael.')

    H2('42.1 Onde está tudo (pasta E:\\PROJETOS\\BOLSA DE VALORES)')
    tabela(['O quê', 'Arquivo'], [
        ['Pesquisa profunda (17 buscas, com fontes e "não confirmado" onde não deu para checar)', r'PESQUISA\PESQUISA_PROFUNDA.md'],
        ['Experiência dada ao Pesquisador e erros dele corrigidos', r'PESQUISA\RELATORIO_DO_PESQUISADOR.md'],
        ['Lista do que o agente terá (13 papéis, ferramentas, multimodal, 9 telas, riscos R1–R10)', r'LISTA_DO_AGENTE.md'],
        ['Decisão: um programa ou vários (e como se ligam)', r'DECISAO\DECISAO_UM_OU_VARIOS.md'],
        ['Protótipo de tela (HTML, abre sem servidor; F1 = passo a passo com balões)', r'PROTOTIPO\index.html'],
        ['Manual curto do protótipo', r'MANUAL_DO_PROTOTIPO.md'],
        ['Camada GEP (27 nós, 29 ligações, 5 variáveis propostas)', r'GEP\gravar_grafo_bolsa.py → E:\NERAEL_GEP\bolsa.gep.sqlite'],
        ['Página de avaliação do doug (🎤 + 📍 + ✅❌🟡)', r'Downloads\Feedbacks\23 - Bolsa de Valores (protótipo, lista e decisão 06.12)'],
    ])

    H2('42.2 Decisão: 5 programas pequenos, não um só')
    P('Recomendação: BV_MESA (a mesa, onde ficam os 13 papéis de análise), BV_DADOS (cotações e documentos), BV_LEITOR (gráficos, '
      'balanços e notícias em imagem/PDF), BV_LAB (testar estratégias no passado) e BV_GUARDA (veto e diário imutável). '
      'Ligados por HTTP local 127.0.0.1, no mesmo molde do VA ↔ Pesquisador, e reaproveitando Pesquisador, MCR, Ocrota e OTA. '
      'Plano B: 2 programas. Motivos: ritmos diferentes, recurso pesado isolado, o GUARDA precisa ser independente de quem opera, '
      'falha isolada e entrega por etapas. As portas 47950–47954 são PROPOSTAS (não conferi se estão livres). '
      'Três decisões ficam com o doug (estão no fim de DECISAO_UM_OU_VARIOS.md).')

    H2('42.3 Telas do protótipo (print)')
    foto('01_inicio.png', 'Print 1 – Início: faixa "🔒 sem dinheiro real", resumo do dia e atalhos.')
    foto('04_mesa.png', 'Print 2 – Mesa: os papéis de análise, cada um com a sua opinião e a dúvida declarada.')
    foto('05_lab_testado.png', 'Print 3 – Laboratório: teste de estratégia no passado (números são "X": nenhum resultado foi medido).')
    foto('10_programas.png', 'Print 4 – Programas: diagrama com a Mesa no centro e as ligações entre os 5 programas e os já existentes.')
    foto('tour_05.png', 'Print 5 – Passo a passo com balões (F1): aponta cada parte da tela.')

    H2('42.4 Como o protótipo foi testado')
    P('Bancada com Playwright, em PC (1440×900) e celular deitado (844×390): 32 de 32 conferências passaram '
      '(sem texto estourando, sem rolagem lateral, balões do tour dentro da tela, abas trocando). Isto prova a TELA, não o agente. '
      'Resultado em PROTOTIPO\\testes\\RESULTADO_BANCADA.json. Os tickers (ABCD3, MODL4…) são inventados de propósito.')

    H2('42.5 Fontes (tipos de letra)')
    tabela(['Uso', 'Fonte', 'Tamanho'], [
        ['Texto e botões', 'Segoe UI (cai para a do sistema)', '14 a 15 px'],
        ['Números, tickers e valores', 'Cascadia Mono, depois Consolas, com algarismos de largura igual', '13 a 14 px'],
        ['Títulos das telas', 'Segoe UI, peso 600', '18 a 22 px'],
        ['Rótulos', 'Segoe UI em maiúsculas com espaço entre letras', '11 a 12 px'],
    ])

    H2('42.6 Estilos')
    tabela(['Peça', 'Cor', 'Por quê'], [
        ['Fundo / painel', '#14161c / #1c1f27', 'escuro suave, não preto puro (conforto visual do doug)'],
        ['Texto', '#e6e3da', 'branco quente, contraste alto sem brilho'],
        ['Destaque', '#e0b862', 'dourado calmo'],
        ['Alta / baixa / informação', '#6fbf8e / #d9777a / #7aa7d9', 'sempre com sinal (+/−) ou palavra, nunca só a cor (verde/vermelho)'],
        ['Faixa de proteção', '🔒 "sem dinheiro real"', 'sempre visível'],
    ])
    for t in ['Dicas em balão ao passar o mouse e passo a passo de 17 balões (motor comum tour.js, tecla F1).',
              'Nenhum número de resultado inventado: onde ainda não há medida, aparece "X".',
              'Celular deitado (padrão comum): mesmas telas, abas rolam sem estourar.']:
        B(t)

    H2('42.7 Pesquisa online feita (resumo; fontes completas em PESQUISA_PROFUNDA.md)')
    tabela(['Assunto', 'O que foi aproveitado', 'Fonte'], [
        ['Agentes de IA do setor', 'TradingAgents e FinRobot (papéis como numa corretora), FinGPT/FinBERT-PT-BR para texto', 'ver PESQUISA_PROFUNDA.md (links por item)'],
        ['Erro clássico de teste', 'vazamento do futuro (look-ahead) e sobreajuste por muitas tentativas: o LAB precisa cortar no tempo e contar tentativas', 'PESQUISA_PROFUNDA.md, seção de riscos'],
        ['Dados no Brasil', 'a B3 não tem API pública gratuita em tempo real; usar CVM dados abertos, BCB SGS e brapi (com limites declarados)', 'dados.cvm.gov.br; api.bcb.gov.br; brapi.dev'],
        ['Regra', 'CVM Res. 179/23 e imposto sobre ganhos (15% / 20%): conferir com contador/advogado, as fontes se contradizem', 'gov.br/cvm'],
        ['Tela: cor', 'cor nunca sozinha (WCAG 1.4.1): alta/baixa com sinal +/− ou palavra', 'https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html'],
        ['Tela: confiança da IA', 'mostrar confiança não garante uso certo; só a forma em frequência calibrada ajudou (novatos); virou o risco R10', 'https://arxiv.org/pdf/2401.05612 ; https://iris.unica.it/retrieve/80537a46-14b7-4172-b3bf-6f5f6cd74fc5/IUI_2023.pdf'],
    ])
    P('A base escura sem preto puro é escolha de conforto visual do doug, não conclusão de estudo.')
    P('Ainda NÃO pesquisado (ficou como tarefa para o Pesquisador): Fundamentus, Trademap, Clear, XP, Rico, Nubank, Warren, Profit, Tryd, '
      'TradingView, Kensho, Holly AI, IBKR, Nelogica, preços do brapi, fatos relevantes da CVM.')

    H2('42.8 Limites honestos')
    for t in ['Não existe agente funcionando: só pesquisa, lista, decisão, protótipo e grafo GEP.',
              'Nenhuma estratégia foi testada; nenhum número de ganho existe.',
              'Pontos de lei e imposto precisam de contador ou advogado.',
              'Portas dos programas propostas e não conferidas.']:
        B(t)


def main():
    teste = '--teste' in sys.argv
    doc = DOC
    if teste:
        doc = os.path.join(os.environ.get('TEMP', '.'), 'domingo_teste_bolsa.docx')
        shutil.copy2(DOC, doc)
    else:
        fim = time.time() + 40 * 60
        while os.path.exists(TRAVA):
            try:
                t = json.load(open(TRAVA, encoding='utf-8'))
            except (ValueError, OSError):
                t = {}
            if t.get('dono') == EU or time.time() - os.path.getmtime(TRAVA) >= 20 * 60:
                break
            if time.time() > fim:
                print('TRAVADO por', t.get('dono'), '- esperei 40 min e não mexi')
                return 2
            time.sleep(20)
        r = subprocess.run(['powershell', '-NoProfile', '-Command', '(Get-Process WINWORD -ErrorAction SilentlyContinue | Measure-Object).Count'],
                           capture_output=True, text=True)
        if r.stdout.strip() not in ('0', ''):
            print('Word aberto - não mexi')
            return 3
        with open(TRAVA, 'w', encoding='utf-8') as fh:
            json.dump({'dono': EU, 'desde': time.strftime('%Y-%m-%dT%H:%M:%S'), 'o_que': 'acrescentar seção 42 – Bolsa de Valores no fim'}, fh, ensure_ascii=False)
    try:
        d = docx.Document(doc)
        if any(p.text.startswith(TITULO[:30]) for p in d.paragraphs):
            print('seção já existe - não dupliquei')
            return 0
        if not teste:
            os.makedirs(os.path.dirname(BACKUP), exist_ok=True)
            shutil.copy2(DOC, BACKUP)
        n0 = len(d.paragraphs)
        montar(d)
        d.save(doc)
        d2 = docx.Document(doc)
        ok = sum(1 for p in d2.paragraphs if p.text.startswith(TITULO[:30]))
        print(f'{"TESTE em cópia" if teste else "documento"}: parágrafos {n0} → {len(d2.paragraphs)}; imagens {len(d2.inline_shapes)}; seção nova {ok}/1')
        return 0 if ok == 1 else 1
    finally:
        if not teste and os.path.exists(TRAVA):
            try:
                if json.load(open(TRAVA, encoding='utf-8')).get('dono') == EU:
                    os.remove(TRAVA)
            except Exception:
                pass


if __name__ == '__main__':
    sys.exit(main())
