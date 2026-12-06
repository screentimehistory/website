---
title: Como ver o histórico do Tempo de Uso no Mac
description: No Mac, o histórico do Tempo de Uso fica em Ajustes do Sistema > Tempo de Uso > Atividade em Apps e Sites, no menu de data. Volta só umas quatro semanas.
question: Como ver o histórico do Tempo de Uso no Mac?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Abra Ajustes do Sistema > Tempo de Uso > Atividade em Apps e Sites e volte no tempo com as setas ou o menu pop-up de data.** Você pode ver dias avulsos ou semanas inteiras, só do Mac ou de todos os seus dispositivos. O histórico volta só cerca de quatro semanas: os dias mais antigos são apagados pelo macOS, e não existe ajuste, exportação ou cópia no iCloud que os guarde por mais tempo.

## Ver dias e semanas anteriores no Mac

1. Escolha **menu Apple** > **Ajustes do Sistema** e clique em **Tempo de Uso** na barra lateral.
2. Clique em **Atividade em Apps e Sites**.
3. Use o menu pop-up **Dispositivo** para escolher este Mac, o seu iPhone ou **Todos os Dispositivos**.
4. Use as **setas para a esquerda e para a direita** para andar um dia de cada vez, ou abra o **menu pop-up de data** e escolha uma semana, como **Semana Passada**.
5. Abaixo do gráfico, use o menu pop-up **Mostrar** para alternar entre apps e categorias, e clique num app para ver o tempo dele naquele período.
6. Clique em **Hoje** para voltar ao dia atual.

Para o histórico de ativações e notificações, volte ao painel do Tempo de Uso e abra **Ativações** ou **Notificações**; eles têm controles de data parecidos.

Se o seu iPhone não aparece no menu pop-up **Dispositivo**, ative **Sincronizar Entre Dispositivos** no iPhone e no Mac. Veja [Tempo de Uso no Mac](/screen-time-on-mac/) para a configuração.

## Até quando ele volta, e por quê

A Apple não divulga um número, mas o relatório do Mac guarda mais ou menos as mesmas quatro semanas que o iPhone. Quando um dia fica velho demais, ele some dos Ajustes do Sistema e do banco de dados por trás deles. Não existe visão por mês ou por ano, então perguntas como "quanto usei o Mac em março?" não têm resposta só com o relatório da Apple. Mais detalhes: [até quando o Tempo de Uso guarda o histórico](/see-screen-time-from-months-ago/).

## Onde o histórico fica no disco

Os dados do Tempo de Uso no Mac ficam em bancos de dados do sistema, não num arquivo que você possa abrir. Historicamente, o principal é o `knowledgeC.db` em `~/Library/Application Support/Knowledge/`, com o uso de apps na tabela `ZOBJECT`, em streams como `/app/usage`. Desde o macOS 13, a Apple também registra boa parte disso no Biome (`~/Library/Biome`), cujos formatos não são documentados e mudam entre versões.

Ler esses arquivos exige dar Acesso Total ao Disco ao Terminal ou a outra ferramenta. Se for tentar, copie o arquivo antes e consulte a cópia. Os registros cobrem a mesma janela curta, então isso não revela um histórico mais antigo. Veja [knowledgeC.db e o Tempo de Uso](/knowledgec-db-screen-time/).

## Perguntas comuns

### Dá para exportar o histórico do Tempo de Uso do Mac?

Não pelos Ajustes do Sistema; não há botão de exportar. As opções são capturas de tela, copiar os números à mão, consultar o banco de dados você mesmo ou usar um app que o lê. Veja [exportar dados do Tempo de Uso no Mac](/export-screen-time-data-mac/).

### Por que o Mac mostra menos dias que o iPhone?

Cada dispositivo guarda a própria janela a partir de quando o Tempo de Uso foi ativado nele. Se o Tempo de Uso ou o Sincronizar Entre Dispositivos foi ativado há pouco tempo no Mac, ou se o Mac foi redefinido ou está com outra Conta Apple, ele tem menos para mostrar.

### Um backup do Time Machine guarda o Tempo de Uso antigo?

Um backup do Time Machine pode incluir cópias desses bancos de dados do sistema, mas a Apple não oferece nenhuma forma de restaurar o histórico do Tempo de Uso a partir dele, e trocar bancos de dados do sistema à mão pode causar problemas. Não conte com isso como histórico.

## Onde o Screen Time History ajuda

O [Screen Time History](/) é um app para Mac que lê esses mesmos dados com a sua permissão (Acesso Total ao Disco) e guarda todos os dias a partir da instalação, para você ter visões por mês e por ano, médias diárias, tempo por app e a exportação de todo o seu histórico. Com Sincronizar Entre Dispositivos ativado, o seu iPhone entra também. Ele não consegue restaurar dias que o macOS apagou antes da instalação.
