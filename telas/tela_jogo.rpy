## TELA DO JOGO: caixa de texto, nome, selo "DIA", auto/skip e menu de pausa animado
## -------------------------------------------------------------
## Como usar:
## 1. Copie este arquivo e as pastas gui/jogo/ e fonts/ para a pasta game/ do projeto.
## 2. No screens.rpy, APAGUE (ou comente) estes blocos inteiros:
##      screen say(who, what):
##      screen quick_menu():
##    (deixe as linhas "default quick_menu = True" e "config.overlay_screens.append(...)").
## 3. Pronto. O selo, o auto e o skip aparecem sempre; o botão hexagonal abre o menu.
##
## Tudo é posicionado a partir do CENTRO da tela, então funciona em 1920x1080 ou 1980x1080.

## Variável que você controla no roteiro:
##   $ dia = 2
## A cor do losango vem do jogador1 (True = azul, False = laranja), em default_boolean.rpy.
default dia = 1

define JOGO_CX = config.screen_width // 2     # centro horizontal da tela

## ---------------- estilos ----------------

style jogo_dialogue:
    font "fonts/SourceSerif4-Regular.ttf"
    size 37
    color "#ffffff"
    outlines [(3, "#000000", 0, 0)]
    line_spacing 2
    xmaximum 820

style jogo_label:
    font "fonts/SourceSerif4-Semibold.ttf"
    size 40
    color "#ffffff"
    outlines [(3, "#000000", 0, 0)]

style jogo_thought is jogo_dialogue

style jogo_dia:
    font "fonts/PermanentMarker-Regular.ttf"
    size 52
    color "#ffffff"
    kerning 1

style placa_menu_texto:
    font "fonts/Anton-Regular.ttf"
    size 50
    kerning 1.5
    color "#f2f0ea"
    hover_color "#0b0b0b"

style placa_menu_num:
    font "fonts/SpaceMono-Bold.ttf"
    size 17
    color "#8d8b85"
    hover_color "#d11205"

## ---------------- caixa de texto ----------------

## Usa fancytext (FancyText) para manter os efeitos de texto do jogo; os três
## parâmetros extras precisam existir exatamente assim.
screen say(who, what, slow_effect = slow_typewriter, slow_effect_delay = 0, always_effect = None):

    style_prefix "jogo"

    fixed:
        pos (JOGO_CX - 600, 711)
        xysize (1194, 333)

        add "gui/jogo/textbox.png"

        if who is not None:
            fixed:
                pos (116, -29)
                xysize (346, 66)
                add "gui/jogo/namebox.png"
                text who id "who" style "jogo_label" font "fonts/SourceSerif4-Semibold.ttf" size 40 color "#ffffff" outlines [(3, "#000000", 0, 0)] align (0.5, 0.5)

        fancytext what id "what" slow_effect slow_effect slow_effect_delay slow_effect_delay always_effect always_effect style "jogo_dialogue" font "fonts/SourceSerif4-Regular.ttf" size 37 color "#ffffff" outlines [(3, "#000000", 0, 0)] line_spacing 2 xsize 820 pos (199, 63)

    ## Retrato lateral (se usar side images)
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0

## ---------------- selo "DIA" + auto/skip ----------------

## true enquanto o menu de pausa está aberto (decide o ícone do botão do selo)
default menu_jogo_aberto = False
define fecha_menu_jogo = [SetVariable("menu_jogo_aberto", False), Hide("menu_jogo")]

## O selo fica numa tela própria, acima do escurecimento do menu (zorder 300),
## então não precisa de cópia dentro do menu e nunca fica escurecido nem some.
screen selo_jogo():

    zorder 300

    if quick_menu:
        use jogo_selo(menu_jogo_aberto)

init python:
    config.overlay_screens.append("selo_jogo")

screen jogo_selo(aberto=False):

    fixed:
        pos (8, 13)
        xysize (394, 112)

        add "gui/jogo/selo.png"

        if aberto:
            imagebutton:
                pos (28, 17)
                idle "gui/jogo/menu_aberto_idle.png"
                hover "gui/jogo/menu_aberto_hover.png"
                focus_mask True
                action fecha_menu_jogo
        else:
            imagebutton:
                pos (28, 17)
                idle "gui/jogo/menu_idle.png"
                hover "gui/jogo/menu_hover.png"
                focus_mask True
                action [SetVariable("menu_jogo_aberto", True), Show("menu_jogo")]

        text "DIA [dia]" style "jogo_dia" pos (138, 20)
        add ("gui/jogo/gem_azul.png" if jogador1 else "gui/jogo/gem_laranja.png") pos (314, 38)

