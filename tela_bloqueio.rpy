screen tela_bloqueio(term):
    frame:
        xysize (480, 360)
        background gera_plano_fundo()
        padding (4, 4, 4, 4)
        #if store.fase == "Locker_Ransomware":
            #Aqui colocar o texto que aparece de fundo falado do sequestro
            #do pc e do resgate que tam que ser pago
        if modo_tela_bloq == "login":
            use tela_login(term)
        else:
            use tela_tty(term)



screen tela_login(term):
    key "ctrl_shift_K_F2" action [
            SetVariable("modo_tela_bloq", "tty"),
            Function(term.sair),
            SetVariable("ENTRADA", ""),
            Call("fala_tty"),
            ]
    frame:
        background gera_idle_bg_img(210, 30)
        xysize(210, 30)
        align (0.5, 0.5)
        padding (4, 4, 4, 4)
        if term.status == "autenticado":
            timer 0.01 action [SetVariable("ENTRADA", ""), Function(term.carregaSO), If(fase == "Locker_Ransomware" and term.usr == "pedro" and store.ESTAGIO_ATUAL == 8, Call("fim_fase_locker_ransomware"))]
        else:
            hbox:
                ysize 30
                yalign 0.5
                spacing 2
                text ("Usuario:" if term.status == "aguardando_user" else "Senha:"):
                    size 7
                    yalign 0.5
                    color "#000000"
                input:
                    value VariableInputValue("ENTRADA")
                    mask ("*" if term.status == "aguardando_senha" else None)
                    size 7
                    yalign 0.5
                    color "#000000"
                    action [
                        Function(term.processaEntrada, ENTRADA),
                        SetVariable("ENTRADA", "")
                        ]
    imagebutton:
        auto "images/desktop/Dica_Icon_%s.png"
        xysize (18, 19)
        xpos 452
        ypos 330
        action Function(term.so.dicas.toggleAberto)
    if term.so.dicas.aberto:
        frame:
            background None
            xysize(200, 200)
            xpos 267
            ypos 5
            use dicas_app(term.so.dicas)

                

screen tela_tty(term):
    key "ctrl_shift_K_F1" action [
            SetVariable("modo_tela_bloq", "login"),
            Function(term.sair),
            SetVariable("ENTRADA", ""),
            ]
    vbox:
        # out_term
        side ("c r"):
            xysize (472, 322)
            spacing 0
            frame:
                xysize (460, 322)
                background gera_inv_scrollable_bg_img(460, 322)
                padding (4, 4, 3, 4)
                viewport id "out_tty":
                    mousewheel True
                    yinitial 1.0
                    vbox:
                        spacing 1
                        for line in term.getHistorico():
                            text line:
                                size 5
                                xalign 0.0
                                bold False
                                color "#ffffff"
            use inv_scrollbar("out_tty", 322)
        # In_term
        hbox:
            spacing 0
            frame:
                background gera_hover_button_img(472, 30)
                xysize (448, 30)
                padding (4, 4, 4, 4)
                hbox:
                    spacing 2
                    text ">":
                        size 5
                        yalign 0.0
                        color "#ffffff"
                    input:
                        value VariableInputValue("ENTRADA")
                        mask ("*" if term.status == "aguardando_senha" or term.status == "atualizando_senha" else None)
                        size 5
                        yalign 0.0
                        color "#ffffff"
                        bold False
                        action [
                            Function(term.processaEntrada, ENTRADA),
                            SetVariable("ENTRADA", "")
                            ]
            imagebutton:
                idle "images/desktop/Dica_Icon_hover.png"
                hover "images/desktop/Dica_Icon_idle.png"
                xysize (18, 19)
                yalign 0.5
                action Function(term.so.dicas.toggleAberto)
    if term.so.dicas.aberto:
        frame:
            background None
            xysize(200, 200)
            xpos 259
            ypos 4
            use dicas_app(term.so.dicas)














