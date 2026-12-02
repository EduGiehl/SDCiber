init python:
    class Dica():
        def __init__(self, dicas):
            self.pos = 0
            self.l_dicas = dicas
            self.aberto = False

        def toggleAberto(self):
            self.aberto = not self.aberto

        def getDica(self):
            return self.l_dicas[self.pos]

        def proxDica(self):
            self.pos = (self.pos + 1) % len(self.l_dicas)

        def voltaDica(self):
            self.pos = (self.pos - 1) % len(self.l_dicas)



screen dicas_app(dicas):
    frame:
        xysize (200, 200)
        background gera_app_bg_img(200, 200)
        padding (4, 2, 4, 2)
        vbox:
            xalign 0.5
            spacing 2
            use t_bar("Dicas", Function(dicas.toggleAberto), 192, 17)

            frame:
                background None
                padding (0, 0, 0, 0)
                top_margin 2
                hbox:
                    xsize 192
                    xalign 0.5
                    spacing 35
                    use botao("Dica Anterior", 75, 13, Function(dicas.voltaDica))
                    use botao("Próxima Dica", 75, 13, Function(dicas.proxDica))

            side ("c r"):
                xysize (192, 158)
                spacing 0
                frame:
                    xysize (180, 158)
                    background gera_scrollable_bg_img(180, 158)
                    padding (4, 4, 3, 4)
                    viewport id "dicas_t":
                        mousewheel True
                        text dicas.getDica():
                            size 5
                            align (0.0, 0.5)
                            color "#000000"
                use scrollbar("dicas_t", 158)

    
