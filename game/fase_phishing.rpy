init python:
    def checaFimFasePhishing(mail):
        if store.fase != "Phishing":
            return
        for m in mail.getRecebidos():
            if m.phishing:
                return
        renpy.run(Call("fim_fase_phishing_A"))



default l_R = [
    Mail(
        titulo="Phishing: Como se Previnir",
        remetente=("SIGA", "siga@ufpr.br"),
        destinatario="Eu",
        conteudo="Phishing é uma técnica de engenharia social que consiste em usufruir de mecanismos digitais para personificar instituições e/ou pessoas com o intuito de manipular a vítima do ataque de modo a obter informações sensíveis.\nA forma como as informações são extraídas variam, desde enganar e persuadir a vítima a fornecê-las diretamente pelo meio de comunicação, até induzi-la a baixar e executar um anexo infectado, instalando sem perceber um malware. Ou, em muitos casos, convencê-la a acessar um site malicioso (i.e., sites falsos) através de um link fornecido.\n\nDiferentes meios são utilizados para a aplicação desse golpe, dentre eles ligações telefônicas, mensagens SMS, emails, redes sociais e aplicativos de mensagem instantânea.\nEm cada um deles diferentes abordagens são tomadas, porém todas seguem um discurso semelhante:\nInformar a vítima sobre algo que requer sua atenção (e.g., um anúncio, uma promoção, um aviso), gerando um senso de urgência. Seguido pela necessidade de alguma ação da vítima, como o envio de informações para validação de algo, o acesso a um link para confirmar ou negar algo, ou algum anexo que demanda verificação.\n\nCaso identificar um email suspeito, que se encaixe na estrutura descrita acima, evite responde-lo ou acessar links e anexos e o exclua.",
        anexos=[""],
        phishing=False
    ),
    Mail(
        titulo="ENCERRAMENTO CONTA E-MAIL",
        remetente=("Matheus Sanches", "matheussanches@ufpr.br"),
        destinatario="Eu",
        conteudo="Olá\n\nRecebemos uma solicitação sua para encerrar sua conta de e-mail do Office 365. Nosso administrador já iniciou esse processo.\n\nCaso você não tenha autorizado essa ação e não tenha conhecimento dela, recomendamos que verifique sua conta.",
        anexos=["CLIQUE AQUI PARA VERIFICAR"],
        phishing=True
    ),
    Mail(
        titulo="Reunião 16/09",
        remetente=("Giovanni Venâncio", "giovanni@inf.ufpr.br"),
        destinatario="Eu",
        conteudo="Próximos passos:\n\nSeguir com a implementação;\n\nPara cada fase implementada: fazer uma descrição (informal) das características (e-mail anterior);\n\nIdeia que o jogo esteja quase pronto, para que na próxima reunião (14 ou 21) vamos fazer uma reunião de validação das fases;\n\nPróxima reunião: 07/10\n\n--\nProf. Giovanni Venâncio, Dr.\nVice-coordenador BCC/UFPR",
        anexos=[""],
        phishing=False
    ),
    Mail(
        titulo="DIVULGAÇÃO DE OPORTUNIDADE DE ESTÁGIO",
        remetente=("Natasha Valentim", "natasha@inf.ufpr.br"),
        destinatario="Eu",
        conteudo="Olá boa tarde!\n\nNossa empresa está com algumas oportunidades de estágio abertas e, considerando que estamos localizados próximos à universidade, gostaríamos de pedir o auxílio para divulgação das mesmas. Em anexo segue a descrição da vaga disponível nessa área.\n\nDesde já, agradeço pela atenção e fico à disposição para fornecer quaisquer informações adicionais que sejam necessárias.\n\nAtenciosamente,\n\nSolo Topografia",
        anexos=["ChatGPT Image 14 de set. de 2026, 13_04_44 (5).png"],
        phishing=False
    ),
    Mail(
        titulo="PREENCHA SEUS DADOS",
        remetente=("SIGA - Ufpr", "shchenco@gmail.com"),
        destinatario="Eu",
        conteudo="Prezado, \n\nInformamos por meio desta que para efetivamente emissão do certificado de Conclusão de Curso se faz necessária a confirmação \n\nO acesso ao formulário deve ser feito através do link abaixo\n\nDesde já agradecemos a compreensão,\n\nSIGA",
        anexos=["http://self.hostgetinfo.com/login_Ufpr"],
        phishing=True
    ),
    Mail(
        titulo="2023 AVISO FINAL-2023 FINAL WARNING",
        remetente=("Davi Cesar", "daviwaidzik@ufpr.br"),
        destinatario="Eu",
        conteudo="Office365\nDear User,\n\nYour E-mail has exceeded the storage limit. You can not send or receive new messages until you validate your RE-mail.To RE-validate Your Mailbox. If find in Spam move it to inbox and verify to Avoid Blocked immediately.\n\n\nSincerely IT Help Desk\nOffice of Information Technology\nThe University\n365 Office 2024",
        anexos=["CLICK HERE IMMEDIATELY"],
        phishing=True
    ),
    Mail(
        titulo="ALERTA PARA TENTATIVAS DE GOLPE POR E-MAIL",
        remetente=("AGTIC", "alunos_ufpr-bounces@grupos.ufpr.br"),
        destinatario="Eu",
        conteudo="Prezados(as), bom dia !\n\nNos últimos dias temos recebido ataques cibernéticos e tentativas de golpe por e-mail, fazendo uso de e-mail institucional. Trata-se de phishing - os golpistas enviam um link malicioso solicitando o preenchimento de dados e/ou atualização de senha.\n\nConstantemente a AGTIC faz campanhas informando a respeito e orientando aos usuários para que NÃO CLIQUEM em links suspeitos e nem atualizem suas senhas em formulários enviados por e-mail, Essa NÃO É uma prática adotada pela AGTIC, existe apenas UM LOCAL para a atualização e/ou alteração de senhas, que é o Portal de Sistemas da UFPR.\n\nQuem clicou no link e enviou seus dados, deve providenciar a alteração da senha NO PORTAL DE SISTEMAS (não é pelo Office, não é em nenhum outro link, é SOMENTE NO PORTAL DE SISTEMAS!!!!!!)\n\nReforçamos que o site da AGTIC está sempre atualizado com instruções, alertas, notícias e normativos relacionados à Segurança da Informação.\n\nAtenciosamente\nEquipe de Comunicação - AGTIC",
        anexos=[""],
        phishing=False
    ),
    Mail(
        titulo="2024 LAST WARNING WARNING",
        remetente=("Alexandre Fernandes", "adalberto.giroldi@ufpr.br"),
        destinatario="Eu",
        conteudo="Office 365\n\nDear User,\nYour mailbox is almost full\n1999MB       2000MB\n\nYour billing information needs to be updated within 24 Hours, If this is not done, we shall Blocked and suspend your account and blocked immediately today.\n\n\nTechnology Services 2024\nSincerely!\nTechnology Customer Service\nOFFICE  MAIL 2024",
        anexos=["PLEASE CLICK HERE to Update now."],
        phishing=True
    ),
    Mail(
        titulo="Notas da P1",
        remetente=("Roberto Ribeiro", "naoresponda@ufpr.br"),
        destinatario="Eu",
        conteudo="Oi Pessoal,\n\nSegue em anexo as notas da Prova 1. Amanha, 07/10, estarei na minha sala das 12:50 às 13:30, a disposição de quem quiser fazer vista da prova 1.\n\nBons estudos!",
        anexos=["P1.pdf"],
        phishing=False
    ),
    Mail(
        titulo="VOCÊ TEM UMA MULTA",
        remetente=("Detran Parana", "detran@gov.pr.br"),
        destinatario="Eu",
        conteudo="Sua multa de transito vence hoje!\n\nEfetue o pagamento através do boleto enviado e evite a suspensão da carteira de motorista.\n\nO não pagamento acarreta na suspensão IMEDIATA da carteira de motorista.",
        anexos=["multa.pdf"],
        phishing=True
    ),
    Mail(
        titulo="Seminário: Decomposição Arbórea eProgramação Dinâmica",
        remetente=("Renato Carmo", "ci1339@listas.inf.ufpr.br"),
        destinatario="Eu",
        conteudo="Data: sexta-feira, 25 de setembro de 2026\n\nHorário: das 17h30 às 19h00\n\nLocal: Sala 103\n\nTítulo: Decomposição Arbórea e Programação Dinâmica\n\nPalestrante: Eduardo Nakanishi\n\nResumo:\n\n    Uma Decomposição Arbórea de um grafo é uma coleção de subconjuntos de vértices do grafo com certas propriedades.  A Largura de uma decomposição arbórea é o tamanho do maior dos subconjuntos de vértices da coleção menos 1.  A Largura Arbórea de um grafo é a menor largura de suas decomposições arbóreas.\n\n    Muitos problemas NP-difíceis admitem algoritmos de programação dinâmica que, a partir de uma decomposição arbórea de largura k da instância, resolvem-na em tempo O(b^k n^c) onde n é o número de vértices do grafo e b e c são constantes.\n\n    Tais problemas, portanto admitem algoritmos de programação dinâmica que os resolvem em tempo polinomial em n quando restritos à classe dos grafos de largura arbórea no máximo k.  Em termos mais técnicos, estes problemas são tratáveis por parâmetro fixo (Fixed Parameter Tractable - FPT) com relação à largura arbórea.\n\n    Neste seminário faremos uma exposição inicial destas ideias e de algumas consequências práticas e teóricas.\n\n\nTodos os interessados são bem-vindos.\n\n--\nRenato\nrenato.carmo.rc@gmail.com\nhttp://www.inf.ufpr.br/renato",
        anexos=[""],
        phishing=False
    ),
    Mail(
        titulo="Promoção IMPERDÍVEL",
        remetente=("Netshoes", "netshoes@info.netshoes.com.br"),
        destinatario="Eu",
        conteudo="Tênis Olympikus Delta de R$ 180,00 por apenas R$ 130,00\n\nCorra e venha garantir o seu antes que acabe!",
        anexos=["posterPromocional.png"],
        phishing=False
    ),
    Mail(
        titulo="2024 SEU E-MAIL ESTAMOS BLOQUEADOS HOJE",
        remetente=("Beatriz Barankievicz", "beatriz.barankievicz@ufpr.br"),
        destinatario="Eu",
        conteudo="Dear User,\nPrezado cliente,\n\nObrigado por usar nosso sistema de verificação.\n\nO desconhecimento deste e-mail levará ao bloqueio permanente e bloqueado imediatamente.\n\nTechnology Services 2024\nSincerely!\nTechnology Customer Service\nOFFICE365   MAIL 2024",
        anexos=["Clique aqui para verificar se você é o verdadeiro proprietário desta conta"],
        phishing=True
    ),
]

