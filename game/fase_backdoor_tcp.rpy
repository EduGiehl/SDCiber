label Backdoor_TCP:
    $ raiz = Diretorio(
            nome = "/",
            conteudo = {
                "C:": Diretorio(
                    nome = "C:",
                    conteudo = {
                        "usuario": Diretorio(
                            nome = "usuario",
                            conteudo = {
                                "Lixeira": Diretorio(
                                    nome = "Lixeira",
                                    conteudo = {}
                                    ),
                                "Downloads": Diretorio(
                                    nome = "Downloads",
                                    conteudo = {
                                        "CsCrackeado2025.exe": Arquivo("CsCrackeado2025.exe", 20000000000),
                                        "crack_macrosoftOffice.exe": Arquivo("crack_macrosoftOffice.exe", 72005092000, "Script_Virus"),
                                        "angri_birds_pirata.exe": Arquivo("angri_birds_pirata.exe", 50972000),
                                        "otimizador.bin": Arquivo("otimizador.bin", 972000, "Backdoor_SSH"),
                                        }
                                    ),
                                "Documentos": Diretorio(
                                    nome = "Documentos",
                                    conteudo = {
                                        "HistoricoEscolar.pdf": Arquivo("HistoricoEscolar.pdf", 150000000),
                                        "Notas.txt": Arquivo("Notas.txt", 74000000),
                                        "faturamento.xls": Arquivo("faturamento.xls", 8057006500),
                                        "multa.pdf": Arquivo("multa.pdf", 7006500, "Backdoor_TCP"),
                                        "Trab": Diretorio(
                                            nome = "Trab",
                                            conteudo = {
                                                "olerite_pagamento.pdf": Arquivo("olerite_pagamento.png", 163040000),
                                                "fatura_0308.pdf": Arquivo("fatura_0308.pdf", 6000040),
                                                }
                                            ),
                                        }
                                    ),
                                "Imagens": Diretorio(
                                    nome = "Imagens",
                                    conteudo = {
                                        "camScanner.png": Arquivo("camScanner.png", 60900400),
                                        "foto.png": Arquivo("foto.png", 900400),
                                        "Capturas de Tela": Diretorio(
                                            nome = "Capturas de Tela",
                                            conteudo = {
                                                "wallpaper.png": Arquivo("wallpaper.png", 2000000),
                                                "1.png": Arquivo("1.png", 2000000),
                                                "2.png": Arquivo("2.png", 2000000),
                                                "3.png": Arquivo("3.png", 2000000),

                                                }
                                            ),
                                        "Wallpapers": Diretorio(
                                            nome = "Wallpapers",
                                            conteudo = {
                                                "img005.png": Arquivo("img005.png", 1708000),
                                                "image23092019.png": Arquivo("image23092019.png", 2350000),
                                                "imgurGatos.png": Arquivo("imgurGatos.png", 54006700),
                                                "stempunk.png": Arquivo("stempunk.png", 3000900),
                                                "downlod_0405.png": Arquivo("downlod_0405.png", 83000410, "Adware"),

                                                }
                                            ),
                                        }
                                    ),
                                "Videos": Diretorio(
                                    nome = "Videos",
                                    conteudo = {
                                        "SherekFULLHD1080pGRATIS.mp4": Arquivo("SherekFULLHD1080pGRATIS.mp4", 30784000000),
                                        "The_Boys_S04EP3.mp4": Arquivo("The_Boys_S04EP3.mp4", 700092000),
                                        "VINGADORES_DOOMSDAY_LEAKED_FULLHD_GRATIS.mp4": Arquivo("VINGADORES_DOOMSDAY_LEAKED_FULLHD_GRATIS.mp4", 9720600, "Locker_Ransomware"),
                                        }
                                    ),
                                }
                            ),
                        }
                    ),
                }
            )
    $ ESTAGIO_ATUAL = 0
    $ DICAS = [
            "Abra o Explorador de Arquivos (icone de pasta)\nVá até o diretório 'Documentos' e abra o arquivo 'multa.pdf'",
            "Abra o Antivirus na aba 'Remover'\nSelecione os sintomas notados",
            "Cunsulte a aba 'Enciclopedia' para confirmar o malware que apresenta os sintomas selecionados",
            "Na aba 'Remover', clique em 'Procurar e Destruir', após selecionar os sintomas, para remover o malware",
            ]
    $ so = SistemaOperacional("pedro", raiz, [], [], DICAS)
    show screen desktop(so)
    mcFala "Po, ainda não acredito que eu tomei uma multa..."
    mcFala "Ainda que eles mandaram um email avisando que o prazo pra efetuar o pagamento estava acabando, e que se eu não pagasse logo ia perder a carteira."
    mcFala "Então já beixei o PDF da multa que eles mandaram em anexo. Agora só abrir ele e pagar."
    mcPensa "Todos os documentos ficam automaticamente no diretório 'Documentos' no Explorador de Arquivos."

    label loop_fase_backdoor_tcp:
        window hide
        pause
        #call screen desktop(so)
        jump loop_fase_backdoor_tcp



