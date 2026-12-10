# SDCiber

Jogo educativo desenvolvido como Trabalho de Conclusão de Curso (TCC) utilizando a engine **Ren'Py**.

## Download direto (pronto para jogar)

Se você quer apenas jogar sem configurar a engine, baixe a versão compilada mais recente:

* **Windows e Linux (`.zip`):** [Inserir link para o arquivo .zip]

---

## Como rodar a partir do código-fonte

Este repositório contém os scripts (`.rpy`) e os diretórios de recursos (`images/`, `fonts/` e `gui/`). Para executá-lo via código-fonte:

1. **Baixe e instale o Ren'Py SDK** no site oficial ([renpy.org](https://www.renpy.org/)) e abra o **Ren'Py Launcher**.
2. **Clone ou baixe este repositório** para uma pasta local no seu computador:
   ```bash
   git clone https://github.com/EduGiehl/SDCiber.git
   ```
3. **Localize o diretório do projeto no Launcher:**
   * Na tela inicial do Ren'Py Launcher, clique em **Preferences** (ou vá até a seção *Projects Directory* nas configurações) e aponte para a pasta onde o repositório foi salvo — ou copie a pasta `SDCiber` para o diretório padrão de projetos do Ren'Py.
4. **Inicie o jogo:**
   * Volte à lista de projetos no Launcher, selecione **SDCiber** e clique em **Launch Project**.

> **Nota:** Na primeira execução a partir dos arquivos fonte, o Ren'Py compila automaticamente os scripts e gera os arquivos internos necessários antes de abrir a janela do jogo.

---

## Estrutura do repositório

* `*.rpy` — Scripts de narrativa, lógica e telas do jogo.
* `images/` — Sprites, fundos e demais assets visuais.
* `fonts/` — Tipografias utilizadas na interface e nos textos.
* `gui/` — Elementos e configurações da interface gráfica.