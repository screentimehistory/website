---
title: Como guardar o histórico do Tempo de Uso para sempre
description: A Apple apaga o Tempo de Uso após cerca de quatro semanas. Salve antes com capturas de tela, uma planilha ou um app para Mac que guarde cada dia.
question: Como conservar meu histórico do Tempo de Uso para sempre?
updated: 2026-12-19
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac
schema: howto
---
**Salve os dados antes que a Apple os apague.** O Tempo de Uso da Apple guarda apenas cerca de quatro semanas, e não existe um ajuste para ampliar esse prazo. Então, guardar o histórico “para sempre” significa copiar os dados para outro lugar pelo menos a cada poucas semanas: com capturas de tela, anotações ou um app que salve tudo automaticamente. Nada consegue salvar dias que já desapareceram. Quanto antes você começar, mais longo será seu histórico.

## Uma rotina semanal sem precisar de outro app

1. Escolha um dia fixo, por exemplo toda segunda-feira, e crie um lembrete recorrente.
2. No iPhone, abra **Ajustes > Tempo de Uso > Média Diária** (no iOS 26 e anteriores: **Ver Todas as Atividades em Apps e Sites**).
3. Toque em **Semana** e deslize o gráfico para voltar à semana que acabou de terminar.
4. Faça uma captura do gráfico com o total e a média diária.
5. Role para baixo e capture **Mais Usados** e, se forem importantes para você, **Ativações** e **Notificações**.
6. Copie o total da semana e a média diária para uma planilha ou nota: uma linha por semana.
7. Coloque as capturas em um álbum do Fotos chamado “Tempo de Uso” para encontrá-las depois.

No Mac, o mesmo relatório fica em **menu Apple > Ajustes do Sistema > Tempo de Uso > Atividade em Apps e Sites**. Escolha o aparelho no menu local **Dispositivo** para manter seus registros consistentes.

Como a Apple guarda aproximadamente quatro semanas, perder uma segunda-feira não é um problema. Ficar um mês inteiro sem registrar deixa uma lacuna permanente.

## As opções, lado a lado

### Capturas de tela

São rápidas e guardam tudo o que aparece na tela, mas é difícil pesquisar ou somar os números depois. Funcionam bem como complemento de um registro.

### Um registro manual

Uma planilha com data, total semanal, média diária e seus três apps mais usados. É fácil somar por mês e ano e criar gráficos. Ela só contém o que você digita, então o detalhamento por app costuma ser limitado.

### Ler a base de dados por conta própria (Mac, avançado)

No Mac, os dados do Tempo de Uso ficam em bases de dados do sistema, como [knowledgeC.db](/knowledgec-db-screen-time/). Com Acesso Total ao Disco para o Terminal, você pode copiar a base, consultá-la com `sqlite3` e salvar os resultados. Ela contém apenas as mesmas poucas semanas, então é preciso repetir o processo regularmente. Além disso, a Apple muda o armazenamento entre versões do macOS sem aviso. [Exportar dados do Tempo de Uso no Mac](/export-screen-time-data-mac/) explica o processo.

### Um app que salva cada dia

Um app para Mac com Acesso Total ao Disco pode ler os mesmos dados do Tempo de Uso e guardar cada dia conforme ele acontece. Isso elimina a necessidade de lembrar toda segunda-feira e mantém os detalhes por app.

## O que pode interromper seu histórico

- **Desativar o Tempo de Uso.** **Desativar Atividade em Apps e Sites** apaga o histórico do dispositivo e desativa os relatórios, Horários do Tempo de Uso e Limites de Tempo (no iOS 26 e anteriores: Repouso e Limites de Apps). Ao ativar de novo, o relatório começa vazio. Alguém que saiba seu código do Tempo de Uso, ou o organizador da família, também pode desativá-lo. Salve antes o que quiser manter.
- **Um aparelho novo.** Um iPhone ou Mac novo geralmente começa o Tempo de Uso do zero, mesmo após uma restauração.
- **Trocar de Conta Apple.** Finalizar a sessão ou usar o Tempo de Uso com outra conta pode zerar o relatório.
- **Sincronizar Entre Dispositivos desativado.** Sem isso, o Mac não consegue ver o uso do iPhone. Qualquer registro feito a partir do Mac vai cobrir apenas o próprio Mac.

A sincronização do Tempo de Uso pelo iCloud não é um backup. Ela compartilha o mesmo período recente entre os aparelhos e apaga os dias antigos no mesmo ritmo.

## O que um backup do aparelho não preserva

