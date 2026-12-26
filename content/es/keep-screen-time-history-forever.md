---
title: Cómo guardar el historial de Tiempo de uso para siempre
description: Apple borra Tiempo de uso tras unas cuatro semanas. Guarda los datos antes con capturas, una hoja de cálculo o una app para Mac que los conserve cada día.
question: ¿Cómo puedo conservar mi historial de Tiempo de uso para siempre?
updated: 2026-12-19
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac
schema: howto
---
**Guárdalo antes de que Apple lo borre.** Tiempo de uso de Apple solo conserva unas cuatro semanas y no hay ningún ajuste para ampliar ese plazo. Así que guardarlo «para siempre» significa copiar los datos a otro sitio al menos cada pocas semanas: con capturas, anotándolos o con una app que los guarde automáticamente. Nada puede guardar los días que ya han desaparecido. Cuanto antes empieces, más largo será tu historial.

## Una rutina semanal sin instalar ninguna app

1. Elige un día fijo, por ejemplo cada lunes, y crea un recordatorio periódico.
2. En el iPhone, abre **Ajustes > Tiempo de uso > Promedio diario** (en iOS 26 y versiones anteriores: **Ver toda la actividad de apps y sitios web**).
3. Toca **Semana** y desliza el gráfico para volver a la semana que acaba de terminar.
4. Haz una captura del gráfico con el total y la media diaria.
5. Baja y haz otra captura de **Más usadas** y, si te interesan, de **Consultas del dispositivo** y **Notificaciones**.
6. Copia el total de la semana y la media diaria en una hoja de cálculo o una nota: una fila por semana.
7. Guarda las capturas en un álbum de Fotos llamado «Tiempo de uso» para no perderlas.

En el Mac, el mismo informe está en **menú Apple > Ajustes del Sistema > Tiempo de uso > Actividad de apps y sitios web**. Elige el dispositivo en el menú desplegable **Dispositivo** para que tus registros sean comparables.

Como Apple conserva unas cuatro semanas, no pasa nada si te saltas un lunes. Si te saltas un mes entero, quedará un hueco permanente.

## Qué opciones tienes

### Capturas de pantalla

Son rápidas y guardan todo lo que aparece en pantalla, pero después cuesta buscar datos o sumarlos. Van bien como respaldo de tus anotaciones.

### Un registro manual

Una hoja de cálculo con la fecha, el total semanal, la media diaria y tus tres apps más usadas. Es fácil sumar los datos por mes y año y hacer gráficos. Solo contiene lo que escribes, así que el detalle por app suele ser limitado.

### Leer la base de datos por tu cuenta (Mac, avanzado)

En el Mac, los datos de Tiempo de uso están en bases de datos del sistema como [knowledgeC.db](/knowledgec-db-screen-time/). Si das acceso total al disco a Terminal, puedes copiarla, consultarla con `sqlite3` y guardar los resultados. Solo contiene esas mismas semanas, así que hay que repetirlo con regularidad. Además, Apple cambia la forma de almacenar los datos entre versiones de macOS sin avisar. [Exportar datos de Tiempo de uso en el Mac](/export-screen-time-data-mac/) explica el proceso.

### Una app que guarde cada día

Una app para Mac con acceso total al disco puede leer los mismos datos de Tiempo de uso y conservar cada día a medida que pasa. Así no dependes de acordarte cada lunes y mantienes el detalle por app.

## Qué puede interrumpir tu historial

- **Desactivar Tiempo de uso.** **Desactivar actividad en apps y sitios web** borra el historial del dispositivo y desactiva los informes, Horario de tiempo de uso y Límites de tiempo (en iOS 26 y versiones anteriores: Tiempo de inactividad y Límites de uso de apps). Al volver a activarlo, el informe empieza vacío. Alguien que conozca tu código de Tiempo de uso, o el organizador de tu grupo familiar, también puede desactivarlo. Guarda primero lo que necesites.
- **Un dispositivo nuevo.** Un iPhone o Mac nuevo suele empezar Tiempo de uso desde cero, incluso después de una restauración.
- **Cambiar de cuenta de Apple.** Cerrar sesión o usar Tiempo de uso con otra cuenta puede reiniciar el informe.
- **Compartir entre dispositivos desactivado.** Sin esta opción, tu Mac no puede ver el uso del iPhone. Por tanto, lo que guardes desde el Mac solo incluirá el Mac.

