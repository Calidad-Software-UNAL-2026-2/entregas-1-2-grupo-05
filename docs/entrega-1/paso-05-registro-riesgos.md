# Paso 5 — Registro de Riesgos de AuditTrack

Línea base de riesgos. La fuente viva son los issues con label `riesgo`; este documento es su copia consolidada.

## [RSG-01] API del software contable no disponible o incompatible

| Campo | Contenido |
|---|---|
| **Categoría** | Externa |
| **Causa** | Cada software contable del mercado expone datos distintos: algunos tienen API limitada, sin entorno de pruebas o solo en ciertos planes de pago. El requisito de interfaz deja el mecanismo definitivo sin definir. |
| **Efecto** | ACT-15 se retrasa. Como está en la ruta crítica, cada día perdido desplaza el cierre. RF-10 queda incompleto y N-8 insatisfecha. |
| **Responsable** | AB — Arquitectura y backend (Python/SQL) (`Jolrueda`) |
| **Probabilidad × impacto** | Alta × Alto = **9 (Alto)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Ejecutar ACT-09 (spike) antes de construir, con una sola API acordada en el contrato. Diseñar un modelo canónico de transacción para que API, CSV y Excel compartan validación. <br>[Contingencia] Si a la mitad de ACT-15 no hay conexión estable, entregar RF-10 con un conector simulado y operar con CSV/Excel mientras se cierra el conector en garantía. |
| **Disparador** | El spike no logra leer un balance completo en 3 días. |
| **Vínculos** | RF-10, N-8, ACT-09, ACT-15 |
| **Residual esperado** | Media × Medio = 4 (Medio) |

## [RSG-02] No cumplir 10.000 transacciones en menos de 5 s con todas las reglas activas

| Campo | Contenido |
|---|---|
| **Categoría** | Técnica |
| **Causa** | El umbral del RNF-01 no dice cuántas reglas se ejecutan. La detección de duplicados compara transacciones entre sí y puede crecer de forma cuadrática. |
| **Efecto** | RNF-01 no conforme en ACT-22, rediseño tardío del motor y retraso en la ruta crítica. |
| **Responsable** | AB — Arquitectura y backend (Python/SQL) (`Jolrueda`) |
| **Probabilidad × impacto** | Media × Alto = **6 (Alto)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Medir en ACT-09 con datos sintéticos, usar consultas por conjuntos e índices en SQL y comparar duplicados por huella (hash). Incluir la prueba de 10.000 transacciones en la integración continua. <br>[Contingencia] Precalcular agregados al importar y ejecutar en segundo plano las reglas costosas, con control de cambios. |
| **Disparador** | La prueba automática supera 4 s. |
| **Vínculos** | RNF-01, RF-11, ACT-09, ACT-16, ACT-22 |
| **Residual esperado** | Baja × Alto = 3 (Medio) |

## [RSG-03] El motor omite hallazgos o genera demasiados falsos positivos

| Campo | Contenido |
|---|---|
| **Categoría** | Técnica |
| **Causa** | La materialidad y los umbrales los configura cada auditor (RF-26) y no existe un conjunto de referencia con la respuesta correcta para validar el motor. |
| **Efecto** | El auditor puede emitir conclusiones equivocadas o descartar las alertas. Se incumple la meta de -20 % de errores. |
| **Responsable** | QA — Aseguramiento de calidad (`saestradac-design`) |
| **Probabilidad × impacto** | Media × Alto = **6 (Alto)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Construir en ACT-20 lotes sintéticos con errores sembrados y medir precisión y exhaustividad de cada regla. Documentar que el sistema apoya y no reemplaza el juicio profesional del auditor. <br>[Contingencia] Desactivar la regla defectuosa por configuración y repetir el análisis de las auditorías abiertas. |
| **Disparador** | Exhaustividad menor que 95 % sobre errores sembrados. |
| **Vínculos** | RF-11, RF-26, N-2, ACT-16, ACT-20 |
| **Residual esperado** | Baja × Alto = 3 (Medio) |

## [RSG-04] Compromiso de disponibilidad contradictorio (90 % frente a 99,9 %)

