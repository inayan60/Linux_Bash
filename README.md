# Linux e Bash: guia de consulta

Referência em português para estudar navegação, arquivos, buscas, permissões,
processos e administração de pacotes. Os nove capítulos combinam explicações
curtas com exemplos; abra o capítulo desejado no índice.

**Escopo:** Bash e ferramentas GNU em Linux. Opções longas e recursos de GNU
Coreutils, Findutils e procps-ng podem não existir no BusyBox, BSD ou macOS.
Confira `help comando` para builtins e `man comando` ou `comando --help` para
programas instalados. Exemplos são independentes, não um script para copiar inteiro.

## Laboratório seguro

Use uma VM Linux descartável, sem dados reais ou pastas do host montadas. Faça
snapshot antes de estudar pacotes, proprietário ou grupo. Comandos com `sudo`
não são necessários para estudar navegação e arquivos próprios.

Para os exercícios de arquivos, abra um Bash novo nessa VM e prepare uma pasta
exclusiva. Não reutilize nomes de arquivos importantes:

```bash
LAB=$(mktemp -d "${TMPDIR:-/tmp}/linux-bash.XXXXXXXX") || exit 1
cd -- "$LAB" || exit 1
mkdir entrada saida backup
printf 'INFO início\nERRO exemplo\nINFO fim\n' > arquivo.log
printf 'palavra de exemplo\nsegunda linha\n' > arquivo.txt
printf '#!/usr/bin/env bash\nprintf "Olá\\n"\n' > script.sh
pwd
```

Substitua caminhos e nomes didáticos pelos arquivos do laboratório. `rm`,
`find -delete`, redirecionamento `>`, `cp` e `mv` podem apagar ou sobrescrever
dados; `chmod` e `chown` podem impedir acesso. Confira `pwd` e liste os alvos
antes de qualquer alteração. Não acrescente `sudo` para contornar erros sem
entender a causa. Para encerrar, feche a sessão e descarte a VM ou restaure o
snapshot; este guia não oferece limpeza recursiva automática.

## Índice