La sincronización de Tiempo de uso con iCloud no es una copia de seguridad. Comparte el mismo periodo reciente entre dispositivos y borra los días antiguos al mismo ritmo.

## Lo que una copia de seguridad del dispositivo no conserva

Una copia de seguridad del iPhone en iCloud o en un ordenador no permite recuperar informes antiguos de forma fiable, aunque los límites se transfieran a un teléfono nuevo. Time Machine copia los archivos del Mac, pero restaurar las bases de datos protegidas de Tiempo de uso no es un método admitido para volver a abrir informes antiguos. Guarda las semanas visibles antes de borrar un dispositivo, cambiar de cuenta o instalar una actualización importante si ya has tenido problemas antes. Consulta [Tiempo de uso en un iPhone nuevo](/screen-time-new-iphone/).

## Añade un diario y un objetivo medible

Apple no tiene una función para seguir tus propios objetivos. Como punto de partida, guarda dos semanas completas de medias diarias, apps más usadas y consultas del dispositivo, siempre con la misma selección de dispositivos. Elige uno o dos objetivos: menos de 45 minutos diarios en apps de redes sociales, 30 minutos menos que tu media actual o menos de 60 consultas. Son ejemplos, no umbrales de salud.

Copia esta ficha semanal en una nota o un cuaderno:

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

No te compliques. Si estás probando un cambio, añade el total diario y una palabra como «viaje» o «entrega». Revisa cuatro fichas cada mes: ¿ha cambiado la media?, ¿se ha desplazado el tiempo de unas apps a otras?, ¿ha servido el cambio? Si casi nunca cumples el objetivo, rebájalo o cambia de método. No rellenes de memoria las semanas olvidadas; deja huecos cuando Apple ya no tenga los datos. [Entender las estadísticas de Tiempo de uso](/screen-time-stats-explained/) te ayuda a interpretar las cifras; el reto de 30 días ofrece una estructura.

## Si tu historial ya ha desaparecido

Abre **Ajustes > Tiempo de uso > Promedio diario** (en iOS 26 y versiones anteriores: **Ver toda la actividad de apps y sitios web**), o **Ajustes del Sistema > Tiempo de uso > Actividad de apps y sitios web** en el Mac. Elige **Semana** y retrocede por las fechas.

- **Solo faltan semanas antiguas:** es el borrado normal por antigüedad. Si falta todo lo anterior a una fecha, puede que Tiempo de uso se reiniciara ese día.
- **Hoy o esta semana aparece vacío o no se actualiza:** puede ser un problema del informe o de sincronización, no necesariamente datos borrados. Si el iPhone no aparece en el menú **Dispositivo** del Mac, apunta a un problema al compartir datos. Comprueba **Compartir entre dispositivos** en todos ellos y usa la misma cuenta de Apple.
- **El informe quedó en blanco tras una actualización:** algunas personas lo cuentan después de actualizaciones importantes de iOS o macOS, aunque Apple no lo documenta. A menudo vuelve a llenarse a lo largo del día siguiente; los días realmente borrados no vuelven.
- **Los días se han desplazado tras un viaje o un cambio de hora:** el uso puede estar asignado a otro día en vez de haber desaparecido. Activa **Ajustes > General > Fecha y hora > Ajuste automático** para evitar cambios manuales del reloj.

El soporte de Apple no tiene una copia aparte del uso borrado que pueda restaurar. Una copia de seguridad antigua tampoco es una forma fiable de recuperarlo.

## Lo que «para siempre» no puede incluir

No puedes añadir días anteriores al momento en que empezaste a guardar los datos. Si necesitas cifras antiguas, busca capturas en Fotos y Mensajes. Para saber qué se puede recuperar y qué no, consulta [Tiempo de uso de hace meses](/see-screen-time-from-months-ago/).

## Dónde ayuda Screen Time History

[Screen Time History](/) es una app para Mac, compatible con macOS 14 o posterior, que lee los mismos datos de Tiempo de uso y conserva cada día desde que la instalas. También incluye el iPhone si Compartir entre dispositivos está activado. El historial se guarda como copia de seguridad en tu propio iCloud y puedes exportar el tiempo diario por app de todo el periodo. Necesita acceso total al disco y no puede recuperar días borrados antes de la instalación.

![Screen Time History muestra todos los días guardados de octubre y noviembre: 45 días y un total de 246 h 3 min](/assets/shot-all-light.webp "Todos los días guardados en una vista: 45 días hasta ahora, con la media diaria y el total.")
