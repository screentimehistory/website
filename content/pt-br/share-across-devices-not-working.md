---
title: Sincronizar Entre Dispositivos do Tempo de Uso não funciona? Soluções
description: Sincronizar Entre Dispositivos exige a mesma Conta Apple e a opção ativada em cada aparelho. Veja como conferir os dois e o que fazer quando a sincronia demora.
question: Por que o Sincronizar Entre Dispositivos do Tempo de Uso não funciona?
updated: 2026-12-01
related: screen-time-on-mac, screen-time-not-updating, screen-time-not-showing-apps, mac-screen-time-history, screen-time-wrong
schema: howto
---
**Confira duas coisas primeiro: a mesma Conta Apple e a opção ativada em todos os aparelhos.** Sincronizar Entre Dispositivos só junta aparelhos com sessão iniciada na mesma Conta Apple, e a Apple diz que a opção precisa ser ativada separadamente em cada aparelho que você quer incluir. Se as duas coisas estão certas, o problema geralmente é de tempo: o uso é sincronizado pelo iCloud e pode atrasar horas, principalmente quando um aparelho está em repouso, offline ou no Modo Pouca Energia.

## Configure o Sincronizar Entre Dispositivos do jeito certo

1. No iPhone, abra **Ajustes** e toque no seu nome no topo. Anote o e-mail da Conta Apple.
2. No Mac, abra **Ajustes do Sistema** e clique no seu nome no topo da barra lateral. Confirme que é a mesma Conta Apple.
3. No iPhone, vá em **Ajustes** > **Tempo de Uso** > **Gerenciar Tempo de Uso** e ative **Sincronizar Entre Dispositivos** (no iOS 26 e anteriores: role para baixo em **Ajustes** > **Tempo de Uso**).
4. No Mac, vá em **Ajustes do Sistema** > **Tempo de Uso**, role para baixo e ative **Sincronizar Entre Dispositivos**.
5. Confira se **Atividade em Apps e Sites** está ativada nos dois aparelhos.
6. Conecte os dois aparelhos ao Wi-Fi, desbloqueie e deixe assim por um tempo.
7. No Mac, abra **Atividade em Apps e Sites** e procure o seu iPhone no menu pop-up **Dispositivo**.

Repita os passos 3 e 5 em qualquer iPad que você queira incluir.

## O que costuma dar errado

### Contas Apple diferentes

A divergência mais comum: o Mac está com uma conta (uma antiga, a do trabalho ou a de alguém da família) e o iPhone com outra. O Tempo de Uso não consegue juntar as duas. Os aparelhos de uma criança são outro caso: eles aparecem para o responsável pelo Compartilhamento Familiar, não pelo Sincronizar Entre Dispositivos.

### A opção está ativada em um aparelho só

Ativar no iPhone não ativa no Mac. O manual da Apple deixa claro que cada aparelho precisa da opção ativada.

### Atraso na sincronização

Não existe um horário fixo de sincronização. O Mac pode mostrar o uso do iPhone de mais cedo naquele dia, ou o total de ontem só hoje. Se o iPhone aparece no menu pop-up **Dispositivo** mas com números antigos, espere um pouco antes de mudar qualquer coisa. Aparelhos bloqueados, em repouso ou no Modo Pouca Energia tendem a sincronizar mais tarde; esse último ponto vem de relatos da comunidade, não da documentação da Apple.

### Versões de sistema muito diferentes

Versões muito diferentes do iOS e do macOS podem se comportar de forma inconsistente. Atualizar os dois para as versões atuais é a solução mais simples.

### Problemas no iCloud

Se o próprio iCloud está com problema em um aparelho (um pedido de início de sessão pendente, novos termos para aceitar em Ajustes), a sincronização do Tempo de Uso pode travar junto. Procure alertas abaixo do seu nome em Ajustes e em Ajustes do Sistema.

## Se continuar sem sincronizar

Estas dicas são sugeridas com frequência nos fóruns da comunidade da Apple, e não são passos oficiais da Apple:

- Desative **Sincronizar Entre Dispositivos** nos dois aparelhos, reinicie os dois e ative de novo.
- Finalize a sessão da Conta Apple no Mac e inicie de novo. Isso pode zerar o Tempo de Uso no Mac.
- Em último caso, desative e reative a Atividade em Apps e Sites. Isso apaga o histórico daquele aparelho, então tire prints antes.

Lembre que os dados sincronizados seguem a janela de cerca de quatro semanas da Apple. Sincronizar Entre Dispositivos não é um arquivo de longo prazo; veja [histórico do Tempo de Uso no Mac](/mac-screen-time-history/).

## Onde o Screen Time History ajuda

O [Screen Time History](/) depende do Sincronizar Entre Dispositivos para incluir o seu iPhone: ele lê o uso do iPhone que foi sincronizado com o Mac, então essa sincronização precisa estar funcionando antes. Quando estiver, o app guarda cada dia sincronizado, iPhone e Mac lado a lado, a partir do dia da instalação, em vez de perdê-los depois de cerca de quatro semanas.