screen quick_menu():

    zorder 100

    if quick_menu and not escolha_ativa:

        ## Skip (▶▶) e Auto (|▶). Ficam vermelhos quando estão ligados.
        imagebutton:
            pos (JOGO_CX + 504, 817)
            auto "gui/jogo/skip_%s.png"
            focus_mask True
            action Skip()

        imagebutton:
            pos (JOGO_CX + 403, 897)
            auto "gui/jogo/auto_%s.png"
            focus_mask True
            action Preference("auto-forward", "toggle")

## ---------------- menu de pausa animado ----------------

transform menu_fundo_tf:
    on show:
        alpha 0.0
        linear 0.25 alpha 1.0
    on hide:
        pause 0.34
        linear 0.24 alpha 0.0

transform menu_painel_tf(d=0.0, dh=0.30):
    on show:
        xoffset -480
        pause d
        easein 0.32 xoffset 0
    on hide:
        pause dh
        easeout 0.26 xoffset -480

## entrada/saída de cada plaquinha (d = atraso na entrada, od = atraso na saída)
transform placa_entra(d, od):
    on show:
        xoffset -620 alpha 0.0
        pause d
        easein 0.30 xoffset 22 alpha 1.0
        easeout 0.16 xoffset 0
    on hide:
        pause od
        ease 0.08 xoffset 20
        easein 0.20 xoffset -620 alpha 0.0

## inclinação + hover (endireita, desliza e cresce um pouco)
transform placa_hover(r, x):
    subpixel True
    rotate_pad False
    on idle:
        ease 0.16 rotate r xoffset x zoom 1.0
    on hover:
        ease 0.16 rotate 0 xoffset (x + 14) zoom 1.05

transform fita_tf(d):
    on show:
        alpha 0.0 zoom 1.6
        pause d
        ease 0.18 alpha 1.0 zoom 1.0
    on hide:
        linear 0.1 alpha 0.0

screen menu_jogo():

    modal True
    zorder 200

    key "game_menu" action fecha_menu_jogo

    ## escurece a cena; clicar fora fecha o menu
    button:
        xysize (config.screen_width, config.screen_height)
        background Solid("#00000080")
        action fecha_menu_jogo
        at menu_fundo_tf

    add "gui/jogo/painel_menu.png" at menu_painel_tf(0.0, 0.30)
    add "gui/jogo/separador_menu.png" pos (115, -93) at menu_painel_tf(0.0, 0.30)

    $ itens = [
        (_("HISTÓRICO"),      fecha_menu_jogo + [ShowMenu("history")]),
        (_("SALVAR"),         fecha_menu_jogo + [ShowMenu("save")]),
        (_("CARREGAR"),       fecha_menu_jogo + [ShowMenu("load")]),
        (_("PREFERÊNCIAS"),   fecha_menu_jogo + [ShowMenu("preferences")]),
        (_("MENU PRINCIPAL"), MainMenu()),
    ]
    $ inclinacoes = [-4, 3, -2.5, 3.5, -2]
    $ desvios = [0, 26, 8, 30, 4]

    for i, (rotulo, acao) in enumerate(itens):
        $ y = 196 + i * 96 + (26 if i == 4 else 0)

        fixed:
            pos (56, y)
            xysize (520, 90)
            at placa_entra(0.16 + i * 0.08, (4 - i) * 0.06)

            button:
                xysize (441, 79)
                background "gui/jogo/placa_idle.png"
                hover_background "gui/jogo/placa_hover.png"
                action acao
                at placa_hover(inclinacoes[i], desvios[i])

                fixed:
                    xysize (430, 68)
                    text rotulo style "placa_menu_texto" xpos 28 yalign 0.5
                    text ("%02d" % (i + 1)) style "placa_menu_num" xalign 1.0 xoffset -22 yalign 0.5

            ## fita adesiva na primeira e na última
            if i == 0:
                add "gui/jogo/fita_1.png" anchor (0.5, 0.5) pos (18, 14) at fita_tf(0.16 + 0.36)
            elif i == 4:
                add "gui/jogo/fita_5.png" anchor (0.5, 0.5) pos (392 + desvios[4], 1) at fita_tf(0.16 + 4 * 0.08 + 0.36)