| Campo | Contenido |
|---|---|
| **Categoría** | Gestión |
| **Causa** | El modelo verbal exige 99,9 % de actividad y el mapa de procesos también lo cita, pero el RNF-03 registrado declara 90 % mensual. |
| **Efecto** | Se diseñaría para unas 72 h de caída al mes cuando el cliente espera unas 43 min. Habría incumplimiento contractual y rediseño de infraestructura. |
| **Responsable** | DP — Dirección de proyecto / Product Owner (`AbrahaMD1010`) |
| **Probabilidad × impacto** | Alta × Alto = **9 (Alto)** |
| **Estrategia** | Evitar |
| **Plan de acción** | [Preventivo] Corregir RNF-03 a 99,9 % antes de aprobar la línea base (ACT-05) y verificar cada RNF contra el modelo verbal con una lista de control. <br>[Contingencia] Si se detecta después del diseño, tramitar el cambio y financiarlo con la reserva de contingencia. |
| **Disparador** | Cualquier RNF con umbral distinto al del modelo verbal. |
| **Vínculos** | RNF-03, N-7, ACT-05, ACT-10 |
| **Residual esperado** | Baja × Medio = 2 (Bajo) |

## [RSG-05] Exposición de datos financieros entre empresas o auditorías

| Campo | Contenido |
|---|---|
| **Categoría** | Datos y seguridad |
| **Causa** | Varias empresas y auditores externos comparten la plataforma, y un mismo usuario participa en varias auditorías con permisos distintos. |
| **Efecto** | Fuga de información confidencial, pérdida de confianza de inversores y posible responsabilidad legal. |
| **Responsable** | DS — DevOps, seguridad y backend (`andresaris1`) |
| **Probabilidad × impacto** | Media × Alto = **6 (Alto)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Filtrar por empresa y auditoría en la capa de datos y no solo en la interfaz. Cifrar en tránsito y en reposo, y automatizar pruebas de acceso cruzado por rol. <br>[Contingencia] Revocar sesiones, aislar el módulo, revisar la bitácora y notificar a los afectados según el procedimiento de incidentes. |
| **Disparador** | Una prueba de acceso cruzado devuelve datos ajenos. |
| **Vínculos** | RNF-08, RF-19, ACT-07, ACT-23 |
| **Residual esperado** | Baja × Alto = 3 (Medio) |

## [RSG-06] Pérdida de segregación de funciones por el acceso administrativo transversal

| Campo | Contenido |
|---|---|
| **Categoría** | Normativa y legal |
| **Causa** | RF-03 permite al administrador actuar como auditor y como gerente. Quien administra los accesos también podría alterar hallazgos. |
| **Efecto** | Se compromete la independencia que la auditoría exige. Los resultados pierden valor probatorio aunque el software funcione bien. |
| **Responsable** | DP — Dirección de proyecto / Product Owner (`AbrahaMD1010`) |
| **Probabilidad × impacto** | Media × Alto = **6 (Alto)** |
| **Estrategia** | Evitar |
| **Plan de acción** | [Preventivo] Rediseñar RF-03 en ACT-03: el administrador no puede modificar hallazgos ni criterios de una auditoría sin asignación explícita y temporal, con motivo registrado en la bitácora. <br>[Contingencia] Exigir una segunda aprobación para toda acción administrativa sobre una auditoría abierta. |
| **Disparador** | Un perfil administrativo edita un hallazgo sin asignación. |
| **Vínculos** | RF-03, RF-12, RF-18, ACT-03, ACT-07 |
| **Residual esperado** | Baja × Medio = 2 (Bajo) |

## [RSG-07] El bloqueo por retiro supera 10 s o pierde trabajo guardado

| Campo | Contenido |
|---|---|
| **Categoría** | Técnica |
| **Causa** | RF-21 exige distinguir lo ya guardado de lo no guardado mientras el usuario sigue escribiendo. Además, el Paso 1 dice «al menos 10 segundos», que se lee como mínimo y no como máximo. |
| **Efecto** | Un usuario retirado sigue operando, o se descartan aportes legítimos. Se incumple el requisito de calidad de la extensión. |
| **Responsable** | DS — DevOps, seguridad y backend (`andresaris1`) |
| **Probabilidad × impacto** | Media × Medio = **4 (Medio)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Corregir la redacción a «a lo sumo 10 segundos». Verificar el permiso en el servidor en cada operación y usar el aviso en pantalla solo como complemento. Probar la concurrencia entre guardar y retirar. <br>[Contingencia] Invalidar la sesión completa de esa auditoría y restaurar desde la bitácora. |
| **Disparador** | El percentil 95 del bloqueo supera 8 s. |
| **Vínculos** | RF-20, RF-21, ACT-13, ACT-23 |
| **Residual esperado** | Baja × Medio = 2 (Bajo) |

