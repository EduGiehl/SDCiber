init python:
    class Malware:
        def __init__(self, categoria, descricao, sintomas):
            self.categoria = categoria
            self.descricao = descricao
            self.sintomas = set(sintomas)



    class Enciclopedia():
        def __init__(self):
            self.malwares = {
                # --- Vírus ---
                "File_Virus": Malware(
                    "File_Virus",
                    "Utiliza programas ou arquivos executáveis como hospedeiros, podendo substituir partes ou sobrescrever completamente o arquivo. Quando executado, o vírus é ativado junto ou no lugar do programa esperado, replicando-se para outros executáveis e realizando ações danosas.",
                    ["Comportamento errático ou fora do esperado", "Ícone ou extensão do arquivo mudou", "Programa trava ao ser executado"]
                ),
                "Boot_Sector_Virus": Malware(
                    "Boot_Sector_Virus",
                    "Infecta a área de inicialização de unidades de armazenamento, ocultando-se junto a metadados. Depende de o usuário utilizar a unidade infectada para inicialização ou de vulnerabilidades no processamento de metadados para ser executado e propagar-se.",
                    ["Mensagens de erro durante a inicialização do dispositivo", "Lentidão ao inicializar o sistema", "Desaparecimento de partições"]
                ),
                "Macro_Virus": Malware(
                    "Macro_Virus",
                    "Se hospeda em arquivos de programas que suportam automações ou macros usando a mesma linguagem (comumente VBA), que possui permissão para interagir diretamente com o sistema operacional. Ao abrir o arquivo, afeta os templates e infecta novos arquivos criados ou abertos.",
                    ["Novos arquivos com formatação fora do padrão", "Solicitações para habilitar macros ao abrir um arquivo"]
                ),
                "Script_Virus": Malware(
                    "Script_Virus",
                    "Escritos em linguagem de script, podem utilizar arquivos autônomos processados pelo próprio sistema operacional como hospedeiros (.html, .sh, .vbs), sem depender de um programa específico para execução.",
                    ["Console ou terminal surgindo e desaparecendo rapidamente", "Redirecionamento de um link para uma página de phishing com alertas falsos"]
                ),

                # --- Worms ---
                "Email_Worm": Malware(
                    "Email_Worm",
                    "Utiliza o e-mail da vítima para se propagar automaticamente para todos os contatos da agenda, enviando uma cópia de si mesmo em anexo.",
                    ["Notificações de falha na entrega de e-mails", "Grande quantidade de mensagens acumuladas nos itens enviados"]
                ),
                "Net_Worm": Malware(
                    "Net_Worm",
                    "Busca na rede local ou externa por serviços de acesso compartilhado ativos (unidades, arquivos ou outros dispositivos), realizando varreduras intensas que consomem largura de banda.",
                    ["Conexão instável com a Internet", "Picos de tráfego de rede constantes"]
                ),
                "IM_Worm": Malware(
                    "IM_Worm",
                    "Propaga-se através de aplicativos de mensagens instantâneas com sessões ativas no dispositivo, enviando cópias de arquivos maliciosos ou links acompanhados de mensagens de engenharia social para os contatos.",
                    ["Grande número de mensagens recebidas de contatos pessoais questionando ou reclamando sobre arquivos ou links recebidos"]
                ),
                "P2P_Worm": Malware(
                    "P2P_Worm",
                    "Dissemina-se através de redes Peer-to-Peer (P2P), copiando-se para diretórios de compartilhamento (como clientes torrent) utilizando nomes chamativos e atrativos.",
                    ["Surgimento de arquivos desconhecidos nas pastas de compartilhamento P2P", "Aumento no tráfego de upload do dispositivo"]
                ),

                # --- Ransomwares ---
                "Locker_Ransomware": Malware(
                    "Locker_Ransomware",
                    "Fere a disponibilidade do sistema utilizando escalada de privilégios para restringir ou bloquear completamente o acesso do usuário aos recursos, periféricos ou à tela de login do dispositivo.",
                    ["Periféricos (mouses e teclados) inoperantes", "Interface sobreposta com janela de aviso de resgate", "Tela de bloqueio com imagem de resgate ou aviso durante a inicialização"]
                ),
                "Crypto_Ransomware": Malware(
                    "Crypto_Ransomware",
                    "Ameaça a integridade do sistema criptografando todos os arquivos do usuário (documentos, imagens, vídeos) e exibindo um pop-up de resgate, frequentemente acompanhado de um temporizador de urgência.",
                    ["Uso elevado de CPU devido ao processo de criptografia", "Alteração de extensões de arquivos", "Alteração de ícones dos arquivos à medida que a criptografia avança"]
                ),

                # --- Spywares ---
                "Adware": Malware(
                    "Adware",
                    "Software que exibe anúncios automaticamente na tela do dispositivo (pop-ups em navegadores ou tela de bloqueio) e coleta dados do usuário para comercialização com anunciantes sem consentimento.",
                    ["Quantidade massiva de anúncios mesmo sem navegar na internet", "Pesquisas redirecionadas", "Conexão instável com a Internet"]
                ),
                "Keylogger": Malware(
                    "Keylogger",
                    "Intercepta a comunicação entre o teclado e softwares legítimos do dispositivo, registrando cada tecla pressionada para roubar credenciais, informações de login e senhas.",
                    ["Consumo elevado de recursos do sistema", "Atraso visível entre o acionamento de teclas e a exibição dos caracteres na tela"]
                ),
                "Ladroes_de_Informacao": Malware(
                    "Ladroes_de_Informacao",
                    "Programas que realizam varreduras profundas no dispositivo em busca de dados sensíveis como contatos, e-mails, nomes de usuário e senhas para uso em roubo de identidade ou golpes de phishing.",
                    ["Acesso excessivo ao disco do dispositivo"]
                ),
                "Stalkerware": Malware(
                    "Stalkerware",
                    "Spyware voltado para o monitoramento contínuo das atividades e gravação oculta de áudios e vídeos por meio de câmeras e microfones conectados.",
                    ["Localização do dispositivo sendo consultada (pinada) com frequência", "LEDs da câmera acendendo em momentos inesperados", "Ícone de uso do microfone aparecendo aleatoriamente"]
                ),

                # --- Backdoors ---
                "Backdoor_TCP": Malware(
                    "Backdoor_TCP",
                    "Script que estabelece um processo servidor abrindo portas TCP ou UDP na interface de rede para gerenciamento de pacotes e acesso remoto, garantindo persistência por meio de escalada de privilégios.",
                    ["Terminal abriu e fechou rapidamente", "Processos desconhecidos usando recursos de CPU e rede constantemente", "Picos de tráfego de rede mesmo com o dispositivo ocioso", "Solicitação suspeita para acessar o firewall"]
                ),
                "Backdoor_SSH": Malware(
                    "Backdoor_SSH",
                    "Variant complexa que explora o protocolo legítimo SSH injetando a chave de acesso do invasor no arquivo de autorizações (~/.ssh/authorized_keys), garantindo acesso remoto sem precisar manter um programa malicioso em execução.",
                    ["Aparição repentina do arquivo authorized_keys sob domínio de um usuário que nunca configurou conexões remotas", "Acesso remoto ao dispositivo em horários incomuns"]
                ),

                # --- Trojans ---
                "Trojan": Malware(
                    "Trojan",
                    "Software que se disfarça de programa legítimo, mas possui funcionalidades ocultas maliciosas incorporadas para instalar outros malwares ou executar rotinas nocivas de forma discreta.",
                    ["Sintomas idênticos aos do malware acoplado ou instalado em sua rotina (ex: comportamentos de Backdoor ou Ransomware)"]
                ),

                # --- Cryptojacking ---
                "Web_Based_Cryptojacking": Malware(
                    "Web_Based_Cryptojacking",
                    "Scripts de mineração de criptomoedas injetados em sites legítimos que executam em segundo plano no navegador, utilizando os recursos computacionais do visitante enquanto o site permanecer aberto.",
                    ["Aumento repentino no uso de CPU e placa de vídeo ao acessar páginas web específicas", "Queda de desempenho e aumento no consumo de energia durante a navegação"]
                ),
                "Host_Based_Cryptojacking": Malware(
                    "Host_Based_Cryptojacking",
                    "Software de mineração de criptomoedas instalado diretamente no sistema operacional do dispositivo através de técnicas de camuflagem para explorar continuamente seus recursos de hardware.",
                    ["Alto uso de CPU e placa de vídeo mesmo com o dispositivo ocioso", "Perda perceptível de desempenho geral", "Aumento no consumo de energia elétrica"]
                )
            }

            self.malware_sel = None

        def setMalwareSel(self, m):
            self.malware_sel = m

        def getInfoMalware(self, m):
            return self.malwares.get(m)

        def getInfoMalwareSel(self):
            return self.getInfoMalware(self.malware_sel)

        def listaMalwares(self):
            return self.malwares.keys()

        def listaTodosSintomas(self):
            l_sintomas = set()
            for m in self.malwares.values():
                l_sintomas.update(m.sintomas)
            return sorted(l_sintomas)

        def getPossiveisMalwares(self, sintomas):
            if sintomas:
                return [m.categoria for m in self.malwares.values() if sintomas.issubset(m.sintomas)]
            return []



    class Scanner():
        def __init__(self, av):
            self.av = av
            self.status = "idle"
            self.arqSel = {}

        def setStatus(self, s):
            self.status = s

        def getStatus(self):
            return self.status

        def setArqSel(self, arq):
            self.arqSel = arq

        def verificar(self, arq):
            if store.fase == "Antivirus":
                if not arq.get("malware"):
                    arqsVerificados.add(arq.get("caminho"))
            self.setArqSel(arq)
            self.setStatus("verificando")
            self.av.sisArq.fechar()



    class Removedor():
        def __init__(self, av):
            self.av = av
            self.l_sintomas = self.av.enciclopedia.listaTodosSintomas()
            self.sintomas_sel = set()

        def isSintomaSel(self, s):
            return s in self.sintomas_sel
                
        def toggleSintomaSel(self, s):
            if self.isSintomaSel(s):
                self.sintomas_sel.discard(s)
            else:
                self.sintomas_sel.add(s)

        def listaSintomas(self):
            return self.l_sintomas

        def listaPossiveisMalwares(self):
            return self.av.enciclopedia.getPossiveisMalwares(self.sintomas_sel)

        def removeMalware(self, malwares):
            if store.fase == "Antivirus":
                arq = self.av.scanner.arqSel
                self.av.scanner.setArqSel(None)
                self.av.scanner.setStatus("idle")
                if arq and arq.get("malware"):
                    if arq.get("malware") in malwares:
                        arqsVerificados.add(arq.get("caminho"))
                        self.av.sisArq.excluiItem(arq.get("caminho"))
                checaFimFaseAv()
                return
            elif store.fase == "Backdoor_TCP" and store.fase in malwares:
                renpy.call("fim_fase_backdoor_tcp")



    class Antivirus():
        def __init__(self, interSisArq):
            self.aberto = False
            self.aba = "Enciclopedia"
            self.sisArq = interSisArq
            self.enciclopedia = Enciclopedia()
            self.remover = Removedor(self)
            self.scanner = Scanner(self)

        def toggleAberto(self):
            self.aberto = not self.aberto

        def setAba(self, aba):
            self.aba = aba

        def getAba(self):
            return self.aba



