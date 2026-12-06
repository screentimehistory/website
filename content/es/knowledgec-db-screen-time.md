---
title: knowledgeC.db y Tiempo de uso en el Mac, explicado
description: knowledgeC.db es una base de datos SQLite de macOS que registra el uso de apps detrás de Tiempo de uso. Dónde está, cómo leerla con seguridad y por qué solo guarda unas semanas.
question: ¿Qué es knowledgeC.db y cómo leo los datos de Tiempo de uso desde ella?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db es una base de datos SQLite en la que macOS registra actividad, por ejemplo qué app estaba en uso y cuándo.** La copia de cada usuario está en `~/Library/Application Support/Knowledge/knowledgeC.db` y es una de las fuentes de Tiempo de uso. Puedes leerla con la herramienta integrada `sqlite3` cuando Terminal tenga acceso total al disco, a ser posible sobre una copia. No está documentada, solo cubre más o menos las mismas cuatro semanas que el informe de Tiempo de uso y, en versiones recientes de macOS, buena parte de los datos de uso se ha trasladado a un almacén más nuevo llamado Biome.

## Dónde está y qué contiene

El archivo está en tu carpeta Library de usuario, junto a archivos complementarios terminados en `-wal` y `-shm` que contienen las escrituras recientes. La tabla principal es `ZOBJECT`. Cada fila es un evento con una hora de inicio y de fin y un nombre de "stream" que indica qué tipo de evento es. Los que importan para Tiempo de uso:

- `/app/usage`: qué app estaba en primer plano; `ZVALUESTRING` contiene el identificador de paquete (por ejemplo `com.apple.Safari`).
- `/app/webUsage`: tiempo en sitios web registrado para los navegadores.

`ZSTARTDATE` y `ZENDDATE` están en tiempo absoluto de Mac: segundos desde el 1 de enero de 2001. Suma 978307200 para obtener tiempo Unix. La columna `ZSOURCE` apunta a la tabla `ZSOURCE`, que incluye un identificador de dispositivo, así que se pueden distinguir las filas sincronizadas desde otros dispositivos.

También hay una copia de todo el sistema en `/private/var/db/CoreDuet/Knowledge/`, que está protegida de forma más estricta. Para tu propio uso, la que hay que mirar es la de tu Library.

## Cómo leerla con seguridad

1. Abre **menú Apple > Ajustes del Sistema > Privacidad y seguridad > Acceso total al disco** y actívalo para **Terminal**. Cierra Terminal y vuelve a abrirlo.
2. Copia la base de datos y sus archivos complementarios a una carpeta tuya: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Abre la copia: `sqlite3 ~/kc/knowledgeC.db`
4. Lista los streams que registra tu Mac: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Comprueba el rango de fechas: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Escribe `.quit` cuando termines y desactiva el acceso total al disco para Terminal si ya no lo necesitas.

Por qué copiar primero: el archivo original lo está usando el sistema. Leer una copia no puede interferir con él y no cambiarás nada por accidente. Copia también el archivo `-wal`, o podrían faltar los registros más recientes.

Si quieres una consulta lista para usar, por app y por día, que genera un archivo de hoja de cálculo, consulta [exportar Tiempo de uso a CSV](/screen-time-csv-export/).

## Límites que conviene tener en cuenta

- **La misma ventana corta.** Los registros se depuran más o menos al mismo ritmo que Tiempo de uso, unas cuatro semanas. La base de datos no es un archivo oculto a largo plazo y los días borrados no se pueden recuperar desde ella.
- **Biome.** Desde macOS 13 e iOS 16, Apple registra gran parte de los datos de uso en Biome, en `~/Library/Biome`, con un formato no documentado. Según tu versión, `knowledgeC.db` puede contener menos de lo que muestra el informe de Tiempo de uso, o algunos streams pueden estar vacíos.
- **No documentada y cambiante.** Apple puede cambiar los nombres de tablas y streams en cualquier actualización. Una consulta que funciona hoy puede no devolver nada después de actualizar.
- **Los totales no siempre coinciden.** Tiempo de uso aplica sus propias reglas a las sesiones solapadas y muy cortas, así que tus sumas pueden diferir del informe de Apple.
- **Datos del iPhone.** El uso del iPhone solo llega al Mac si Compartir entre dispositivos está activado, y dónde se guarda depende de la versión de macOS.

## Preguntas frecuentes

### ¿Puedo abrir knowledgeC.db sin acceso total al disco?

No. macOS protege la carpeta Knowledge, así que Terminal (o cualquier app) recibe "Operation not permitted" hasta que tenga acceso total al disco. Es la única forma en que macOS permite leer los datos de Tiempo de uso.

### ¿knowledgeC.db tiene datos de Tiempo de uso más antiguos que Ajustes del Sistema?

En la práctica, no. Se limpia más o menos al mismo ritmo, así que normalmente verás unas semanas, no meses.

### ¿Hay un knowledgeC.db en el iPhone?

iOS tiene bases de datos parecidas, pero no son accesibles en un iPhone normal. Ni las apps ni los usuarios pueden abrirlas, así que en la práctica el sitio para leer estos datos es el Mac.

### ¿Puedo borrarla o editarla?

No lo hagas. Editar bases de datos del sistema puede estropear Tiempo de uso u otras funciones, y no ganas nada. Trabaja solo con copias.

## Dónde ayuda Screen Time History

[Screen Time History](/) es una app para Mac que lee los datos de Tiempo de uso con acceso total al disco, así que no tienes que escribir consultas ni seguir los cambios de formato. Conserva cada día desde que se instala, incluido el iPhone si Compartir entre dispositivos está activado, y no puede recuperar los días que el sistema ya eliminó.
