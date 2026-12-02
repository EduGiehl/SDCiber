# Definicoes de telas e estilos em comum entre apps
define uiImgPath = "images/ui/"

screen t_bar(title, ac, w, h):
    hbox:
        xysize (w, h)
        xalign 0.5
        text title size 6 align (1.0, 0.5) color "#000"
        imagebutton:
            auto "images/ui/Close_Icon_%s.png"
            xysize (13, 13)
            xalign 1.0 yalign 0.5
            action ac
    


screen botao(texto, w, h, acao):
    button:
        xysize(w, h)
        yalign 0.5
        idle_background gera_idle_button_img(w, h)
        hover_background gera_hover_button_img(w, h)
        selected_background gera_selected_button_img(w, h)
        selected_hover_background gera_selected_button_img(w, h)
        insensitive_background gera_selected_button_img(w, h)

        text texto:
            size 5 align (0.5, 0.5)
            idle_color "#000000"
            hover_color "#ffffff"
            selected_color "#000000"
            selected_hover_color "#000000"
            insensitive_color "#000000"
        action acao

    

screen botao_lista(texto, w, h, acao):
    button:
        xysize(w, h)
        yalign 0.5
        idle_background gera_selected_button_img(w, h)
        hover_background gera_hover_button_img(w, h)
        selected_background gera_dit_button_img(w, h)
        selected_hover_background gera_dit_button_img(w, h)

        text texto:
            size 5 align (0.5, 0.5)
            idle_color "#000000"
            hover_color "#ffffff"
            selected_color "#000000"
            selected_hover_color "#000000"
        action acao



screen scrollbar(vp_id, h):
    $ b_h = h - 26
    vbox:
        xysize (12, h)
        imagebutton:
            idle "[uiImgPath]/Scrollbar_UpArrow_idle.png"
            action Scroll(vp_id, direction="vertical decrease")

        vbar:
            value YScrollValue(vp_id)
            bar_vertical True
            xysize (12, b_h)
            base_bar make_scrollbar_track(12, b_h)
            thumb "[uiImgPath]/Scrollbar_Thumb_idle.png"

        imagebutton:
            idle "[uiImgPath]/Scrollbar_DownArrow_idle.png"
            action Scroll(vp_id, direction="vertical increase")



screen inv_scrollbar(vp_id, h):
    $ b_h = h - 26
    vbox:
        xysize (12, h)
        imagebutton:
            idle "[uiImgPath]/Scrollbar_UpArrow_Inv.png"
            action Scroll(vp_id, direction="vertical decrease")

        vbar:
            value YScrollValue(vp_id)
            bar_vertical True
            xysize (12, b_h)
            base_bar make_inv_scrollbar_track(12, b_h)
            thumb "[uiImgPath]/Scrollbar_Thumb_Inv.png"

        imagebutton:
            idle "[uiImgPath]/Scrollbar_DownArrow_Inv.png"
            action Scroll(vp_id, direction="vertical increase")


##############################################################################
### Estilos
##############################################################################

style check_button:
    idle_foreground Transform("[uiImgPath]/Checkbox_Icon_idle.png", yalign=0.5)
    hover_foreground Transform("[uiImgPath]/Checkbox_Icon_hover.png", yalign=0.5)
    selected_foreground Transform("[uiImgPath]/Checkbox_Icon_selected.png", yalign=0.5)
    left_padding 12

style check_button_text:
    size 5
    yalign 0.5
    color "#000000"
    #layout "nobreak"



define arqImgPath = "images/arquivos/"

style arq_item:
    idle_foreground Transform("[arqImgPath]/Arq_Icon_idle.png", xalign=0.5)
    hover_foreground Transform("[arqImgPath]/Arq_Icon_hover.png", xalign=0.5)
    selected_foreground Transform("[arqImgPath]/Arq_Icon_hover.png", xalign=0.5)
    xminimum 52
    xmaximum 52
    padding (0, 24, 0, 0)
    #top_padding 24

style arq_item_text:
    size 5
    xmaximum 52
    xalign 0.5
    text_align 0.5
    color "#000000"
    #layout "greedy"

style dir_item:
    idle_foreground Transform("[arqImgPath]/Dir_Icon_idle.png", xalign=0.5)
    hover_foreground Transform("[arqImgPath]/Dir_Icon_hover.png", xalign=0.5)
    selected_foreground Transform("[arqImgPath]/Dir_Icon_hover.png", xalign=0.5)
    xminimum 52
    xmaximum 52
    padding (0, 24, 0, 0)
    #top_padding 24 # Aqui ajustar para o ysize dos icones

style dir_item_text:
    size 5
    xmaximum 52
    xalign 0.5
    text_align 0.5
    color "#000000"















##############################################################################
## Definições padrão do renpy
##############################################################################

##############################################################################
## Inicialização
##############################################################################

init offset = -1


################################################################################
## Estilos
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)


style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## Telas no jogo
################################################################################


