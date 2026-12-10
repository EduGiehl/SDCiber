screen tela_infectada:
    frame:
        xysize (480, 360)
        background Composite(
                (480, 360),
                (0,0), Solid("#000000", xsize=480, ysize=360),
                (1,1), Solid("#ffffff", xsize=478, ysize=358),
                (2,2), Solid("#000000", xsize=476, ysize=356),
                )
        padding (4, 4, 4, 4)
        text "Seu computador foi comprometido. Envie 0.4 Btc para: bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh":
            color "#ffffff"
            size 7
            xpos 4
            ypos 4



label Boot_Sector_Virus:
    $ ESTAGIO_ATUAL = 0
    $ DICAS = [
            "Abra o Terminal\nDigite use o comando 'su'\nInsira a senha 'titanium'",
            "Liste todos os dispositivos de armazenamento e suas partições com o comando:\n'fdisk -l'",
            "Verifique e restaure a partição '/dev/sda1' através do comando:\n'fsck -y /dev/sda1'",
            "Verifique e restaure a partição '/dev/sda3' através do comando:\n'fsck -y /dev/sda3'",
            "Monte o sistema de arquivos no diretório '/mnt' usando o comando:\n'mount /dev/sda3 /mnt'",
            "Monte a partição de boot ('/dev/sda1') no diretório '/mnt/boot' usando o comando:\n'mount /dev/sda1 /mnt/boot'",
            "Instale o gerenciador de inicialização 'GRUB' no diretório '/mnt/boot' usando o comando:\n'grub-install -–boot-directory=/mnt/boot /dev/sda'",
            "Reinicie o sistema através do comando 'reboot'",
            "Abra o Terminal\nDigite use o comando 'su'\nInsira a senha 'titanium'",
            "Liste todos os dispositivos de armazenamento e suas partições com o comando:\n'fdisk -l'",
            "Limpe o setor de boot do pendrive (inicio da partição '/dev/sdc'), com o comando:\n'dd if=/dev/zero of=/dev/sdc bs=446 count=1 conv=notrunc'",
            "Agora só executar a verificação e restauração das partições '/dev/sda3' e '/dev/sda1', monta-las nos diretórios '/mnt' e '/mnt/boot' respectivamente, aí reinstalar o GRUB e reiniciar.\nOu seja, só executar os passos 3 ao 7 novamente",
            ]

    $ so = SistemaOperacional("pedro", raiz, [], [], DICAS)

    show screen tela_infectada
    mcFala "O que que cê fez dessa vez?"
    npcFala "Cara, não sei! Ontem ele tava funcionando normal. Mas quando eu liguei ele hoje de manhã, tava assim..."
    npcFala "Aí eu dei uma pesquisada e isso é um ransomware né?! Mas eu não baixei e nem instalei nada ontem..."
    mcFala "Bom, algo você fez, porque ninguém mais usou esse computador depois de você..."
    mcFala "Mas vamos focar em resolver o problema. Pela mensagem pedindo resgate realmente ta com cara de Locker-Ransomware."
    mcFala "A sorte é que esse tipo não destrói os dados. Ele só impede que o usuário acesse o computador."
    mcFala "Existem diferentes formas de fazer isso, esse aqui parece ter afetado o setor de inicialização do sistema."
    mcFala "O que é um porre de resolver porque impede que o sistema operacional sequer inicie."
    npcFala "Quer dizer que não tem o que fazer?"
    mcFala "Não é impossível de resolver, só da mais trabalho do que se ele tivesse só trocado a senha do computador."
    mcFala "Como o sistema não inicia, eu preciso usar uma mídia de recuperação de sistema... Um pendrive com o instalador do sistema no fim das contas."
    mcFala "Aí só usar ele no modo de recuperação, ao invés do de instalação."
    mcFala "Por sorte eu tenho um pronto. Vou colocar ele na porta USB e reiniciar o computar."
    mcPensa "Colocar meu pendrive na porta 2, porque pelo visto já tem um pendrive na porta 1."
    mcPensa "A ordem de inicialização já ta pra usar o pendrive primeiro, mas pra ter certeza vou setar pra iniciar pelo meu pendrive direto. E Iniciando..."
    hide screen tela_infectada
    show screen desktop(so)
    mcFala "Foi. Agora a questão é só limpar e restaurar o setor de boot do hd principal."
    mcFala "Pra isso só preciso do terminal."
    mcPensa "Então a primeira coisa é acessar o terminal como root dando o comando 'su' e colocando a senha 'titanium'."

    label loop_fase_bootsector_virus:
        window hide
        pause
        # call screen desktop(so)
        jump loop_fase_bootsector_virus



