---
title: Como guardar o histórico do Tempo de Uso para sempre
description: O Tempo de Uso apaga os dias após umas quatro semanas. Para guardar para sempre, salve cada semana antes: com print, anotações ou um app que salva todo dia.
question: Como guardar meu histórico do Tempo de Uso para sempre?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Salve antes que a Apple apague.** O Tempo de Uso da Apple guarda só umas quatro semanas, e não há ajuste que faça ele guardar mais. Então "para sempre" significa copiar os dados para outro lugar pelo menos uma vez a cada poucas semanas: com captura de tela, anotando ou com um app que guarda tudo automaticamente. Nada consegue salvar dias que já se foram, por isso quanto antes você começar, maior será o seu histórico.

## Uma rotina semanal que funciona sem nenhum app

1. Escolha um dia fixo, por exemplo toda segunda-feira, e crie um lembrete que se repete.
2. No iPhone, abra **Ajustes > Tempo de Uso > Média Diária** (no iOS 26 e anteriores: **Ver Todas as Atividades em Apps e Sites**).
3. Toque em **Semana** e volte até a semana que acabou de terminar.
4. Faça uma captura de tela do gráfico com o total e a média diária.
5. Role para baixo e capture **Mais Usados** e, se fizer diferença para você, **Ativações** e **Notificações**.
6. Copie o total e a média diária da semana para uma planilha ou nota: uma linha por semana.
7. Mova as capturas para um álbum do app Fotos chamado "Tempo de Uso" para não se perderem.

No Mac, o mesmo relatório fica em **menu Apple > Ajustes do Sistema > Tempo de Uso > Atividade em Apps e Sites**. Escolha o dispositivo no menu pop-up **Dispositivo** para manter o seu registro consistente.

Como a Apple guarda mais ou menos quatro semanas, esquecer uma segunda-feira não tem problema. Pular um mês inteiro deixa um buraco permanente.

## Suas opções, comparadas

### Capturas de tela

Rápidas e completas para o que aparece na tela, mas difíceis de pesquisar ou somar depois. Boas como reserva de um registro.

### Um registro manual

Uma planilha com data, total semanal, média diária e seus três apps mais usados. Fácil de somar por mês e por ano e de transformar em gráfico. Só contém o que você digitar, então o detalhe por app costuma ser limitado.

### Ler o banco de dados você mesmo (Mac, avançado)

No Mac, os dados do Tempo de Uso ficam em bancos de dados do sistema, como o [knowledgeC.db](/knowledgec-db-screen-time/). Com Acesso Total ao Disco para o Terminal, você pode copiá-lo, consultá-lo com `sqlite3` e salvar os resultados. Ele contém só as mesmas poucas semanas, então é preciso repetir regularmente, e a Apple muda o armazenamento entre versões do macOS sem aviso. [Exportar o Tempo de Uso para CSV](/screen-time-csv-export/) mostra o passo a passo.

### Um app que salva todos os dias

Um app para Mac com Acesso Total ao Disco consegue ler os mesmos dados do Tempo de Uso e guardar cada dia conforme ele acontece. Isso acaba com o problema de "lembrar toda segunda-feira" e mantém o detalhe por app.

## O que pode quebrar o seu histórico

- **Desativar o Tempo de Uso.** **Desativar Atividade em Apps e Sites** apaga o histórico daquele dispositivo. Salve o que precisar antes.
- **Um aparelho novo.** Um iPhone ou Mac novo geralmente começa o Tempo de Uso do zero, mesmo depois de uma restauração.
- **Trocar de Conta Apple.** Finalizar a sessão, ou usar o Tempo de Uso com outra conta, pode zerar o relatório.
- **Sincronizar Entre Dispositivos desativado.** Sem ele, o Mac não enxerga o uso do iPhone, então qualquer salvamento feito pelo Mac cobre só o Mac.

A sincronização do Tempo de Uso pelo iCloud não é um backup. Ela compartilha a mesma janela recente entre os dispositivos e apaga os dias antigos no mesmo ritmo.

## O que "para sempre" não pode incluir

Não dá para acrescentar dias de antes de você começar a salvar. Se precisar de números mais antigos, procure capturas de tela antigas no Fotos e no Mensagens. Para saber o que pode e o que não pode ser recuperado, veja [Tempo de Uso de meses atrás](/see-screen-time-from-months-ago/).

## Onde o Screen Time History ajuda

O [Screen Time History](/) é um app para Mac (macOS 14 ou posterior) que lê os mesmos dados do Tempo de Uso e guarda todos os dias a partir da instalação, incluindo o seu iPhone quando Sincronizar Entre Dispositivos está ativado. O histórico fica com backup no seu próprio iCloud, e você pode exportar o tempo diário por app de todo o período. Ele precisa de Acesso Total ao Disco e não consegue recuperar dias apagados antes da instalação.