default l_E = []

label Phishing:
    $ ESTAGIO_ATUAL = 0
    $ DICAS = [
            "Abra o aplicativo de Email\n\n(Icone de carta na Barra de Tarefas)",
            "Selecione o primeiro email da lista para visualizar seu conteúdo",
            "Verifique todos os emails recebidos e exclua os que identificar como suspeitos",
            "O primeiro email da lista na aba de Recebidos contém informações sobre como identificar emails não confiáveis",
            "Para excluir um email basta seleciona-lo e clicar no botão 'Excluir'",
            ]
    $ so = SistemaOperacional("pedro", raiz, l_R, l_E, DICAS)

    show screen desktop(so)

    mcFala "Cabei de passar um café, bora começar o dia..."
    mcFala "Primeira coisa é checar os emails."

    label phishing_desktop_loop:
        window hide
        pause
        jump phishing_desktop_loop
        

label fala_sobre_email:
    #show screen desktop(so)
    mcFala "Pior que com os avanços da IA os cara tão automatizando a criação desses email de phishing."
    mcFala "Melhor fazer uma limpeza nos emails antes de responder ou baixar qualquer coisa então..."
    mcPensa "Basicamente só deletar qualquer email suspeito segundo a descrição que eles mandaram."
    return

label fala_anexos:
    #show screen desktop(so)
    mcFala "Eu definitivamente não devia abrir nenhum link ou anexo antes ter certeza que removi todos os email suspeitos!."
    return

label fim_fase_phishing_A:
    #show screen desktop(so)
    mcFala "E pronto. Acredito que esse era o último."
    mcFala "Um saco ter que fazer isso todo dia, mas é melhor do que ter que lidar com as consequências de um golpe desses."
    $ renpy.full_restart()

