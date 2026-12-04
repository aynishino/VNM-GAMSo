## AVISOS DE CONFIRMAÇÃO (versão E: faixa + plaquinhas retas)
## -------------------------------------------------------------
## Como usar:
## 1. Copie este arquivo e as pastas gui/aviso/ e fonts/ para a pasta game/ do projeto.
## 2. No screens.rpy, APAGUE (ou comente) o bloco inteiro "screen confirm(message, yes_action, no_action):"
##    (os estilos "confirm_..." podem ficar).
## 3. Pronto: sair do jogo, voltar ao menu, sobrescrever/apagar save etc. usam esta tela,
##    já com as mensagens em português (lista no fim do arquivo).

style aviso_mensagem:
    font "fonts/SourceSerif4-Semibold.ttf"
    size 38
    color "#ffffff"
    text_align 0.5
    xalign 0.5
    line_spacing 4
    xmaximum 1500

style aviso_botao:
    xysize (199, 76)
    padding (0, 0, 7, 7)
    background "gui/aviso/botao_idle.png"
    hover_background "gui/aviso/botao_hover.png"

style aviso_botao_text:
    font "fonts/Anton-Regular.ttf"
    size 50
    kerning 2.5
    color "#f2f0ea"
    hover_color "#0b0b0b"
    xalign 0.5
    yalign 0.5

screen confirm(message, yes_action, no_action):

    ## acima do selo "DIA"/menu (zorder 300), que assim fica escurecido e sem clique
    modal True
    zorder 400

    style_prefix "aviso"

    ## escurece tudo atrás
    add Solid("#00000099")

    ## faixa de ponta a ponta, com linha branca em cima e embaixo
    fixed:
        ypos 340
        ysize 400

        add Solid("#060606f0")
        add "gui/aviso/linha.png" xalign 0.5 yalign 0.0
        add "gui/aviso/linha.png" xalign 0.5 yalign 1.0

        vbox:
            align (0.5, 0.5)
            spacing 70

            text _(message) style "aviso_mensagem"

            hbox:
                xalign 0.5
                spacing 70

                button:
                    style "aviso_botao"
                    action yes_action
                    text _("SIM") style "aviso_botao_text"

                button:
                    style "aviso_botao"
                    action no_action
                    text _("NÃO") style "aviso_botao_text"

    ## Botão direito / Esc = Não
    key "game_menu" action no_action

## As mensagens em português já vêm de game/tl/None/common.rpym, por isso
## o bloco "translate None strings" do pacote foi removido (duplicaria).
