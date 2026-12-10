init python:
    class Firewall:
        def __init__(self):
            self.aberto = False

        def toggleAberto(self):
            self.aberto = not self.aberto



screen firewall_app(fire):
    frame:
        xysize (225, 150)
        background gera_app_bg_img(225, 150)
        padding (4, 2, 4, 2)
        vbox:
            xalign 0.5
            spacing 2
            use t_bar("Alerta de Segurança - Firewall", Function(fire.toggleAberto), 217, 17)

            frame:
                background None
                padding (0, 0, 0, 0)
                top_margin 2
                side ("c r"):
                    xysize (217, 109)
                    spacing 0
                    frame:
                        xysize (205, 109)
                        background gera_scrollable_bg_img(205, 109)
                        padding (4, 4, 3, 4)
                        viewport id "mensagem_fire":
                            mousewheel True
                            vbox:
                                spacing 2
                                text "O Firewall bloqueou uma tentativa de conexão de rede não autorizada do aplicativo 'Leitor de PDF'.":
                                    size 5
                                    color "#000000"
                                text "Nome:      Adobe Acrobat Reader\nEditor:      Adobe Systems Incorporated\nCaminho:   /C:/Program Files/Adobe/Acrobat Reader DC/Reader/AcroRd32.exe":
                                    size 5
                                    color "#000000"
                                text "Deseja permitir que este aplicativo acesse a rede através do firewall?":
                                    size 5
                                    color "#000000"
                                text "[[!] Atenção: Permitir acesso à rede para leitores de documentos locais pode expor seu sistema a riscos de segurança.":
                                    size 5
                                    color "#000000"
                    use scrollbar("mensagem_fire", 109)
            hbox:
                xsize 217
                xalign 0.5
                spacing 50
                use botao("Permitir Acesso", 75, 13, Call("fala_permitiu_acesso_firewall"))
                use botao("Negar Acesso", 75, 13, [Function(fire.toggleAberto), Call("fala_negou_acesso_firewall")])
