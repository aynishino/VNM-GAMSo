## Tela de SAVE / LOAD (versão "páginas só com números")
## -------------------------------------------------------------
## Como usar:
## 1. Copie este arquivo e as pastas gui/save/ e fonts/ para a pasta game/ do projeto.
## 2. No screens.rpy, APAGUE (ou comente) o bloco inteiro "screen file_slots(title):".
##    As telas "save" e "load" do screens.rpy continuam como estão: elas chamam
##    file_slots, que agora é esta aqui. O título vira "SAVE" ou "LOAD" sozinho.
## 3. O jogo precisa estar em 1920x1080.
##
## Clique esquerdo no slot: salva/carrega.  Delete (ou botão direito do controle): apaga o save.

define SAVE_FUNDO = "gui/save/fundo.png"          # textura escura + painel vermelho + linhas
define SAVE_PERSONAGEM = "gui/save/claudia.png"   # troque para usar outra personagem na tela de load

## Tamanho da miniatura do save (16:9, cabe dentro do slot)
init 1 python:
    config.thumbnail_width = 329
    config.thumbnail_height = 185

transform retornar_tf:
    subpixel True
    transform_anchor True
    anchor (0.5, 0.5)
    rotate -3
    on idle:
        ease 0.14 rotate -3 zoom 1.0
    on hover, selected_hover:
        ease 0.14 rotate -1 zoom 1.06

style save_titulo:
    font "fonts/PlayfairDisplay-BlackItalic.ttf"
    size 172
    color "#ffffff"
    kerning 3

style save_slot:
    xysize (339, 211)
    padding (0, 0)
    background "gui/save/slot_idle.png"
    hover_background "gui/save/slot_hover.png"

style save_slot_texto:
    font "fonts/SourceSerif4-Semibold.ttf"
    size 22
    color "#ffffff"

style save_slot_vazio:
    font "fonts/SourceSerif4-Semibold.ttf"
    size 28
    color "#6d6d6d"
    hover_color "#ffffff"

style save_pagina:
    xysize (56, 72)
    padding (0, 0)
    background None
    selected_background "gui/save/marca.png"

style save_pagina_text:
    font "fonts/SourceSerif4-Semibold.ttf"
    size 38
    selected_size 50
    color "#a9a9a9"
    hover_color "#ffffff"
    selected_color "#ffffff"
    xalign 0.5
    yalign 0.5

style save_retornar:
    xysize (425, 120)
    left_padding 100
    right_padding 62
    background "gui/save/retornar_idle.png"
    hover_background "gui/save/retornar_hover.png"

style save_retornar_text:
    font "fonts/PlayfairDisplay-BlackItalic.ttf"
    size 44
    kerning 0.9
    color "#ffffff"
    hover_color "#000000"
    xalign 0.5
    yalign 0.5

screen file_slots(title):

    add SAVE_FUNDO
    add SAVE_PERSONAGEM

    ## Título (SAVE / LOAD)
    text title.upper() style "save_titulo" anchor (0.5, 0.5) pos (1348, 100)

    ## 6 slots
    grid 3 2:
        pos (815, 270)
        xspacing 13
        yspacing 32

        for i in range(6):
            $ slot = i + 1

            button:
                style "save_slot"
                action FileAction(slot)
                key "save_delete" action FileDelete(slot)

                fixed:
                    xysize (339, 211)

                    if FileLoadable(slot):
                        fixed:
                            pos (5, 5)
                            xysize (328, 200)
                            clipping True
                            add Transform(FileScreenshot(slot), xsize=328, ysize=200, fit="cover") align (0.5, 0.5)
                        add "gui/save/faixa.png" pos (5, 145)
                        text FileTime(slot, format=_("{#file_time}%d/%m/%Y  %H:%M"), empty=""):
                            style "save_slot_texto"
                            pos (20, 196) yanchor 1.0
                        $ nome = FileSaveName(slot)
                        if nome:
                            text nome style "save_slot_texto" size 18 color "#cfcfcf" pos (20, 170) yanchor 1.0
                    else:
                        text _("Vazio") style "save_slot_vazio" align (0.5, 0.5)

    ## Barra de páginas  < A Q 1 2 3 4 5 6 7 8 9 >
    hbox:
        pos (888, 780)
        spacing 14

        imagebutton:
            idle "gui/save/anterior_idle.png"
            hover "gui/save/anterior_hover.png"
            action FilePagePrevious()

        textbutton _("A") style "save_pagina" action FilePage("auto")
        textbutton _("Q") style "save_pagina" action FilePage("quick")

        for page in range(1, 10):
            textbutton "[page]" style "save_pagina" action FilePage(page)

        imagebutton:
            idle "gui/save/proxima_idle.png"
            hover "gui/save/proxima_hover.png"
            action FilePageNext()

    ## Retornar
    button:
        style "save_retornar"
        at retornar_tf
        pos (1669, 970)
        action Return()
        text _("RETORNAR") style "save_retornar_text"
