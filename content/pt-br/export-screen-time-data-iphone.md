---
title: Como exportar os dados do Tempo de Uso do iPhone
description: O iPhone não exporta o Tempo de Uso. Tire prints ou anote o relatório à mão, ou sincronize com um Mac via Sincronizar Entre Dispositivos e salve de lá.
question: Como exportar os dados do Tempo de Uso do iPhone?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**Não existe opção de exportar no iPhone.** O Tempo de Uso do iOS não tem botão de exportar, compartilhar nem baixar, e os apps não conseguem ler os dados brutos dele no celular. Na prática você tem dois caminhos: copiar o relatório à mão (capturas de tela ou anotações) ou ativar **Sincronizar Entre Dispositivos** para que o uso do iPhone vá para um Mac, e tirar os dados de lá. Em qualquer caso, você só consegue as últimas quatro semanas, mais ou menos, porque é só isso que a Apple guarda.

## Caminho 1: copiar o relatório à mão

1. Abra **Ajustes > Tempo de Uso** e toque em **Média Diária** (no iOS 26 e anteriores: **Ver Todas as Atividades em Apps e Sites**).
2. Toque em **Semana** (ou em **Dia** para dias específicos).
3. Faça uma captura de tela do gráfico com o total e a média diária.
4. Role a tela e capture **Mais Usados**, **Ativações**, **Primeiro Uso Após Ativação** e **Notificações**, conforme precisar. Antes, toque em **Mostrar Mais** abaixo de Mais Usados para ver a lista completa de apps.
5. Volte para as semanas anteriores e repita para cada semana que quiser.
6. Se precisar dos números numa planilha, digite-os a partir das capturas. O Texto ao Vivo permite selecionar e copiar o texto de uma captura de tela, o que agiliza bastante.

Funciona em qualquer iPhone, não precisa de computador, e você pode compartilhar as capturas direto do app Fotos. Fica lento se você quiser detalhes por app de muitos dias.

## Caminho 2: sincronizar com um Mac e exportar de lá

Se você tem um Mac com a mesma Conta Apple, o Tempo de Uso do iPhone pode aparecer nele:

1. No iPhone, abra **Ajustes > Tempo de Uso > Gerenciar Tempo de Uso** e ative **Sincronizar Entre Dispositivos** (no iOS 26 e anteriores, a opção fica direto em **Ajustes > Tempo de Uso**).
2. No Mac, abra **menu Apple > Ajustes do Sistema > Tempo de Uso** e ative **Sincronizar Entre Dispositivos** na parte de baixo do painel.
3. Espere um pouco para sincronizar e, no Mac, abra **Atividade em Apps e Sites** e escolha o seu iPhone no menu pop-up **Dispositivo**.

Com os dados do iPhone no Mac, você tem mais opções: ler o banco de dados do sistema com `sqlite3` ou usar um app para Mac que lê os dados do Tempo de Uso. Veja [exportar dados do Tempo de Uso no Mac](/export-screen-time-data-mac/) e o passo a passo de [exportar o Tempo de Uso para CSV](/screen-time-csv-export/).

Se o iPhone nunca aparece no menu de dispositivos, veja [Sincronizar Entre Dispositivos não funciona](/share-across-devices-not-working/).

## O que não funciona

- **Backups do iPhone.** Um backup pelo Finder ou pelo iCloud não é uma exportação legível do Tempo de Uso, e restaurar um backup não traz de volta relatórios antigos.
- **Apps da App Store.** As APIs do Tempo de Uso da Apple permitem que apps definam limites e mostrem parte do uso nas próprias telas, mas não entregam o histórico bruto de uso ao app para exportação.

## Perguntas comuns

### Dá para exportar o Tempo de Uso do iPhone para um arquivo CSV?

Não. O Tempo de Uso do iOS não exporta CSV nem nenhum outro tipo de arquivo. O mais perto que dá para chegar no celular é digitar os números numa planilha a partir das capturas de tela.

### Até quando dá para exportar?

Só até onde o Tempo de Uso ainda mostra, ou seja, cerca de quatro semanas. Os dias mais antigos são apagados e nenhum método consegue exportá-los.

### Preciso de um Mac?

Só para o caminho 2. Capturas de tela e anotações manuais funcionam só com o iPhone.

### Os dados do iPhone do meu filho vão sincronizar com o meu Mac?

Não de forma confiável. O Sincronizar Entre Dispositivos sincroniza aparelhos com a mesma Conta Apple, e a criança usa a própria conta. O Compartilhamento Familiar permite ver o relatório da criança, mas, para guardar os números dela, capturas de tela desse relatório são o caminho confiável.

## Onde o Screen Time History ajuda

O [Screen Time History](/) é um app para Mac, então segue o caminho 2: com Sincronizar Entre Dispositivos ativado, ele lê os dados do Tempo de Uso do iPhone que chegam ao Mac, guarda todos os dias a partir da instalação e pode exportar o tempo diário por app de todo o histórico. Ele não consegue exportar dias que a Apple apagou antes da instalação.
