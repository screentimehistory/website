---
title: Cómo guardar tu historial de Tiempo de uso para siempre
description: Tiempo de uso borra los días al cabo de unas cuatro semanas. Para guardarlo para siempre, copia cada semana antes: una captura, un registro o una app que lo guarde.
question: ¿Cómo guardo mi historial de Tiempo de uso para siempre?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Guárdalo antes de que Apple lo borre.** Tiempo de uso de Apple solo conserva unas cuatro semanas y no hay ningún ajuste para que guarde más. Así que "para siempre" significa copiar los datos a otro sitio al menos una vez cada pocas semanas: con capturas, apuntándolos o con una app que los guarde automáticamente. Nada puede salvar los días que ya han desaparecido, así que cuanto antes empieces, más largo será tu historial.

## Una rutina semanal que funciona sin ninguna app

1. Elige un día fijo, por ejemplo todos los lunes, y pon un recordatorio que se repita.
2. En el iPhone, abre **Ajustes > Tiempo de uso > Promedio diario** (en iOS 26 y versiones anteriores: **Ver toda la actividad (apps/sitios web)**).
3. Toca **Semana** y desliza hacia atrás hasta la semana que acaba de terminar.
4. Haz una captura de la gráfica con el total y el promedio diario.
5. Desplázate hacia abajo y haz captura de **Más usadas** y, si te interesan, de **Consultas del dispositivo** y **Notificaciones**.
6. Copia el total de la semana y el promedio diario en una hoja de cálculo o una nota: una fila por semana.
7. Mueve las capturas a un álbum de Fotos llamado "Tiempo de uso" para que no se pierdan.

En un Mac, el mismo informe está en **menú Apple > Ajustes del Sistema > Tiempo de uso > Actividad de apps y sitios web**. Elige el dispositivo en el menú desplegable **Dispositivo** para que tu registro sea coherente.

Como Apple guarda unas cuatro semanas, no pasa nada si se te olvida un lunes. Si se te olvida un mes entero, queda un hueco para siempre.

## Tus opciones, comparadas

### Capturas de pantalla

Rápidas y completas para lo que aparece en pantalla, pero difíciles de buscar o de sumar después. Están bien como respaldo de un registro.

### Un registro manual

Una hoja de cálculo con la fecha, el total semanal, el promedio diario y tus tres apps principales. Es fácil sumar por meses y años y hacer gráficas. Solo contiene lo que escribes, así que el detalle por app suele ser limitado.

### Leer la base de datos tú mismo (Mac, avanzado)

En un Mac, los datos de Tiempo de uso están en bases de datos del sistema como [knowledgeC.db](/knowledgec-db-screen-time/). Si das acceso total al disco a Terminal, puedes copiarla, consultarla con `sqlite3` y guardar los resultados. Solo contiene las mismas pocas semanas, así que tienes que repetirlo con regularidad, y Apple cambia el almacenamiento entre versiones de macOS sin avisar. [Exportar Tiempo de uso a CSV](/screen-time-csv-export/) explica cómo hacerlo.

### Una app que guarde cada día

Una app para Mac con acceso total al disco puede leer los mismos datos de Tiempo de uso y guardar cada día según pasa. Así te olvidas de "acordarte todos los lunes" y conservas el detalle por app.

## Lo que puede romper tu historial

- **Desactivar Tiempo de uso.** **Desactivar actividad en apps y sitios web** borra el historial de ese dispositivo. Guarda antes lo que necesites.
- **Un dispositivo nuevo.** Un iPhone o un Mac nuevo suele empezar Tiempo de uso desde cero, incluso después de restaurar una copia.
- **Cambiar de cuenta de Apple.** Cerrar sesión, o usar Tiempo de uso con otra cuenta, puede reiniciar el informe.
- **Compartir entre dispositivos desactivado.** Sin esta opción, el Mac no ve el uso del iPhone, así que lo que guardes desde el Mac solo cubrirá el Mac.

La sincronización de Tiempo de uso con iCloud no es una copia de seguridad. Comparte la misma ventana reciente entre dispositivos y borra los días antiguos al mismo ritmo.

## Lo que "para siempre" no puede incluir

No puedes añadir días de antes de empezar a guardar. Si necesitas cifras más antiguas, busca capturas viejas en Fotos y en Mensajes. Para saber qué se puede recuperar y qué no, consulta [Tiempo de uso de hace meses](/see-screen-time-from-months-ago/).

## Dónde ayuda Screen Time History

[Screen Time History](/) es una app para Mac (macOS 14 o posterior) que lee los mismos datos de Tiempo de uso y conserva cada día desde que la instalas, incluido tu iPhone si Compartir entre dispositivos está activado. El historial se guarda como copia de seguridad en tu propio iCloud y puedes exportar el tiempo diario por app de todo el periodo. Necesita acceso total al disco y no puede recuperar días borrados antes de la instalación.
