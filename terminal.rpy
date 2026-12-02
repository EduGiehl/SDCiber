init python:
    class Terminal:
        def __init__(self, so, sisArq, user=None):
            self.aberto = False
            self.so = so
            self.sisArq = sisArq
            self.usr = user
            self.usrAux = None
            self.historico = []
            self.contas = {"root":"titanium", "pedro":"b4ta7a"}
            self.status = "autenticado" if self.usr else "aguardando_user"
            self.atualizaHistorico(self.prompt)

        @property
        def prompt(self):
            if self.status == "aguardando_user":
                return " -- Autenticação Necessária --\nUsuário:"
            elif self.status == "aguardando_senha" or self.status == "atualizando_senha":
                return "Senha:"
            return f"Usuário: {self.usr}\nDiretório atual: {self.sisArq.getLocAtual()}"

        def setStatus(self, s):
            self.status = s

        def setUsr(self, u):
            self.usr = u

        def setUsrAux(self, usr):
            self.usrAux = usr

        def autenticaUsr(self, senha):
            s = self.contas.get(self.usrAux)
            if not s:
                self.setStatus("aguardando_user")
                u = self.usrAux
                self.setUsrAux(None)
                return f"Erro: Usuário '{u}' não encontrado."
            elif senha != s:
                self.setStatus("aguardando_user")
                self.setUsrAux(None)
                return f"Erro: Senha incorreta."
            self.usr = self.usrAux
            self.setStatus("autenticado")
            self.setUsrAux(None)
            return None

        def carregaSO(self):
            self.so.setUsr(self.usr)

        def sair(self):
            self.setUsr(None)
            self.setUsrAux(None)
            self.clear()
            self.setStatus("aguardando_user")
            self.atualizaHistorico(self.prompt)

        def toggleAberto(self):
            self.aberto = not self.aberto

        def cd(self, path):
            self.atualizaHistorico(f"Navegando para '{path}'...")
            erro = self.sisArq.navegaDir(path)
            if erro:
                self.atualizaHistorico(erro)

        def ls(self, parametros=None):
            if not parametros:
                l, erro = self.sisArq.listaItensDir()
                if erro:
                    self.atualizaHistorico(erro)
                    return
                l_aux = [item.get("nome") for item in l]
                out = "\n".join(l_aux)
                self.atualizaHistorico(out)
                return
            entradaSeparada = parametros.strip().split(" ")
            if len(entradaSeparada) >= 2:
                l, erro = self.sisArq.listaItensDir(entradaSeparada[1])
                if erro:
                    self.atualizaHistorico(erro)
                    return
                l_aux = [item.get("tamanho") + "    " + item.get("nome") for item in l]
                out = "./\n../\n" + "\n".join(l_aux)
                self.atualizaHistorico(out)
                return
            if entradaSeparada[0].startswith("-"):
                l, erro = self.sisArq.listaItensDir()
                if erro:
                    self.atualizaHistorico(erro)
                    return
                l_aux = [item.get("tamanho") + "    " + item.get("nome") for item in l]
                out = "./\n../\n" + "\n".join(l_aux)
                self.atualizaHistorico(out)
                return
            l, erro = self.sisArq.listaItensDir(entradaSeparada[0])
            if erro:
                self.atualizaHistorico(erro)
                return
            l_aux = [item.get("nome") for item in l]
            out = "\n".join(l_aux)
            self.atualizaHistorico(out)

        def cat(self, caminho):
            arq, erro = self.sisArq.getItem(caminho)
            if erro:
                self.atualizaHistorico(erro)
                return
            if arq.get("tipo") == "Diretorio":
                self.atualizaHistorico("Erro: comando 'cat' não funciona em diretórios.")
                return
            if fase == "Locker_Ransomware":
                if arq.get("nome") == "background_service.service":
                    self.atualizaHistorico("[[Unit]\nDescription=Gerenciador de Sessão e Atualização de Fontes do Sistema\nAfter=network.target\n\n\n[[Service]\nType=simple\n# Binário a ser executado\nExecStart=/home/usuario/.cache/.sys_service --daemon\n\n# Reinicia o processo sempre que detectar que não está executando\nRestart=always\n# Tempo de espera antes de reiniciar o processo derrubado (5 segundos)\nRestartSec=5\n\n\n[[Install]\n# Define que o serviço inicia automaticamente junto com o ambiente do usuário\nWantedBy=default.target\n\n")
                    renpy.run(Call("fala_persis1_fase_locker"))
                    return
                elif arq.get("nome") == "update_system.desktop":
                    self.atualizaHistorico("[[Desktop Entry]\nType=Application\nName=Xorg Session Framework Update\nComment=Mantém os drivers gráficos atualizados em segundo plano\n# Binário a ser executado\nExec=python3 /home/usuario/.local/share/.cache/locker_malware.py --lock\nIcon=system-software-update\nTerminal=false\nNoDisplay=true\nX-GNOME-Autostart-enabled=true\n")
                    renpy.run(Call("fala_persis2_fase_locker"))
                    return
            elif fase == "Backdoor_SSH":
                pass
            renpy.run(Call("fala_irrelevancia"))

        def tail(self, caminho):
            arq, erro = self.sisArq.getItem(caminho)
            if erro:
                self.atualizaHistorico(erro)
                return
            if arq.get("tipo") == "Diretorio":
                self.atualizaHistorico("Erro: 'tail' só pode ser usado em arquivos.")
                return
            if fase == "Locker_Ransomware":
                if arq.get("nome") == ".bashrc":
                    if store.ESTAGIO_ATUAL <= 6:
                        self.atualizaHistorico("# enable programmable completion features\nif [[ -f /etc/bash_completion ] && ! shopt -oq posix; then\n    . /etc/bash_completion\nfi\n(python3 /home/usuario/.local/share/.cache/locker_malware.py &) > /dev/null 2>&1")
                        renpy.run(Call("fala_persis3_fase_locker"))
                    else:
                        self.atualizaHistorico("\n# enable programmable completion features\nif [[ -f /etc/bash_completion ] && ! shopt -oq posix; then\n    . /etc/bash_completion\nfi")
                    return
            elif fase == "Backdoor_SSH":
                if arq.get("nome") == "auth.log":
                    if self.usr == "root":
                        self.atualizaHistorico("2026-10-15T03:14:19.102345-03:00 amadeus sshd[[5210]: Connection from 203.0.113.85 port 49232 on 192.168.1.50 port 22 rdomain ''\n2026-10-15T03:14:22.456789-03:00 amadeus sshd[[5210]: Accepted publickey for pedro from 203.0.113.85 port 49232 ssh2: RSA SHA256:exT/AtTaCkErKeyY7vB9xK1mP5zQ8wR2tY4uI3o\n2026-10-15T03:14:22.460112-03:00 amadeus sshd[[5210]: pam_unix(sshd:session): session opened for user pedro by (uid=0)\n2026-10-15T03:45:10.789123-03:00 amadeus sshd[[5210]: Received disconnect from 203.0.113.85 port 49232:11: user request\n2026-10-15T03:45:10.800456-03:00 amadeus sshd[[5210]: pam_unix(sshd:session): session closed for user pedro\n2026-10-15T08:40:45.112233-03:00 amadeus login[[1022]: pam_unix(login:session): session opened for user pedro by (uid=0)\n2026-10-15T08:40:45.115566-03:00 amadeus systemd-logind[[412]: New session 3 of user pedro.\n2026-10-15T08:45:12.334455-03:00 amadeus su[[6105]: (to root) pedro on tty1\n2026-10-15T08:45:12.340112-03:00 amadeus su[[6105]: pam_unix(su:session): session opened for user root by pedro(uid=1001)")
                        renpy.run(Call("fala_log"))
                    else:
                        self.atualizaHistorico("Erro: Permissão insuficiente.")
                    return
            renpy.run(Call("fala_irrelevancia"))

        def sed(self, parametros):
            paramSeparado = parametros.strip().split(" ")
            arq, erro = self.sisArq.getItem(paramSeparado[-1])
            if erro:
                self.atualizaHistorico(erro)
                return
            if arq.get("tipo") == "Diretorio":
                self.atualizaHistorico("Erro: 'sed' só pode ser usado em arquivos.")
                return
            if fase == "Locker_Ransomware":
                if store.ESTAGIO_ATUAL != 6:
                    renpy.run(Call("fala_ordem_comandos"))
                    return
                if paramSeparado[0] == "-i" and paramSeparado[1] == "'$d'":
                    store.ESTAGIO_ATUAL += 1
                    renpy.run(Call("fala_etapas_fase_locker"))
                else:
                    renpy.run(Call("fala_comando_errado"))
                return
            renpy.run(Call("fala_irrelevancia"))

        def systemctl(self, parametros):
            if fase == "Locker_Ransomware":
                if store.ESTAGIO_ATUAL != 0:
                    renpy.run(Call(fala_ordem_comandos))
                    return
                if parametros == "--user --global disable background_service.service":
                    store.ESTAGIO_ATUAL += 1
                    renpy.run(Call("fala_etapas_fase_locker"))
                else:
                    renpy.run(Call("fala_comando_errado"))
                return
            renpy.run(Call("fala_irrelevancia"))

        def pkill(self, parametros):
            if fase == "Locker_Ransomware":
                if store.ESTAGIO_ATUAL != 1:
                    renpy.run(Call("fala_ordem_comandos"))
                    return
                if parametros == "-u pedro":
                    store.ESTAGIO_ATUAL += 1
                    renpy.run(Call("fala_etapas_fase_locker"))
                else:
                    renpy.run(Call("fala_comando_errado"))
                return
            renpy.run(Call("fala_irrelevancia"))

        def passwd(self, entrada):
            if fase == "Locker_Ransomware":
                if store.ESTAGIO_ATUAL != 7:
                    renpy.run(Call("fala_ordem_comandos"))
                    return
                if self.status == "atualizando_senha":
                    if self.usr == "root":
                        self.contas[self.usrAux] = entrada
                        store.ESTAGIO_ATUAL += 1
                        renpy.run(Call("fala_etapas_fase_locker"))
                    else:
                        self.atualizaHistorico("Erro: Permissão insuficiente!")
                    self.setUsrAux(None)
                    self.setStatus("autenticado")
                    return
                if not self.contas.get(entrada):
                    self.atualizaHistorico(f"Erro: Usuário '{entrada}' não encontrado.")
                    return
                self.setUsrAux(entrada)
                self.setStatus("atualizando_senha")
                return
            renpy.run(Call("fala_irrelevancia"))

        def rm(self, caminho):
            if fase == "Locker_Ransomware":
                if caminho.endswith(".sys_service") or caminho.endswith("background_service.service"):
                    if store.ESTAGIO_ATUAL != 2 and store.ESTAGIO_ATUAL != 3:
                        renpy.run(Call(fala_ordem_comandos))
                        return
                    erro = self.sisArq.excluiItem(caminho)
                    if erro:
                        self.atualizaHistorico(erro)
                        return
                    store.ESTAGIO_ATUAL += 1
                    if store.ESTAGIO_ATUAL == 4:
                        renpy.run(Call("fala_etapas_fase_locker"))
                    return
                elif caminho.endswith("update_system.desktop") or caminho.endswith("locker_malware.py"):
                    if store.ESTAGIO_ATUAL != 4 and store.ESTAGIO_ATUAL != 5:
                        renpy.run(Call(fala_ordem_comandos))
                        return
                    erro = self.sisArq.excluiItem(caminho)
                    if erro:
                        self.atualizaHistorico(erro)
                        return
                    store.ESTAGIO_ATUAL += 1
                    if store.ESTAGIO_ATUAL == 6:
                        renpy.run(Call("fala_etapas_fase_locker"))
                    return
            elif fase == "Backdoor_SSH":
                if caminho.endswith("authorized_keys"):
                    if store.ESTAGIO_ATUAL != 0:
                        renpy.run(Call(fala_ordem_comandos))
                        return
                    erro = self.sisArq.excluiItem(caminho)
                    if erro:
                        self.atualizaHistorico(erro)
                        return
                    store.ESTAGIO_ATUAL += 1
                    renpy.run(Call("fala_etapas_fase_backdoor_ssh"))
                elif caminho.endswith("otimizador.bin"):
                    if store.ESTAGIO_ATUAL != 1:
                        renpy.run(Call(fala_ordem_comandos))
                        return
                    erro = self.sisArq.excluiItem(caminho)
                    if erro:
                        self.atualizaHistorico(erro)
                        return
                    store.ESTAGIO_ATUAL += 1
                    renpy.run(Call("fala_etapas_fase_backdoor_ssh"))
            renpy.run(Call("fala_irrelevancia"))

        def su(self):
            self.usrAux = "root"
            self.setStatus("aguardando_senha")

        def ufw(self, parametros):
            if fase == "Backdoor_SSH":
                if store.ESTAGIO_ATUAL != 2:
                    renpy.run(Call(fala_ordem_comandos))
                    return
                if parametros == "deny from 203.0.113.85":
                    store.ESTAGIO_ATUAL += 1
                    renpy.run(Call("fala_etapas_fase_backdoor_ssh"))
                else:
                    renpy.run(Call("fala_comando_errado"))
                return
            renpy.run(Call("fala_irrelevancia"))

        def fdisk(self, parametros):
            if parametros != "-l":
                renpy.run(Call("fala_comando_errado"))
                return
            if fase == "Boot_Sector_Virus":
                if store.ESTAGIO_ATUAL != 1 and store.ESTAGIO_ATUAL != 9:
                    renpy.run(Call(fala_ordem_comandos))
                    return
                self.atualizaHistorico("Disco /dev/sda: 465,76 GiB, 500107862000 bytes, 976773168 setores\nModelo do disco: WDC WD5000AAKX-6\nUnidades: setores de 1 * 512 = 512 bytes\nTamanho de setor (lógico/físico): 512 bytes / 512 bytes\nTamanho de E/S (mínimo/ótimo): 512 bytes / 512 bytes\nTipo de rótulo do disco: dos\nIdentificador do disco: 0x1a2b3c4d\n\nDispositivo      Início   	          Fim    	Setores Tamanho Tipo\n/dev/sda1 *      2048  	  1050623      1048576       512M BIOS inicialização\n/dev/sda2  1050624      9439231      8388608      	4G Linux swap\n/dev/sda3  9439232  976771091  967331860    461,3G Linux sistema de arquivos\n\n")
                self.atualizaHistorico("Disco /dev/sdb: 7,46 GiB, 8003635200 bytes, 15632100 setores\nModelo do disco: LiveUSB\nUnidades: setores de 1 * 512 = 512 bytes\nTamanho de setor (lógico/físico): 512 bytes / 512 bytes\nTamanho de E/S (mínimo/ótimo): 512 bytes / 512 bytes\nTipo de rótulo do disco: dos\nIdentificador do disco: 0x8f7e6d5c\n\nDispositivo    Início           Fim      Setores Tamanho Tipo\n/dev/sdb1 *    2048 15632099  15630052        7,4G Linux\n\n")
                self.atualizaHistorico("Disco /dev/sdc: 14,91 GiB, 16000000000 bytes, 31250000 setores\nModelo do disco: USB Flash Drive\nUnidades: setores de 1 * 512 = 512 bytes\nTamanho de setor (lógico/físico): 512 bytes / 512 bytes\nTamanho de E/S (mínimo/ótimo): 512 bytes / 512 bytes\nTipo de rótulo do disco: dos\nIdentificador do disco: 0x44556677\n\nDispositivo     Início           Fim      Setores Tamanho Tipo\n/dev/sdc1  *    2048  31249999  31247952      14,9G Linux\n")
                store.ESTAGIO_ATUAL += 1
                renpy.run(Call("fala_etapas_fase_bootsector_v"))
                return
            renpy.run(Call("fala_irrelevancia"))

        def fsck(self, parametros):
            if not "-y" in parametros:
                renpy.run(Call("fala_comando_errado"))
                return
            if fase == "Boot_Sector_Virus":
                if store.ESTAGIO_ATUAL != 2 and store.ESTAGIO_ATUAL != 3 and store.ESTAGIO_ATUAL != 11 and store.ESTAGIO_ATUAL != 12:
                    renpy.run(Call(fala_ordem_comandos))
                    return
                if parametros.endswith("/dev/sda1"):
                    self.atualizaHistorico("fsck de util-linux 2.37.2\ne2fsck 1.46.5 (30-Dec-2021)\n/dev/sda1: limpo, 45/32768 arquivos, 3210/131072 blocos\n")
                elif parametros.endswith("/dev/sda3"):
                    self.atualizaHistorico("fsck de util-linux 2.37.2\ne2fsck 1.46.5 (30-Dec-2021)\n/dev/sda3: limpo, 145230/3052800 arquivos, 1205432/12211076 blocos\n")
                else:
                    renpy.run(Call("fala_irrelevancia"))
                    return
                store.ESTAGIO_ATUAL += 1
                if store.ESTAGIO_ATUAL == 4 or store.ESTAGIO_ATUAL == 13:
                    renpy.run(Call("fala_etapas_fase_bootsector_v"))
                return
            renpy.run(Call("fala_irrelevancia"))

        def mount(self, parametros):
            if fase == "Boot_Sector_Virus":
                if parametros == "/dev/sda3 /mnt":
                    if store.ESTAGIO_ATUAL == 4 or store.ESTAGIO_ATUAL == 13:
                        store.ESTAGIO_ATUAL += 1
                        renpy.run(Call("fala_etapas_fase_bootsector_v"))
                    else:
                        renpy.run(Call("fala_ordem_comandos"))
                    return
                elif parametros == "/dev/sda1 /mnt/boot":
                    if store.ESTAGIO_ATUAL == 5 or store.ESTAGIO_ATUAL == 14:
                        store.ESTAGIO_ATUAL += 1
                        renpy.run(Call("fala_etapas_fase_bootsector_v"))
                    else:
                        renpy.run(Call("fala_ordem_comandos"))
                    return
            renpy.run(Call("fala_irrelevancia"))

        def grub_install(self, parametros):
            if fase == "Boot_Sector_Virus":
                if store.ESTAGIO_ATUAL != 6 and store.ESTAGIO_ATUAL != 15:
                    renpy.run(Call("fala_ordem_comandos"))
                    return
                if parametros == "--boot-directory=/mnt/boot /dev/sda":
                    self.atualizaHistorico("Instalando para a plataforma i386-pc.\nInstalação concluída. Nenhum erro relatado.\n")
                    store.ESTAGIO_ATUAL += 1
                    renpy.run(Call("fala_etapas_fase_bootsector_v"))
                    return 
                renpy.run(Call("fala_comando_errado"))
                return
            renpy.run(Call("fala_irrelevancia"))

        def reboot(self):
            if fase == "Boot_Sector_Virus":
                if store.ESTAGIO_ATUAL == 7:
                    store.ESTAGIO_ATUAL += 1
                    self.setUsr("pedro")
                    self.clear()
                    self.aberto = False
                    self.atualizaHistorico(self.prompt)
                    renpy.run(Call("bootsector_virus_volta"))
                    return
                elif store.ESTAGIO_ATUAL == 16:
                    self.aberto = False
                    self.so.setUsr(None)
                    self.atualizaHistorico(self.prompt)
                    renpy.run(Call("fim_fase_bootsector_virus"))
                renpy.run(Call("fala_ordem_comandos"))
                return
            renpy.run(Call("fala_irrelevancia"))

        def dd(self, parametros):
            if fase == "Boot_Sector_Virus":
                if store.ESTAGIO_ATUAL != 10:
                    renpy.run(Call("fala_ordem_comandos"))
                    return
                if parametros == "if=/dev/zero of=/dev/sdc bs=446 count=1 conv=notrunc":
                    store.ESTAGIO_ATUAL += 1
                    self.atualizaHistorico("1+0 records in\n1+0 records out\n446 bytes copied, 0.000115 s, 3.9 MB/s")
                    renpy.run(Call("fala_etapas_fase_bootsector_v"))
                    return
                renpy.run(Call("fala_comando_errado"))
                return
            renpy.run(Call("fala_irrelevancia"))
                    
        def atualizaHistorico(self, texto):
            if len(self.historico) >= 50:
                self.historico.pop(0)
            self.historico.append(texto)

        def getHistorico(self):
            return self.historico

        def clear(self):
            self.historico.clear()

        def processaEntrada(self, entrada):
            renpy.run(SetVariable("ENTRADA", ""))
            if not entrada.strip():
                return
            if self.status == "aguardando_senha" or self.status == "atualizando_senha":
                self.atualizaHistorico("> " + "*"*len(entrada))
            else:
                self.atualizaHistorico("> " + entrada)

            if self.status == "aguardando_user":
                self.setUsrAux(entrada)
                self.setStatus("aguardando_senha")
                self.atualizaHistorico(self.prompt)
                return
            elif self.status == "aguardando_senha":
                erro = self.autenticaUsr(entrada)
                if erro:
                    self.atualizaHistorico(erro)
                else:
                    self.clear()
                self.atualizaHistorico(self.prompt)
                if fase == "Locker_Ransomware":
                    if self.usr == "root" and store.ESTAGIO_ATUAL == 0:
                        renpy.run(Call("fala_etapas_fase_locker"))
                elif fase == "Backdoor_SSH":
                    if self.usr == "root" and store.ESTAGIO_ATUAL == 0:
                        renpy.run(Call("fala_etapas_fase_backdoor_ssh"))
                elif fase == "Boot_Sector_Virus":
                    store.ESTAGIO_ATUAL += 1
                    renpy.run(Call("fala_etapas_fase_bootsector_v"))
                return
            elif self.status == "atualizando_senha":
                self.passwd(entrada)
                self.atualizaHistorico(self.prompt)
                return

            entradaSeparada = entrada.strip().split(" ", 1)
            comando = entradaSeparada[0]
            if len(entradaSeparada) > 1:
                parametros = entradaSeparada[1]
            else:
                parametros = None

            if comando == "cd":
                if parametros:
                    self.cd(parametros)
                else:
                    self.atualizaHistorico("Erro: 'cd' requer argumentos")
            elif comando == "ls":
                self.ls(parametros)
            elif comando == "cat":
                if parametros:
                    self.cat(parametros)
                else:
                    self.atualizaHistorico("Erro: 'cat' requer argumentos")
            elif comando == "tail":
                if parametros:
                    self.tail(parametros)
                else:
                    self.atualizaHistorico("Erro: 'tail' requer argumentos")
            elif comando == "sed":
                if parametros:
                    self.sed(parametros)
                else:
                    self.atualizaHistorico("Erro: 'sed' requer argumentos")
            elif comando == "rm":
                if parametros:
                    self.rm(parametros)
                else:
                    self.atualizaHistorico("Erro: 'rm' requer argumentos")
            elif comando == "systemctl":
                if parametros:
                    self.systemctl(parametros)
                else:
                    self.atualizaHistorico("Erro: 'systemctl' requer argumentos")
            elif comando == "pkill":
                if parametros:
                    self.pkill(parametros)
                else:
                    self.atualizaHistorico("Erro: 'pkill' requer argumentos")
            elif comando == "passwd":
                if parametros:
                    self.passwd(parametros)
                else:
                    self.atualizaHistorico("Erro: 'passwd' requer argumentos")
            elif comando == "clear":
                self.clear()
            elif comando == "su":
                self.su()
            elif comando == "reboot":
                self.reboot()
            elif comando == "fdisk":
                if parametros:
                    self.fdisk(parametros)
                else:
                    self.atualizaHistorico("Erro: 'fdisk' requer argumentos")
            elif comando == "fsck":
                if parametros:
                    self.fsck(parametros)
                else:
                    self.atualizaHistorico("Erro: 'fsck' requer argumentos")
            elif comando == "mount":
                if parametros:
                    self.mount(parametros)
                else:
                    self.atualizaHistorico("Erro: 'mount' requer argumentos")
            elif comando == "grub-install":
                if parametros:
                    self.grub_install(parametros)
                else:
                    self.atualizaHistorico("Erro: 'grub-install' requer argumentos")
            elif comando == "dd":
                if parametros:
                    self.dd(parametros)
                else:
                    self.atualizaHistorico("Erro: 'dd' requer argumentos")
            elif comando == "ufw":
                if parametros:
                    self.ufw(parametros)
                else:
                    self.atualizaHistorico("Erro: 'ufw' requer argumentos")
            else:
                self.atualizaHistorico(f"Erro: Comando '{comando}' não reconhecido")
            self.atualizaHistorico(self.prompt)