## [RSG-08] Incumplimiento en el tratamiento de datos personales

| Campo | Contenido |
|---|---|
| **Categoría** | Normativa y legal |
| **Causa** | Los libros contables contienen datos de terceros (clientes, proveedores, empleados) y la nube puede alojarlos fuera de Colombia. Aplica la Ley 1581 de 2012. |
| **Efecto** | Sanciones, suspensión del tratamiento o bloqueo del paso a producción. |
| **Responsable** | DP — Dirección de proyecto / Product Owner (`AbrahaMD1010`) |
| **Probabilidad × impacto** | Media × Alto = **6 (Alto)** |
| **Estrategia** | Transferir |
| **Plan de acción** | [Preventivo] Fijar por contrato que la empresa cliente es responsable y la consultora es encargada del tratamiento. Exigir al proveedor de nube cláusulas de transmisión de datos y constituir póliza. Usar solo datos sintéticos o anonimizados en pruebas. <br>[Contingencia] Activar asesoría legal y migrar a una región autorizada. |
| **Disparador** | Datos reales detectados en un entorno de pruebas. |
| **Vínculos** | RNF-08, N-7, ACT-02, ACT-07 |
| **Residual esperado** | Baja × Alto = 3 (Medio) |

## [RSG-09] Bitácora alterable por personal con acceso a la base de datos

| Campo | Contenido |
|---|---|
| **Categoría** | Datos y seguridad |
| **Causa** | RF-18 garantiza inmutabilidad frente a los usuarios de la aplicación, pero no frente a quien administra la base de datos. |
| **Efecto** | La trazabilidad pierde valor como evidencia (N-3) y RNF-14 se cumple solo en apariencia. |
| **Responsable** | DS — DevOps, seguridad y backend (`andresaris1`) |
| **Probabilidad × impacto** | Baja × Alto = **3 (Medio)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Bitácora de solo adición con encadenamiento de huellas y credenciales separadas para su escritura. <br>[Contingencia] Verificar la cadena, restaurar desde copia externa y registrar el incidente. |
| **Disparador** | Falla la verificación diaria de la cadena. |
| **Vínculos** | RF-18, RNF-14, N-3, ACT-06, ACT-11 |
| **Residual esperado** | Baja × Medio = 2 (Bajo) |

## [RSG-10] Política de conservación de evidencias sin definir

| Campo | Contenido |
|---|---|
| **Categoría** | Normativa y legal |
| **Causa** | RNF-14 remite a una «política definida» que no existe. En Colombia los papeles del comerciante se conservan diez años (Ley 962 de 2005, art. 28). |
| **Efecto** | Costo de almacenamiento subestimado o eliminación de evidencia que debía conservarse. |
| **Responsable** | DP — Dirección de proyecto / Product Owner (`AbrahaMD1010`) |
| **Probabilidad × impacto** | Media × Medio = **4 (Medio)** |
| **Estrategia** | Evitar |
| **Plan de acción** | [Preventivo] Definir en ACT-03 el plazo de conservación y quién responde por los datos al terminar el contrato. <br>[Contingencia] Suspender todo borrado y entregar al cliente una exportación verificable. |
| **Disparador** | ACT-05 llega sin plazo de conservación aprobado. |
| **Vínculos** | RNF-14, N-3, ACT-03 |
| **Residual esperado** | Baja × Medio = 2 (Bajo) |

## [RSG-11] Metas de -30 % y -20 % imposibles de demostrar

| Campo | Contenido |
|---|---|
| **Categoría** | Gestión |
| **Causa** | Las metas se comparan con «procesos manuales», pero no existe una medición previa de tiempo ni de errores. |
| **Efecto** | El proyecto puede terminar sin poder probar el beneficio prometido, y la aceptación queda sujeta a discusión. |
| **Responsable** | QA — Aseguramiento de calidad (`saestradac-design`) |
| **Probabilidad × impacto** | Alta × Medio = **6 (Alto)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Ejecutar ACT-04 para medir una auditoría manual de referencia antes de construir y repetir la misma auditoría en el piloto (ACT-28). <br>[Contingencia] Reconstruir la línea base con registros históricos del cliente y acordar un rango de tolerancia. |
| **Disparador** | ACT-04 sin caso de referencia en la semana 2. |
| **Vínculos** | N-1, ACT-04, ACT-28 |
| **Residual esperado** | Baja × Medio = 2 (Bajo) |

