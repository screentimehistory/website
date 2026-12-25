---
title: ¿Tiempo de uso no se actualiza? Por qué se congela y cómo arreglarlo
description: Tiempo de uso puede dejar de actualizarse tras una actualización, en modo de bajo consumo o si la sincronización va lenta. Reinicia, actualiza y revisa Compartir entre dispositivos.
question: ¿Por qué no se actualiza mi Tiempo de uso?
updated: 2026-12-01
related: screen-time-not-showing-apps, share-across-devices-not-working, screen-time-wrong, screen-time-reset-after-ios-update, screen-time-on-mac
schema: howto
---
**Normalmente es un retraso, no datos perdidos.** En el propio dispositivo, Tiempo de uso suele actualizarse en pocos minutos, pero el informe puede quedarse congelado después de una actualización de software, cuando el dispositivo va justo de batería o cuando el uso de otro dispositivo todavía no se ha sincronizado. En un solo dispositivo, reiniciar lo arregla casi siempre. Si los números atascados son de otro dispositivo (tu iPhone visto desde el Mac, o el móvil de un hijo visto desde el de su padre o su madre), la causa es casi siempre la sincronización, que puede ir con horas de retraso.

## Haz que Tiempo de uso vuelva a actualizarse

1. Cierra Ajustes (o Ajustes del Sistema en el Mac) del todo y vuelve a abrirlo. El informe no siempre se actualiza mientras ya está abierto.
2. Comprueba que **Actividad de apps y sitios web** sigue activada en **Ajustes** > **Tiempo de uso**.
3. Reinicia el dispositivo.
4. Instala las actualizaciones pendientes en **Ajustes** > **General** > **Actualización de software** (Mac: **Ajustes del Sistema** > **General** > **Actualización de software**).
5. Asegúrate de que la fecha y la hora son correctas: activa **Ajuste automático** en **Ajustes** > **General** > **Fecha y hora**.
6. Para los datos de otro dispositivo, conecta ambos a una red wifi, desbloquéalos y déjalos así un rato. Comprueba que **Compartir entre dispositivos** está activado en los ajustes de Tiempo de uso de los dos.

## Por qué Tiempo de uso deja de actualizarse

### La sincronización entre dispositivos va lenta

El uso de otros dispositivos viaja a través de iCloud. Apple no promete ningún plazo y, en la práctica, puede tardar desde minutos hasta muchas horas. Un dispositivo en reposo, sin conexión o con poca batería puede no enviar sus datos hasta más tarde. Es el motivo más habitual de que el Mac muestre el total de tu iPhone de hace horas.

### Modo de bajo consumo y límites en segundo plano

El modo de bajo consumo reduce la actividad en segundo plano, incluida parte de la sincronización. Según cuentan los usuarios, la sincronización de Tiempo de uso puede ir más lenta mientras está activado. Apple no lo documenta para Tiempo de uso en concreto, así que tómalo como un factor probable, no confirmado.

### Justo después de una actualización de iOS o macOS

Es frecuente que la gente vea el informe congelado o en blanco durante un día más o menos tras una actualización importante. Un reinicio, y a veces simplemente esperar, suele devolverlo a la normalidad. Si hay una solución, suele llegar en una actualización menor posterior, así que sigue instalándolas.

### Cambios de fecha, hora o zona horaria

Si el reloj ha dado un salto, Tiempo de uso puede apuntar el uso en el día equivocado, y parece que hoy no avanza. Viajar entre zonas horarias tiene el mismo efecto durante un día.

### El informe de un hijo no avanza

Con En familia, el dispositivo del menor tiene que estar conectado a internet y con sesión iniciada en su cuenta de Apple para que el padre o la madre vea números nuevos. Lo primero que hay que probar es reiniciar el dispositivo del menor.

## Último recurso

Si el informe lleva días sin moverse:

- Cierra sesión en tu cuenta de Apple y vuelve a iniciarla (Ajustes > tu nombre > **Cerrar sesión**). Esto puede reiniciar Tiempo de uso en ese dispositivo.
- Desactiva y vuelve a activar **Actividad de apps y sitios web**. Es una sugerencia habitual en los foros de la comunidad de Apple y sí reinicia el registro, pero borra el historial de ese dispositivo.
- Si nada de esto funciona, contacta con el soporte de Apple.

Antes de probar estas opciones, haz capturas de lo que quieras conservar. Si el informe está vacío en lugar de congelado, consulta [Tiempo de uso no muestra datos](/screen-time-not-showing-apps/).

## Dónde ayuda Screen Time History

[Screen Time History](/) lee los datos de Tiempo de uso de tu Mac, así que muestra lo que Apple ha registrado y sincronizado, con los mismos retrasos: los días del iPhone aparecen cuando ya se han sincronizado con el Mac. Lo que aporta es que, desde el día de la instalación, los días ya registrados se conservan, de modo que un reinicio de último recurso en el Mac no borra el historial que ya está guardado.
