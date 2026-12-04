## TELA DE DIGITAR O NOME (renpy.input) — versão F
## -------------------------------------------------------------
## Como usar:
## 1. Copie este arquivo e as pastas gui/nome/ e fonts/ para a pasta game/ do projeto.
## 2. No screens.rpy, APAGUE (ou comente) o bloco inteiro "screen input(prompt):"
##    (os estilos "input_..." podem ficar).
## 3. No roteiro, pergunte assim (a palavra colorida usa as cores dos jogadores):
##
##      $ jogador_ativo = "azul"
##      $ nome_azul = renpy.input("Qual o nome do jogador {color=[COR_AZUL]}azul{/color}?", length=14).strip() or "Azul"
##
##      $ jogador_ativo = "laranja"
##      $ nome_laranja = renpy.input("Qual o nome do jogador {color=[COR_LARANJA]}laranja{/color}?", length=14).strip() or "Laranja"
##
##    O cursor de digitação usa a cor de jogador_ativo (a mesma variável do losango do selo).
##    Enter ou o botão CONFIRMAR enviam o nome.

define COR_AZUL = "#00a4ff"
define COR_LARANJA = "#ff8a00"

init python:
    def nome_cor_caret():
        try:
            cor = COR_LARANJA if store.jogador_ativo == "laranja" else COR_AZUL
        except Exception:
            cor = COR_AZUL
        return Text("|", font="fonts/SourceSerif4-Semibold.ttf", size=44, color=cor)

    ## Botão CONFIRMAR: devolve o que está escrito no campo (igual a apertar Enter)
    def nome_confirmar():
        w = renpy.get_widget("input", "input")
        if w is not None:
            return w.content
        return None

style nome_pergunta:
    font "fonts/SourceSerif4-Semibold.ttf"
    size 40
    color "#ffffff"
    text_align 0.5
    xalign 0.5
    xmaximum 1500

style nome_campo:
    xysize (680, 74)
    background Solid("#f2f0ea")
    padding (26, 0, 26, 0)

style nome_input:
    font "fonts/SourceSerif4-Semibold.ttf"
    size 44
    color "#111111"
    yalign 0.5
    xmaximum 628

style nome_botao:
    xysize (311, 69)
    padding (0, 0, 10, 10)
    background "gui/nome/confirmar_idle.png"
    hover_background "gui/nome/confirmar_hover.png"
    yalign 0.5

style nome_botao_text:
    font "fonts/Anton-Regular.ttf"
    size 44
    kerning 2.2
    color "#f2f0ea"
    hover_color "#0b0b0b"
    xalign 0.5
    yalign 0.5

screen input(prompt):

    style_prefix "nome"

    ## escurece a cena
    add Solid("#00000099")

    ## faixa de ponta a ponta
    fixed:
        ypos 330
        ysize 420

        add Solid("#060606f0")
        add "gui/nome/linha.png" xalign 0.5 yalign 0.0
        add "gui/nome/linha.png" xalign 0.5 yalign 1.0

        vbox:
            align (0.5, 0.5)
            spacing 36

            text prompt style "nome_pergunta"

            hbox:
                xalign 0.5
                spacing 40

                frame:
                    style "nome_campo"
                    input id "input" style "nome_input" caret nome_cor_caret()

                button:
                    style "nome_botao"
                    action Function(nome_confirmar)
                    text _("CONFIRMAR") style "nome_botao_text"
