style char_name1_style:
    ypos 10
    color "#1338BE"

style char_name2_style:
    ypos 10
    color "#f56300"

## O texto "Jogador: nome" ficava atrás do selo "DIA" da tela de jogo (tela_jogo.rpy).
## A tela continua existindo (os roteiros ainda fazem show/hide dela), mas não desenha mais nada.
screen char_name_screen(message, jogador, okay=Return(True), cancel=Return(False)):
    null

screen energy_screen(message, jogador, okay=Return(True), cancel=Return(False)):
    if jogador1:
        vbox:
            style "char_name1_style"
            xpos 1500
            text "{color=#1338BE}Energia: [message]{/color}"
    else:
        vbox:
            style "char_name2_style"
            xpos 1500
            text "{color=#f56300}Energia: [message]{/color}"