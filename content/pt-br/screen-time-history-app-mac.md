---
title: "Screen Time History para Mac: o que faz e como configurar"
description: O Screen Time History é um app para Mac que guarda o seu Tempo de Uso além das quatro semanas da Apple, com o iPhone via Sincronizar Entre Dispositivos.
question: Existe um app para Mac que guarde o histórico do Tempo de Uso?
updated: 2026-12-01
related: keep-screen-time-history-forever, screen-time-history-vs-apple-screen-time, mac-screen-time-history, share-across-devices-not-working, export-screen-time-data-mac
schema: howto
faq: true
---
**Sim: o Screen Time History é um app para Mac que salva o seu Tempo de Uso todos os dias, para que ele não se perca depois do limite de mais ou menos quatro semanas da Apple.** Ele lê os mesmos dados do Tempo de Uso que o seu Mac já registra e, com Sincronizar Entre Dispositivos ativado, inclui também o seu iPhone. Precisa do macOS 14 ou posterior e de Acesso Total ao Disco. Ele guarda o histórico a partir do dia em que você o instala; não consegue trazer de volta dias que a Apple já apagou.

## Como configurar

1. Baixe o app na [página de download](/) e abra o DMG.
2. Arraste o **Screen Time History** para a pasta **Aplicativos** e abra-o a partir dela.
3. Abra **menu Apple** > **Ajustes do Sistema** > **Privacidade e Segurança** > **Acesso Total ao Disco**.
4. Ative a chave ao lado de **Screen Time History**. Se ele não estiver na lista, clique no botão de adicionar (+) e escolha-o em Aplicativos. Abra o app de novo se ele pedir.
5. No iPhone, abra **Ajustes** > **Tempo de Uso** > **Gerenciar Tempo de Uso** e ative **Sincronizar Entre Dispositivos** (no iOS 26 e anteriores, a opção fica direto em **Ajustes** > **Tempo de Uso**).
6. No Mac, abra **Ajustes do Sistema** > **Tempo de Uso** e ative **Sincronizar Entre Dispositivos** também. Os dois aparelhos precisam usar a mesma Conta Apple.

O app é notarizado pela Apple e se atualiza sozinho. Se os dados do iPhone não aparecerem na hora, dê um tempo para o iCloud sincronizar ou veja [Sincronizar Entre Dispositivos não funciona](/share-across-devices-not-working/).

## O que ele mostra

- **Totais e médias diárias** de qualquer dia, semana, mês ou ano, com a variação em relação ao período anterior.
- **Categorias** e **apps mais usados** por dia ou por período.
- **Um mapa de calor por horário do dia**, com totais de madrugada, manhã, tarde e noite.
- **Ativações** e o **primeiro app usado após cada ativação**.
- **iPhone e Mac lado a lado**, para você ver de qual aparelho veio o tempo.
- **Exportação** do tempo diário por app de todo o histórico salvo.

## Por que ele precisa de Acesso Total ao Disco

O macOS guarda o Tempo de Uso em bancos de dados protegidos do sistema. O Acesso Total ao Disco é a única forma que o macOS oferece para um app lê-los. O app usa esse acesso para ler os dados do Tempo de Uso; ele não precisa de conta.

## Privacidade

Não há conta nem analytics. O histórico salvo tem backup no seu próprio iCloud, na pasta do app, e nada é enviado ao desenvolvedor.

## Limites, sendo honesto

- **O histórico começa no dia da instalação.** Dias que a Apple apagou antes de você instalar não podem ser recuperados, nem por este app nem por ninguém. Quanto antes instalar, mais você guarda.
- **Precisa de um Mac.** Ele roda num Mac com macOS 14 ou posterior.
- **Os dados do iPhone dependem da sincronização da Apple.** Sem Sincronizar Entre Dispositivos nos dois aparelhos e sem a mesma Conta Apple, só o uso do Mac entra. Atrasos na sincronização do sistema da Apple também atrasam os dados do iPhone no app.
- **Ele mostra o que a Apple registra.** Se o Tempo de Uso contar algo errado, o app mostra o mesmo número. Veja [por que o Tempo de Uso pode estar errado](/screen-time-wrong/).
- **Ele não bloqueia apps.** Não há Limites de Tempo nem Horários do Tempo de Uso (Repouso e Limites de Apps no iOS 26 e anteriores) nem controle parental. Continue usando o Tempo de Uso da Apple para isso; este app funciona ao lado dele. Para uma comparação lado a lado, veja [Screen Time History x Tempo de Uso da Apple](/screen-time-history-vs-apple-screen-time/).

## Perguntas frequentes

### Funciona sem Mac?

Não. Ele roda no Mac e lê os dados do Tempo de Uso de lá. Os dados do seu iPhone chegam até ele por Sincronizar Entre Dispositivos.

### Ele muda os meus ajustes do Tempo de Uso?

Não. Ele lê os dados do Tempo de Uso; não bloqueia nem limita apps e não substitui os controles da Apple. O Tempo de Uso da Apple continua funcionando como antes.

### O que acontece se eu reinstalar o macOS ou trocar de Mac?

O histórico salvo tem backup no seu próprio iCloud, na pasta do app, então ele não fica guardado só no disco de um Mac.

## Onde o Screen Time History ajuda

Esta página é sobre o próprio [Screen Time History](/). Resumindo: instale o quanto antes, ative Sincronizar Entre Dispositivos no iPhone e no Mac e, a partir daí, cada dia de Tempo de Uso fica guardado para vistas por mês e ano, comparações e exportação, sem depender da janela de quatro semanas da Apple.