Um backup do iPhone no iCloud ou no computador não restaura relatórios antigos de forma confiável, mesmo quando os limites são transferidos para um telefone novo. O Time Machine copia arquivos do Mac, mas restaurar as bases protegidas do Tempo de Uso não é uma forma oficialmente compatível de reabrir relatórios antigos. Salve as semanas ainda visíveis antes de apagar um aparelho, trocar de conta ou instalar uma atualização importante se você já teve problemas antes. Veja [Tempo de Uso em um iPhone novo](/screen-time-new-iphone/).

## Acrescente um diário e uma meta mensurável

A Apple não tem um recurso para acompanhar metas pessoais. Para ter uma referência inicial, salve duas semanas completas de médias diárias, apps mais usados e ativações, sempre com a mesma seleção de dispositivos. Escolha uma ou duas metas, como menos de 45 minutos por dia em apps de redes sociais, 30 minutos abaixo da sua média atual ou menos de 60 ativações. São exemplos, não limites de saúde.

Copie esta ficha semanal para uma nota ou um caderno:

```
Week of: ____
Device(s): iPhone / Mac / All Devices
Daily average: ____   Previous week: ____
Top 3 apps and time: ____
Pickups/day: ____   First app after pickup: ____
Heaviest time of day: ____
What happened this week: ____
Best use of screen time: ____
Time I'd rather have spent differently: ____
One thing to try next week: ____
Goal met: ____
```

Seja breve. Se estiver testando uma mudança, acrescente o total diário e uma palavra como “viagem” ou “prazo”. Revise quatro fichas por mês: a média mudou? O tempo passou de um app para outro? A mudança ajudou? Se quase nunca consegue atingir a meta, reduza-a ou tente outro método. Não preencha semanas esquecidas de memória; deixe as lacunas quando a Apple já não tiver os dados. [Entenda as estatísticas do Tempo de Uso](/screen-time-stats-explained/) ajuda a interpretar os números; o desafio de 30 dias oferece uma estrutura.

## Se seu histórico já desapareceu

Abra **Ajustes > Tempo de Uso > Média Diária** (no iOS 26 e anteriores: **Ver Todas as Atividades em Apps e Sites**) ou **Ajustes do Sistema > Tempo de Uso > Atividade em Apps e Sites** no Mac. Escolha **Semana** e volte pelas datas.

- **Só faltam semanas antigas:** é a exclusão normal por tempo de retenção. Se tudo antes de uma data desapareceu, o Tempo de Uso pode ter sido zerado naquele dia.
- **Hoje ou esta semana está vazio ou não atualiza:** pode ser um problema no relatório ou na sincronização, não necessariamente dados apagados. No Mac, a ausência do iPhone no menu **Dispositivo** aponta para um problema no compartilhamento. Confira **Sincronizar Entre Dispositivos** em todos os aparelhos e use a mesma Conta Apple.
- **O relatório ficou vazio depois de uma atualização:** algumas pessoas relatam isso após grandes atualizações do iOS ou do macOS, embora a Apple não documente o problema. Ele costuma voltar a ser preenchido ao longo do dia seguinte; os dias realmente apagados não voltam.
- **Os dias ficaram deslocados depois de uma viagem ou mudança de horário:** o uso pode estar associado a outro dia, em vez de ter sumido. Ative **Ajustes > Geral > Data e Hora > Automaticamente** para evitar mudanças manuais no relógio.

O Suporte da Apple não tem uma cópia separada do uso apagado para restaurar. Um backup antigo também não é uma forma confiável de recuperá-lo.

## O que “para sempre” não pode incluir

Não dá para acrescentar dias anteriores ao início dos seus registros. Se precisar de números mais antigos, procure capturas no Fotos e no Mensagens. Para entender o que pode ou não ser recuperado, veja [Tempo de Uso de meses atrás](/see-screen-time-from-months-ago/).

## Onde o Screen Time History ajuda

O [Screen Time History](/) é um app para Mac, compatível com macOS 14 ou posterior, que lê os mesmos dados do Tempo de Uso e guarda cada dia a partir da instalação, incluindo o iPhone quando Sincronizar Entre Dispositivos está ativado. O histórico tem backup no seu próprio iCloud, e você pode exportar o tempo diário por app de todo o período. Ele precisa de Acesso Total ao Disco e não consegue recuperar dias apagados antes da instalação.

![Screen Time History mostrando todos os dias salvos de outubro e novembro: 45 dias e um total de 246 h 3 min](/assets/shot-all-light.webp "Todos os dias salvos em uma só visualização: 45 dias até agora, com a média diária e o total.")