## [RSG-12] Usuarios clave no disponibles por cierre contable y temporada tributaria

| Campo | Contenido |
|---|---|
| **Categoría** | Usuario y adopción |
| **Causa** | El proyecto inicia en enero. En el primer trimestre se preparan estados financieros y asambleas ordinarias, y luego llega la temporada de renta: auditores y contadores están en su pico de trabajo. |
| **Efecto** | Talleres de requisitos (ACT-03) y línea base manual (ACT-04) sin participantes. ACT-03 está en la ruta crítica. |
| **Responsable** | DP — Dirección de proyecto / Product Owner (`AbrahaMD1010`) |
| **Probabilidad × impacto** | Alta × Medio = **6 (Alto)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Pactar la agenda antes del inicio, hacer talleres de máximo 90 min y designar un suplente por rol. Validar por escrito lo que no requiera reunión. <br>[Contingencia] Trabajar con contadores externos asesores y ratificar luego con el cliente. |
| **Disparador** | Dos talleres aplazados en la misma semana. |
| **Vínculos** | ACT-03, ACT-04, ACT-24, ACT-28 |
| **Residual esperado** | Media × Bajo = 2 (Bajo) |

## [RSG-13] No alcanzar SUS de 80 ni la curva de aprendizaje de 2 h

| Campo | Contenido |
|---|---|
| **Categoría** | Usuario y adopción |
| **Causa** | Conviven perfiles muy distintos (auditor, contador, gerente, director), y RF-23 y RF-26 son pantallas técnicamente densas. |
| **Efecto** | RNF-04 y RNF-05 no conformes al final, con rediseño de interfaz tardío. |
| **Responsable** | FU — Frontend y UX (JavaScript) (`ssaldarriagas-crypto`) |
| **Probabilidad × impacto** | Media × Medio = **4 (Medio)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Probar el prototipo con usuarios en ACT-08, ofrecer perfiles de mapeo y reglas predefinidas, y ayuda en contexto. <br>[Contingencia] Corregir en ACT-25 las tareas con peor puntaje y reforzar la capacitación. |
| **Disparador** | SUS del prototipo menor que 70. |
| **Vínculos** | RNF-04, RNF-05, RF-23, RF-26, ACT-08, ACT-24 |
| **Residual esperado** | Baja × Medio = 2 (Bajo) |

## [RSG-14] Gráficos e informes no accesibles según WCAG 2.1 AA

| Campo | Contenido |
|---|---|
| **Categoría** | Usuario y adopción |
| **Causa** | Los paneles comunican con color y figuras, y las bibliotecas de gráficos suelen no ser legibles por lectores de pantalla. |
| **Efecto** | RNF-06 no conforme y exclusión de usuarios con discapacidad. |
| **Responsable** | FU — Frontend y UX (JavaScript) (`ssaldarriagas-crypto`) |
| **Probabilidad × impacto** | Media × Medio = **4 (Medio)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Elegir la biblioteca de gráficos por su accesibilidad, ofrecer siempre tabla equivalente y revisar contraste y teclado en cada incremento. <br>[Contingencia] Entregar la vista tabular como alternativa conforme y corregir el gráfico en garantía. |
| **Disparador** | Errores de nivel A o AA en la revisión automática. |
| **Vínculos** | RNF-06, RF-16, RF-29, RF-30, ACT-19, ACT-24 |
| **Residual esperado** | Baja × Medio = 2 (Bajo) |

## [RSG-15] Crecimiento del alcance por nuevos conectores y formatos

