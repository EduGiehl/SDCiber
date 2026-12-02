
label Locker_Ransomware:
    $ ESTAGIO_ATUAL = 0
    $ DICAS = [
            "Abra o TTY unsando 'ctrl+shift+f2'",
            "Entre como root, basta digitar o usuário 'root' e a senha 'titanium'",
            "Use o comando: 'ls -la' para verificar o diretório '/home/usuario/.config/systemd/user/' em busca de algum arquivo '.service' suspeito.",
            "Utilize o comando 'cat' para verificar o conteúdo do arquivo 'background_service.service' encontrado.",
            "Desative o watchdog através do comando:\n'systemctl --user --global disable background_service.service'",
            "Finalize todos os processos do usuário infectado para garantir que o malware não está mais rodando.\nComando: 'pkill -u pedro'",
            "Delete o arquivo .service que confgurava o watchdog e o binário do malware que ele executava.\nSó usar: 'rm /home/usuario/.cache/.sys_service'\nE depois: 'rm /home/usuario/.config/systemd/user/background_service.service'",
            "Verificar o diretório '/home/usuario/.config/autostart' usando o comando 'ls -la' em busca de algum arquivo '.desktop' suspeito.",
            "Confirmar o conteúdo do arquivo 'update_system.desktop' encontrado utiizando o comando 'cat'.",
            "Delete o arquivo suspeito e o binário do malware executado por ele.\nBasta usar os comandos:'rm /home/usuario/.config/autostart/update_system.desktop'\nE 'rm /home/usuario/.local/share/.cache/locker_malware.py'",
            "Verifique as últimas linhas do arquivo '.bashrc' no diretório '/home/usuario' usando o comando 'tail'.\nOu seja, 'tail /home/usuario/.bashrc'",
            "Remova a última linha do arquivo '.bashrc' através do comando 'sed -i '$d''.\nOu seja, use: 'sed -i '$d' /home/usuario/.bashrc'",
            "Altere a senha do usuário através do comando: 'passwd pedro' e insira a senha 'batata'.",
            "Volte para a interface gráfica pressionando 'ctrl+shift+f1'",
            "Entre com o usuário 'pedro' e a senha 'batata'",
            ]

    $ so = SistemaOperacional(None, raiz, [], [], DICAS)

    show screen desktop(so)

    mcFala "Opa, que rolou?"
    npcFala "Cara eu recebi um email do Detran falando que eu tinha uma multa em aberto que ia vencer. Ai eu baixei o PDF da multa pra pagar."
    mcPensa "Aquele monte de palestra de conscientização sobre golpes digitais e como se previnir serviu pra nada aparentemente..."
    npcFala "Só que quando eu abri o PDF ele bloqueou a tela sozinho. E agora eu não consigo mais entrar."
    mcFala "E é por isso que a gente tem um usuário com permissões administrativas separado ao invés de dar permissões para todo mundo."
    mcFala "Que daí quando acontece algo assim, o problema fica contido no seu usuário, e a gente consegue resolver por meio da conta de root."
    mcFala "Bom, vamos resolver essa bucha aí..."
    mcPensa "Primeira coisa é abrir o tty e entrar como root."
    mcPensa "Só dar 'ctrl+shift+f2' (Nota: Em sistemas UNIX reais o atalho é ctrl+alt+f2)"

    label loop_fase_locker:
        window hide
        pause
        #call screen desktop(so)
        jump loop_fase_locker

label fala_tty:
    #show screen desktop(so)
    mcPensa "Agora, pra entrar como root o usuário é 'root' e a senha é 'titanium'"
    return

