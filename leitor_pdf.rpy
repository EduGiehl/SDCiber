init python:
    class LeitorPdf:
        def __init__(self):
            self.aberto = False

        def toggleAberto(self):
            self.aberto = not self.aberto



screen leitor_pdf_app(leitor):
    frame:
        xysize (222, 250)
        background gera_app_bg_img(222, 250)
        padding (4, 2, 4, 2)
        vbox:
            xalign 0.5
            spacing 2
            use t_bar("Leitor de PDF", Function(leitor.toggleAberto), 214, 17)

            frame:
                background None
                padding (0, 0, 0, 0)
                top_margin 2
                side ("c r"):
                    xysize (214, 223)
                    spacing 0
                    frame:
                        xysize (202, 223)
                        background gera_scrollable_bg_img(202, 223)
                        padding (4, 4, 3, 4)
                        viewport id "leitor_cont":
                            mousewheel True
                            text "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.":
                                size 5
                                color "#000000"
                    use scrollbar("leitor_cont", 223)