screen antivirus_app(av):
    frame:
        xysize (360, 308)
        background gera_app_bg_img(360, 308)
        padding (4, 2, 4, 2)

        vbox:
            xsize 352
            xalign 0.5
            spacing 2

            # Titulo e botão de fechar
            use t_bar("Antivirus - 1.0", Function(av.toggleAberto), 352, 17)

            frame:
                background None
                padding (0, 0, 0, 0)
                top_margin 2

                hbox:
                    xsize 352
                    xalign 0.5
                    spacing 5

                    # Botão da Enciclopedia
                    use botao("Enciclopedia", 60, 13, [SelectedIf(av.getAba() == "Enciclopedia"), Function(av.setAba, "Enciclopedia")])

                    # Botão do Scanner
                    use botao("Verificar", 60, 13, [SelectedIf(av.getAba() == "Verificar"), Function(av.setAba, "Verificar")])

                    # Botão do Removedor
                    use botao("Remover", 60, 13, [SelectedIf(av.getAba() == "Remover"), Function(av.setAba, "Remover")])

            $ av_curr_tab = av.getAba()
            if av_curr_tab == "Enciclopedia":
                use av_enciclopedia(av.enciclopedia)
            elif av_curr_tab == "Verificar":
                use av_scanner(av.scanner)
            else:
                use av_remove(av.remover)