| Campo | Contenido |
|---|---|
| **Categoría** | Gestión |
| **Causa** | La «integración con software contable existente» no acota cuántos ni cuáles programas. |
| **Efecto** | Se multiplica el esfuerzo de MOD-03 y se excede el plazo fijo de seis meses. |
| **Responsable** | DP — Dirección de proyecto / Product Owner (`AbrahaMD1010`) |
| **Probabilidad × impacto** | Alta × Medio = **6 (Alto)** |
| **Estrategia** | Evitar |
| **Plan de acción** | [Preventivo] Declarar en el alcance y el contrato un conector por API más CSV y Excel. Los demás son cambios con costo. <br>[Contingencia] Aplicar control de cambios: intercambiar alcance de igual tamaño en puntos de función o firmar otrosí. |
| **Disparador** | Solicitud de un segundo conector. |
| **Vínculos** | RF-07, RF-08, RF-10, ACT-03, ACT-15 |
| **Residual esperado** | Baja × Medio = 2 (Bajo) |

## [RSG-16] Caída de terceros que impide el 99,9 %

| Campo | Contenido |
|---|---|
| **Categoría** | Externa |
| **Causa** | La disponibilidad compuesta es el producto de la nube, la base de datos, el 2FA y el correo. Con 2FA obligatorio (RNF-09), si cae el proveedor nadie ingresa. |
| **Efecto** | RNF-03 no conforme por causas ajenas al código. |
| **Responsable** | DS — DevOps, seguridad y backend (`andresaris1`) |
| **Probabilidad × impacto** | Media × Medio = **4 (Medio)** |
| **Estrategia** | Transferir |
| **Plan de acción** | [Preventivo] Contratar proveedores con acuerdo de nivel de servicio y compensación, y calcular la disponibilidad compuesta en ACT-06. <br>[Contingencia] Habilitar un segundo factor alterno (código temporal sin conexión) y enviar el correo por cola con reintentos. |
| **Disparador** | Indisponibilidad del proveedor mayor que 10 min. |
| **Vínculos** | RNF-03, RNF-09, RF-17, ACT-06, ACT-10 |
| **Residual esperado** | Baja × Medio = 2 (Bajo) |

## [RSG-17] Importación de montos o fechas alterados sin error visible

| Campo | Contenido |
|---|---|
| **Categoría** | Datos y seguridad |
| **Causa** | Los archivos contables colombianos usan coma decimal y punto de miles. Excel reinterpreta fechas y números largos, y los CSV llegan en varias codificaciones. Un valor puede cambiar y seguir siendo válido. |
| **Efecto** | Se auditan cifras falsas. El error es silencioso y contamina análisis, hallazgos e informes. |
| **Responsable** | AB — Arquitectura y backend (Python/SQL) (`Jolrueda`) |
| **Probabilidad × impacto** | Alta × Alto = **9 (Alto)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Exigir configuración regional explícita en el mapeo (RF-23), conciliar totales débito/crédito y número de registros contra el origen (RF-09) y pedir confirmación del usuario. <br>[Contingencia] Revertir el lote completo (RNF-13) e invalidar los análisis derivados. |
| **Disparador** | Diferencia distinta de cero en la conciliación de totales. |
| **Vínculos** | RF-07, RF-08, RF-09, RF-23, RNF-13, ACT-14, ACT-20 |
| **Residual esperado** | Baja × Alto = 3 (Medio) |

## [RSG-18] Estimación sin datos históricos frente a un plazo fijo

| Campo | Contenido |
|---|---|
| **Categoría** | Gestión |
| **Causa** | El equipo no tiene velocidad ni productividad medidas, y el plazo de seis meses es una restricción del modelo verbal. |
| **Efecto** | Retraso en la ruta crítica y recorte de pruebas al final. |
| **Responsable** | DP — Dirección de proyecto / Product Owner (`AbrahaMD1010`) |
| **Probabilidad × impacto** | Media × Alto = **6 (Alto)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Contrastar FPA, Planning Poker y PERT, reservar tiempo tras el cierre planificado y recalibrar con la velocidad observada al terminar el primer sprint. <br>[Contingencia] Posponer, con aval del cliente, las historias de menor valor (RF-30, RF-28) sin reducir las pruebas. |
| **Disparador** | Velocidad observada 20 % menor que el pronóstico. |
| **Vínculos** | Todas las actividades de la ruta crítica |
| **Residual esperado** | Media × Medio = 4 (Medio) |

## [RSG-19] Indisponibilidad de un integrante con rol único

