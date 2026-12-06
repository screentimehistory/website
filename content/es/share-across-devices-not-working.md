---
title: Compartir entre dispositivos de Tiempo de uso no funciona: soluciones
description: Compartir entre dispositivos necesita la misma cuenta de Apple en todos los dispositivos y la opción activada en cada uno. Cómo comprobarlo y qué hacer si sincroniza lento.
question: ¿Por qué no funciona Compartir entre dispositivos en Tiempo de uso?
updated: 2026-12-01
related: screen-time-on-mac, screen-time-not-updating, screen-time-not-showing-apps, mac-screen-time-history, screen-time-wrong
schema: howto
---
**Comprueba primero dos cosas: la misma cuenta de Apple y la opción activada en cada dispositivo.** Compartir entre dispositivos solo combina dispositivos con sesión iniciada en la misma cuenta de Apple, y Apple indica que la opción se tiene que activar por separado en cada dispositivo que quieras incluir. Si las dos cosas están bien, el problema suele ser de tiempos: el uso se sincroniza a través de iCloud y puede ir con horas de retraso, sobre todo cuando un dispositivo está en reposo, sin conexión o en modo de bajo consumo.

## Configura bien Compartir entre dispositivos

1. En el iPhone, abre **Ajustes** y toca tu nombre en la parte superior. Fíjate en el correo de la cuenta de Apple.
2. En el Mac, abre **Ajustes del Sistema** y haz clic en tu nombre en la parte superior de la barra lateral. Confirma que es la misma cuenta de Apple.
3. En el iPhone, ve a **Ajustes** > **Tiempo de uso** > **Gestionar tiempo de uso** y activa **Compartir entre dispositivos** (en iOS 26 y versiones anteriores: desplázate hacia abajo en **Ajustes** > **Tiempo de uso**).
4. En el Mac, ve a **Ajustes del Sistema** > **Tiempo de uso**, desplázate hacia abajo y activa **Compartir entre dispositivos**.
5. Asegúrate de que **Actividad de apps y sitios web** está activada en los dos dispositivos.
6. Conecta los dos dispositivos a una red wifi, desbloquéalos y déjalos así un rato.
7. En el Mac, abre **Actividad de apps y sitios web** y busca tu iPhone en el menú desplegable **Dispositivo**.

Repite los pasos 3 y 5 en cualquier iPad que quieras incluir.

## Qué suele fallar

### Cuentas de Apple distintas

Es el desajuste más común: el Mac tiene sesión iniciada con una cuenta (una antigua, la del trabajo o la de un familiar) y el iPhone con otra. Tiempo de uso no puede combinarlas. Los dispositivos de un hijo son un caso aparte: le aparecen al padre o a la madre a través de En familia, no de Compartir entre dispositivos.

### La opción solo está activada en un dispositivo

Activarla en el iPhone no la activa en el Mac. La guía de Apple deja claro que cada dispositivo la necesita.

### Retraso de sincronización

No hay un calendario fijo de sincronización. El Mac puede mostrar el uso del iPhone de hace unas horas, o el total de ayer hasta hoy. Si el iPhone aparece en el menú desplegable **Dispositivo** pero con cifras antiguas, dale tiempo antes de cambiar nada. Los dispositivos bloqueados, en reposo o en modo de bajo consumo tienden a sincronizar más tarde; esto último lo cuentan los usuarios, no lo documenta Apple.

### Versiones de software muy distintas

Versiones de iOS y macOS muy diferentes pueden comportarse de forma irregular. Lo más sencillo es actualizar los dos a la versión actual.

### Problemas con iCloud

Si iCloud tiene algún problema en un dispositivo (un aviso para volver a iniciar sesión, unos términos nuevos que aceptar en Ajustes), la sincronización de Tiempo de uso puede quedarse parada con él. Busca avisos debajo de tu nombre en Ajustes y en Ajustes del Sistema.

## Si sigue sin sincronizar

Estas son sugerencias habituales de los foros de la comunidad de Apple, no pasos oficiales de Apple:

- Desactiva **Compartir entre dispositivos** en los dos dispositivos, reinícialos y vuelve a activarlo.
- Cierra sesión en la cuenta de Apple en el Mac y vuelve a iniciarla. Esto puede reiniciar Tiempo de uso en el Mac.
- Como último recurso, desactiva y vuelve a activar la actividad en apps y sitios web. Borra el historial de ese dispositivo, así que haz capturas antes.

Ten en cuenta que los datos sincronizados siguen la ventana de unas cuatro semanas de Apple. Compartir entre dispositivos no es un archivo a largo plazo; consulta [historial de Tiempo de uso en el Mac](/mac-screen-time-history/).

## Dónde ayuda Screen Time History

[Screen Time History](/) depende de Compartir entre dispositivos para incluir tu iPhone: lee el uso del iPhone que se ha sincronizado con el Mac, así que primero necesita que esa sincronización funcione. Cuando funciona, la app conserva cada día sincronizado, con el iPhone y el Mac lado a lado, desde el día en que la instalas, en lugar de perderlos al cabo de unas cuatro semanas.