label fala_etapas_fase_locker:
    #show screen desktop(so)
    if ESTAGIO_ATUAL == 0:
        mcFala "Próximo passo é neutralizar o malware. Porém não adianta apenas deletar o arquivo que infectou o computador..."
        mcFala "Os malwares utilizam diversas técnicas e mecanismos para garantir a persistência no dispositivo infectado."
        mcFala "Então, pra lidar com um malware, primeiro é preciso desativar esses mecanismos."
        mcFala "Os três principais mecanismos que os malwares usam para garantir a persistência são:"
        mcFala "ativação no login via interface gráfica, ativação por execução de bash e execução automática via watchdog."
        mcFala "Esse último executa o malware automaticamente sempre que detectar que ele foi fechado. Então é por ele que eu começo."
        mcFala "Watchdogs são configurados através de arquivos de unidade de serviço do systemd (.service)."
        mcFala "Esses arquivos definem como o gerenciador de processos do sistema (systemd) lida com um processo em segundo plano."
        mcFala "Malwares costumam explorar isso criando um arquvio .service próprio para manter-se em execução."
        mcFala "Logo, basta verificar se algum arquivo .service foi criado no diretório '/home/usuario/.config/systemd/user/' e confirmar seu conteúdo."
        mcPensa "Pra ter certeza que vi tudo que tinha no diretório melhor usar o comando 'ls -la' e daí pra verificar o conteúdo só dar 'cat' no arquivo."
    elif ESTAGIO_ATUAL == 1:
        mcFala "Boa! Com isso eu desativei o watchdog do malware. Agora preciso garantir que todas as instâncias dele foram fechadas."
        mcFala "Posso usar o comando 'pkill -u nome_usuario' pra isso."
        mcFala "Esse comando vai encerrar todos os processos do usuário 'nome_usuario' que estão rodando."
        mcPensa "Então o comando que eu preciso rodar é:\n'pkill -u pedro'"
    elif ESTAGIO_ATUAL == 2:
        mcFala "Com isso todas as instâncias do malware que estavam rodando foram fechadas."
        mcFala "Agora posso deletar o binário do malware que o watchdog usava e o arquivo de configuração do watchdog."
        mcPensa "O caminho para o binário do malware está na linha 'ExecStart' do arquivo de configuração do watchdog."
        mcPensa "Aí é só dar 'rm' nesse caminho.\nE depois dar 'rm' no background_service.service"
    elif ESTAGIO_ATUAL == 4:
        mcFala "Perfeito! Isso desativou completamente o watchdog e por consequência o primeiro mecanismo de persistência do malware."
        mcFala "A próxima etapa é desativar a ativação automática do malware no login via interface gráfica."
        mcFala "Sempre que um usuário faz login pela interface gráfica o sistema consulta os arquivos de configuração de inicialização (.desktop) e executa o programa referente a cada um."
        mcFala "Tais aquivos ficam armazenados no diretório '/home/usuario/.config/autostart'"
        mcFala "Malwares costumam inserir os próprios .desktop nesse mesmo diretório"
        mcPensa "A idéia então é verificar se algum arquivo .desktop foi criado em '/home/usuario/.config/autostart' e verificar o conteúdo."
        mcPensa "Novamente usar os comandos 'ls -la' e 'cat'."
    elif ESTAGIO_ATUAL == 6:
        mcFala "Mais um mecanismo desativado, falta só mais um!"
        mcFala "A ativação por bash é simples se comparada aos outros mecanismos. Aqui o malware injeta um trecho de código malícioso no fim do arquivo '.bashrc'."
        mcFala "Desse modo, sempre que o usuário abrir um terminal, esse código malícioso é executado."
        mcFala "Logo, basta verificar se tem algum código malícioso no fim do arquivo '.bashrc'"
        mcPensa "O arquivo '.bashrc' está no diretório '/home/usuario'."
        mcPensa "Para verificar as últimas linhas dele basta usar o comando 'tail'."

    elif ESTAGIO_ATUAL == 7:
        mcFala "E foi! Todos os mecanismos de persistência foram desativados e todos os binários deletados."
        mcFala "Com isso da pra garantir que o malware foi neutralizado com sucesso!"
        mcFala "Pra finalizar então, só definir uma nova senha."
        mcPensa "Pra alterar a senha de um usuário basta usar o comando: 'passwd nome_user' como root, e inserir a nova senha."
        npcFala "Coloca ai a senha 'batata' que é fácil pra mim lembrar..."
        mcPensa "Eu devia dar um esporro nele e mandar usar uma senha melhor mas ah, outra hora eu ensino a usar um gerenciador de senhas..."
    elif ESTAGIO_ATUAL == 8:
        mcFala "Ok, senha alterada, só voltar para o modo visual e entrar."
        mcPensa "Pra voltar pra interface gráfica só dar 'ctrl+shift+f1'"
        mcPensa "(Nota: Novamente 'alt' foi trocado por 'shift' e a tecla de função (f1 a f12) varia de acordo com a distibuição Linux)"
    return


label fala_persis1_fase_locker:
    #show screen desktop(so)
    mcFala "Como o esperado, esse é o arquivo que o systemd usa para configurar o watchdog do malware."
    mcFala "A linha 'ExecStart=/home/usuario/.cache/.sys_service --daemon' define o caminho absoluto para o binário que o systemd tem que executar."
    mcFala "Ou seja, o malware."
    mcFala "E a linha 'Restart=always' é o que garante que o processo sempre vai estar em execução."
    mcFala "Confirmado isso, podemos desabilitar esse watchdog por meio do nome do arquivo .service de configuração."
    mcPensa "Só usar o comando:\n'systemctl --user --global disable background_service.service'"
    return

label fala_persis2_fase_locker:
    #show screen desktop(so)
    mcFala "Orra, aqui os caras nem tentaram esconder kkkkk."
    mcFala "A linha 'Exec=phyton3 /home/usuario/.local/share/.cache/locker_malware.py --lock' indica pro sistema o caminho absoluto do binário do programa."
    mcFala "E nesse caso o nome do programa é meio explicativo: 'locker_malware.py'..."
    mcFala "Bom, aqui não tem segredo, só deletar o binário do malware e depois o arquivo 'update_system.desktop'."
    mcPensa "Novamente basta dar 'rm' separadamente em cada um dos arquivos."
    return

label fala_persis3_fase_locker:
    #show screen desktop(so)
    mcFala "Ha, olha só, a última linha do .bashrc executa exatamente o mesmo binário que era executado no mecanismo anterior."
    mcFala "Ou seja, menos trabalho pra mim, porque eu já deletei ele. Então a única coisa que preciso fazer é remover essa última linha do .bashrc."
    mcPensa "Pra remover a última linha posso usar o comando 'sed -i '$d'' no arquivo .bashrc."
    return

label fala_irrelevancia:
    #show screen desktop(so)
    mcPensa "Tenho certeza que isso não é relevante pro que eu tenho que fazer."
    return

label fala_comando_errado:
    #show screen desktop(so)
    mcPensa "Quase que faço cagada!! Melhor prestar mais atenção no camando que vou executar pra não errar."
    return

label fala_ordem_comandos:
    #show screen desktop(so)
    mcPensa "Não adianta executar isso agora. Pra resolver o problema tenho que ir por etapas, executando os comandos certos na ordem certa."
    return

label fim_fase_locker_ransomware:
    #show screen desktop(so)
    mcFala "Problema resolvido! Agora presta mais atenção no que cê abre no computador. Verifica no antivirus antes pelo menos..."
    npcFala "Pode deixar!..."
    $ renpy.full_restart()


