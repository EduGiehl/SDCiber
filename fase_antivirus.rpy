init python:
    def checaFimFaseAv():
        if todosArqs.issubset(arqsVerificados):
            renpy.run(Call("fim_fase_av"))
            
define todosArqs = {
    "/C:/usuario/Downloads/CsCrackeado2025.exe",
    "/C:/usuario/Downloads/angri_birds_pirata.exe",
    "/C:/usuario/Downloads/crack_macrosoftOffice.exe",
    "/C:/usuario/Downloads/otimizador.bin"

    "/C:/usuario/Documentos/HistoricoEscolar.pdf",
    "/C:/usuario/Documentos/faturamento.xls",
    "/C:/usuario/Documentos/Notas.txt",
    "/C:/usuario/Documentos/multa.pdf",
    "/C:/usuario/Documentos/Trab/olerite_pagamento.pdf",
    "/C:/usuario/Documentos/Trab/fatura_0308.pdf",

    "/C:/usuario/Imagens/camScanner.png",
    "/C:/usuario/Imagens/foto.png",
    "/C:/usuario/Imagens/Capturas de Tela/wallpaper.png",
    "/C:/usuario/Imagens/Capturas de Tela/1.png",
    "/C:/usuario/Imagens/Capturas de Tela/2.png",
    "/C:/usuario/Imagens/Capturas de Tela/3.png",
    "/C:/usuario/Imagens/Wallpapers/img005.png",
    "/C:/usuario/Imagens/Wallpapers/image23092019.png",
    "/C:/usuario/Imagens/Wallpapers/imgurGatos.png",
    "/C:/usuario/Imagens/Wallpapers/stempunk.png",
    "/C:/usuario/Imagens/Wallpapers/downlod_0405.png",

    "/C:/usuario/Videos/SherekFULLHD1080pGRATIS.mp4",
    "/C:/usuario/Videos/The_Boys_S04EP3.mp4",
    "/C:/usuario/Videos/VINGADORES_DOOMSDAY_LEAKED_FULLHD_GRATIS.mp4",
    }
default arqsVerificados = set()



#Diretorio(
#    nome = "Template",
#    conteudo = {
#        "template.txt": Arquivo("template.txt", 20),
#        "template1.txt": Arquivo("template1.txt", 26),
#        "home": Diretorio(
#            nome = "home",
#            conteudo = {
#                "teste.txt": Arquivo("teste.txt", 10000),
#                }
#            ),
#        }
#    )

label Antivirus:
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
            "Abra o Antivirus\nIcone de escudo na barra da ferramentas.",
            "Acesse a aba 'Verificar' e selecione um arquivo",
            "Caso o arquivo esteja infectado, acesse a aba 'Remover'",
            "Selecione os sintomas corretos para o malware identificado",
            "Os sintomas de cada malware podem ser consultados na aba 'Enciclopédia'",
            "Clique em 'Procurar e Destruir'",
            "Repita o processo para todos os arquivos das pastas Downloads, Documentos, Audios, Videos e Imagens",
            ]

    $ so = SistemaOperacional("pedro", raiz, [], [], DICAS)

    show screen desktop(so)

    mcFala "Última vez que eu levei o computador pra arrumar o técnico falou que eu devia ter mais cuidado com o que eu abro no computador."
    mcFala "E que eu devia pelo menos verificar os arquivos e programas no antivírus antes de sair abrindo eles."
    mcFala "Especialmente anexos de email e coisas pirateadas. Afinal a pirataria e emails de phishing são as formas mais comuns de disseminação de malwares."
    mcFala "Principalmente porque qualquer tipo de arquivo pode conter malwares."
    mcFala "O ideal na verdade seria evitar a pirataria por completo e que os filtros de spam lidassem com esses emails automaticamente."
    mcFala "Mas não é todo mundo que tem condições de assinar 30 serviços de streaming pra ver filmes e séries."
    mcFala "Isso sem contar os programas que uso pra trabalho, como Word, PowerPoint, AutoCad..."
    mcFala "E os filtros do email sempre deixam passar alguns emails suspeitos."
    mcFala "Então eu realmente devia começar a verificar as coisas que eu baixo antes de abrir!"
    mcFala "Isso me lembra que eu baixei um monte de filmes e jogos pirata e diversos anexos de email..."
    mcFala "Acho que é uma boa começar verificando todos eles antes de abrir."
    mcPensa "Se não me engano é só abrir o antivírus, ícone de escudo na barra de ferramentas, e ir na aba de verificar..."
    mcFala "Bom é que o sistema já deixa tudo meio organizado: Os filmes ficam na pasta de vídeos, e em Documentos ficam planilhas, PDFs e documentos de texto."
    mcFala "As pastas Áudios e Imagens são auto explicativas. E em Downloads ficam todos os programas e jogos."

    label av_desktop_loop:
        window hide
        pause
        #call screen desktop(so)
        jump av_desktop_loop


label av_malware_detected:
    #show screen desktop(so)
    mcFala "Eita parece que ele detectou um malware."
    mcFala "Melhor fazer a remoção dele através do antivirus pra ter certeza que não vai ficar nada!"
    mcPensa "Só acessar a aba 'Remover' e aí basta selecionar os sintomas desse malware e clicar em 'Procurar e Destruir'..."
    return

label fim_fase_av:
    #show screen desktop(so)
    mcFala "Pronto. Esse era o último."
    mcFala "Agora tenho certeza que meu Pc tá livre de ameaças..."
    mcFala "Pelo menos até eu baixar mais alguma coisa."
    $ renpy.full_restart()

label fim_fase_av_b:
    $ so.terminal.toggleAberto()
    $ renpy.pause(0.9, hard=True)
    $ so.terminal.toggleAberto()
    mcFala "Eita... Acho que isso não era pra acontecer."
    $ renpy.pause(2.0, hard=True)
    show screen tela_infectada
    $ renpy.pause(0.5, hard=True)
    mcFala "Malditos pensamentos intrusivos!!"
    mcFala "Eu ainda falei que devia verificar os arquivos no Antivirus antes de abrir qualquer coisa..."
    mcFala "Mas não... Vamos abrir o primeiro arquivo que eu ver, o que pode dar errado não é?!"
    mcFala "Tá aí o resultado... Lá vamos nós levar o computador para o técnico arrumar de novo..."
    $ renpy.full_restart()
