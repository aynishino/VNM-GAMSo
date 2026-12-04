## TELA "SOBRE"
## -------------------------------------------------------------
## Como usar:
## 1. Copie este arquivo e as pastas gui/sobre/ e fonts/ para a pasta game/ do projeto.
## 2. No screens.rpy, APAGUE (ou comente) o bloco inteiro "screen about():"
##    (os estilos "about_..." podem ficar).
## 3. A versão vem de config.version (options.rpy). Se você preencher gui.about
##    (também no options.rpy), esse texto aparece embaixo das licenças.

define SOBRE_CX = config.screen_width // 2

transform sobre_retornar_tf:
    subpixel True
    transform_anchor True
    anchor (0.5, 0.5)
    rotate -3
    on idle:
        ease 0.14 rotate -3 zoom 1.0
    on hover, selected_hover:
        ease 0.14 rotate -1 zoom 1.06

style sobre_titulo:
    font "fonts/PlayfairDisplay-BlackItalic.ttf"
    size 124
    color "#ffffff"

style sobre_texto:
    font "fonts/SourceSerif4-Regular.ttf"
    size 30
    color "#ffffff"
    line_spacing 6
    text_align 0.5
    xalign 0.5
    xmaximum 1000

style sobre_retornar:
    xysize (425, 120)
    left_padding 100
    right_padding 62
    background "gui/sobre/retornar_idle.png"
    hover_background "gui/sobre/retornar_hover.png"

style sobre_retornar_text:
    font "fonts/PlayfairDisplay-BlackItalic.ttf"
    size 44
    kerning 0.9
    color "#ffffff"
    hover_color "#000000"
    xalign 0.5
    yalign 0.5

screen about():

    tag menu

    add "gui/sobre/fundo.jpg" xalign 0.5

    text _("SOBRE") style "sobre_titulo" anchor (0.5, 0.5) pos (SOBRE_CX, 109)

    vbox:
        xalign 0.5
        ypos 380
        spacing 40

        text _("Versão [config.version!t]") style "sobre_texto"

        text _("Feito com {a=https://www.renpy.org/}{color=#ffffff}{u}Ren'Py{/u}{/color}{/a} [renpy.version_only].") style "sobre_texto"

        text _("Este programa contém software livre sob várias licenças, incluindo a Licença MIT e a GNU Lesser General Public License. A lista completa, com links para o código-fonte, está {a=https://www.renpy.org/l/license}{color=#ffffff}{u}aqui{/u}{/color}{/a}.") style "sobre_texto"

        if gui.about:
            text "[gui.about!t]" style "sobre_texto"

    ## Retornar
    button:
        style "sobre_retornar"
        at sobre_retornar_tf
        pos (config.screen_width - 278, 996)
        action Return()
        text _("RETORNAR") style "sobre_retornar_text"
