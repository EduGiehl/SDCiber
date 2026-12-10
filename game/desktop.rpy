init python:
    class SistemaOperacional():
        def __init__(self, user, r, l_R, l_E, d):
            self.gArqs = GerenciadorArquivos(r)
            self.antivirus = Antivirus(self.gArqs.getInterfaceSisArqs())
            self.terminal = Terminal(self, self.gArqs.getInterfaceSisArqs(), user)
            self.mail = GerenciadorMail(l_R, l_E)
            self.expArqs = ExploradorArquivos(self.gArqs.getInterfaceSisArqs())
            self.dicas = Dica(d)
            self.firewall = Firewall()
            self.leitorPdf = LeitorPdf()
            self.usr = user

        def setUsr(self, u):
            self.usr = u

screen menu_sistema:
    button:
        xfill True yfill True
        action Hide("menu_sistema")
    frame:
        xpos 3
        ypos 285
        background gera_idle_bg_img(27, 48)
        padding (4, 4, 4, 4)
        vbox:
            align (0.5, 0.0)
            textbutton "Sair":
                align (0.5, 0.0)
                action Function(renpy.full_restart)



screen desktop(so):
    if not so.usr:
        use tela_bloqueio(so.terminal)
    else:
        frame:
            xysize (480, 360)
            background gera_plano_fundo()
            padding (2, 2, 2, 2)
            draggroup:
                xpos 2
                ypos 2
                xysize (472, 328)
                if so.antivirus.aberto:
                    drag:
                        drag_name "av_window"
                        xpos 10
                        ypos 10
                        drag_handle (0, 0, 341, 20)
                        use antivirus_app(so.antivirus)
                if so.mail.aberto:
                    drag:
                        drag_name "mail_window"
                        xpos 20
                        ypos 10
                        drag_handle (0, 0, 341, 20)
                        use mail_app(so.mail)
                if so.expArqs.aberto:
                    drag:
                        drag_name "fileExp_window"
                        xpos 130
                        ypos 10
                        drag_handle (0, 0, 211, 20)
                        use explorador_arquivos_app(so.expArqs)
                if so.dicas.aberto:
                    drag:
                        drag_name "dicas_window"
                        xpos 250
                        ypos 5
                        drag_handle (0, 0, 181, 20)
                        use dicas_app(so.dicas)
                if so.leitorPdf.aberto:
                    drag:
                        drag_name "pdf_window"
                        xpos 50
                        ypos 50
                        drag_handle (0, 0, 203, 20)
                        use leitor_pdf_app(so.leitorPdf)
                if so.terminal.aberto:
                    drag:
                        drag_name "term_window"
                        xpos 130
                        ypos 10
                        drag_handle (0, 0, 203, 20)
                        use terminal_app(so.terminal)
                if so.firewall.aberto:
                    drag:
                        drag_name "firewall_window"
                        xpos 150
                        ypos 150
                        drag_handle (0, 0, 206, 20)
                        use firewall_app(so.firewall)
            frame:
                background gera_idle_bg_img(476, 26)
                xysize(476, 26)
                xpos 0
                ypos 330
                padding (4, 0, 0, 0)
                hbox:
                    ysize 22
                    yalign 0.5
                    spacing 5
                    # Botão Iniciar/Menu_Sistema
                    imagebutton:
                        auto "images/desktop/Iniciar_Icon_%s.png"
                        xysize(19, 19)
                        yalign 0.5
                        action Show("menu_sistema")
                    imagebutton:
                        auto "images/desktop/Mail_Icon_%s.png"
                        xysize(19, 19)
                        yalign 0.5
                        action Function(so.mail.toggleAberto)
                    imagebutton:
                        auto "images/desktop/Av_Icon_%s.png"
                        xysize(17, 20)
                        yalign 0.5
                        action Function(so.antivirus.toggleAberto)
                    imagebutton:
                        auto "images/desktop/FileExp_Icon_%s.png"
                        xysize(19, 19)
                        yalign 0.5
                        action Function(so.expArqs.toggleAberto)
                    imagebutton:
                        auto "images/desktop/Terminal_Icon_%s.png"
                        xysize(19, 19)
                        yalign 0.5
                        action Function(so.terminal.toggleAberto)
                    frame:
                        background None
                        xysize(327, 19)
                        yalign 0.5
                    imagebutton:
                        auto "images/desktop/Dica_Icon_%s.png"
                        xysize (18, 19)
                        yalign 0.5
                        action Function(so.dicas.toggleAberto)


    
