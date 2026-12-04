## TELA DE HISTÓRICO (versão F: etiqueta inclinada + balão)
## -------------------------------------------------------------
## Como usar:
## 1. Copie este arquivo e as pastas gui/historico/ e fonts/ para a pasta game/ do projeto.
## 2. No screens.rpy, APAGUE (ou comente) o bloco inteiro "screen history():"
##    (as linhas "define config.history_length = 250" e os estilos "history_..."
##    podem ficar).
## 3. Funciona em 1920 ou 1980 de largura (centralizado), 1080 de altura.

define HIST_CX = config.screen_width // 2

transform hist_etiqueta_tf:
    rotate -3
    rotate_pad False

transform hist_inclina(r):
    rotate r
    rotate_pad False

transform hist_retornar_tf:
    subpixel True
    transform_anchor True
    anchor (0.5, 0.5)
    rotate -3
    on idle:
        ease 0.14 rotate -3 zoom 1.0
    on hover, selected_hover:
        ease 0.14 rotate -1 zoom 1.06

style hist_titulo:
    font "fonts/PlayfairDisplay-BlackItalic.ttf"
    size 124
    color "#ffffff"

style hist_etiqueta:
    background Frame("gui/historico/etiqueta.png", 4, 4, 10, 10)
    padding (20, 4, 26, 10)

style hist_etiqueta_text:
    font "fonts/Anton-Regular.ttf"
    size 32
    kerning 1.2
    color "#f2f0ea"

style hist_balao:
    background Frame("gui/historico/balao.png", 30, 30, 34, 34)
    padding (30, 16, 38, 26)
    xsize 1010

style hist_balao_narracao is hist_balao:
    background Frame("gui/historico/balao_narracao.png", 30, 30, 34, 34)

style hist_fala:
    font "fonts/SourceSerif4-Regular.ttf"
    size 32
    color "#111111"
    line_spacing 5

style hist_narracao is hist_fala:
    color "#d8d6d0"
    italic True

style hist_barra:
    bar_vertical True
    bar_invert True
    xsize 14
    base_bar Frame("gui/historico/barra_trilho.png", 0, 0, 0, 0)
    ## O cursor tem altura mínima: com histórico longo o tamanho proporcional
    ## ficava de poucos pixels e a barra vermelha sumia.
    thumb Window(Null(), background=Frame("gui/historico/barra_cursor.png", 0, 4, 0, 4), xfill=True, yminimum=70)

style hist_retornar:
    xysize (425, 120)
    left_padding 100
    right_padding 62
    background "gui/historico/retornar_idle.png"
    hover_background "gui/historico/retornar_hover.png"

style hist_retornar_text:
    font "fonts/PlayfairDisplay-BlackItalic.ttf"
    size 44
    kerning 0.9
    color "#ffffff"
    hover_color "#000000"
    xalign 0.5
    yalign 0.5


screen history():

    tag menu

    ## Evita que o histórico mostre a si mesmo enquanto está aberto
    predict False

    add "gui/historico/fundo.jpg" xalign 0.5

    text _("HISTÓRICO") style "hist_titulo" anchor (0.5, 0.5) pos (HIST_CX, 109)

    $ inclinacoes = [-0.6, 0.5, -0.3, 0.7]

    viewport id "hist_vp":
        pos (HIST_CX - 700, 236)
        xysize (1370, 680)
        mousewheel True
        draggable True
        yinitial 1.0

        vbox:
            spacing 18
            xsize 1340

            if not _history_list:
                text _("O histórico ainda está vazio.") style "hist_narracao" color "#d8d6d0"

            for n, h in enumerate(_history_list):

                hbox:
                    spacing 4

                    ## coluna do nome (etiqueta preta inclinada)
                    fixed:
                        xsize 260
                        ysize 64
                        if h.who:
                            frame:
                                style "hist_etiqueta"
                                xalign 1.0
                                ypos 10
                                at hist_etiqueta_tf
                                text h.who.upper() style "hist_etiqueta_text"

                    ## balão (fala) ou caixa escura (narração)
                    ## A inclinação recorta tudo que passa da caixa (rotate_pad False), então
                    ## o bloco ganha uma margem em volta (padding) onde cabem o rabicho,
                    ## os cantos girados e a sombra.
                    frame:
                        background None
                        padding (40, 10, 16, 14)
                        at hist_inclina(inclinacoes[n % 4])

                        fixed:
                            fit_first True

                            if h.who:
                                frame:
                                    style "hist_balao"
                                    text h.what style "hist_fala" substitute False
                                add "gui/historico/rabicho.png" pos (-38, 16)
                            else:
                                frame:
                                    style "hist_balao_narracao"
                                    text h.what style "hist_narracao" substitute False

    vbar value YScrollValue("hist_vp") style "hist_barra" pos (HIST_CX + 680, 236) ysize 680

    ## Retornar
    button:
        style "hist_retornar"
        at hist_retornar_tf
        pos (config.screen_width - 278, 996)
        action Return()
        text _("RETORNAR") style "hist_retornar_text"
