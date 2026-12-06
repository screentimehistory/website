---
title: Cómo ver el historial de Tiempo de uso en el Mac
description: En el Mac, el historial de Tiempo de uso está en Ajustes del Sistema > Tiempo de uso > Actividad de apps y sitios web, con el menú de fecha. Llega a unas cuatro semanas.
question: ¿Cómo veo mi historial de Tiempo de uso en el Mac?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Abre Ajustes del Sistema > Tiempo de uso > Actividad de apps y sitios web y retrocede con las flechas o con el menú desplegable de fecha.** Puedes ver días sueltos o semanas completas, solo del Mac o de todos tus dispositivos. El historial solo llega a unas cuatro semanas: macOS borra los días más antiguos y no hay ningún ajuste, exportación ni copia en iCloud que los conserve más tiempo.

## Ver días y semanas anteriores en el Mac

1. Elige **menú Apple** > **Ajustes del Sistema** y haz clic en **Tiempo de uso** en la barra lateral.
2. Haz clic en **Actividad de apps y sitios web**.
3. Usa el menú desplegable **Dispositivo** para elegir este Mac, tu iPhone o **Todos los dispositivos**.
4. Usa las **flechas izquierda y derecha** para moverte día a día, o abre el **menú desplegable de fecha** y elige una semana, como **Última semana**.
5. Debajo de la gráfica, usa el menú desplegable para cambiar entre **Mostrar apps** y **Mostrar categorías**, y haz clic en una app para ver su tiempo en ese periodo.
6. Haz clic en **Hoy** para volver al día actual.

Para ver el historial de consultas y notificaciones, vuelve al panel Tiempo de uso y abre **Consultas del dispositivo** o **Notificaciones**; tienen controles de fecha parecidos.

Si tu iPhone no aparece en el menú desplegable **Dispositivo**, activa **Compartir entre dispositivos** tanto en el iPhone como en el Mac. Consulta [Tiempo de uso en el Mac](/screen-time-on-mac/) para configurarlo.

## Hasta dónde llega y por qué

Apple no publica una cifra, pero el informe del Mac guarda más o menos las mismas cuatro semanas que el del iPhone. Cuando un día se queda fuera, desaparece de Ajustes del Sistema y de la base de datos que hay debajo. No hay vista de mes ni de año, así que preguntas como "¿cuánto usé el Mac en marzo?" no se pueden responder solo con el informe de Apple. Más detalles: [cuánto tiempo guarda Tiempo de uso](/see-screen-time-from-months-ago/).

## Dónde se guarda el historial en el disco

Los datos de Tiempo de uso de un Mac se guardan en bases de datos del sistema, no en un archivo que puedas abrir sin más. Tradicionalmente la principal es `knowledgeC.db`, en `~/Library/Application Support/Knowledge/`, con el uso de apps en la tabla `ZOBJECT` bajo nombres de stream como `/app/usage`. Desde macOS 13, Apple también registra gran parte de esto en Biome (`~/Library/Biome`), cuyos formatos no están documentados y cambian entre versiones.

Para leer estos archivos hay que dar acceso total al disco a Terminal o a otra herramienta. Si lo intentas, copia primero el archivo y consulta la copia. Los registros cubren la misma ventana corta, así que no vas a descubrir historial más antiguo. Consulta [knowledgeC.db y Tiempo de uso](/knowledgec-db-screen-time/).

## Preguntas frecuentes

### ¿Puedo exportar el historial de Tiempo de uso desde el Mac?

Desde Ajustes del Sistema no; no hay botón para exportar. Las opciones son hacer capturas, copiar las cifras a mano, consultar tú mismo la base de datos o usar una app que la lea. Consulta [exportar datos de Tiempo de uso en el Mac](/export-screen-time-data-mac/).

### ¿Por qué mi Mac muestra menos días que mi iPhone?

Cada dispositivo guarda su propia ventana desde que se activó Tiempo de uso en él. Si activaste Tiempo de uso o Compartir entre dispositivos hace poco en el Mac, o si el Mac se restableció o tiene otra cuenta de Apple, tiene menos que mostrar.

### ¿Una copia de Time Machine conserva el Tiempo de uso antiguo?

Una copia de Time Machine puede incluir copias de estas bases de datos del sistema, pero Apple no ofrece ninguna forma de restaurar el historial de Tiempo de uso desde ella, y sustituir bases de datos del sistema a mano puede causar problemas. No cuentes con ello como historial.

## Dónde ayuda Screen Time History

[Screen Time History](/) es una app para Mac que lee estos mismos datos con tu permiso (acceso total al disco) y conserva cada día desde que la instalas, así que tienes vistas de mes y de año, promedios diarios, tiempo por app y exportación de todo tu historial. Con Compartir entre dispositivos activado, incluye tu iPhone. No puede restaurar los días que macOS borró antes de instalarla.