## Tela de Fala #################################################################
##
## A tela say é usada para exibir o diálogo para o jogador. Ela recebe dois
## parâmetros, who e what, que são o nome do personagem que fala e o texto a ser
## exibido, respectivamente. (O parâmetro who pode ser None (Nenhum) se nenhum
## nome for fornecido).
##
## Essa tela deve criar um texto exibível com o id "what", pois o Ren'Py o
## utiliza para gerenciar a exibição de texto. Ela também pode criar exibíveis
## com id "who" e id "window" para aplicar propriedades de estilo.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what, ehPensamento=False):
    $ altu = 75
    $ larg = 394

    window:
        id "window"
        xysize (larg, altu)
        align (0.5, 1.0)
        yoffset -4
        padding (4, 4, 4, 4)
        if ehPensamento:
            background gera_hover_button_img(larg, altu)
        else:
            background gera_idle_bg_img(larg, altu)

        if who is not None:
            window:
                id "namebox"
                xysize (100, 25)
                ypos -2
                yanchor 1.0
                xpos -4
                padding (4, 4, 4, 4)
                if ehPensamento:
                    background gera_hover_button_img(100, 25)
                else:
                    background gera_idle_bg_img(100, 25)
                text who id "who":
                    size 9
                    if ehPensamento:
                        color "#ffffff"
                    else:
                        color "#000000"
                    
        text what id "what":
            size 7
            align (0.0, 0.5)
            if ehPensamento:
                color "#ffffff"
            else:
                color "#000000"
                


    ## Se houver uma imagem lateral, exiba-a acima do texto. Não exiba na
    ## variante do telefone - não há espaço.
    #if not renpy.variant("small"):
    #    add SideImage() xalign 0.0 yalign 1.0


## Disponibilize a caixa de nome para estilização por meio do objeto Character.
init python:
    config.character_id_prefixes.append('namebox')


## Tela de entrada #############################################################
##
## Essa tela é usada para exibir renpy.input. O parâmetro prompt é usado para
## passar um prompt de texto.
##
## Essa tela deve criar um displayable de entrada com id "input" para aceitar os
## vários parâmetros de entrada.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Tela de escolha #############################################################
##
## Essa tela é usada para exibir as opções no jogo apresentadas pela instrução
## de menu. O único parâmetro, itens, é uma lista de objetos, cada um com campos
## de legenda e ação.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    style_prefix "choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    properties gui.text_properties("choice_button")


## Tela do menu rápido #########################################################
##
## O menu rápido é exibido no jogo para fornecer acesso fácil aos menus fora do
## jogo.

screen quick_menu():

    ## Certifique-se de que isso apareça na parte superior de outras telas.
    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"
            style "quick_menu"

            textbutton _("Voltar") action Rollback()
            textbutton _("Histórico") action ShowMenu('history')
            textbutton _("Pular") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Automotivo") action Preference("auto-forward", "toggle")
            textbutton _("Salvar") action ShowMenu('save')
            textbutton _("Q.Salvar") action QuickSave()
            textbutton _("Q. Carga") action QuickLoad()
            textbutton _("Prefs") action ShowMenu('preferences')


## Esse código garante que a tela quick_menu seja exibida no jogo, sempre que o
## jogador não tiver ocultado explicitamente a interface.

default quick_menu = False

################################################################################
## Telas do menu principal e do menu do jogo
################################################################################



## Tela do menu principal ######################################################
##
## Usado para exibir o menu principal quando o Ren'Py é iniciado.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## Isso garante que qualquer outra tela de menu seja substituída.
    tag menu
    use telaSelecao


## Tela do menu do jogo ########################################################
##
## Isso estabelece a estrutura básica comum de uma tela de menu de jogo. Ela
## é chamada com o título da tela e exibe o plano de fundo, o título e a
## navegação.
##
## O parâmetro de rolagem pode ser Nenhum ou um dos parâmetros "viewport"
## ou "vpgrid". Essa tela deve ser usada com um ou mais filhos, que são
## transcluídos (colocados) dentro dela.

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):
    pass


## Confirmar tela ##############################################################
##
## A tela de confirmação é chamada quando Ren'Py quer fazer uma pergunta de sim
## ou não ao jogador.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

#Aqui definir a tela usando os bg que eu crio em preto e branco e tudo mais
# pra poder deletar os styles na parte de baixo desse bloco
screen confirm(message, yes_action, no_action):

    ## Certifique-se de que outras telas não recebam entrada enquanto essa tela
    ## estiver sendo exibida.
    modal True

    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 45

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("Sim") action yes_action
                textbutton _("Não") action no_action

    ## Clique com o botão direito do mouse e escape a resposta "não".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame([ "gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.text_properties("confirm_button")


## Tela de notificação #########################################################
##
## A tela de notificação é usada para mostrar uma mensagem ao jogador. (Por
## exemplo, quando o jogo é salvo rapidamente ou quando uma captura de tela é
## feita).
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")
