
define mcFala = Character("Eu", what_prefix="\"", what_suffix="\"")
define mcPensa = Character("Pensamento", what_prefix="{i}", what_suffix="{/i}", show_ehPensamento=True)
define npcFala = Character("Funcionario", what_prefix="\"", what_suffix="\"")
default so = None
default fase = None
default DICAS = []
default ESTAGIO_ATUAL = 0
default ENTRADA = ""
default modo_tela_bloq = "login"
default raiz = Diretorio(
        nome = "/",
        conteudo = {
            "var": Diretorio(
                nome = "var",
                conteudo = {
                    "log": Diretorio(
                        nome = "log",
                        conteudo = {
                            "auth.log": Arquivo("auth.log", 54073200),
                            }
                        ),
                    }
                ),
            "home": Diretorio(
                nome = "home",
                conteudo = {
                    "usuario": Diretorio(
                        nome = "usuario",
                        conteudo = {
                            "Lixeira": Diretorio(
                                nome = "Lixeira",
                                conteudo = {}
                                ),
                            ".local": Diretorio(
                                nome = ".local",
                                conteudo = {
                                    "share": Diretorio(
                                        nome = "share",
                                        conteudo = {
                                            ".cache": Diretorio(
                                                nome = ".cache",
                                                conteudo = {
                                                    "locker_malware.py": Arquivo("locker_malware.py", 4490086),
                                                    }
                                                ),
                                            }
                                        ),
                                    }
                                ),
                            ".cache": Diretorio(
                                nome = ".cache",
                                conteudo = {
                                    ".sys_service": Arquivo(".sys_service", 980200),
                                    }
                                ),
                            ".config": Diretorio(
                                nome = ".config",
                                conteudo = {
                                    "autostart": Diretorio(
                                        nome = "autostart",
                                        conteudo = {
                                            "update_system.desktop": Arquivo("update_system.desktop", 7082240),
                                            }
                                        ),
                                    "systemd": Diretorio(
                                        nome = "systemd",
                                        conteudo = {
                                            "user": Diretorio(
                                                nome = "user",
                                                conteudo = {
                                                    "background_service.service": Arquivo("background_service.service", 61094000),
                                                    }
                                                ),
                                            }
                                        ),
                                    }
                                ),
                            ".bashrc": Arquivo(".bashrc", 74050000),
                            ".ssh": Diretorio(
                                nome = ".ssh",
                                conteudo = {
                                    "authorized_keys": Arquivo("authorized_keys", 2000),
                                    }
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
