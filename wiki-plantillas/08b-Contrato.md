# Paso 8.3 — Contrato de suministro de software AuditTrack

> **Borrador académico de la Entrega 1.** Las partes, condiciones comerciales, plazos de revisión y valores propuestos requieren revisión del equipo y aprobación del cliente antes de su firma. No constituye un contrato firmado ni asesoría jurídica.

Entre **[nombre e identificación del cliente]**, representado por **[representante]**, en adelante el CLIENTE, y **[nombre e identificación del proveedor]**, representado por **[representante]**, en adelante el PROVEEDOR, se propone celebrar el presente contrato de suministro de software:

## Primera. Objeto

El PROVEEDOR diseñará, construirá, integrará, verificará y entregará AuditTrack, una aplicación web de apoyo a auditorías contables, conforme a la línea base de requisitos y al PMP [[08a-PMP]]. La herramienta apoya el juicio del auditor, pero no emite automáticamente su dictamen.

## Segunda. Alcance y entregables

El alcance comprende los módulos de usuarios y roles, auditorías, importación de datos financieros, análisis y hallazgos, e informes y visualización, con los requisitos transversales y la extensión de retiro de usuarios. Incluye un conector por API con un software contable y la importación de CSV y Excel.

Se entregarán el código fuente y sus instrucciones de despliegue, diseño y documentación técnica, manuales por rol, resultados de verificación, capacitación, piloto y acta de cierre, según los hitos H1 a H8 de [[04b-Declaracion-Alcance]] y [[06a-Intro-Estimacion]].

No se incluyen conectores adicionales, llevar la contabilidad, facturación electrónica o integración con la DIAN, emisión automática del dictamen, migración de auditorías históricas, aplicaciones móviles nativas, modelos predictivos, ni operación, soporte o mantenimiento posteriores al cierre. Las correcciones de garantía de la cláusula novena no amplían estos servicios.

## Tercera. Plazo y dependencias

El inicio propuesto es el 18/01/2027 y el cierre planeado el 18/06/2027; el límite previsto del proyecto es el 16/07/2027. Las fechas dependen de la firma y de la disponibilidad oportuna de usuarios, datos autorizados y acceso al entorno de pruebas del software contable. Si una dependencia se retrasa, las partes registrarán el impacto y acordarán por escrito el ajuste aplicable; no se modifica automáticamente el plazo.

## Cuarta. Precio y pagos propuestos

El precio propuesto es **$259.318.957 COP antes de IVA**, sujeto a confirmación de impuestos, cotizaciones y aprobación de las partes. Incluye los costos y reservas estimados en [[06b-Presupuesto-Curva-S]]; la reserva de gestión es una previsión incluida en el precio propuesto, no un cobro adicional automático.

| Desembolso | Porcentaje | Condición propuesta |
|---|---|---|
| 1 | 15 % | Firma del contrato |
| 2 | 20 % | Aprobación de H3: arquitectura y diseño |
| 3 | 25 % | Aprobación de H6: análisis, hallazgos e informes |
| 4 | 25 % | Aprobación de H7: verificación y validación |
| 5 | 15 % | Acta de aceptación final de H8 |

La facturación, el plazo de pago y las condiciones tributarias se acordarán antes de la firma. Los porcentajes suman el 100 % del precio; ningún cambio de alcance supone pago adicional sin un acuerdo escrito.

## Quinta. Aceptación y rechazo

El PROVEEDOR presentará cada entregable con evidencia de verificación. El CLIENTE revisará los criterios aplicables de la línea base, incluidos los 30 RF y 14 RNF; entre ellos, procesamiento de 10.000 transacciones en menos de 5 s, informes en 3 s o menos en el 95 % de los casos, disponibilidad mensual de al menos 99,9 %, 2FA, y bloqueo de acceso por retiro en máximo 10 s. Las condiciones y métodos de prueba se documentarán antes de ejecutar la aceptación.

Como propuesta, el CLIENTE dispondrá de **10 días hábiles** desde la entrega completa para aceptar o comunicar por escrito los incumplimientos y sus evidencias. El PROVEEDOR presentará un plan y un plazo de corrección acordados y entregará nuevamente el producto para revisión. El silencio no equivale a aceptación. El acta final identificará la versión aceptada, evidencias, observaciones y firmas de ambas partes.