label fala_etapas_fase_bootsector_v:
    #show screen desktop(so)
    if ESTAGIO_ATUAL == 1:
        mcFala "Beleza, preciso verificar os dispositivos de armazenamento conectados pra saber o que consertar."
        mcPensa "Pra isso posso usar o comando 'fdisk -l', que vai listar todos os discos e partições."

    elif ESTAGIO_ATUAL == 2:
        mcFala "Ok, o hd principal é o '/dev/sda'. Ele tem três partições, a de inicialização ('/dev/sda1'), a swap ('/dev/sda2'), e o sistema de arquivos principal ('/dev/sda3')."
        mcFala "O ransomware tá dentro da partição de inicialização. Mas pode ser que tenha corrompido o sistema de arquivos."
        mcFala "Então, antes de reinstalar o gerenciador de boot pra remover o malware, eu preciso garantir que que as partições '/dev/sda1' e '/dev/sda3' não estão corrompidas."
        mcPensa "Posso usar o comando 'fsck -y [[PARTIÇÃO]' para checar o sistema de arquivos da partição passada."
        mcPensa "A flag '-y' aplica automaticamente as correções, restaurando o sistema de arquivos da partição."

    elif ESTAGIO_ATUAL == 4:
        mcFala "Agora pra remover o malware primeiro tenho que montar a partição onde ele tá e associar ela com o sistema de arquivos principal do hd."
        mcFala "Então vamos por etapas. Primeiro montar o sistema de arquivos."
        mcPensa "Só usar o comando 'mount /dev/sda3 /mnt'."

    elif ESTAGIO_ATUAL == 5:
        mcFala "Agora montar o setor de inicialização do sistema e associar ele ao sistema de arquivos montando na partição '/mnt'."
        mcPensa "Pra fazer isso é só usar o comando 'mount /dev/sda1 /mnt/boot'."

    elif ESTAGIO_ATUAL == 6:
        mcFala "Com isso, a partição de inicialização tá montada em '/mnt/boot', e eu posso reinstalar o GRUB nela, o que vai remover o malware completamente."
        mcPensa "Só dar o comando 'grub-install --boot-directory=/mnt/boot /dev/sda'."

    elif ESTAGIO_ATUAL == 7:
        mcFala "Pra finalizar, só reiniciar o computador…"
        mcPensa "Comando é intuitivo 'reboot'."

    elif ESTAGIO_ATUAL == 9:
        mcFala "Agora é identificar o pendrive infectado…"
        mcPensa "Só listar os dispositivos de armazenamento conectados de novo com o comando 'fdisk -l'."

    elif ESTAGIO_ATUAL == 10:
        mcFala "Ok, como o meu pendrive tem só 8Gb, então o hd principal é o '/dev/sda' e o pendrive infectado é o '/dev/sdc'."
        mcFala "Próxima coisa que tenho que fazer é limpar o setor de boot do pendrive infectado. Ou seja, os primeiros 446 bytes dele."
        mcPensa "Pra fazer isso é só dar o comando 'dd if=/dev/zero of=/dev/sdc bs=446 count=1 conv=notrunc'."
        mcPensa "Esse comando escreve um bloco de 446 bytes de zeros no início da partição ‘/dev/sdc’."

    elif ESTAGIO_ATUAL == 11:
        mcFala "Boa. Com o malware removido do pendrive, agora vamos remover ele do hd principal de novo."
        mcFala "Começando por verificar e restaurar as partições do hd."
        mcPensa "Só dar os comandos 'fsck -y /dev/sda1' e 'fsck -y /dev/sda3' um depois do outro."

    elif ESTAGIO_ATUAL == 13:
        mcFala "Agora é montar a partição '/dev/sda3' em '/mnt' com o comando 'mount'."
        mcPensa "Ou seja, só dar 'mount /dev/sda3 /mnt'."

    elif ESTAGIO_ATUAL == 14:
        mcFala "Com isso feito, podemos montar a partição '/dev/sda1' em '/mnt/boot', também com o comando 'mount'."
        mcPensa "Ou seja, 'mount /dev/sda1 /mnt/boot'."

    elif ESTAGIO_ATUAL == 15:
        mcFala "Por fim, é só reinstalar o gerenciador de boot do sistema de novo…"
        mcPensa "Pra isso só usar o comando 'grub-install –boot-directory=/mnt/boot /dev/sda'."

    elif ESTAGIO_ATUAL == 16:
        mcFala "Agora sim, só dar 'reboot' e remover o pendrive que deve funcionar."
    return