screen av_enciclopedia(enciclo):
    hbox:
        spacing 2
        side ("c r"):
            xysize (129, 266)
            spacing 0
            frame:
                background gera_scrollable_bg_img(117, 266)
                xysize (117, 266)
                padding (3, 3, 2, 3)
                viewport id "enc_malware_list":
                    mousewheel True
                    vbox:
                        xsize 112
                        xalign 0.5
                        spacing 1
                        for m in enciclo.listaMalwares():
                            use botao_lista(m.replace("_", " "), 112, 19, [SelectedIf(enciclo.malware_sel == m), Function(enciclo.setMalwareSel, m)])
            use scrollbar("enc_malware_list", 266)

        side ("c r"):
            xysize (221, 266)
            spacing 0
            frame:
                background gera_scrollable_bg_img(209, 266)
                xysize (209, 266)
                padding (4, 4, 4, 4)
                viewport id "enc_malware_desc":
                    mousewheel True
                    $ av_malware_sel = enciclo.getInfoMalwareSel()
                    if av_malware_sel:
                        vbox:
                            xsize 201
                            spacing 10
                            text av_malware_sel.categoria size 9 bold True xalign 0.5 color "#000000"
                            text av_malware_sel.descricao size 5 color "#000000"
                            text "Os sintomas apresentados por uma infecção desse tipo são:" size 5 color "#000000"
                            for s in av_malware_sel.sintomas:
                                text s size 5 color "#000000"
                    else:
                        text "Selecione um Malware para ver detalhes.":
                            size 5
                            xalign 0.5
                            color "#000000"
            use scrollbar("enc_malware_desc", 266)



