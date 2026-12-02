
define fases = {
        "Usuário Iniciante": [
            "Phishing",
            "Antivirus",
            "Backdoor_TCP",
            ],
        "Usuário Avançado": [
            "Backdoor_SSH", 
            "Locker_Ransomware",
            "Boot_Sector_Virus", 
            ],
        }

define descricao = {
        "Backdoor_SSH": "Ensina que alguns malwares exploram funcionalidades legítimas do sistema, o que dificulta sua detecção e remoção.", 
        "Boot_Sector_Virus": "Conscientiza sobre a importância da classificação correta dos malwares, ensinando como a taxonomia incorreta pode atrapalhar na remoção deles.", 
        "Locker_Ransomware": "Demonstra como a separação de responsabilidades e o gerenciamento adequado de permissões ajuda na mitigação de uma infecção por malware.",
        "Phishing": "Foca em conscientizar sobre ataques de phishing, especialmente via email, ensinando como identificar e lidar com tais emails.",
        "Antivirus": "Conscientiza sobre a utilização de um antivírus, demonstrando que qualquer tipo de arquivo pode conter malwares.",
        "Backdoor_TCP": "Ensina que ler avisos do sistema pode prevenir muitos ataques, afinal muitas vezes uma infecção por malware ocorre por falta de atenção.",
        }

default fase_sel = None

screen telaSelecao:
    frame:
        background gera_plano_fundo()
        xysize (480, 360)
        padding (0, 0, 0, 0)
        imagebutton:
            auto "images/ui/Close_Icon_%s.png"
            xysize (13, 13)
            xpos 459
            ypos 8
            action Quit()

        vbox:
            xpos 85
            ypos 34
            spacing 10
            frame:
                background gera_idle_bg_img(310, 34)
                xysize (310, 34)
                padding (2, 2, 2, 2)
                text "Selecione uma fase":
                    size 9
                    align (0.5, 0.5)
                    color "#000000"
            hbox:
                spacing 24
                for nivel in fases.keys():
                    vbox:
                        spacing 0
                        frame:
                            background gera_idle_bg_img(143, 34)
                            xysize (143, 34)
                            padding (2, 2, 2, 2)
                            text nivel:
                                size 7
                                color "#000000"
                                align (0.5, 0.5)
                        side("c r"):
                            xysize (143, 178)
                            spacing 0
                            frame:
                                background gera_scrollable_bg_img(131, 178)
                                padding (10, 10, 9, 10)
                                viewport id "[nivel]_fases_list":
                                    mousewheel True
                                    vbox:
                                        spacing 8
                                        xsize 112
                                        xalign 0.5
                                        for f in fases.get(nivel):
                                            use botao(f.replace("_", " "), 112, 30, SetVariable("fase_sel", f))
                            use scrollbar("[nivel]_fases_list", 178)

            # Descritor da fase, so um textinho simples descrevendo a
            # fase selecionada e do lado o botão para jogar
            if fase_sel:
                hbox:
                    ysize 50
                    yalign 0.5
                    spacing 8
                    frame:
                        background gera_idle_bg_img(290, 50)
                        xysize (290, 50)
                        padding (4, 4, 4, 4)
                        text descricao.get(fase_sel):
                            size 7
                            align (0.5, 0.5)
                            color "#000000"
                    use botao("Jogar", 87, 30, [SetVariable("fase", fase_sel), Start(fase_sel)])
