label bootsector_virus_volta:
    show screen tela_infectada
    mcFala "Ué, eu limpei o setor de inicialização do hd, porque ele abriu isso de novo?"
    mcFala "Se fosse só um Locker Ransomware ele não teria voltado assim direto. Não antes do sistema inicializar pelo menos..."
    mcFala "Mas como essa é a única máquina afetada não pode ser um Worm também."
    mcFala "Cê falou que não fez nada fora do comum né?! Não baixou ou abriu nenhum arquivo ou programa estranho ontem?"
    npcFala "Não não, só as coisa padrão..."
    mcPensa "Mesmo se fosse um Vírus ele precisaria chegar no computador de alguma forma, então o usuário teria que ter baixado ele... A menos..."
    mcFala "E esse pendrive conectado aí atrás é de quem?"
    npcFala "Ah, é meu. Eu achei no chão perto das lixeiras lá na faculdade."
    mcFala "Isso explica como o malware chegou no computador. Você não precisou baixar ele, ele tava no seu pendrive o tempo todo."
    npcFala "Mas eu apaguei todos os arquivos do pendrive antes de usar, e to usando ele a semanas e nada aconteceu..."
    mcFala "Nem todo malware é visivel pra nós, alguns são visiveis apenas para a máquina."
    mcFala "O fato de ele conseguir executar e infectar o computador antes mesmo do sistema iniciar fala muito..."
    mcFala "O único malware com tal capacidade é o Boot Sector Vírus, que infecta dispositivos de armazenamento, se alojando no setor de boot deles."
    mcFala "Quando um computador tenta inicializar o sistema através de um dispositivo infectado, o vírus executa e se espalha para os outros dispositivos de armazenamento conectados."
    mcFala "O que explica porque você não teve problemas antes. Provavelmente  você não tentou dar boot pelo pendrive né?"
    npcFala "Realmente não. Mas eu não fiz isso aqui no laboratório também."
    mcFala "Os computadores aqui do laboratório estão configurados pra inicializar primeiro usando a mídia USB, pra facilitar a manutenção."
    mcFala "E aí como você deixou o pendrive quando desligou o computador ontem, ao ligar ele hoje de manhã ele tentou iniciar pelo pendrive."
    npcFala "Mas o pendrive não tem um instalador de sistema então nem daria pra dar boot. Como que isso funciona?"
    mcFala "Basicamente quando você liga um computador ele verifica o setor de boot do dispositivo de armazenamento em busca do sistema pra iniciar."
    mcFala "Caso o dispositivo não tiver um sistema, o setor de boot indica isso pro computador e avisa pra ele ir para o próximo item da lista de inicialização."
    mcFala "Por isso não tem problema deixar o computador pra inicializar pela mídia USB, porque ele vai simplesmente ignorar se ela não tiver um sistema instalado."
    mcFala "A questão é que esse vírus infecta justamente o setor de boot do dispositivo, fazendo com que ele indique pro computador que tem um sistema pra ser executado"
    mcFala "Porém o sistema que é executado nada mais é que o próprio vírus."
    mcFala "Ou seja, antes de remover o virus do hd principal, tenho que lidar com o pendrive."
    mcFala "Então deixa eu reiniciar o sistema pelo meu pendrive de novo..."
    hide screen tela_infectada
    #show screen desktop(so)
    mcFala "E lá vamos nós!"
    mcFala "Primeiramente, abrir o terminal e entrar como root."
    mcPensa "Lembrando que é só dar ‘su’ e colocar a senha 'titanium'."
    return

label fim_fase_bootsector_virus:
    #show screen desktop(so)
    mcFala "Diálogo explicando a lição da fase e pontuando a importância da taxonomia correta..."
    $ renpy.full_restart()