screen terminal_app(term):
    frame:
        background gera_app_bg_img(222, 276)
        xysize (222, 276)
        padding (1, 2, 1, 1)
        vbox:
            use t_bar("Terminal - 1.0", Function(term.toggleAberto), 216, 17)
            # out_term
            frame:
                background None
                padding (0, 0, 0, 0)
                top_margin 2
                
                side ("c r"):
                    xysize (220, 224)
                    spacing 0
                    frame:
                        xysize (208, 224)
                        background gera_inv_scrollable_bg_img(208, 224)
                        padding (4, 4, 3, 4)
                        viewport id "out_term":
                            mousewheel True
                            yinitial 1.0
                            vbox:
                                spacing 1
                                for line in term.getHistorico():
                                    text line:
                                        size 5
                                        xalign 0.0
                                        bold False
                                        color "#ffffff"
                    use inv_scrollbar("out_term", 224)
            # In_term
            frame:
                background gera_hover_button_img(220, 30)
                xysize (220, 30)
                padding (4, 4, 4, 4)
                hbox:
                    spacing 2
                    text ">":
                        size 5
                        yalign 0.0
                        color "#ffffff"
                    input:
                        value VariableInputValue("ENTRADA")
                        size 5
                        yalign 0.0
                        color "#ffffff"
                        bold False
                        action [
                            Function(term.processaEntrada, ENTRADA),
                            SetVariable("ENTRADA", "")
                            ]
















