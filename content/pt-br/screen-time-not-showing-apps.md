---
title: Tempo de Uso não mostra os apps? Veja como encontrar os que faltam
description: Se o Tempo de Uso mostra o total, mas faltam apps, a lista pode estar cortada, em outro dispositivo ou travada. Veja como encontrar os apps que sumiram.
question: Por que o Tempo de Uso não mostra os apps?
updated: 2026-12-02
related: screen-time-by-app, screen-time-not-adding-up, screen-time-not-updating, screen-time-not-working
schema: howto
---
**Na maioria das vezes, os apps estão lá, mas a forma de exibir a lista acaba escondendo alguns.** O Tempo de Uso só mostra os principais até você tocar em **Mostrar Mais**, pode estar filtrado para um único dispositivo e atribui parte do tempo a sites ou itens do sistema, em vez de ao nome de um app. Se aparece um total, mas a lista de apps está completamente vazia, o relatório costuma estar travado; reiniciar e atualizar o sistema resolve. Se o relatório inteiro estiver em branco, comece por [Tempo de Uso não aparece](/screen-time-not-showing-apps/).

## Encontre os apps que parecem ter sumido

### No iPhone ou iPad

1. Abra **Ajustes > Tempo de Uso** e toque em **Média Diária** (no iOS 26 e anteriores: **Ver Todas as Atividades em Apps e Sites**).
2. Escolha **Dia** ou **Semana** e o dia que você quer consultar.
3. Se tiver mais de um dispositivo, toque em **Dispositivos** no topo e escolha aquele em que o app é usado, ou todos os dispositivos.
4. Role até **Mais Usados** e toque em **Mostrar Mais** até chegar ao fim da lista.
5. Toque em **Mostrar Categorias** para mudar para categorias e, depois, em uma categoria para ver os apps dela. Toque novamente para voltar aos apps.

### No Mac

1. Abra **menu Apple > Ajustes do Sistema > Tempo de Uso** e clique em **Atividade em Apps e Sites**.
2. Escolha o dispositivo no menu pop-up **Dispositivo**, ou **Todos os Dispositivos**.
3. Clique em **Mostrar Apps** (não em **Mostrar Categorias**) e percorra a lista.

## Por que alguns apps não aparecem

### A lista está cortada

Só os apps mais usados aparecem de início. Um app que você usou por poucos minutos pode estar bem mais abaixo na lista.

### Você está vendo outro dispositivo

Se o Mac estiver mostrando o iPhone, ou vice-versa, a lista só contém apps usados no dispositivo selecionado. Os apps usados no iPad não aparecem quando o iPhone está selecionado.

### O tempo foi atribuído a um site ou a uma tela do sistema

Um vídeo assistido no Safari aparece como o site, não como um app. O tempo na Tela de Início e na Tela Bloqueada não é atribuído a nenhum app. É também por isso que [a soma dos tempos dos apps não bate com o total](/screen-time-not-adding-up/).

### O dia ainda não terminou ou os dados não foram sincronizados

No próprio dispositivo, os apps normalmente aparecem em poucos minutos. Os dados de outro dispositivo chegam com a sincronização, que pode levar horas. Veja [Tempo de Uso não sincroniza](/screen-time-not-syncing/).

### O app foi apagado

O uso de um app apagado pode sumir da lista ou aparecer sem o ícone. Isso depende da versão do iOS, e a Apple não documenta esse comportamento.

## O total aparece, mas a lista de apps está vazia

Esse é um erro de relatório mencionado nos fóruns da Apple, muitas vezes após uma atualização. Tente nesta ordem:

1. **Reinicie o dispositivo.**
2. **Atualize** em **Ajustes > Geral > Atualização de Software** (Mac: **Ajustes do Sistema > Geral > Atualização de Software**).
3. **Confira se Atividade em Apps e Sites está ativada** em **Ajustes > Tempo de Uso**.
4. **Desative e reative Sincronizar Entre Dispositivos** se os apps que faltam forem de outro dispositivo.
5. Como último recurso, **desative e reative Atividade em Apps e Sites**. Isso apaga o histórico e os limites do Tempo de Uso daquele dispositivo; leia [Por que meu Tempo de Uso zerou?](/screen-time-reset/) antes.

## Apps que não aparecem ao definir um limite

Ao adicionar um limite de tempo (Limite de Apps no iOS 26 e anteriores), a tela de seleção mostra categorias e os apps instalados naquele dispositivo. Um app instalado apenas em outro aparelho não aparece ali. Instale-o primeiro ou defina o limite no aparelho em que ele está instalado.

## Perguntas frequentes

### Por que aparece "Outros" em vez do nome dos apps?

Parte do uso não fica vinculada a um app identificável. Se "Outros" continua crescendo sem motivo, é um erro conhecido: reinicie e atualize. Veja [O Tempo de Uso está errado?](/screen-time-wrong/).

### Posso ver os apps de uma semana atrás?

Sim, por cerca de quatro semanas. Volte na visualização **Semana** ou **Dia**. Os dias mais antigos são apagados pela Apple.

## Como o Screen Time History pode ajudar

O [Screen Time History](/) lista os apps mais usados em qualquer dia, semana, mês ou ano desde a instalação, tanto no Mac quanto no iPhone quando Sincronizar Entre Dispositivos está ativado, com exportação diária por app. Ele lê os dados da própria Apple; se a Apple não registrou um app, ele também não consegue mostrá-lo.