| Capítulo | Descrição | Comandos |
|----------|-----------|----------|
| [Consulta rápida](#consulta-rapida) | Resumo de navegação, análise e processos | [Navegação e Listagem](#navegacao), [Visualização e Análise](#visualizacao), [Análise de Processos](#analise) |
| [Capítulo 1](#capitulo-1) | Navegação e Listagem | [ls](#ls), [cd](#cd), [pwd](#pwd) |
| [Capítulo 2](#capitulo-2) | Manipulação de Diretórios | [mkdir](#mkdir), [rmdir](#rmdir) |
| [Capítulo 3](#capitulo-3) | Manipulação de Arquivos | [rm](#rm), [cp](#cp), [mv](#mv), [touch](#touch) |
| [Capítulo 4](#capitulo-4) | Visualização de Arquivos | [cat](#cat), [less](#less), [head](#head), [tail](#tail) |
| [Capítulo 5](#capitulo-5) | Busca e Localização | [find](#find), [grep](#grep), [which](#which), [locate](#locate) |
| [Capítulo 6](#capitulo-6) | Permissões e Propriedades | [chmod](#chmod), [chown](#chown), [chgrp](#chgrp) |
| [Capítulo 7](#capitulo-7) | Informações do Sistema | [df](#df), [du](#du), [ps](#ps), [top](#top) |
| [Capítulo 8](#capitulo-8) | Diferenças entre Distribuições | – |
| [Capítulo 9](#capitulo-9) | Variáveis e Histórico | – |






<a id="consulta-rapida"></a>

## Comandos e combinações para consulta rápida

<details>
<summary>Clique para expandir as combinações essenciais</summary>


### Navegação e Análise Rápida
<a id="navegacao"></a>

  * **`ls -lha`**: Lista arquivos e diretórios com detalhes (`-l`), tamanhos legíveis (`-h`) e entradas ocultas (`-a`).
  * **`cd -`**: Alterna para o diretório anterior, se `OLDPWD` estiver definido.
  * **`find . -type f -mtime -7`**: Localiza arquivos regulares modificados há menos de sete períodos de 24 horas, a partir do diretório atual.


### Visualização e Análise de Logs
<a id="visualizacao"></a>

  * **`tail -f arquivo.log`**: Acompanha novas linhas; encerre com `Ctrl+C`. O caminho `/var/log/syslog` não existe em toda distribuição; sistemas com systemd podem usar `journalctl -f`, sujeito a permissões.
  * **`grep -nF -- "ERRO" arquivo.log`**: Filtra texto literal com números de linha, sem o processo extra de `cat`. Um pipe (`|`) passa a saída de um comando para outro, como em `ps aux | less`.
  * **`grep -rin -- "configuração" entrada/`**: Busca recursiva sem distinguir maiúsculas. No GNU grep, `-r` não segue links encontrados na árvore; `-R` segue todos e pode sair do escopo desejado.
  * **`du -sh -- *`**: Resume o espaço de cada entrada não oculta; o curinga `*` normalmente exclui nomes iniciados por ponto. Para incluir o total com ocultos, use `du -sh .`.

<a id="analise"></a>

### Análise de Processos

  * **`pgrep -af -- nome_do_servico`**: Busca pelo padrão na linha de comando dos processos (procps-ng). Pode encontrar processos não relacionados; confirme PID e argumentos.
  * **`top -u nome_do_usuario`**: Monitora o uso de recursos (CPU, memória) apenas para os processos de um usuário específico.

</details>

-----

<a id="capitulo-1"></a>

## Capítulo 1: Navegação e Listagem

<details>
<summary>Clique para expandir o conteúdo sobre ls, cd e pwd</summary>

<a id="ls"></a>

### ls

  * **O que é**: O comando `ls` (list) é um dos mais fundamentais. Ele é usado para listar arquivos e diretórios.

#### **Ls básico**

-----

Lista arquivos e diretórios do diretório atual:

```bash
ls
```

Lista incluindo arquivos ocultos:

```bash
ls -a
```

Lista em formato longo com detalhes:

```bash
ls -l
```

#### **Combinações mais usadas**

-----

Lista tudo com detalhes (incluindo ocultos):

```bash
ls -la
```

Lista com tamanhos legíveis:

```bash
ls -lh
```

Lista ordenando por data de modificação:

```bash
ls -lt
```

Lista recursivamente em subdiretórios:

```bash
ls -R
```

#### **Opções do ls**

**-a ou --all**
Mostra todos os arquivos, incluindo os ocultos (que começam com ponto):

```bash
ls -a
```

**-l (formato longo)**
Exibe informações detalhadas: permissões, proprietário, grupo, tamanho, data de modificação.

```bash
ls -l
```

**-h ou --human-readable**
Com a opção `-l`, mostra tamanhos de arquivos em formato legível (ex: K, M, G).

```bash
ls -lh
```

**-t**
Ordena a listagem por data e hora de modificação, mostrando os mais recentes primeiro.

```bash
ls -t
```

**-r ou --reverse**
Inverte a ordem da listagem.

```bash
ls -r
```

**-S**
Ordena os arquivos por tamanho, do maior para o menor.

```bash
ls -S
```

**-R ou --recursive**
Lista recursivamente o conteúdo de todos os subdiretórios.

```bash
ls -R
```

**-d ou --directory**
Lista apenas o diretório em si, e não o seu conteúdo. Útil com curingas.

```bash
ls -d */
```

**--color**
Adiciona cores à saída GNU. `auto` usa cores ao escrever em um terminal;
`always` inclui sequências de controle também em arquivos e pipes.

```bash
ls --color=auto
```

-----
<a id="cd"></a>

### cd

  * **O que é**: O comando `cd` (change directory) é usado para mudar o diretório de trabalho atual.

#### **cd básico**

-----

Vai para o diretório home do usuário:

```bash
cd
```

Vai para um diretório específico:

```bash
cd /caminho/para/diretorio
```

Volta um diretório acima:

```bash
cd ..
```

Volta ao diretório anterior:

```bash
cd -
```

#### **Opções do cd**

**-L (padrão)**
Segue links simbólicos.

```bash
cd -L /caminho/com/link
```

**-P**
Usa a estrutura física do sistema de arquivos, ignorando e resolvendo links simbólicos para o caminho real.

```bash
cd -P /caminho/com/link
```

#### **Navegação com variáveis**

-----

Vai para o diretório home (mesmo que `cd` sozinho):

```bash
cd -- "$HOME"
```

Usa o diretório anterior armazenado:

```bash
cd -- "$OLDPWD"
```

-----
<a id="pwd"></a>

### pwd

  * **O que é**: O comando `pwd` (print working directory) exibe o caminho completo do seu diretório de trabalho atual.

#### **pwd básico**

-----

Mostra o diretório atual:

```bash
pwd
```

#### **Opções do pwd**

**-L (padrão no builtin do Bash)**
Mostra o caminho lógico, que pode conter links simbólicos. O programa externo
GNU `pwd` pode ter outro padrão; use `-L` ou `-P` explicitamente.

```bash
pwd -L
```

**-P**
Mostra o caminho físico, resolvendo os links simbólicos para o caminho real.

```bash
pwd -P
```

</details>

-----

<a id="capitulo-2"></a>

## Capítulo 2: Manipulação de Diretórios

<details>
<summary>Clique para expandir o conteúdo sobre mkdir e rmdir</summary>

<a id="mkdir"></a>

### mkdir

  * **O que é**: O comando `mkdir` (make directory) é usado para criar novos diretórios.

#### **mkdir básico**

-----

Cria um diretório simples:

```bash
mkdir nome-do-diretorio
```

Cria múltiplos diretórios:

```bash
mkdir dir1 dir2 dir3
```

#### **Opções do mkdir**

**-p ou --parents**
Cria os diretórios pais necessários no caminho, caso eles não existam.

`-m` não define o modo dos pais criados por `-p`, nem altera diretórios já
existentes. Os modos efetivos também dependem do contexto, como a `umask`.

```bash
mkdir -p caminho/completo/para/diretorio
```

**-v ou --verbose**
Mostra uma mensagem para cada diretório que é criado, confirmando a ação.

```bash
mkdir -v novo-diretorio
```

**-m ou --mode**
Define as permissões do diretório no momento da criação.

```bash
mkdir -m 755 diretorio-com-permissoes
```

#### **Combinações úteis**

-----

Cria uma estrutura de diretórios completa com mensagens de confirmação:

```bash
mkdir -pv projetos/2024/janeiro
```

Cria um diretório com permissões restritas (apenas para o proprietário):

```bash
mkdir -m 700 diretorio-privado
```

-----
<a id="rmdir"></a>

### rmdir

  * **O que é**: O comando `rmdir` (remove directory) é usado para remover diretórios, mas **apenas se estiverem vazios**. Se o diretório contiver arquivos ou subdiretórios, o comando falhará.

#### **rmdir básico**

-----

Remove um diretório vazio:

```bash
rmdir nome-do-diretorio
```

Remove múltiplos diretórios vazios:

```bash
rmdir dir1 dir2 dir3
```

#### **Opções do rmdir**

**-p ou --parents**
Remove o diretório e seus pais, se eles ficarem vazios após a remoção.

```bash
rmdir -p caminho/completo/diretorio
```

**-v ou --verbose**
Mostra uma mensagem para cada diretório removido.

```bash
rmdir -v diretorio-vazio
```

</details>

-----

<a id="capitulo-3"></a>

## Capítulo 3: Manipulação de Arquivos

<details>
<summary>Clique para expandir o conteúdo sobre rm, cp, mv e touch</summary>

<a id="rm"></a>

### rm

  * **O que é**: `rm` remove nomes de arquivos e, com recursão, diretórios. Não usa lixeira nem oferece desfazer. Recuperação não é garantida; remover um arquivo também não é apagamento seguro dos dados no armazenamento.

#### **Rm básico**

-----

Remove um arquivo:

```bash
rm arquivo.txt
```

Remove múltiplos arquivos:

```bash
rm arquivo1.txt arquivo2.txt
```

#### **Opções do rm**

**-f ou --force**
Remove arquivos sem pedir confirmação e ignora erros se o arquivo não existir.

```bash
rm -f arquivo-que-pode-nao-existir.txt
```

**-i**
Pergunta antes de remover cada arquivo, o que serve como uma medida de segurança.

```bash
rm -i arquivo-importante.txt
```

**-r ou -R ou --recursive**
Remove diretórios e todo o seu conteúdo, incluindo subdiretórios e arquivos.

```bash
rm -r diretorio-completo
```

**-v ou --verbose**
Mostra o nome de cada arquivo que está sendo removido.

```bash
rm -v arquivo.txt
```

#### **Combinações perigosas mas úteis**

-----

Remove um diretório e seu conteúdo sem perguntar. **Esta é uma combinação perigosa e deve ser usada com extrema cautela.**

```bash
rm -rf diretorio
```

Remove uma árvore com perguntas (`-i`) e detalhes (`-v`). `rm -rv` **não pede
confirmação por causa de `-v`**; essa opção apenas informa as remoções.

```bash
rm -riv -- diretorio
```

Remove forçado com detalhes.

```bash
rm -fv arquivo*
```

-----
<a id="cp"></a>

### cp

  * **O que é**: O comando `cp` (copy) é usado para copiar arquivos e diretórios.

#### **cp básico**

-----

Copia um arquivo para outro local:

```bash
cp arquivo.txt /destino/
```

Copia um arquivo com um novo nome:

```bash
cp arquivo.txt novo-nome.txt
```

Copia múltiplos arquivos para um diretório:

```bash
cp arquivo1.txt arquivo2.txt /destino/
```

#### **Opções do cp**

**-r ou -R ou --recursive**
Copia diretórios e seus conteúdos recursivamente.

```bash
cp -r diretorio-origem diretorio-destino
```

**-v ou --verbose**
Mostra os arquivos sendo copiados.

```bash
cp -v arquivo.txt /destino/
```

**-u ou --update**
Copia se o destino não existir ou se a origem for mais recente que o destino.

```bash
cp -u arquivo.txt backup/
```

**-i ou --interactive**
Pergunta antes de sobrescrever um arquivo existente no destino.

```bash
cp -i arquivo.txt destino/
```

**-p ou --preserve=mode,ownership,timestamps**
Tenta preservar modo, propriedade e tempos de acesso/modificação. Preservar
proprietário pode exigir privilégios; `-p` não equivale a preservar todos os atributos.

```bash
cp -p arquivo.txt backup/
```

#### **Combinações úteis**

-----

Copia um diretório recursivamente, preservando os atributos de `-p` e mostrando detalhes:

```bash
cp -rpv origem destino
```

Para cópia em modo arquivo no GNU, `cp -a origem destino` tenta preservar
estrutura e atributos mais amplos, incluindo links. Não substitui uma política
de backup. Se `destino` já for um diretório, a origem é copiada para dentro dele.

Copia um arquivo e cria um backup numerado se o arquivo de destino já existir:

```bash
cp --backup=numbered arquivo.txt destino/
```

-----
<a id="mv"></a>

### mv

  * **O que é**: O comando `mv` (move) é usado para mover ou renomear arquivos e diretórios.

#### **mv básico**

-----

Move/renomeia um arquivo:

```bash
mv arquivo.txt novo-nome.txt
```

Move um arquivo para um diretório:

```bash
mv arquivo.txt /destino/
```

Move múltiplos arquivos para um diretório:

```bash
mv arquivo1.txt arquivo2.txt /destino/
```

#### **Opções do mv**

**-v ou --verbose**
Mostra os arquivos sendo movidos.

```bash
mv -v arquivo.txt /destino/
```

**-i ou --interactive**
Pergunta antes de sobrescrever um arquivo existente.

```bash
mv -i arquivo.txt destino/
```

**-u ou --update**
Move se o destino não existir ou se a origem for mais recente que o destino.

```bash
mv -u arquivo.txt backup/
```

**-n ou --no-clobber**
Não sobrescreve arquivos existentes no destino.

```bash
mv -n arquivo.txt destino/
```

#### **Combinações úteis**

-----

Move arquivos com confirmação e detalhes.

```bash
mv -iv arquivos* /destino/
```

-----
<a id="touch"></a>

### touch

  * **O que é**: O comando `touch` é usado para criar arquivos vazios ou para atualizar o timestamp (data e hora de acesso/modificação) de um arquivo existente.

#### **touch básico**

-----

Cria um arquivo vazio:

```bash
touch novo-arquivo.txt
```

Cria múltiplos arquivos:

```bash
touch arquivo1.txt arquivo2.txt arquivo3.txt
```

Atualiza o timestamp de um arquivo existente para a data e hora atual:

```bash
touch arquivo-existente.txt
```

#### **Opções do touch**

**-c ou --no-create**
Evita a criação do arquivo se ele não existir.

```bash
touch -c arquivo-que-pode-nao-existir.txt
```

**-t**
Define um timestamp específico. O formato é `[[CC]YY]MMDDhhmm[.ss]`.

```bash
touch -t 202312251430.30 arquivo.txt
```

**-r ou --reference**
Usa o timestamp de outro arquivo como referência para a atualização.

```bash
touch -r arquivo-referencia.txt arquivo-novo.txt
```

</details>

-----

<a id="capitulo-4"></a>

## Capítulo 4: Visualização de Arquivos

<details>
<summary>Clique para expandir o conteúdo sobre cat, less, head e tail</summary>

<a id="cat"></a>

### cat

  * **O que é**: O comando `cat` (concatenate) exibe o conteúdo de arquivos. É ideal para arquivos pequenos, pois mostra todo o conteúdo de uma vez.

#### **cat básico**

-----

Mostra o conteúdo de um arquivo:

```bash
cat arquivo.txt
```

Mostra o conteúdo de múltiplos arquivos em sequência:

```bash
cat arquivo1.txt arquivo2.txt
```

#### **Opções do cat**

**-n ou --number**
Numera todas as linhas de saída.

```bash
cat -n arquivo.txt
```

**-b ou --number-nonblank**
Numera apenas as linhas que não estão em branco.

```bash
cat -b arquivo.txt
```

**-A ou --show-all**
Mostra caracteres não imprimíveis em notação visível, `$` no fim das linhas e
`^I` para tabulações. Espaços comuns continuam sendo espaços; o arquivo não é alterado.

```bash
cat -A arquivo.txt
```

**-s ou --squeeze-blank**
Agrupa linhas vazias consecutivas em uma só na saída; não altera o arquivo original.

```bash
cat -s arquivo.txt
```

#### **Uso com redirecionamento**

-----

Lê o conteúdo digitado da entrada padrão; termine com `Ctrl+D` em uma linha
vazia. `>` cria o destino ou **trunca um arquivo existente antes de executar `cat`**.

```bash
cat > novo-arquivo.txt
```

Adiciona o conteúdo digitado ao final de um arquivo existente:

```bash
cat >> arquivo-existente.txt
```

Concatena o conteúdo de vários arquivos em um novo arquivo:

```bash
cat arquivo1.txt arquivo2.txt > arquivo-concatenado.txt
```

-----
<a id="less"></a>

### less

  * **O que é**: `less` permite ler arquivos de forma paginada sem imprimir tudo no terminal. Pode fazer leituras e manter buffers além da página visível; o consumo depende do arquivo e das operações realizadas.

#### **less básico**

-----

Visualiza um arquivo, permitindo navegação página por página:

```bash
less arquivo.txt
```

#### **Navegação no less**

  - **Espaço**: avança para a próxima página.
  - **b**: volta para a página anterior.
  - **q**: sai do programa.
  - **/**`texto`: busca por um texto específico.
  - **n**: vai para a próxima ocorrência da busca.
  - **G**: vai para o final do arquivo.
  - **g**: volta para o início do arquivo.

#### **Opções do less**

**-N**
Mostra números de linha à esquerda.

```bash
less -N arquivo.txt
```

**-S**
Não quebra linhas longas, permitindo rolar para os lados.

```bash
less -S arquivo-com-linhas-longas.txt
```

**-i**
Ignora caixa se o padrão não contiver maiúsculas. Use `-I` para ignorar caixa
mesmo quando o padrão contiver letras maiúsculas.

```bash
less -i arquivo.txt
```

-----
<a id="head"></a>

### head

  * **O que é**: O comando `head` exibe as primeiras linhas de um arquivo de texto. Por padrão, ele mostra as 10 primeiras linhas.

#### **head básico**

-----

Mostra as primeiras 10 linhas:

```bash
head arquivo.txt
```

#### **Opções do head**

**-n ou --lines**
Especifica o número de linhas a serem exibidas.

```bash
head -n 20 arquivo.txt
```

Forma abreviada:

```bash
head -20 arquivo.txt
```

**-c ou --bytes**
Mostra um número específico de bytes do início do arquivo.

```bash
head -c 100 arquivo.txt
```

#### **Múltiplos arquivos**

-----

Mostra o cabeçalho de múltiplos arquivos, um após o outro.

```bash
head arquivo1.txt arquivo2.txt
```

-----
<a id="tail"></a>

### tail

  * **O que é**: O comando `tail` exibe as últimas linhas de um arquivo. Por padrão, ele mostra as 10 últimas linhas. É muito usado para monitorar arquivos de log em tempo real.

#### **tail básico**

-----

Mostra as últimas 10 linhas:

```bash
tail arquivo.txt
```

#### **Opções do tail**

**-n ou --lines**
Especifica o número de linhas a serem exibidas.

```bash
tail -n 20 arquivo.txt
```

Forma abreviada:

```bash
tail -20 arquivo.txt
```

**-f ou --follow**
Monitora o arquivo em tempo real, exibindo novas linhas assim que são adicionadas. Ideal para logs.

```bash
tail -f arquivo.log
```

**-c ou --bytes**
Mostra um número específico de bytes do final do arquivo.

```bash
tail -c 100 arquivo.txt
```

#### **Combinações úteis**

-----

Monitora as últimas 50 linhas de um arquivo em tempo real:

```bash
tail -n 50 -f arquivo.log
```

Mostra o conteúdo do arquivo a partir da linha 10:

```bash
tail -n +10 arquivo.txt
```

</details>

-----

<a id="capitulo-5"></a>

## Capítulo 5: Busca e Localização

<details>
<summary>Clique para expandir o conteúdo sobre find, grep, which e locate</summary>

### Diferenças entre os comandos de busca

  * **`grep`**: Procura por **texto** dentro de arquivos. Ele não se importa com nomes de arquivos ou localização, apenas com o conteúdo.
  * **`find`**: Procura por **arquivos e diretórios** com base em critérios como nome, tipo, tamanho ou data. Ele navega pela estrutura de diretórios em tempo real.
  * **`which`**: Geralmente busca executáveis no `$PATH`; comportamento e disponibilidade variam. Para saber como o Bash interpreta um nome, prefira `type` ou `command -v`.
  * **`locate`**: Busca caminhos em um índice, que pode estar desatualizado ou excluir diretórios. A implementação (por exemplo, plocate) costuma agendar `updatedb`; também pode permitir atualização manual.

<a id="find"></a>

### find

  * **O que é**: O comando `find` é uma ferramenta poderosa para localizar arquivos e diretórios em uma hierarquia de diretórios.

#### **find básico**

-----

Busca e lista todos os arquivos e diretórios a partir do diretório atual (`.`).

```bash
find .
```

Busca por um nome de arquivo específico no diretório atual:

```bash
find . -name "arquivo.txt"
```

Busca por nome, ignorando maiúsculas e minúsculas:

```bash
find . -iname "*.TXT"
```

#### **Busca por tipo**

**-type f** (arquivos regulares)

```bash
find . -type f
```

**-type d** (diretórios)

```bash
find . -type d
```

**-type l** (links simbólicos)

```bash
find . -type l
```

#### **Busca por tamanho**

Busca entradas maiores que 100 MiB (`M` representa unidades de 1.048.576 bytes):

```bash
find . -size +100M
```

Busca arquivos regulares menores que 1 KiB, usando bytes para evitar o
arredondamento de unidades de `-size`. `-size -1k` selecionaria apenas tamanho
zero, pois o GNU find arredonda para cima antes da comparação.

```bash
find . -type f -size -1024c
```

Busca arquivos com exatamente 50 bytes:

```bash
find . -type f -size 50c
```

#### **Busca por tempo**

Busca arquivos modificados nos últimos 7 dias:

```bash
find . -type f -mtime -7
```

Busca entradas cujo número de períodos completos de 24 horas desde o último
acesso é maior que 30. `atime` pode ser limitado por opções como `relatime` ou
`noatime`; não prova que ninguém leu o arquivo.

```bash
find . -atime +30
```

#### **Executar ações**

Primeiro liste os alvos, no laboratório. Aspas protegem o curinga contra expansão
pelo shell; `-type f` restringe a arquivos regulares.

```bash
find . -type f -name "*.tmp" -print
```

Depois de conferir os resultados, `-exec` executa um comando para cada alvo.
`{}` representa o caminho e `\;` encerra a ação. Aqui, `-i` pergunta por remoção.

```bash
find . -type f -name "*.tmp" -exec rm -i -- {} \;
```

`-delete` apaga sem perguntar e implica `-depth`; não é uma simulação nem
combina com `-prune` como se fosse uma simples listagem. Não troque a ordem dos
testes: uma ação colocada antes dos filtros pode alcançar alvos indevidos.

```bash
find . -depth -type f -name "*.log" -print
# Só no laboratório, após revisar a mesma seleção com -depth:
find . -depth -type f -name "*.log" -delete
```

#### **Combinações úteis**

-----

Busca arquivos `.txt` modificados na última semana e que são do tipo arquivo.

```bash
find . -name "*.txt" -type f -mtime -7
```

Busca diretórios vazios:

```bash
find . -type d -empty
```

Busca arquivos regulares maiores que 100 MiB e mostra detalhes. `{} +` agrupa
vários caminhos em cada chamada, sem separá-los por espaços de forma insegura.

```bash
find . -type f -size +100M -exec ls -lh -- {} +
```

-----
<a id="grep"></a>

### grep

  * **O que é**: O comando `grep` (global regular expression print) é usado para buscar por padrões de texto dentro de arquivos.

#### **grep básico**

-----

Busca a palavra "palavra" em um arquivo:

```bash
grep "palavra" arquivo.txt
```

Busca a palavra em todos os arquivos `.txt` do diretório:

```bash
grep "palavra" *.txt
```

#### **Opções do grep**

**-i ou --ignore-case**
Realiza a busca sem diferenciar maiúsculas e minúsculas.

```bash
grep -i "palavra" arquivo.txt
```

**-r ou --recursive**
Busca de forma recursiva em todos os arquivos de um diretório e seus subdiretórios.

```bash
grep -r "palavra" /caminho/diretorio
```

**-n ou --line-number**
Mostra o número da linha onde o padrão foi encontrado.

```bash
grep -n "palavra" arquivo.txt
```

**-v ou --invert-match**
Mostra as linhas que **NÃO** contêm o padrão de busca.

```bash
grep -v "palavra" arquivo.txt
```

**-c ou --count**
Conta **linhas selecionadas**, não o total de ocorrências do padrão.

```bash
grep -c "palavra" arquivo.txt
```

**-l ou --files-with-matches**
Lista apenas o nome dos arquivos que contêm o padrão, sem mostrar o conteúdo das linhas.

```bash
grep -l "palavra" *.txt
```

**-A, -B, -C** (contexto)
Mostra linhas adicionais: `-A` (after) mostra as próximas N linhas, `-B` (before) mostra as anteriores, e `-C` (context) mostra ambas.

```bash
grep -A 3 -B 2 "palavra" arquivo.txt
```

#### **Expressões regulares**

-----

Busca linhas que começam com a palavra "palavra":

```bash
grep "^palavra" arquivo.txt
```

Busca linhas que terminam com a palavra "palavra":

```bash
grep "palavra$" arquivo.txt
```

Busca `p` seguido por qualquer caractere e depois `lavra`:

```bash
grep "p.lavra" arquivo.txt
```

#### **Combinações úteis**

-----

Busca recursiva, case-insensitive, com números de linha no diretório atual:

```bash
grep -rin "palavra" .
```

Exibe um arquivo de configuração sem linhas iniciadas por `#`; não interpreta
comentários no fim da linha nem a sintaxe do formato. Para ignorar também
comentários indentados e linhas vazias, use `grep -Ev '^[[:space:]]*(#|$)'`.

```bash
grep -v "^#" arquivo-config.txt
```

-----
<a id="which"></a>

### which

  * **O que é**: `which` geralmente procura executáveis no `PATH` (podem ser scripts, não só binários). Não é uma forma confiável de identificar builtins, funções e aliases do shell atual. Sua implementação pode variar.

#### **which básico**

-----

Mostra o caminho completo do comando `ls`:

```bash
which ls
```

No Bash, `cd` é builtin, e `pwd` também pode ser. Consulte a resolução real:

```bash
type -a ls pwd cd
command -v ls
command -v cd
```

#### **Opções do which**

**-a**
Mostra todos os caminhos para o comando, mesmo que ele apareça em múltiplos diretórios no `$PATH`.

```bash
which -a python
```

-----
<a id="locate"></a>

### locate

  * **O que é**: O comando `locate` é um utilitário de busca rápida de arquivos. Diferente do `find`, ele não busca no sistema de arquivos em tempo real, mas sim em um banco de dados pré-indexado, o que o torna muito mais rápido. Por isso, os resultados podem não estar totalmente atualizados.

#### **locate básico**

-----

Busca um arquivo por nome, de forma rápida:

```bash
locate arquivo.txt
```

Busca sem diferenciar maiúsculas e minúsculas:

```bash
locate -i ARQUIVO.TXT
```

#### **Opções do locate**

**-c ou --count**
Apenas conta quantos arquivos foram encontrados, sem listá-los.

```bash
locate -c "*.pdf"
```

**-l ou --limit**
Limita o número de resultados exibidos.

```bash
locate -l 10 "*.jpg"
```

#### **Atualizar banco de dados**

-----

`updatedb` refaz o índice segundo a configuração e exclusões da implementação.
Pode gerar carga de I/O e normalmente requer root para o banco global; não
garante cobertura completa. Só execute em VM autorizada e consulte o agendamento.

```bash
sudo updatedb
```

</details>

-----

<a id="capitulo-6"></a>

## Capítulo 6: Permissões e Propriedades

<details>
<summary>Clique para expandir o conteúdo sobre chmod, chown e chgrp</summary>

### Diferenças entre os comandos

  * **`chmod`**: **Ch**ange **mod**e. Altera as permissões de acesso (leitura, escrita, execução) de arquivos e diretórios.
  * **`chown`**: **Ch**ange **own**er. Altera o proprietário (usuário e/ou grupo) de arquivos e diretórios.
  * **`chgrp`**: **Ch**ange **gr**ou**p**. Altera apenas o grupo de arquivos e diretórios. É uma alternativa mais simples para o `chown` quando a mudança se restringe ao grupo.

<a id="chmod"></a>

### chmod

  * **O que é**: O comando `chmod` (change mode) é usado para alterar as permissões de arquivos e diretórios.

#### **chmod básico**

-----

Modo octal - define permissões absolutas:

```bash
chmod 644 arquivo.txt
```

Modo simbólico - adiciona permissão de execução para o proprietário:

```bash
chmod u+x script.sh
```

Remove a permissão de escrita para todos:

```bash
chmod a-w arquivo.txt
```

#### **Valores octais comuns**

  - **755**: `rwxr-xr-x` (proprietário: leitura, escrita, execução; grupo e outros: leitura e execução)
  - **644**: `rw-r--r--` (proprietário: leitura e escrita; grupo e outros: apenas leitura)
  - **600**: `rw-------` (apenas o proprietário pode ler e escrever)
  - **700**: `rwx------` (diretório ou executável acessível só pelo proprietário).
  - **777**: `rwxrwxrwx` (concede todos os bits `rwx`; não desativa ACLs, SELinux, opções de montagem ou outras restrições). Não é solução genérica para erro de acesso.

Os valores são a soma de leitura `4`, escrita `2` e execução `1`, para cada
classe. Em diretórios, `r` lista nomes, `x` permite atravessar/buscar entradas e
`w`, junto de `x`, permite criar/remover entradas. A remoção depende do diretório
pai, não apenas da escrita no arquivo; o sticky bit pode restringi-la. ACLs,
bits especiais e políticas de segurança exigem análise adicional.

#### **Modo simbólico**

**Usuários**

  - **u**: `user` (proprietário)
  - **g**: `group` (grupo)
  - **o**: `others` (outros)
  - **a**: `all` (todos)

**Operações**

  - **+**: adiciona permissão
  - **-**: remove permissão
  - **=**: define a permissão exata, substituindo as anteriores.

**Permissões**

  - **r**: `read` (leitura)
  - **w**: `write` (escrita)
  - **x**: `execute` (execução)

#### **Exemplos simbólicos**

-----

Adiciona permissão de execução para o proprietário:

```bash
chmod u+x script.sh
```

Remove as permissões de escrita para o grupo e outros:

```bash
chmod go-w arquivo.txt
```

Define a permissão de apenas leitura para todos:

```bash
chmod a=r arquivo.txt
```

#### **Opções do chmod**

**-R ou --recursive**
Aplica a alteração recursivamente. **Não use `chmod -R 755` indiscriminadamente**:
isso torna arquivos comuns executáveis e legíveis por outros. Para uma árvore
privada do laboratório, uma alternativa simbólica é:

```bash
chmod -R u=rwX,go= -- diretorio
```

`X` concede execução/busca apenas a diretórios ou a arquivos que já tinham algum
bit de execução. Essa política remove acesso de grupo/outros, portanto também
precisa de revisão. Para políticas distintas, selecione arquivos e diretórios
separadamente com `find`; não aplique exemplos à árvore de um sistema.

**-v ou --verbose**
Mostra as mudanças realizadas em cada arquivo.

```bash
chmod -v u+x script.sh
```

-----
<a id="chown"></a>

### chown

Os nomes `usuario` e `grupo` abaixo são marcadores: substitua por contas reais
da VM descartável. `chown` e `chgrp` não são exercícios para executar no host;
antes de recursão, registre proprietário, grupo, modos e ACLs para recuperação.

  * **O que é**: O comando `chown` (change owner) é usado para alterar o proprietário de um arquivo ou diretório. Ele também pode alterar o grupo. Geralmente requer privilégios de root.

#### **chown básico**

-----

Muda o proprietário do arquivo:

```bash
sudo chown usuario arquivo.txt
```

Muda o proprietário e o grupo do arquivo:

```bash
sudo chown usuario:grupo arquivo.txt
```

Muda apenas o grupo (sintaxe alternativa):

```bash
sudo chown :grupo arquivo.txt
```

#### **Opções do chown**

**-R ou --recursive**
Aplica a mudança de proprietário e/ou grupo recursivamente.

```bash
sudo chown -R usuario:grupo diretorio
```

**-v ou --verbose**
Mostra os detalhes das mudanças realizadas.

```bash
sudo chown -v usuario arquivo.txt
```

**--reference**
Usa o proprietário e grupo de outro arquivo como referência para a mudança.

```bash
sudo chown --reference=arquivo-referencia.txt arquivo-destino.txt
```

-----
<a id="chgrp"></a>

### chgrp

  * **O que é**: O comando `chgrp` (change group) é usado para alterar o grupo de um arquivo ou diretório. É uma alternativa mais específica para o `chown` quando você precisa mudar apenas o grupo.

#### **chgrp básico**

-----

Muda o grupo do arquivo:

```bash
sudo chgrp grupo arquivo.txt
```

#### **Opções do chgrp**

**-R ou --recursive**
Aplica a mudança de grupo recursivamente.

```bash
sudo chgrp -R grupo diretorio
```

**-v ou --verbose**
Mostra os detalhes das mudanças realizadas.

```bash
sudo chgrp -v grupo arquivo.txt
```

</details>

-----

<a id="capitulo-7"></a>

## Capítulo 7: Informações do Sistema

<details>
<summary>Clique para expandir o conteúdo sobre df, du, ps e top</summary>

<a id="df"></a>

### df

  * **O que é**: O comando `df` (disk free) exibe a quantidade de espaço livre e usado nos sistemas de arquivos montados.

#### **df básico**

-----

Mostra o espaço em disco de todos os sistemas de arquivos:

```bash
df
```

#### **Opções do df**

**-h ou --human-readable**
Mostra tamanhos em potências de 1024 (ex.: `M`, `G`). Use `-H` para potências de 1000.

```bash
df -h
```

**-T ou --print-type**
Mostra o tipo do sistema de arquivos (ex: `ext4`, `xfs`).

```bash
df -T
```

**-i ou --inodes**
Mostra informações sobre os inodes (estruturas de dados que armazenam informações sobre arquivos).

```bash
df -i
```

#### **Combinações úteis**

-----

Informações completas e legíveis sobre o sistema de arquivos:

```bash
df -hT
```

Informações do **sistema de arquivos que contém** o caminho, não o tamanho do diretório:

```bash
df -h /home
```

-----
<a id="du"></a>

### du

  * **O que é**: O comando `du` (disk usage) estima o uso de espaço em disco de arquivos e diretórios.

#### **du básico**

-----

Mostra o uso do disco do diretório atual, incluindo subdiretórios:

```bash
du
```

#### **Opções do du**

**-h ou --human-readable**
Mostra tamanhos em potências de 1024 (ex.: `M`, `G`); `--si` usa potências de 1000.

```bash
du -h
```

**-s ou --summarize**
Mostra apenas o total de uso do disco para o diretório, sem detalhar o conteúdo.

```bash
du -s
```

**-a ou --all**
Inclui arquivos individuais na listagem.

```bash
du -a
```

**-c ou --total**
Mostra o total geral ao final da listagem.

```bash
du -c
```

**--max-depth**
Limita a profundidade da varredura de diretórios.

```bash
du --max-depth=1
```

#### **Combinações úteis**

-----

Mostra um resumo legível do uso de disco do diretório atual:

```bash
du -sh
```

Lista os 10 maiores diretórios (requer `sort` e `head`):

```bash
du -h | sort -hr | head -n 10
```

A lista inclui o diretório atual e totais de subdiretórios aninhados, que se
sobrepõem; não some essas linhas. `df` e `du` podem divergir por arquivos abertos
já removidos, metadados, blocos reservados, arquivos esparsos ou pontos de montagem.

Faz uma análise do uso de disco apenas no primeiro nível de subdiretórios:

```bash
du -h --max-depth=1
```

-----
<a id="ps"></a>

### ps

  * **O que é**: O comando `ps` (process status) exibe uma lista de processos ativos no sistema em um determinado momento.

#### **ps básico**

-----

No procps-ng, por padrão seleciona processos com o mesmo UID efetivo e o mesmo
terminal do processo que chamou `ps`; outras implementações podem diferir.

```bash
ps
```

#### **Opções do ps**

**aux**
Mostra todos os processos de todos os usuários, incluindo os que não estão associados a um terminal.

```bash
ps aux
```

**-ef**
Mostra todos os processos em um formato completo, com mais informações.

```bash
ps -ef
```

**-u**
Mostra os processos de um usuário específico.

```bash
ps -u usuario
```

#### **Combinações úteis**

-----

Busca pelo padrão na linha de comando, sem incluir um processo `grep` da própria
busca. O resultado não comprova a saúde de um serviço.

```bash
pgrep -af -- nome-do-processo
```

Lista processos ordenados pelo uso de CPU (do maior para o menor):

```bash
ps aux --sort=-pcpu
```

Lista processos ordenados pelo uso de memória:

```bash
ps aux --sort=-pmem
```

-----
<a id="top"></a>

### top

  * **O que é**: O comando `top` fornece uma visão dinâmica e em tempo real dos processos em execução no sistema, com informações sobre uso de CPU e memória.

#### **top básico**

-----

Inicia o monitor de sistema em tempo real:

```bash
top
```

#### **Comandos interativos no top**

  - **q**: sair do programa.
  - **k**: enviar um sinal a um PID (altera o sistema; evite durante consultas e confirme alvo/permissões).
  - **M**: ordenar a lista por uso de memória.
  - **P**: ordenar a lista por uso de CPU.
  - **1**: alternar entre o resumo agregado das CPUs e o resumo por CPU lógica.
  - **h**: exibir a tela de ajuda.

#### **Opções do top**

**-p**
Monitora um processo com um PID específico:

```bash
top -p 1234
```

**-u**
Monitora os processos de um usuário específico:

```bash
top -u usuario
```

**-n**
Define o número de atualizações que o programa deve fazer antes de sair.

```bash
top -n 5
```

#### **Alternativas modernas**

-----

`htop` é uma alternativa interativa opcional, que pode precisar de instalação:

```bash
htop
```

</details>

-----



## Capítulo 8: Diferenças entre Distribuições (Gerenciadores de Pacotes)

<details>
<summary>Clique para expandir o conteúdo sobre Gerenciadores de Pacotes</summary>

<a id="capitulo-8"></a>

Os **gerenciadores de pacotes** simplificam a instalação, atualização, remoção e gerenciamento de software no Linux.
Eles são um dos pontos mais importantes de **diferença entre distribuições**.

---

### Como identificar a distribuição e o kernel

O arquivo mais comum é o `/etc/os-release`, mas nem sempre ele existe (principalmente em sistemas antigos).
Outras formas:

```bash
# Método padrão (sistemas modernos)
cat /etc/os-release

# Em sistemas baseados em Red Hat
cat /etc/redhat-release

# Banner configurável; pode não identificar a distribuição corretamente
cat /etc/issue

# Identifica kernel e máquina, não a distribuição
uname -a
```

Se `/etc/os-release` não existir, consulte `/usr/lib/os-release`. Prefira os campos
`ID`, `VERSION_ID` e `ID_LIKE`; nem todos são obrigatórios. A presença de `apt`,
`dnf` ou `pacman` é apenas uma pista: múltiplos gerenciadores podem coexistir,
inclusive em contêineres e chroots. `uname -a` não substitui essa identificação.

---

### Gerenciadores de pacotes

Os comandos abaixo **mudam o sistema** (inclusive índices e caches). Use apenas
a família da VM em teste, revise a transação e mantenha snapshot/backup. Remover
um pacote pode remover dependências e serviços. Não há reversão universal.

#### Debian/Ubuntu: `apt` e `apt-get`

`apt` é voltado ao uso interativo; em scripts, prefira as interfaces de `apt-get`
e `apt-cache` com opções explícitas. `update` atualiza o índice, não os pacotes.
`upgrade` pode instalar dependências novas, mas não remove pacotes instalados;
`full-upgrade` pode remover pacotes e exige revisão adicional.

```bash
sudo apt update               # Atualiza a lista de pacotes
sudo apt upgrade              # Atualiza pacotes instalados
sudo apt install nome_do_pacote   # Instala um pacote
sudo apt remove nome_do_pacote    # Remove um pacote
```

---

#### Família Fedora/RHEL: `dnf` e `yum`

O comando e sua implementação dependem da distribuição/versão: há DNF4, DNF5
e sistemas legados com YUM. O nome `yum` também pode ser uma interface de
compatibilidade. Confira a versão e a documentação da distribuição, sem assumir
que nomes diferentes correspondem sempre a ferramentas independentes.

```bash
sudo dnf check-update             # Verifica por atualizações
sudo dnf upgrade                  # Atualiza pacotes
sudo dnf install nome_do_pacote   # Instala um pacote
sudo dnf remove nome_do_pacote    # Remove um pacote
```

No DNF4, `check-update` retorna **100** quando há atualizações, **0** quando não
há e **1** em erro; 100 não deve ser tratado automaticamente como falha. No DNF5,
a documentação usa `check-upgrade`. A consulta pode
atualizar metadados; `sudo` não é necessário para toda consulta de pacotes.

Em sistemas com YUM ou interface compatível, pode aparecer:

```bash
sudo yum check-update
sudo yum upgrade
```

---

#### Arch Linux: `pacman`

Arch exige atualizações completas: **atualizações parciais não são suportadas**.
Não use `pacman -Sy pacote` para instalar após sincronizar índices sem atualizar
o restante. Leia os avisos do Arch antes de uma atualização e revise a transação.

```bash
sudo pacman -Syu                 # Atualiza repositórios e pacotes
sudo pacman -Syu nome_do_pacote  # Atualiza o sistema e instala um pacote
sudo pacman -R nome_do_pacote    # Remove um pacote
```

---

### Como consultar ferramentas disponíveis

Se você acabou de acessar um sistema desconhecido e quer saber **qual gerenciador está disponível**, teste:

```bash
command -v apt
command -v dnf
command -v yum
command -v pacman
```

Cada resultado mostra apenas que o shell consegue resolver aquele nome. Confirme
o sistema em `os-release` e a versão da ferramenta antes de escolher comandos.

</details>


---

-----



## Capítulo 9: Variáveis e Histórico

<details>
<summary>Clique para expandir o conteúdo sobre variáveis de ambiente e histórico de comandos</summary>

<a id="capitulo-9"></a>

### Variáveis de Ambiente Essenciais

  * **O que são**: Variáveis de ambiente são valores nomeados que influenciam o comportamento de programas e do shell.

  * **`PATH`**:

      * Mostra os diretórios onde o shell procura por comandos executáveis.

    <!-- end list -->

    ```bash
    printf '%s\n' "$PATH"
    ```

      * Adiciona um novo diretório ao seu `$PATH`:

    <!-- end list -->

    ```bash
    export PATH="${PATH}:/novo/diretorio"
    ```

  * **`HOME`**:

      * Caminho para o diretório home do usuário atual.

    <!-- end list -->

    ```bash
    printf '%s\n' "$HOME"
    ```

  * **`USER`**:

      * Nome geralmente definido no login; pode ser alterado e não prova identidade. `USERNAME` não é uma variável padrão do Bash em Linux. Consulte `id -un` para o nome associado ao UID efetivo.

    <!-- end list -->

    ```bash
    printf '%s\n' "$USER"
    ```

  * **`PWD`**:

      * Caminho para o diretório de trabalho atual.

    <!-- end list -->

    ```bash
    printf '%s\n' "$PWD"
    ```

  * **`OLDPWD`**:

      * Caminho para o diretório anterior.

    <!-- end list -->

    ```bash
    printf '%s\n' "${OLDPWD-}"
    ```

-----

### Histórico de Comandos

As expansões `!` são recursos do Bash interativo quando a expansão de histórico
está habilitada. **Reexecutam comandos**, inclusive alterações destrutivas: use
`history` ou `Ctrl+R` para inspecionar primeiro e edite a linha antes de Enter.
`!123:p`, por exemplo, mostra a expansão sem executá-la. Os exemplos `!` abaixo
são notação interativa, não testes de comportamento em scripts.

  * **O que é**: O histórico de comandos armazena os comandos que você executou, permitindo reexecutá-los ou editá-los facilmente.

#### **history básico**

-----

Mostra o histórico de comandos:

```bash
history
```

Executa um comando pelo seu número no histórico:

```bash
!123
```

Executa o último comando digitado:

```bash
!!
```

Executa o último comando que começava com 'git':

```bash
!git
```

#### **Busca no histórico**

-----

Busca interativa (pressione `Ctrl+R` e comece a digitar):

```text
(reverse-i-search)`git': git status
```

Limpa todo o histórico da sessão atual:

```bash
history -c
```

`history -c` limpa a lista em memória, não garante remoção do arquivo indicado
por `HISTFILE`, de outras sessões, logs, auditoria ou backups. Não é medida de
segurança nem procedimento para esconder atividade. Não digite senhas/tokens
na linha de comando; se um segredo vazar, revogue-o/rotacione-o.

</details>

## Boas práticas de Bash

- Use aspas em expansões (`"$variavel"`) para evitar divisão em palavras e
  expansão de curingas involuntárias. `*` fora de aspas é expandido pelo shell.
- Em ferramentas GNU, `--` encerra opções: `rm -i -- "arquivo.txt"` protege
  nomes iniciados por hífen, mas não protege contra selecionar o alvo errado.
- `>` sobrescreve; `>>` acrescenta. Não redirecione a saída para o mesmo arquivo
  que está sendo lido. `2>` redireciona erros; não os descarte durante diagnóstico.
- Variáveis do shell não são automaticamente exportadas. `export NOME=valor`
  transmite o valor aos processos filhos, não ao processo pai. Mudanças de `PATH`
  neste guia valem para a sessão e seus filhos; só adicione diretórios confiáveis,
  sem componentes vazios ou `.`. Persistência depende dos arquivos de inicialização.
- GNU grep usa regex por padrão; use `-F` para texto literal e `-w` para palavras.
  Seu status usual é 0 (selecionou linhas), 1 (nenhuma) e 2 (erro). Sem `pipefail`,
  o status de um pipeline geralmente é o do último comando, não o de todos.

## Fontes e compatibilidade

Consulta editorial: **1 de dezembro de 2026**. Este guia não fixa uma versão de
distribuição; a documentação instalada e a política do ambiente prevalecem.

| Assunto | Referência oficial |
| --- | --- |
| Arquivos, permissões, espaço e sistema | [GNU Coreutils](https://www.gnu.org/software/coreutils/manual/coreutils.html) (manual consultado: 9.12), [rm](https://www.gnu.org/software/coreutils/manual/html_node/rm-invocation.html), [cp](https://www.gnu.org/software/coreutils/manual/html_node/cp-invocation.html), [chmod](https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html) |
| Builtins, variáveis e histórico | [GNU Bash](https://www.gnu.org/software/bash/manual/bash.html), [histórico](https://www.gnu.org/software/bash/manual/html_node/Bash-History-Builtins.html) |
| Busca por nome, tamanho e ações | [GNU Findutils: find(1), fonte do manual](https://git.savannah.gnu.org/cgit/findutils.git/plain/find/find.1) |
| Padrões e contagem de linhas | [GNU grep: fonte do manual](https://git.savannah.gnu.org/cgit/grep.git/plain/doc/grep.in.1) |
| Paginação e busca | [less: fonte do manual](https://github.com/gwsw/less/blob/master/less.nro.VER), [FAQ do projeto](https://www.greenwoodsoftware.com/less/faq.html) |
| Processos | [procps-ng: ps](https://gitlab.com/procps-ng/procps/-/blob/master/man/ps.1), [top](https://gitlab.com/procps-ng/procps/-/blob/master/man/top.1), [pgrep](https://gitlab.com/procps-ng/procps/-/blob/master/man/pgrep.1) |
| Identificação da distribuição | [os-release](https://www.freedesktop.org/software/systemd/man/latest/os-release.html) |
| Pacotes Debian/Ubuntu | [apt(8), Debian stable](https://manpages.debian.org/stable/apt/apt.8.en.html) |
| DNF4 e DNF5 | [DNF: comandos (fonte)](https://github.com/rpm-software-management/dnf/blob/master/doc/command_ref.rst), [DNF5: check-upgrade (fonte)](https://github.com/rpm-software-management/dnf5/blob/main/doc/commands/check-upgrade.8.rst) |
| Arch Linux | [Manutenção e atualizações completas](https://wiki.archlinux.org/title/System_maintenance), [pacman(8)](https://man.archlinux.org/man/pacman.8.en) |

## Validação e contribuições

Execute `python scripts/validate_docs.py` na raiz com Python 3.10+ e Bash no
`PATH`. O validador usa apenas a biblioteca padrão: verifica cercas, estrutura
básica, destinos e âncoras locais, e passa cada bloco `bash` a `bash -n` pela
entrada padrão. **Não executa os exemplos**, não testa privilégios, resultados
ou compatibilidade em Linux e não consulta links externos. A CI repete essas
verificações. Revise conteúdo e fontes além de obter um resultado verde.

## Publicação no GitHub Pages

A fonte configurada do Pages é a pasta `/docs` da branch `main`.
[docs/index.md](docs/index.md) é a página de entrada e aponta para os capítulos
deste README, que permanece como fonte única do guia. Mantenha essa pasta e seu
índice versionados: removê-los quebra a publicação, mesmo que a CI de Markdown
passe. Consulte a [documentação oficial de fontes do Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Licença

Para relatos de vulnerabilidades, consulte a [política de segurança](SECURITY.md).

O material de autoria deste repositório está sob a [licença MIT](LICENSE),
copyright 2026 inayan60. Manuais, citações e outros materiais de terceiros
continuam sujeitos às suas próprias licenças; os links não os relicenciam.
