init python:
    import time
    class DescritorArquivo:
        def __init__(self, nome):
            self.nome = nome
            self.dir = None

        @property
        def tam(self) -> int:
            return 0

        def setNome(self, n):
            self.nome = n

        def getNome(self):
            return self.nome

        def setDir(self, d):
            self.dir = d

        def getDir(self):
            return self.dir

        def getCaminho(self):
            c = self.getNome()
            d = self.getDir()
            while d:
                if d.getNome() == "/":
                    return "/" + c
                c = d.getNome() + "/" + c
                d = d.getDir()
            return c

        def getTamanho(self):
            numBytes = self.tam
            for u in ["B", "KB", "MB", "GB", "TB"]:
                if numBytes < 1024.0:
                    return f"{numBytes:.2f} {u}"
                numBytes /= 1024.0
            return f"{numBytes:.2f} TB"

        def getInfo(self):
            return {
                    "nome": self.getNome(),
                    "tamanho": self.getTamanho(),
                    "caminho": self.getCaminho(),
                    "tipo": "Diretorio" if isinstance(self, Diretorio) else "Arquivo",
                    }

    class Arquivo(DescritorArquivo):
        def __init__(self, nome, tam=0, malware=None):
            super().__init__(nome)
            self._tam = tam
            self.malware = malware

        @property
        def tam(self) -> int:
            return self._tam

        def getInfo(self):
            info = super().getInfo()
            if self.malware:
                info["malware"] = self.malware
            return info
                
    class Diretorio(DescritorArquivo):
        def __init__(self, nome, conteudo):
            super().__init__(nome)
            self.conteudo = conteudo
            for item in self.conteudo.values():
                item.setDir(self)

        @property
        def tam(self) -> int:
            return sum(item.tam for item in self.conteudo.values())

        def getConteudo(self):
            return sorted(self.conteudo.values(), key=lambda item: item.nome)

        def removerItem(self, item):
            self.conteudo.pop(item.getNome())
            item.setDir(None)

        def adicionarItem(self, item):
            self.conteudo[item.getNome()] = item
            item.setDir(self)

        def getItem(self, n):
            return self.conteudo.get(n)

        def getSubdir(self, n):
            item = self.getItem(n)
            if isinstance(item, Diretorio):
                return item
            return None

        def getArq(self, n):
            item = self.getItem(n)
            if isinstance(item, Arquivo):
                return item
            return None
                
    class GerenciadorArquivos():
        def __init__(self, r):
            self.dir_raiz = r
            if store.fase == "Antivirus" or store.fase == "Backdoor_TCP":
                self.dir_home = self.dir_raiz.getItem("C:").getItem("usuario")
            else:
                self.dir_home = self.dir_raiz.getItem("home").getItem("usuario")
            self.dir_lixo = self.dir_home.getItem("Lixeira")
            self.interfaces = []
            
        def getInterfaceSisArqs(self):
            intSisArq = InterfaceSistemaArquivos(self, len(self.interfaces))
            self.interfaces.append(intSisArq)
            return intSisArq

        def encontraItem(self, caminhoAbs="/"):
            if not caminhoAbs.startswith("/"):
                return None, f"Erro: Caminho '{caminhoAbs}' invalido."
            d = self.dir_raiz
            partes = caminhoAbs.split("/")
            for t in partes:
                if t == "":
                    continue
                elif isinstance(d, Arquivo):
                    return None, f"Erro: '{d.getNome()}' não é um diretório."
                prox = d.getItem(t)
                if prox:
                    d = prox
                else:
                    return None, f"Erro: '{t}' não encontrado em '{d.getDir()}'"
            return d, None

        def deletaItem(self, caminhoAbs):
            item, erro = self.encontraItem(caminhoAbs)
            if erro:
                return erro
            item.getDir().removerItem(item)
            self.dir_lixo.adicionarItem(item)
            return None

    class InterfaceSistemaArquivos():
        def __init__(self, gA, ide):
            self.gArq = gA
            self.id = ide
            self.l_voltar = []
            self.l_avancar = []
            self.dir_atual = self.gArq.dir_home
            self.arq_sel = {}
            self.ultimoItem = None
            self.t_anterior = 0.0

        def voltar(self):
            if self.l_voltar:
                self.l_avancar.append(self.dir_atual)
                self.dir_atual = self.l_voltar.pop()
            self.arq_sel = {}

        def avancar(self):
            if self.l_avancar:
                self.l_voltar.append(self.dir_atual)
                self.dir_atual = self.l_avancar.pop()
            self.arq_sel = {}

        def home(self):
            if self.dir_atual != self.gArq.dir_home:
                self.l_avancar.clear()
                self.l_voltar.append(self.dir_atual)
                self.dir_atual = self.gArq.dir_home
            self.arq_sel = {}

        def atualizaDir(self, d):
            self.l_voltar.append(self.dir_atual)
            self.dir_atual = d
            self.l_avancar.clear()
            self.arq_sel = {}

        def expandeCaminho(self, caminho):
            # Expande o caminho recebido para o caminho absoluto
            if caminho.startswith("/"):
                cExp = caminho
            elif caminho.startswith("~"):
                cExp = self.gArq.dir_home.getCaminho() + caminho[1:]
            else:
                cExp = self.dir_atual.getCaminho() + "/" + caminho
            partes = cExp.split("/")
            cFinal = []
            # Processa cada parte do caminho lidando com '.' e '..'
            for t in partes:
                if t == "" or t == ".":
                    continue
                elif t == "..":
                    if cFinal:
                        cFinal.pop()
                else:
                    cFinal.append(t)
            # Junta as partes do caminho novamente separadas por '/'
            return "/" + "/".join(cFinal)
                
        def listaItensDir(self, caminho="."):
            caminhoAbsoluto = self.expandeCaminho(caminho)
            d, erro = self.gArq.encontraItem(caminhoAbsoluto)
            if erro:
                return None, erro
            if isinstance(d, Arquivo):
                return None, d.getNome()
            return [item.getInfo() for item in d.getConteudo()], None

        def navegaDir(self, caminho):
            caminhoAbsoluto = self.expandeCaminho(caminho)
            d, erro = self.gArq.encontraItem(caminhoAbsoluto)
            if erro:
                return erro
            if isinstance(d, Arquivo):
                return f"Erro: '{d.getNome()}' não é um diretório."
            self.atualizaDir(d)

        def getItem(self, caminho):
            caminhoAbsoluto = self.expandeCaminho(caminho)
            item, erro = self.gArq.encontraItem(caminhoAbsoluto)
            if erro:
                return None, erro
            return item.getInfo(), None

        def excluiItem(self, caminho):
            caminhoAbsoluto = self.expandeCaminho(caminho)
            return self.gArq.deletaItem(caminhoAbsoluto)

        def getLocAtual(self):
            return self.dir_atual.getCaminho()

        def fechar(self):
            self.l_avancar.clear()
            self.l_voltar.clear()
            self.dir_atual = self.gArq.dir_home
            self.arq_sel = {}
            self.t_anterior = 0.0
            self.ultimoItem = {}

        def handleClickItem(self, item):
            self.arq_sel = item
            t_atual = time.time()
            eh_duplo = (self.arq_sel == self.ultimoItem) and ((t_atual - self.t_anterior) < 0.4)
            if eh_duplo:
                if self.arq_sel.get("tipo") == "Diretorio":
                    self.navegaDir(self.arq_sel.get("nome"))
                elif fase == "Backdoor_TCP":
                    if self.arq_sel.get("nome") == "multa.pdf":
                        self.t_anterior = 0.0
                        self.ultimoItem = {}
                        renpy.call("sintomas_backdoor_tcp")
                    else:
                        renpy.call("fala_irrelevancia")
                elif fase == "Antivirus":
                    renpy.call("fim_fase_av_b")
                    
                self.t_anterior = 0.0
                self.ultimoItem = {}
            else:
                self.t_anterior = t_atual
                self.ultimoItem = self.arq_sel


    class ExploradorArquivos():
        def __init__(self, sisArq):
            self.aberto = False
            self.sisArq = sisArq

        def toggleAberto(self):
            self.aberto = not self.aberto

    import re
    def preparar_nome(nome):
        # 1. Insere quebra após underscores e pontos
        nome_formatado = nome.replace("_", "_\u200b").replace(".", ".\u200b")
        # 2. Insere quebra em limites CamelCase (minúscula seguida de maiúscula, ex: macrosoftOffice)
        nome_formatado = re.sub(r'(?<=[a-z])(?=[A-Z])', '\u200b', nome_formatado)
        # 3. Insere quebra de letra para número (ex: S04, Ep3)
        nome_formatado = re.sub(r'(?<=[a-zA-Z])(?=[0-9])', '\u200b', nome_formatado)
        # 4. Insere quebra de número para letra (ex: 4EP, 3D)
        nome_formatado = re.sub(r'(?<=[0-9])(?=[a-zA-Z])', '\u200b', nome_formatado)
        return nome_formatado


