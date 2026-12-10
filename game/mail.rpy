init python:
    class Mail:
        def __init__(self, titulo, remetente, destinatario, conteudo, anexos, phishing):
            self.titulo = titulo
            self._remetente = remetente
            self.destinatario = destinatario
            self.conteudo = conteudo
            self.anexos = anexos
            self.phishing = phishing

        @property
        def nomeRemetente(self):
            return self._remetente[0]

        @property
        def mailRemetente(self):
            return self._remetente[1]

        @property
        def remetente(self):
            return f"{self._remetente[0]} <{self._remetente[1]}>"

    class GerenciadorMail:
        def __init__(self, l_rec, l_env):
            self.aberto = False
            self.l_recebidos = l_rec
            self.l_enviados = l_env
            self.l_lixeira = []
            self.mail_sel = None
            self.aba = "Recebidos"

        def toggleAberto(self):
            self.aberto = not self.aberto

        def setAba(self, aba):
            self.aba = aba

        def getAba(self):
            return self.aba

        def trocaAba(self, aba):
            self.setAba(aba)
            self.setMailSel(None)

        def setMailSel(self, mail):
            self.mail_sel = mail

        def getMailSel(self):
            return self.mail_sel

        def getEnviados(self):
            return self.l_enviados

        def getRecebidos(self):
            return self.l_recebidos

        def getLixo(self):
            return self.l_lixeira

        def getMailList(self):
            aba = self.getAba()
            if aba == "Recebidos":
                return self.getRecebidos()
            elif aba == "Enviados":
                return self.getEnviados()
            else:
                return self.getLixo()

        def deletaMailSel(self):
            if self.mail_sel in self.l_recebidos:
                self.l_recebidos.remove(self.mail_sel)
            elif self.mail_sel in self.l_enviados:
                l_enviados.remove(self.mail_sel)
            self.l_lixeira.append(self.mail_sel)
            self.setMailSel(None)
                    


screen mail_app(mail):
    frame:
        xysize (360, 284)
        background gera_app_bg_img(360, 284)
        padding (4, 2, 4, 2)

        vbox:
            xsize 352
            xalign 0.5
            spacing 2
            use t_bar("Email - 1.0", Function(mail.toggleAberto), 352, 17)

            frame:
                background None
                padding (0, 0, 0, 0)
                top_margin 2

                hbox:
                    xsize 352
                    xalign 0.5
                    spacing 5

                    use botao("Enviados", 60, 13, [SelectedIf(mail.getAba() == "Enviados"), Function(mail.trocaAba, "Enviados")])

                    use botao("Recebidos", 60, 13, [SelectedIf(mail.getAba() == "Recebidos"), Function(mail.trocaAba, "Recebidos")])

                    use botao("Lixeira", 60, 13, [SelectedIf(mail.getAba() == "Lixeira"), Function(mail.trocaAba, "Lixeira")])

                    if mail.getAba() == "Recebidos" and mail.getMailSel():
                        use botao("Excluir", 60, 13, [Function(mail.deletaMailSel), Function(checaFimFasePhishing, mail)])
                    else:
                        frame:
                            background None
                            xysize(60, 13)

            use conteudo(mail)



screen conteudo(mail):
    hbox:
        spacing 2
        # Lista de emails da aba atual
        side ("c r"):
            xysize (129, 242)
            spacing 0
            frame:
                background gera_scrollable_bg_img(117, 242)
                xysize (117, 242)
                padding (3, 3, 2, 3)
                viewport id "mail_list":
                    mousewheel True
                    vbox:
                        xsize 112
                        xalign 0.5
                        spacing 1
                        for m in mail.getMailList():
                            use botao_lista(m.nomeRemetente, 112, 19, [SelectedIf(mail.getMailSel() == m), Function(mail.setMailSel, m), If(m.titulo == "Phishing: Como se Previnir", Call("fala_sobre_email"))])
            use scrollbar("mail_list", 242)

        # Caso tenho selecionado algum email mostra as informações dele
        if mail.getMailSel():
            $ mail_sel = mail.getMailSel()
            vbox:
                spacing 2

                # Titulo do email selecionado
                frame:
                    xysize (221, 25)
                    background gera_idle_bg_img(221, 25)
                    padding (4, 4, 4, 4)
                    text mail_sel.titulo:
                        size 5
                        yalign 0.5
                        color "#000000"

                # Conteudo do email selecionado
                side ("c r"):
                    xysize (221, 215)
                    spacing 0
                    frame:
                        background gera_scrollable_bg_img(209, 215)
                        xysize(209, 215)
                        padding (3, 3, 2, 3)
                        viewport id "mail_conteudo":
                            mousewheel True
                            vbox:
                                xsize 204
                                xalign 0.5
                                spacing 5
                                text "De: [mail_sel.remetente]":
                                    size 5
                                    color "#000000"
                                text "Para: " + mail_sel.destinatario:
                                    size 5
                                    color "#000000"
                                text mail_sel.conteudo:
                                    size 7
                                    color "#000000"
                                for a in mail_sel.anexos:
                                    textbutton a:
                                        text_size 5
                                        text_color "#000000"
                                        text_hover_underline True
                                        action Call("fala_anexos")
                    use scrollbar("mail_conteudo", 215)
                        


