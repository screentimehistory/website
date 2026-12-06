---
title: knowledgeC.db e o Tempo de Uso no Mac, explicado
description: O knowledgeC.db é o banco SQLite do macOS que registra o uso de apps por trás do Tempo de Uso. Onde fica, como ler com segurança e por que só tem semanas.
question: O que é o knowledgeC.db e como ler dados do Tempo de Uso nele?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**O knowledgeC.db é um banco de dados SQLite em que o macOS registra atividades como qual app estava em uso e quando.** A cópia de cada usuário fica em `~/Library/Application Support/Knowledge/knowledgeC.db` e é uma das fontes por trás do Tempo de Uso. Você pode lê-lo com a ferramenta nativa `sqlite3` depois de dar Acesso Total ao Disco ao Terminal, de preferência numa cópia. Ele não é documentado, cobre só mais ou menos as mesmas quatro semanas do relatório do Tempo de Uso e, nas versões recentes do macOS, boa parte dos dados de uso passou para um armazenamento mais novo chamado Biome.

## Onde fica e o que tem dentro

O arquivo fica na Biblioteca do seu usuário, ao lado de arquivos auxiliares terminados em `-wal` e `-shm`, que guardam as gravações recentes. A tabela principal é a `ZOBJECT`. Cada linha é um evento com hora de início e de fim e um nome de "stream" que diz que tipo de evento é. Os que importam para o Tempo de Uso:

- `/app/usage`: qual app estava em primeiro plano, com `ZVALUESTRING` guardando o identificador de pacote (bundle identifier), por exemplo `com.apple.Safari`.
- `/app/webUsage`: tempo em sites registrado para navegadores.

`ZSTARTDATE` e `ZENDDATE` estão em tempo absoluto do Mac: segundos desde 1º de janeiro de 2001. Some 978307200 para chegar ao tempo Unix. A coluna `ZSOURCE` aponta para a tabela `ZSOURCE`, que inclui um identificador do dispositivo, então dá para distinguir as linhas sincronizadas de outros aparelhos.

Também existe uma cópia para todo o sistema em `/private/var/db/CoreDuet/Knowledge/`, protegida de forma mais rígida. Para o seu próprio uso, a que interessa é a da sua Biblioteca.

## Como ler com segurança

1. Abra **menu Apple > Ajustes do Sistema > Privacidade e Segurança > Acesso Total ao Disco** e ative para o **Terminal**. Encerre e abra o Terminal de novo.
2. Copie o banco de dados e os arquivos auxiliares para uma pasta sua: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Abra a cópia: `sqlite3 ~/kc/knowledgeC.db`
4. Liste os streams que o seu Mac registra: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Confira o intervalo de datas: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Digite `.quit` quando terminar e desative o Acesso Total ao Disco do Terminal se não precisar mais.

Por que copiar antes: o arquivo original está em uso pelo sistema. Ler uma cópia não interfere nele, e você não corre o risco de alterar nada sem querer. Copie também o arquivo `-wal`, senão os registros mais recentes podem ficar de fora.

Para uma consulta pronta, por app e por dia, que gera um arquivo de planilha, veja [exportar o Tempo de Uso para CSV](/screen-time-csv-export/).

## Limites para ter em mente

- **A mesma janela curta.** Os registros são limpos mais ou menos no mesmo ritmo do Tempo de Uso, cerca de quatro semanas. O banco de dados não é um arquivo oculto de longo prazo, e dias apagados não podem ser recuperados dele.
- **Biome.** Desde o macOS 13 e o iOS 16, a Apple registra boa parte dos dados de uso no Biome, em `~/Library/Biome`, num formato não documentado. Dependendo da sua versão, o `knowledgeC.db` pode ter menos do que o relatório do Tempo de Uso mostra, ou alguns streams podem estar vazios.
- **Não documentado e em mudança.** A Apple pode mudar nomes de tabelas e streams em qualquer atualização. Uma consulta que funciona hoje pode não retornar nada depois de uma atualização.
- **Os totais nem sempre batem.** O Tempo de Uso aplica regras próprias a sessões sobrepostas e muito curtas, então as suas somas podem ser diferentes do relatório da Apple.
- **Dados do iPhone.** O uso do iPhone só chega ao Mac quando Sincronizar Entre Dispositivos está ativado, e onde ele fica armazenado depende da versão do macOS.

## Perguntas comuns

### Dá para abrir o knowledgeC.db sem Acesso Total ao Disco?

Não. O macOS protege a pasta Knowledge, então o Terminal (ou qualquer app) recebe "Operation not permitted" até ter Acesso Total ao Disco. É a única forma de o macOS permitir a leitura dos dados do Tempo de Uso.

### O knowledgeC.db tem dados do Tempo de Uso mais antigos que os Ajustes do Sistema?

Na prática, não. Ele é limpo mais ou menos no mesmo ritmo, então você normalmente vai ver algumas semanas, não meses.

### Existe um knowledgeC.db no iPhone?

O iOS tem bancos de dados parecidos, mas eles não ficam acessíveis num iPhone comum. Nem apps nem usuários conseguem abri-los, então o Mac é o lugar prático para ler esses dados.

### Posso apagar ou editar o arquivo?

Não faça isso. Editar bancos de dados do sistema pode quebrar o Tempo de Uso ou outros recursos, e não há nada a ganhar. Trabalhe só em cópias.

## Onde o Screen Time History ajuda

O [Screen Time History](/) é um app para Mac que lê os dados do Tempo de Uso com Acesso Total ao Disco, então você não precisa escrever consultas nem acompanhar mudanças de formato. Ele guarda todos os dias a partir da instalação, incluindo o iPhone quando Sincronizar Entre Dispositivos está ativado, e não consegue trazer de volta dias que o sistema já removeu.
