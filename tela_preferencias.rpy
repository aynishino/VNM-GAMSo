## Tela de PREFERÊNCIAS (versão A: sem laterais, caixinhas de marcar)
## -------------------------------------------------------------
## Como usar:
## 1. Copie este arquivo e as pastas gui/pref/ e fonts/ para a pasta game/ do projeto.
##    (Se você instalou o pacote da versão B antes, este arquivo substitui o dela.)
## 2. No screens.rpy, APAGUE (ou comente) o bloco inteiro "screen preferences():"
##    (vai até a próxima linha que começa com "style" ou "screen").
## 3. O jogo precisa estar em 1920x1080.

transform pref_retornar_tf:
    subpixel True
    transform_anchor True
    anchor (0.5, 0.5)
    rotate -3
    on idle:
        ease 0.14 rotate -3 zoom 1.0
    on hover, selected_hover:
        ease 0.14 rotate -1 zoom 1.06

style pref_titulo:
    font "fonts/PlayfairDisplay-BlackItalic.ttf"
    size 124
    color "#ffffff"

style pref_cabecalho:
    font "fonts/PlayfairDisplay-BlackItalic.ttf"
    size 44
    color "#ffffff"

style pref_rotulo:
    font "fonts/SourceSerif4-Semibold.ttf"
    size 28
    color "#e6e6e6"

## Opção com caixinha: a caixinha é o fundo do botão (fica à esquerda), o texto vem depois
style pref_opcao:
    ysize 44
    left_padding 48
    right_padding 6
    background "gui/pref/caixa_vazia.png"
    hover_background "gui/pref/caixa_vazia_hover.png"
    selected_background "gui/pref/caixa_marcada.png"
    selected_hover_background "gui/pref/caixa_marcada_hover.png"

style pref_opcao_text:
    font "fonts/SourceSerif4-Semibold.ttf"
    size 30
    color "#a9a9a9"
    hover_color "#ffffff"
    selected_color "#ffffff"
    yalign 0.5

style pref_testar:
    background Frame("gui/pref/testar.png", 8, 8, 8, 8)
    hover_background Frame("gui/pref/testar_hover.png", 8, 8, 8, 8)
    left_padding 18
    right_padding 22
    top_padding 6
    bottom_padding 10
    yalign 0.5

style pref_testar_text:
    font "fonts/PlayfairDisplay-BlackItalic.ttf"
    size 24
    color "#ffffff"
    hover_color "#000000"

style pref_barra:
    xsize 550
    ysize 48
    left_bar Frame("gui/pref/trilho_cheio.png", 0, 0, 0, 0)
    right_bar Frame("gui/pref/trilho_vazio.png", 0, 0, 0, 0)
    thumb "gui/pref/marcador.png"
    thumb_offset 20

style pref_retornar:
    xysize (425, 120)
    left_padding 100
    right_padding 62
    background "gui/pref/retornar_idle.png"
    hover_background "gui/pref/retornar_hover.png"

style pref_retornar_text:
    font "fonts/PlayfairDisplay-BlackItalic.ttf"
    size 44
    kerning 0.9
    color "#ffffff"
    hover_color "#000000"
    xalign 0.5
    yalign 0.5


screen preferences():

    tag menu

    add "gui/pref/fundo_a.jpg"

    text _("PREFERÊNCIAS") style "pref_titulo" anchor (0.5, 0.5) pos (960, 109)

    ## ---- Opções ----
    $ grupos = [
        (_("Tela"), [
            (_("Janela"), Preference("display", "window")),
            (_("Tela cheia"), Preference("display", "fullscreen")),
        ]),
        (_("Voltar (rollback)"), [
            (_("Desativado"), Preference("rollback side", "disable")),
            (_("Esquerda"), Preference("rollback side", "left")),
            (_("Direita"), Preference("rollback side", "right")),
        ]),
        (_("Pular"), [
            (_("Texto não lido"), Preference("skip", "toggle")),
            (_("Após escolhas"), Preference("after choices", "toggle")),
            (_("Transições"), InvertSelected(Preference("transitions", "toggle"))),
        ]),
    ]

    for g, (cabecalho, opcoes) in enumerate(grupos):
        vbox:
            pos (370 + g * 407, 250)
            spacing 14

            text cabecalho style "pref_cabecalho"
            null height 2

            for rotulo, acao in opcoes:
                textbutton rotulo style "pref_opcao" action acao

    ## linha fina separando opções e sliders
    add Solid("#ffffff2e") pos (370, 566) xysize (1180, 2)

    ## ---- Sliders ----
    ## coluna da esquerda
    vbox:
        pos (370, 600)
        spacing 10
        text _("Velocidade do texto") style "pref_rotulo"
        bar value Preference("text speed") style "pref_barra"

    vbox:
        pos (370, 714)
        spacing 10
        text _("Tempo do avanço automático") style "pref_rotulo"
        bar value Preference("auto-forward time") style "pref_barra"

    textbutton _("Silenciar tudo"):
        style "pref_opcao"
        pos (370, 872)
        action Preference("all mute", "toggle")

    ## coluna da direita
    if config.has_music:
        vbox:
            pos (1000, 600)
            spacing 10
            text _("Volume da música") style "pref_rotulo"
            bar value Preference("music volume") style "pref_barra"

    if config.has_sound:
        vbox:
            pos (1000, 714)
            spacing 10
            text _("Volume dos efeitos") style "pref_rotulo"
            bar value Preference("sound volume") style "pref_barra"

    if config.has_voice:
        vbox:
            pos (1000, 828)
            spacing 10
            text _("Volume da voz") style "pref_rotulo"
            hbox:
                spacing 18
                bar value Preference("voice volume") style "pref_barra" xsize 400
                textbutton _("TESTAR") style "pref_testar" action Play("voice", config.sample_voice)

    ## ---- Retornar ----
    button:
        style "pref_retornar"
        at pref_retornar_tf
        pos (1651, 988)
        action Return()
        text _("RETORNAR") style "pref_retornar_text"