screen explorador_arquivos_app(expArq):
    frame:
        xysize (230, 219)
        background gera_app_bg_img(230, 219)
        padding (4, 2, 4, 2)
        vbox:
            xsize 222
            xalign 0.5
            spacing 2
            use t_bar("Explorador de Arquivos", Function(expArq.toggleAberto), 222, 17)
            use explorador_arquivos(expArq.sisArq)



screen explorador_arquivos(sisArqs):
    frame:
        xalign 0.5
        background None
        padding (0, 0, 0, 0)
        top_margin 2

        vbox:
            xsize 222
            xalign 0.5
            spacing 2

            hbox:
                xsize 222
                xalign 0.0
                spacing 2

                # Botão de voltar
                imagebutton:
                    auto "images/ui/Back_Icon_%s.png"
                    xysize (17, 13)
                    action Function(sisArqs.voltar)

                # Botão de avancar
                imagebutton:
                    auto "images/ui/Foward_Icon_%s.png"
                    xysize (17, 13)
                    action Function(sisArqs.avancar)

                # Botão de home
                imagebutton:
                    auto "images/ui/Home_Icon_%s.png"
                    xysize (17, 13)
                    action Function(sisArqs.home)

                # Barra do caminho ate o diretorio atual
                frame:
                    xysize (165, 13)
                    background gera_selected_button_img(165, 13)
                    padding (4, 2, 4, 2)
                    text sisArqs.getLocAtual():
                        color "#000000"
                        size 4
                        align (0.0, 0.5)

            side ("c r"):
                xysize(222, 177)
                xalign 0.5
                spacing 0
                frame:
                    background gera_scrollable_bg_img(210, 177)
                    xysize (210, 177)
                    padding (4, 6, 3, 6)
                    viewport id "exp_arqs_[sisArqs.id]":
                        mousewheel True
                        vbox:
                            xsize 203
                            spacing 15
                            $ conteudo, _ = sisArqs.listaItensDir()
                            $ n_itens = len(conteudo)
                            for i in range(0, n_itens, 3):
                                hbox:
                                    spacing 22
                                    for j in range(min(3, n_itens - i)):
                                        $ item = conteudo[i+j]
                                        textbutton preparar_nome(item.get("nome")):
                                            style ("dir_item" if item.get("tipo") == "Diretorio" else "arq_item")
                                            selected (sisArqs.arq_sel == item)
                                            action Function(sisArqs.handleClickItem, item)
                use scrollbar("exp_arqs_[sisArqs.id]", 177)

