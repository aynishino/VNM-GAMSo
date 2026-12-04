## TRANSIÇÕES ENTRE TELAS
## -------------------------------------------------------------
## Quatro transições prontas (as mesmas do canvas):
##   trans_laminas   1 · Lâmina      faixa vermelha inclinada cruza a tela      (~0,8 s)
##   trans_faixas    2 · Faixas      faixas preto/vermelho em cascata            (~0,76 s)
##   trans_pincelada 3 · Pincelada   bloco preto com o separador de pincel       (~0,9 s)
##   trans_recorte   4 · Recorte     a tela nova entra em 3 tiras diagonais      (~0,6 s)
##
## Como usar:
## 1. Copie este arquivo e a pasta gui/transicao/ para a pasta game/ do projeto.
## 2. Pronto: a transição escolhida em TRANSICAO_MENUS passa a ser usada ao entrar,
##    sair e trocar entre os menus (save, load, preferências, histórico) e ao ir do
##    menu principal para eles. Não precisa mexer no options.rpy.
## 3. Para trocar, mude só a linha "TRANSICAO_MENUS = ..." abaixo (ex.: trans_pincelada).
##    Também dá para usar no roteiro:  scene bg deserto with trans_laminas

init 1 python:
    TRANSICAO_MENUS = trans_faixas                 # <- troque aqui

    config.enter_transition = TRANSICAO_MENUS      # jogo -> menu (save/load/pref/histórico)
    config.exit_transition = TRANSICAO_MENUS       # menu -> jogo
    config.intra_transition = TRANSICAO_MENUS      # trocar de tela dentro do menu
    config.main_game_transition = TRANSICAO_MENUS  # menu principal -> save/load/pref
    config.game_main_transition = TRANSICAO_MENUS  # voltar ao menu principal


## ---------- 2 · Faixas ----------
transform faixa_tf(img, i):
    img
    xpos -132 ypos (i * 180 - 3)
    xoffset 2100
    pause (i * 0.019)
    easein 0.24 xoffset -200
    pause 0.12
    easeout 0.22 xoffset -2700

transform trans_faixas(new_widget=None, old_widget=None):
    delay 0.76
    contains:
        old_widget
        pause 0.34
        new_widget
    contains:
        faixa_tf("gui/transicao/faixa_preta.png", 0)
    contains:
        faixa_tf("gui/transicao/faixa_vermelha.png", 1)
    contains:
        faixa_tf("gui/transicao/faixa_preta.png", 2)
    contains:
        faixa_tf("gui/transicao/faixa_vermelha.png", 3)
    contains:
        faixa_tf("gui/transicao/faixa_preta.png", 4)
    contains:
        faixa_tf("gui/transicao/faixa_vermelha.png", 5)


## ---------- 1 · Lâmina ----------
transform lamina_tf(img, d):
    img
    xpos -186 ypos -200
    xoffset -2900
    pause d
    easein 0.31 xoffset -380
    pause 0.12
    easeout 0.35 xoffset 2500

transform trans_laminas(new_widget=None, old_widget=None):
    delay 0.86
    contains:
        old_widget
        pause 0.37
        new_widget
    contains:
        lamina_tf("gui/transicao/lamina_preta.png", 0.06)
    contains:
        lamina_tf("gui/transicao/lamina_vermelha.png", 0.0)


## ---------- 3 · Pincelada ----------
transform trans_pincelada(new_widget=None, old_widget=None):
    delay 0.88
    contains:
        old_widget
        pause 0.42
        new_widget
    contains:
        "gui/transicao/pincelada.png"
        xoffset -3100
        easein 0.36 xoffset -360
        pause 0.12
        easeout 0.38 xoffset 2400


## ---------- 4 · Recorte ----------
transform recorte_tf(new_widget, i, lado):
    Fixed(AlphaMask(new_widget, "gui/transicao/recorte_mascara_%d.png" % i), "gui/transicao/recorte_borda_%d.png" % i)
    xoffset (lado * 2100)
    pause ((i - 1) * 0.08)
    easein 0.32 xoffset (-lado * 30)
    ease 0.10 xoffset 0

transform trans_recorte(new_widget=None, old_widget=None):
    delay 0.64
    contains:
        old_widget
        pause 0.60
        new_widget
    contains:
        recorte_tf(new_widget, 1, -1)
    contains:
        recorte_tf(new_widget, 2, 1)
    contains:
        recorte_tf(new_widget, 3, -1)
