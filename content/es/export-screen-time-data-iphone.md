---
title: Cómo exportar los datos de Tiempo de uso del iPhone
description: El iPhone no permite exportar Tiempo de uso. Puedes hacer capturas o anotar el informe a mano, o sincronizarlo con un Mac mediante Compartir entre dispositivos.
question: ¿Cómo exporto los datos de Tiempo de uso de mi iPhone?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**En el iPhone no hay opción para exportar.** Tiempo de uso en iOS no tiene botón para exportar, compartir ni descargar, y las apps no pueden leer sus datos en bruto en el teléfono. Tienes dos caminos prácticos: copiar el informe a mano (capturas de pantalla o un registro) o activar **Compartir entre dispositivos** para que el uso del iPhone se sincronice con un Mac, y sacar los datos desde el Mac. En ambos casos solo obtienes más o menos las últimas cuatro semanas, porque es todo lo que guarda Apple.

## Opción 1: copiar el informe a mano

1. Abre **Ajustes > Tiempo de uso** y toca **Promedio diario** (en iOS 26 y versiones anteriores: **Ver toda la actividad (apps/sitios web)**).
2. Toca **Semana** (o **Día** para días sueltos).
3. Haz una captura de la gráfica con el total y el promedio diario.
4. Desplázate y haz capturas de **Más usadas**, **Consultas del dispositivo**, la lista de apps usadas primero tras cada consulta y **Notificaciones**, según lo que necesites. Antes, toca **Mostrar más** debajo de Más usadas para ver la lista completa de apps.
5. Desliza hacia semanas anteriores y repite con cada semana que quieras.
6. Si necesitas las cifras en una hoja de cálculo, cópialas a partir de las capturas. Texto en vivo te permite seleccionar y copiar el texto de una captura, lo que agiliza bastante el trabajo.

Funciona en cualquier iPhone, no necesitas ordenador y puedes compartir las capturas directamente desde Fotos. Eso sí, es lento si quieres el detalle por app de muchos días.

## Opción 2: sincronizar con un Mac y exportar desde allí

Si tienes un Mac con la misma cuenta de Apple, el Tiempo de uso de tu iPhone puede aparecer en él:

1. En el iPhone, abre **Ajustes > Tiempo de uso > Gestionar tiempo de uso** y activa **Compartir entre dispositivos** (en iOS 26 y versiones anteriores está directamente en **Ajustes > Tiempo de uso**).
2. En el Mac, abre **menú Apple > Ajustes del Sistema > Tiempo de uso** y activa **Compartir entre dispositivos** en la parte inferior del panel.
3. Deja que pase un rato para que se sincronice y luego, en el Mac, abre **Actividad de apps y sitios web** y elige tu iPhone en el menú desplegable **Dispositivo**.

Cuando los datos del iPhone ya están en el Mac, tienes más opciones: leerlos de la base de datos del sistema con `sqlite3` o usar una app para Mac que lea los datos de Tiempo de uso. Consulta [exportar datos de Tiempo de uso en el Mac](/export-screen-time-data-mac/) y el paso a paso de [exportar Tiempo de uso a CSV](/screen-time-csv-export/).

Si el iPhone nunca aparece en el menú de dispositivos, consulta [Compartir entre dispositivos no funciona](/share-across-devices-not-working/).

## Lo que no funciona

- **Copias de seguridad del iPhone.** Una copia de seguridad en el Finder o en iCloud no es una exportación legible de Tiempo de uso, y restaurarla no recupera informes antiguos.
- **Apps de la App Store.** Las API de Tiempo de uso de Apple permiten a las apps poner límites y mostrar parte del uso dentro de sus propias pantallas, pero no les entregan el historial de uso en bruto para exportarlo.

## Preguntas frecuentes

### ¿Puedo exportar Tiempo de uso a un archivo CSV desde el iPhone?

No. Tiempo de uso en iOS no exporta a CSV ni a ningún otro formato de archivo. Lo más parecido que puedes hacer en el teléfono es pasar las cifras a una hoja de cálculo a partir de capturas.

### ¿Hasta qué fecha puedo exportar?

Solo hasta donde Tiempo de uso todavía muestra datos, es decir, unas cuatro semanas. Los días más antiguos se borran y ningún método puede exportarlos.

### ¿Necesito un Mac?

Solo para la opción 2. Las capturas y el registro manual funcionan solo con el iPhone.

### ¿Se sincronizan con mi Mac los datos del iPhone de mi hijo?

No de forma fiable. Compartir entre dispositivos sincroniza los dispositivos que usan la misma cuenta de Apple, y un niño usa la suya propia. En familia te permite ver el informe de un menor, pero para conservar sus cifras lo más fiable es hacer capturas de ese informe.

## Dónde ayuda Screen Time History

[Screen Time History](/) es una app para Mac, así que sigue la opción 2: con Compartir entre dispositivos activado, lee los datos de Tiempo de uso del iPhone que se sincronizan con el Mac, conserva cada día desde la instalación y puede exportar el tiempo diario por app de todo el historial. No puede exportar los días que Apple borró antes de instalarla.
