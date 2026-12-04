## TELA DE ESCOLHAS (menu: do Ren'Py) — até 4 opções, de qualquer tamanho
## -------------------------------------------------------------
## Como usar:
## 1. Copie este arquivo e a pasta gui/escolha/ para a pasta game/ do projeto
##    (usa as fontes da pasta fonts/ do pacote da tela do jogo).
## 2. No screens.rpy, APAGUE (ou comente) o bloco inteiro "screen choice(items):".
##
## A caixa de cada opção acompanha o texto: tem largura mínima e máxima; texto longo
## quebra em 2 (ou 3) linhas e a caixa cresce para baixo.

init python:
    ## quantas linhas o texto da opção vai ocupar (1 a 3), para escolher a caixa certa
    def escolha_linhas(texto):
        try:
            w, h = Text(texto, style="escolha_texto").size(width=874)
            return max(1, min(3, int(round(h / 47.0))))
        except Exception:
            return 1 if len(texto) <= 48 else (2 if len(texto) <= 100 else 3)

## true enquanto a tela de escolhas está aberta (usada pelo quick_menu)
default escolha_ativa = False

transform escolha_tf:
    subpixel True
    on idle:
        ease 0.14 xoffset 0
    on hover:
        ease 0.14 xoffset 10

style escolha_texto:
    font "fonts/SourceSerif4-Semibold.ttf"
    size 36
    color "#ffffff"
    outlines [(3, "#000000", 0, 0)]
    xmaximum 874
    yalign 0.5

style escolha_tecla:
    xysize (52, 46)
    padding (0, 0)
    background "gui/escolha/tecla_idle.png"
    hover_background "gui/escolha/tecla_hover.png"
    yalign 0.5

style escolha_tecla_text:
    font "fonts/Anton-Regular.ttf"
    size 24
    color "#000000"
    hover_color "#ffffff"
    align (0.5, 0.5)

screen choice(items):

    ## esconde os botões de auto/skip enquanto as escolhas estão na tela
    on "show" action SetVariable("escolha_ativa", True)
    on "hide" action SetVariable("escolha_ativa", False)

    ## escurece um pouco a cena
    add Solid("#00000047")

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 22

        for n, i in enumerate(items):
            $ linhas = escolha_linhas(i.caption)

            button:
                xalign 0.5
                xminimum 640
                xmaximum 1080
                left_padding 49
                right_padding 81
                ysize {1: 95, 2: 142, 3: 189}[linhas]
                background Frame("gui/escolha/placa_%d_idle.png" % linhas, 44, 0, 44, 0)
                hover_background Frame("gui/escolha/placa_%d_hover.png" % linhas, 44, 0, 44, 0)
                hover_foreground Transform("gui/escolha/seta.png", xpos=-74, yalign=0.5)
                action i.action
                at escolha_tf

                hbox:
                    spacing 24
                    yalign 0.5

                    frame:
                        style "escolha_tecla"
                        text str(n + 1) style "escolha_tecla_text"

                    text i.caption style "escolha_texto"

    ## Teclas 1–4 escolhem direto
    for n, i in enumerate(items[:4]):
        key str(n + 1) action i.action