label sintomas_backdoor_tcp:
    #show screen desktop(so)
    $ so.terminal.toggleAberto()
    $ renpy.pause(0.9, hard=True)
    $ so.terminal.toggleAberto()
    $ renpy.pause(0.3, hard=True)
    $ so.leitorPdf.toggleAberto()

    mcFala "Oxi, porque o terminal abriu e fechou sozinho?? Eu abri um pdf..."

    $ so.firewall.toggleAberto()
    return



label fala_permitiu_acesso_firewall:
    #show screen desktop(so)
    mcFala "Ah claro! Porque não permitir que o programa nem um pouo suspeito acesse o firewall?! O que poderia dar de errado não é mesmo..."
    mcFala "É claro que isso é uma péssima ideia! Um arquivo pdf baixado não devia precisar acessar a Internet, e muito menos precisar passar pelo firewall."
    mcPensa "Eu devia negar o acesso!"
    return



label fala_negou_acesso_firewall:
    #show screen desktop(so)
    mcFala "To achando isso tudo muito esquisito. Primeiro o terminal abre e fecha sozinho, depois tem um pedido pra acessar o firewall..."
    mcPensa "Acho bom dar uma olhada na aba 'Enciclopedia' do Antivirus pra ver se isso não é algum malware..."
    mcPensa "Eu sei que o Antivirus consegue identificar e remover um malware com base nos sintomas que você indicar na aba 'Remover'..."
    return



label fim_fase_backdoor_tcp:
    #show screen desktop(so)
    mcFala "Agora entendi o que o técnico falou sobre como a maioria das infecções por malwares ocorrem por falta de atenção ou ignorância do usuário."
    mcFala "Que só aceita as coisas sem nem ler direito, ou não pesquisa para ter certeza de que aquilo é verídico."
    mcFala "Mesmo eu li o email dizendo que tinha uma multa pendente que ia vencer e não questionei como o Detran conseguiu meu email pra começo de conversa."
    mcFala "O que ocasionou eu baixar e abrir um arquivo infectado com um malware."
    mcFala "Ainda que eu lembrava um pouco da explicação do técnico sobre o firewall e como eu devia ler com atenção qualquer alerta do sistema antes de permitir o acesso a ele."
    mcFala "Melhor prestar mais atenção nas coisas daqui pra frente. Nunca baixar anexos de emails suspeitos."
    mcFala "E sempre que baixar algo, verificar no Antivirus antes de abrir para ter certeza que não é um malware."
    mcFala "Além disso, sempre ler os alertas do sistema antes de permitir qualquer coisa."
    mcFala "Que aí mesmo que eu acabe baixando algum arquivo infectado eu consigo evitar um problema maior."
    $ renpy.full_restart()