| Campo | Contenido |
|---|---|
| **Categoría** | Gestión |
| **Causa** | Son cinco personas y cada una cubre un rol sin suplente. Los integrantes también tienen carga académica (parciales y finales). |
| **Efecto** | Se detiene la actividad de ese rol. El caso más sensible es arquitectura y backend, dueño de la ruta crítica. |
| **Responsable** | DP — Dirección de proyecto / Product Owner (`AbrahaMD1010`) |
| **Probabilidad × impacto** | Media × Medio = **4 (Medio)** |
| **Estrategia** | Aceptar |
| **Plan de acción** | [Contingencia] Cada rol tiene un suplente designado, el código se revisa entre pares y la documentación queda en la wiki. Ante una ausencia mayor que 3 días, el suplente toma la actividad y se usa la reserva de contingencia para horas adicionales. |
| **Disparador** | Ausencia mayor que 3 días hábiles. |
| **Vínculos** | ACT-06, ACT-14, ACT-15, ACT-16 |
| **Residual esperado** | Media × Medio = 4 (Medio) |

## [RSG-20] Cambio normativo contable o tributario durante el proyecto

| Campo | Contenido |
|---|---|
| **Categoría** | Normativa y legal |
| **Causa** | Las normas de información financiera, de aseguramiento y tributarias pueden cambiar en el periodo, por ejemplo en criterios o formatos. |
| **Efecto** | Reglas de análisis o formatos desactualizados al desplegar. |
| **Responsable** | DP — Dirección de proyecto / Product Owner (`AbrahaMD1010`) |
| **Probabilidad × impacto** | Baja × Medio = **2 (Bajo)** |
| **Estrategia** | Aceptar |
| **Plan de acción** | [Contingencia] Mantener las reglas como configuración (RF-26) y no como código. Al publicarse un cambio, evaluar el impacto con el asesor contable y tramitarlo como cambio de alcance. |
| **Disparador** | Publicación de una norma que afecte un criterio configurado. |
| **Vínculos** | RF-22, RF-26, N-2 |
| **Residual esperado** | Baja × Bajo = 1 (Bajo) |

## [RSG-21] Escalabilidad sin volumen objetivo definido

| Campo | Contenido |
|---|---|
| **Categoría** | Técnica |
| **Causa** | RNF-07 exige soportar «el volumen objetivo acordado», pero ese volumen no está acordado. |
| **Efecto** | El requisito no es verificable. Puede haber sobrecosto por sobredimensionar o degradación por quedarse corto. |
| **Responsable** | DP — Dirección de proyecto / Product Owner (`AbrahaMD1010`) |
| **Probabilidad × impacto** | Media × Medio = **4 (Medio)** |
| **Estrategia** | Evitar |
| **Plan de acción** | [Preventivo] Acordar en ACT-03 usuarios concurrentes, auditorías activas y transacciones por empresa, y reescribir la métrica de RNF-07. <br>[Contingencia] Adoptar por defecto un múltiplo de 10 sobre RNF-01 como volumen de prueba en ACT-22. |
| **Disparador** | ACT-05 llega sin cifra aprobada para RNF-07. |
| **Vínculos** | RNF-07, ACT-03, ACT-22 |
| **Residual esperado** | Baja × Medio = 2 (Bajo) |

## [RSG-22] Contenido malicioso en archivos importados o exportados

| Campo | Contenido |
|---|---|
| **Categoría** | Datos y seguridad |
| **Causa** | Una celda que empieza por =, +, - o @ puede ejecutarse como fórmula al abrir el informe en Excel. También se reciben soportes adjuntos (RF-27). |
| **Efecto** | Compromiso del equipo del gerente o del auditor que abre el informe, con AuditTrack como vector. |
| **Responsable** | DS — DevOps, seguridad y backend (`andresaris1`) |
| **Probabilidad × impacto** | Baja × Alto = **3 (Medio)** |
| **Estrategia** | Mitigar |
| **Plan de acción** | [Preventivo] Neutralizar fórmulas al exportar (RF-15), validar tipo y tamaño, y analizar los adjuntos antes de guardarlos. <br>[Contingencia] Retirar el archivo, bloquear la descarga y avisar a quienes lo obtuvieron. |
| **Disparador** | El analizador detecta contenido activo. |
| **Vínculos** | RF-08, RF-15, RF-27, ACT-18, ACT-23 |
| **Residual esperado** | Baja × Medio = 2 (Bajo) |
