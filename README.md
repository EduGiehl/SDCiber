# SDCiber

Jogo educativo desenvolvido como Trabalho de Conclusão de Curso (TCC) utilizando a engine **Ren'Py**.

## Download direto (pronto para jogar)

Se você quer apenas jogar sem precisar instalar ou configurar a engine, baixe a versão compilada mais recente na seção de **Releases** deste repositório:

* **Windows e Linux (`.zip`):** [Acesse a página de Releases](https://github.com/EduGiehl/SDCiber/releases) e baixe o arquivo `.zip` em **Assets**.

---

## Como rodar a partir do código-fonte

O repositório já está organizado na estrutura padrão do Ren'Py, com todos os scripts e recursos dentro do diretório `game/`.

1. **Baixe e instale o Ren'Py SDK** no site oficial ([renpy.org](https://www.renpy.org/)) e abra o **Ren'Py Launcher**.
2. **Baixe ou clone este repositório:**
   * Pelo Git:
     ```bash
     git clone https://github.com/EduGiehl/SDCiber.git
     ```
   * Ou clique em **Code** > **Download ZIP** aqui no GitHub e extraia o arquivo no seu computador.
3. **Importe o projeto no Launcher:**
   * No Ren'Py Launcher, clique em **Preferences** e ajuste o **Projects Directory** para apontar para a pasta onde você salvou o projeto (ou mova a pasta `SDCiber` para dentro da sua pasta padrão de projetos do Ren'Py).
4. **Inicie o jogo:**
   * Volte à tela inicial do Launcher, selecione **SDCiber** na lista de projetos e clique em **Launch Project**.

> **Nota:** Na primeira execução a partir dos arquivos fonte, o Ren'Py compila automaticamente os scripts antes de abrir a janela do jogo.

---

## Estrutura do repositório

* `game/` — Diretório principal reconhecido pelo Ren'Py:
  * `*.rpy` — Scripts de narrativa, lógica e telas do jogo.
  * `images/` — Sprites, fundos e demais assets visuais.
  * `fonts/` — Tipografias utilizadas na interface e nos textos.
  * `gui/` — Elementos e configurações da interface gráfica.
