## Menu principal com "plaquinhas" (versão E)
## -------------------------------------------------------------
## Como usar:
## 1. Copie a pasta gui/menu/ e este arquivo para a pasta game/ do seu projeto.
## 2. Copie também a pasta fonts/ (Anton e IBM Plex Mono, licença OFL, uso livre em jogos).
## 3. No screens.rpy, APAGUE (ou comente) o bloco original "screen main_menu():"
##    para não ficar com duas telas de mesmo nome.
## 4. Ajuste MENU_FUNDO para a imagem do seu fundo (sala + personagem + logo,
##    sem o texto do menu antigo).

define MENU_FUNDO = "gui/main_menu.png"
define MENU_PAD = 26          # margem transparente em volta de cada placa nos PNGs
define MENU_ALTURA = 71       # altura da placa
define MENU_CENTRO_X = 1520   # centro horizontal da coluna de botões
define MENU_TOPO = 474        # topo da primeira placa
define MENU_PASSO = 99        # distância vertical entre placas (altura + espaço)

init python:
    class Placa(object):
        def __init__(self, texto, largura, desvio, inclinacao, enfeites, numero_esquerda=False):
            self.texto = texto
            self.largura = largura
            self.desvio = desvio
            self.inclinacao = inclinacao
            self.enfeites = enfeites
            self.numero_esquerda = numero_esquerda

    ## Enfeites: (imagem, x, y) com x/y = CENTRO do enfeite em relação
    ## ao canto superior esquerdo da placa. "L" = largura da placa.
    MENU_PLACAS = [
        Placa("JOGAR",        480, -20, -6.0, [("fita_a.png", 10, 3), ("riscos.png", "L+32", 50)]),
        Placa("CARREGAR",     540,  26,  4.5, [("clipe.png", "L-43", 2), ("seta_curva.png", -52, 4)]),
        Placa("PREFERÊNCIAS", 580,   0, -3.5, []),
        Placa("EXTRAS",       520,  18,  5.0, [("bola.png", "L+39", 44)]),
        Placa("SOBRE",        480, -14, -5.0, [("setinha.png", "L+40", 44)], numero_esquerda=True),
        Placa("SAIR",         440, -24,  4.0, [("fita_b.png", "L-10", 70)], numero_esquerda=True),
    ]

    def menu_x(valor, largura):
        if isinstance(valor, str):
            return largura + int(valor[1:])
        return valor

## Inclinação + zoom. Quando "ativo" muda, o Ren'Py anima a partir do estado anterior.
transform placa_tf(inclinacao, ativo):
    subpixel True
    transform_anchor True
    anchor (0.5, 0.5)
    ease 0.15 rotate (inclinacao * 0.6 if ativo else inclinacao) zoom (1.1 if ativo else 1.0)

style placa_texto:
    font "fonts/Anton-Regular.ttf"
    size 58
    kerning 1.5

style placa_numero:
    font "fonts/IBMPlexMono-Bold.ttf"
    size 18
    color "#f2f0ea"
    outlines [(0, "#0b0b0b", 2, 2)]

screen main_menu():
    tag menu

    default sel = 0

    ## Troque NullAction() de Extras pela sua tela, ex.: ShowMenu("extras")
    $ acoes = [Start(), ShowMenu("load"), ShowMenu("preferences"), ShowMenu("bobcachievements"), ShowMenu("about"), Quit(confirm=False)]

    add MENU_FUNDO

    for i, p in enumerate(MENU_PLACAS):
        $ ativo = (sel == i)
        $ cw = p.largura + 2 * MENU_PAD
        $ ch = MENU_ALTURA + 2 * MENU_PAD

        button:
            at placa_tf(p.inclinacao, ativo)
            pos (MENU_CENTRO_X + p.desvio, MENU_TOPO + MENU_ALTURA // 2 + i * MENU_PASSO)
            xysize (cw, ch)
            padding (0, 0)
            background ("gui/menu/placa_%d_%s.png" % (i, "on" if ativo else "off"))
            focus_mask True
            default_focus (i == 0)
            action acoes[i]
            hovered SetScreenVariable("sel", i)
            # hover_sound "audio/hover.ogg"

            fixed:
                xysize (cw, ch)

                ## seta listrada do item selecionado
                if ativo:
                    add "gui/menu/seta.png" anchor (0.5, 0.5) pos (MENU_PAD - 115, MENU_PAD + 36)

                text p.texto:
                    style "placa_texto"
                    color ("#0b0b0b" if ativo else "#f2f0ea")
                    anchor (0.5, 0.5)
                    pos (MENU_PAD + p.largura // 2, MENU_PAD + 38)

                ## número 01–06
                if p.numero_esquerda:
                    text ("%02d" % (i + 1)) style "placa_numero" xanchor 0.0 xpos (MENU_PAD - 34) ypos (MENU_PAD - 16)
                else:
                    text ("%02d" % (i + 1)) style "placa_numero" xanchor 1.0 xpos (MENU_PAD + p.largura + 36) ypos (MENU_PAD - 16)

                ## fita, clipe, rabiscos
                for img, ex, ey in p.enfeites:
                    add ("gui/menu/" + img) anchor (0.5, 0.5) pos (MENU_PAD + menu_x(ex, p.largura), MENU_PAD + ey)