screen av_remove(rm):
    hbox:
        spacing 2
        frame:
            background gera_app_bg_img(221, 266)
            xysize(221, 266)
            padding (0, 2, 0, 0)
            vbox:
                spacing 0
                frame:
                    background None
                    xysize(221, 17)
                    text "Sintomas":
                        size 7
                        align (0.5, 0.5)
                        color "#000000"
                side ("c r"):
                    xysize(221, 247)
                    spacing 0
                    frame:
                        background gera_scrollable_bg_img(209, 247)
                        xysize (209, 247)
                        padding (4, 4, 4, 4)
                        viewport id "sintomas_l":
                            mousewheel True
                            vbox:
                                xsize 201
                                xalign 0.0
                                spacing 4
                                for s in rm.listaSintomas():
                                    textbutton s:
                                        style "check_button"
                                        action [SelectedIf(rm.isSintomaSel(s)), Function(rm.toggleSintomaSel, s)]
                    use scrollbar("sintomas_l", 247)
                            
        vbox:
            spacing 2
            side ("c r"):
                xysize (129, 247)
                spacing 0
                frame:
                    background gera_scrollable_bg_img(117, 247)
                    xysize (117, 247)
                    padding (4, 4, 4, 4)
                    viewport id "possiveis_malwares":
                        mousewheel True
                        vbox:
                            xsize 113
                            xalign 0.5
                            spacing 5

                            $ possiveis = rm.listaPossiveisMalwares()
                            if not rm.sintomas_sel:
                                text "Selecione os sintomas":
                                    size 5
                                    color "#000000"
                                    xalign 0.5
                            elif not possiveis:
                                text "Nenhum malware com os sintomas selecionados":
                                    size 5
                                    xalign 0.5
                                    color "#000000"
                            else:
                                for m in possiveis:
                                    text m:
                                        size 5
                                        color "#000000"
                                        xalign 0.5
                use scrollbar("possiveis_malwares", 247)

            use botao("Procurar e Destruir", 129, 17, If(len(possiveis) == 1, Function(rm.removeMalware, possiveis)))
            # Se quiser ser mais especifico e forçar o jogador a ir na
            # enciclopedia e ler sobre os possiveis malwares pra identificar
            # todos os sintomas e o exato que ta infectando o pc, muda a
            # condição do if para == 1 antes tava 1<=len(possiveis)<=5



