label Backdoor_SSH:
    $ ESTAGIO_ATUAL = 0
    $ DICAS = [
            "Abra o Terminal\nDigite use o comando 'su'\nInsira a senha 'titanium'",
            "Verifique o arquivo 'auth.log' no diretório '/var/log'\nPara isso use o comando 'tail'",
            "Delete o arquivo 'authorized_keys' do diretório '/home/usuario/.ssh'\nPara isso use o comando 'rm'",
            "Delete o arquivo 'otimizador.bin' do diretório '/home/usuario/Downloads'\nPara isso use o comando 'rm'",
            "Bloqueie o IP do invasor no firewall usando o comando:\n'ufw deny from 203.0.113.85'"
            ]
    $ so = SistemaOperacional("pedro", raiz, [], [], DICAS)
    show screen desktop(so)
    mcFala "Então cê decidiu finalmente começar a trabalhar de casa, foi?! Só tenta manter o horário pra eu não ficar recebendo aqueles email de aviso sobre conexão remota…."
    npcFala "Pior que não. Cê sabe que eu nem configurei o SSH pra fazer conexão remota aqui porque prefiro vir presencialmente…"
    mcFala "Bruh!... Então a gente tem um problema, porque eu recebi um email de aviso de acesso remoto do seu usuário ontem a noite."
    mcFala "Assumi que cê tava configurando o SSH pra começar a trabalhar de casa. Mas cê não foi você…"
    mcFala "Melhor eu checar o log de autenticação do sistema pra ter certeza do que rolou e entender como resolver essa parada aí…"
    mcPensa "Primeiro preciso entrar como sudo no terminal, só dar 'su' e inserir a senha 'titanium'."

    label loop_fase_backdoor_ssh:
        window hide
        pause
        #call screen desktop(so)
        jump loop_fase_backdoor_ssh


label fala_etapas_fase_backdoor_ssh:
    #show screen desktop(so)
    if ESTAGIO_ATUAL == 0:
        mcPensa "O arquivo '/var/log/auth.log' costuma ser gigante, mas como o alerta do firewall foi recente, posso me ater a checar apenas as últimas linhas dele usando o comando 'tail'."
    elif ESTAGIO_ATUAL == 1:
        mcFala "Com isso a gente fechou o ponto de entrada que tava sendo usado. Agora é garantir que ele não vai ser aberto de novo."
        mcFala "Alguma ideia de como o invasor conseguiu injetar uma chave ssh no seu usuário?"
        npcFala "Eu tava testando um otimizador de código que baixei de um fórum ontem mas ele não abriu. Aí achei que não tivesse funcionado."
        mcFala "Possivelmente foi isso. Onde ele tá?"
        npcFala "O binário tá em 'Downloads'. É o 'otimizador.bin'."
        mcPensa "Só dar ‘rm’ nele também então."
    elif ESTAGIO_ATUAL == 2:
        mcFala "Deletado o malware, vamos bloquear o ip do invasor pra garantir que ele não tente usar força bruta pra entra de novo."
        mcFala "Para fazer isso é só configurar o firewall para negar qualquer requisição do ip que apareceu no arquivo de log."
        mcPensa "Para adicionar essa regra no firewall basta usar o comando 'ufw deny from \[IP\]'"
    elif ESTAGIO_ATUAL == 3:
        mcFala "E resolvido, agora o sistema está seguro de novo. Toma cuidado com o que executar daqui pra frente."
        npcFala "Pode deixar, foi mal..."
        $ renpy.full_restart()
    return
        
label fala_log:
    #show screen desktop(so)
    mcFala "Ok, pelo log parece que alguém conseguiu acesso remoto ao seu usuário através de uma chave ssh."
    mcFala "Mas não há registros de que o invasor tenha feito uma escalada de privilégios ou tentado manter um método alternativo de acesso, como cadastrar um novo usuário oculto."
    mcFala "Portanto, pra lidar com isso basta remover a chave ssh do seu usuário, deletar o arquivo que infectou o computador pra começo de conversa e bloquear o ip do invasor."
    mcPensa "Começando pela chave, como ele não usa ssh de qualquer forma, é só remover o arquivo 'authorized_keys' que fica em '/home/usuario/.ssh' usando o comando 'rm'."
    return

