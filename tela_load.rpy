## Tela de LOAD (save espelhada, com o gato)
## -------------------------------------------------------------
## Precisa do pacote da tela de save já instalado (usa as mesmas imagens,
## fontes e estilos: slots, barra de páginas, botão retornar).
##
## Como usar:
## 1. Copie este arquivo e os arquivos de gui/save/ (fundo_load.jpg e gato.png)
##    para a pasta game/ do projeto.
## 2. No screens.rpy, dentro de "screen load():", troque a linha
##        use file_slots(_("Load"))
##    por
##        use file_slots_load(_("Load"))

define LOAD_FUNDO_TELA = "gui/save/fundo_load.png"
define LOAD_PERSONAGEM_TELA = "gui/save/gato.png"

transform retornar_load_tf:
    subpixel True
    transform_anchor True
    anchor (0.5, 0.5)
    rotate 3
    on idle:
        ease 0.14 rotate 3 zoom 1.0
    on hover, selected_hover:
        ease 0.14 rotate 1 zoom 1.06

screen file_slots_load(title):

    add LOAD_FUNDO_TELA
    add LOAD_PERSONAGEM_TELA

    text title.upper():
        style "save_titulo"
        outlines [(4, "#000000", 0, 0)]
        anchor (0.5, 0.5)
        pos (572, 100)

    ## 6 slots
    grid 3 2:
        pos (62, 270)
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
        pos (136, 780)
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
        at retornar_load_tf
        pos (251, 970)
        action Return()
        text _("RETORNAR") style "save_retornar_text"