screen av_scanner(scanner):
    hbox:
        spacing 2
        vbox:
            xsize 120
            spacing 8
            frame:
                background None
                xsize 120
                padding (0, 2, 0, 0)
                use botao("Slecionar Arquivo", 120, 17, [SelectedIf(scanner.getStatus() == "selecionar"), Function(scanner.setArqSel, None), Function(scanner.setStatus, "selecionar")])

            if scanner.arqSel:
                if scanner.arqSel.get("tipo") == "Diretorio":
                    add "[arqImgPath]/Dir_Icon_idle.png" xalign 0.5
                else:
                    add "[arqImgPath]/Arq_Icon_idle.png" xalign 0.5
                text scanner.arqSel.get("nome"):
                    color "#000000"
                    size 5
                    xalign 0.5
                if scanner.getStatus() == "verificado":
                    text "Tamanho: " + scanner.arqSel.get("tamanho"):
                        color "#000000"
                        size 5
                        xalign 0.0
                    text "Caminho: " + scanner.arqSel.get("caminho"):
                        color "#000000"
                        size 5
                        xalign 0.0

        if scanner.getStatus() == "selecionar":
            frame:
                xysize (230, 215)
                background gera_idle_bg_img(230, 215)
                padding (4, 2, 4, 2)
                vbox:
                    xsize 222
                    xalign 0.5
                    spacing 2
                    use explorador_arquivos(scanner.av.sisArq)
                    hbox:
                        spacing 2
                        xalign 1.0
                        use botao("Cancelar", 75, 13, [Function(scanner.setStatus, "idle"), Function(scanner.av.sisArq.fechar)])
                        use botao("Verificar", 75, 13, If(scanner.av.sisArq.arq_sel.get("tipo") == "Arquivo", Function(scanner.verificar, scanner.av.sisArq.arq_sel)))

        elif scanner.getStatus() == "verificando":
            frame:
                background None
                xysize (230, 266)
                padding (5, 0, 0, 0)
                text "Verificando arquivo. Aguarde...":
                    color "#000000"
                    size 7
                    align (0.5, 0.0)
            timer 2.0 action [Function(scanner.setStatus, "verificado"), Function(checaFimFaseAv)]

        elif scanner.getStatus() == "verificado":
            if scanner.arqSel.get("malware"):
                timer 3 action Call("av_malware_detected")

                $ m = scanner.av.enciclopedia.getInfoMalware(scanner.arqSel.get("malware"))
                side ("c r"):
                    xysize (230, 266)
                    xalign 0.5
                    spacing 0
                    frame:
                        background gera_scrollable_bg_img(218, 266)
                        xysize (218, 266)
                        padding (3, 3, 2, 3)
                        viewport id "scan_report":
                            mousewheel True
                            vbox:
                                xsize 213
                                spacing 3
                                text m.categoria:
                                    color "#000000"
                                    size 9 bold True
                                    xalign 0.5
                                text m.descricao:
                                    color "#000000"
                                    size 5
                                    xalign 0.0
                                text "Os sintomas apresentados em uma infecção por [m.categoria] podem ser consultados na aba Enciclopedia.":
                                    color "#000000"
                                    size 5
                                    xalign 0.0

                    use scrollbar("scan_report", 266)

            else:
                frame:
                    background None
                    xysize (230, 266)
                    padding (5, 2, 2, 2)
                    text "Nenhum Malware detectado. Porém podem ocorrer falsos negativos, afinal nenhum antivirus é superpoderoso. Logo, recomenda-se a verificação do arquivo por mais de um antivirus. =)":
                        color "#000000"
                        size 7
                        align (0.0, 0.0)