La disponibilidad mensual se medirá en operación durante un mes completo; una prueba breve de carga o un piloto más corto no la demuestra por sí solo. Las metas de reducción de tiempo y errores se evaluarán en el piloto frente a la medición del proceso manual, con datos y método acordados.

## Sexta. Obligaciones de las partes

El PROVEEDOR asignará personal, protegerá la información, ejecutará las pruebas previstas y comunicará riesgos y desviaciones. El CLIENTE designará un responsable para decisiones y aceptación, facilitará auditores y contadores para talleres y piloto y gestionará los permisos y accesos necesarios al software contable. Ambas partes revisarán las decisiones de seguridad, integración y tratamiento de datos antes de su ejecución.

## Séptima. Cambios y terceros

Un cambio se documentará con su impacto en requisitos, riesgos, plazo y precio. DP y el CLIENTE decidirán si se rechaza, intercambia por alcance de igual tamaño o aprueba mediante otrosí firmado. Un segundo conector por API es un ejemplo de cambio fuera de alcance.

El PROVEEDOR coordinará los servicios de nube, 2FA y prueba de penetración previstos; el acceso y las condiciones del proveedor contable deben acordarse con el CLIENTE. Una caída de un tercero se registrará y gestionará según el plan de riesgos; sus efectos contractuales se definirán por escrito según la responsabilidad y los acuerdos aplicables.

## Octava. Confidencialidad y datos

Las partes usarán los datos financieros y personales únicamente para el objeto acordado, restringirán su acceso por funciones y aplicarán cifrado en tránsito y en reposo, 2FA y trazabilidad conforme a los requisitos aprobados. En desarrollo y pruebas se usarán datos sintéticos o anonimizados; cualquier excepción requerirá autorización y controles acordados.

El tratamiento de datos se ajustará a la normativa aplicable y a las instrucciones del CLIENTE. Se prevé una política de conservación de evidencias de diez años, sujeta a confirmación jurídica y a las obligaciones aplicables al CLIENTE. Se propone que la confidencialidad continúe durante cinco años después de terminado el contrato, sin perjuicio de plazos legales superiores. La devolución o eliminación de datos al cierre debe acordarse antes de firmar.

## Novena. Propiedad intelectual y garantía

Se propone transferir al CLIENTE los derechos patrimoniales sobre los desarrollos realizados específicamente para AuditTrack una vez pagado el precio completo, respetando las licencias y derechos de componentes de terceros. El detalle de licencias y excepciones se documentará en la entrega.

Se propone una garantía de **tres meses desde la aceptación final** para corregir defectos reproducibles frente a la línea base aceptada, sin incluir nuevas funcionalidades ni operación continua. Los canales, tiempos de respuesta, exclusiones y condiciones de garantía deben acordarse antes de firmar.

## Décima. Incumplimientos y controversias

Ante un incumplimiento, la parte afectada notificará por escrito los hechos y las partes acordarán un plazo razonable de subsanación. Como propuesta sujeta a revisión jurídica, por retraso imputable al PROVEEDOR se aplicaría una penalización del **0,5 % del precio por semana completa de retraso**, hasta un máximo del **10 %**. No se aplica automáticamente a retrasos atribuibles al CLIENTE o a terceros: primero se documentarán su causa e impacto.

Si el incumplimiento grave no se subsana en el plazo acordado o se alcanza el límite de penalización, cualquiera de las partes podrá solicitar la terminación y la liquidación de las prestaciones ejecutadas, conforme a lo que se pacte y a la normativa aplicable. Ante controversias, se propone una etapa inicial de negociación directa y, si no hay acuerdo, conciliación; el mecanismo posterior y sus plazos quedan pendientes de negociación y revisión jurídica.

## Undécima. Vigencia y firmas

La vigencia comenzará con la firma y comprenderá la ejecución, aceptación y garantía acordadas. Todo cambio requerirá acuerdo escrito.

| CLIENTE | PROVEEDOR |
|---|---|
| Nombre y cargo: __________________ | Nombre y cargo: __________________ |
| Firma: __________________________ | Firma: __________________________ |
| Fecha: __________________________ | Fecha: __________________________ |
