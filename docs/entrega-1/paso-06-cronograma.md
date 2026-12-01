# Paso 6 — Fichas de actividades del cronograma

La fuente viva son los issues con label `actividad`; este documento es su copia para transcribir o verificar.

## [ACT-01] Iniciar el proyecto y consolidar el plan base

**Milestone:** H1 - Proyecto iniciado y planificado · **Labels:** actividad, ruta-critica · **Start date:** 2027-01-18 · **Target date:** 2027-01-22

### Descripción de la actividad

Reunión de inicio, acuerdo de trabajo, tablero de GitHub y plan base (alcance, cronograma, presupuesto).

- **Predecesoras:** ninguna
- **Semana de inicio:** 1
- **Semana de fin:** 1
- **Fechas (Start date / Target date):** 2027-01-18 / 2027-01-22
- **Roles y dedicación:** DP 75 %, AB 50 %, QA 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 3
- **Más probable (M):** 4
- **Pesimista (P):** 6
- **Tiempo Esperado (TE):** 4,17
- **Desviación Estándar (σ):** 0,50

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 0,00
- **Fin más temprano (EF):** 4,17
- **Inicio más tardío (LS):** 0,00
- **Fin más tardío (LF):** 4,17
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-02] Planificar calidad, seguridad y riesgos

**Milestone:** H1 - Proyecto iniciado y planificado · **Labels:** actividad · **Start date:** 2027-01-22 · **Target date:** 2027-01-27

### Descripción de la actividad

Estrategia de riesgos, umbrales, plan de pruebas de los RNF y política de protección de datos.

- **Predecesoras:** [ACT-01]
- **Semana de inicio:** 1
- **Semana de fin:** 2
- **Fechas (Start date / Target date):** 2027-01-22 / 2027-01-27
- **Roles y dedicación:** QA 75 %, DS 75 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 2
- **Más probable (M):** 3
- **Pesimista (P):** 5
- **Tiempo Esperado (TE):** 3,17
- **Desviación Estándar (σ):** 0,50

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 4,17
- **Fin más temprano (EF):** 7,33
- **Inicio más tardío (LS):** 8,17
- **Fin más tardío (LF):** 11,33
- **Holgura:** 4,00

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-03] Refinar RF y RNF con auditores y contadores

**Milestone:** H2 - Línea base de requisitos aprobada · **Labels:** actividad, ruta-critica · **Start date:** 2027-01-22 · **Target date:** 2027-02-02

### Descripción de la actividad

Talleres por módulo, cierre de criterios de aceptación pendientes (RF-01, RF-02) y de métricas abiertas (RNF-03, RNF-07, RNF-14).

- **Predecesoras:** [ACT-01]
- **Semana de inicio:** 1
- **Semana de fin:** 3
- **Fechas (Start date / Target date):** 2027-01-22 / 2027-02-02
- **Roles y dedicación:** DP 75 %, AB 50 %, FU 50 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 5
- **Más probable (M):** 7
- **Pesimista (P):** 10
- **Tiempo Esperado (TE):** 7,17
- **Desviación Estándar (σ):** 0,83

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 4,17
- **Fin más temprano (EF):** 11,33
- **Inicio más tardío (LS):** 4,17
- **Fin más tardío (LF):** 11,33
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-04] Medir la línea base del proceso manual de auditoría

**Milestone:** H2 - Línea base de requisitos aprobada · **Labels:** actividad · **Start date:** 2027-01-22 · **Target date:** 2027-01-29

### Descripción de la actividad

Medir tiempo y errores de una auditoría manual de referencia, para poder demostrar después las metas de -30 % y -20 %.

- **Predecesoras:** [ACT-01]
- **Semana de inicio:** 1
- **Semana de fin:** 2
- **Fechas (Start date / Target date):** 2027-01-22 / 2027-01-29
- **Roles y dedicación:** QA 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 4
- **Más probable (M):** 5
- **Pesimista (P):** 8
- **Tiempo Esperado (TE):** 5,33
- **Desviación Estándar (σ):** 0,67

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 4,17
- **Fin más temprano (EF):** 9,50
- **Inicio más tardío (LS):** 89,33
- **Fin más tardío (LF):** 94,67
- **Holgura:** 85,17

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-05] Aprobar la línea base de requisitos

**Milestone:** H2 - Línea base de requisitos aprobada · **Labels:** actividad, ruta-critica · **Start date:** 2027-02-02 · **Target date:** 2027-02-04

### Descripción de la actividad

Revisión de consistencia y aprobación formal de los 30 RF y 14 RNF.

- **Predecesoras:** [ACT-02], [ACT-03]
- **Semana de inicio:** 3
- **Semana de fin:** 3
- **Fechas (Start date / Target date):** 2027-02-02 / 2027-02-04
- **Roles y dedicación:** DP 75 %, QA 50 %, AB 50 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 1
- **Más probable (M):** 2
- **Pesimista (P):** 4
- **Tiempo Esperado (TE):** 2,17
- **Desviación Estándar (σ):** 0,50

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 11,33
- **Fin más temprano (EF):** 13,50
- **Inicio más tardío (LS):** 11,33
- **Fin más tardío (LF):** 13,50
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-06] Diseñar la arquitectura y el modelo de datos SQL

**Milestone:** H3 - Arquitectura y diseño aprobados · **Labels:** actividad, ruta-critica · **Start date:** 2027-02-04 · **Target date:** 2027-02-16

### Descripción de la actividad

Arquitectura modular, modelo relacional, bitácora de solo adición y modelo canónico de transacción contable.

- **Predecesoras:** [ACT-05]
- **Semana de inicio:** 3
- **Semana de fin:** 5
- **Fechas (Start date / Target date):** 2027-02-04 / 2027-02-16
- **Roles y dedicación:** AB 100 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 6
- **Más probable (M):** 8
- **Pesimista (P):** 12
- **Tiempo Esperado (TE):** 8,33
- **Desviación Estándar (σ):** 1,00

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 13,50
- **Fin más temprano (EF):** 21,83
- **Inicio más tardío (LS):** 13,50
- **Fin más tardío (LF):** 21,83
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-07] Diseñar seguridad, permisos y cumplimiento

**Milestone:** H3 - Arquitectura y diseño aprobados · **Labels:** actividad · **Start date:** 2027-02-04 · **Target date:** 2027-02-11

### Descripción de la actividad

RBAC por auditoría, 2FA, cifrado en tránsito y en reposo, segregación de funciones y tratamiento de datos personales.

- **Predecesoras:** [ACT-05]
- **Semana de inicio:** 3
- **Semana de fin:** 4
- **Fechas (Start date / Target date):** 2027-02-04 / 2027-02-11
- **Roles y dedicación:** DS 100 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 3
- **Más probable (M):** 5
- **Pesimista (P):** 8
- **Tiempo Esperado (TE):** 5,17
- **Desviación Estándar (σ):** 0,83

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 13,50
- **Fin más temprano (EF):** 18,67
- **Inicio más tardío (LS):** 18,00
- **Fin más tardío (LF):** 23,17
- **Holgura:** 4,50

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-08] Diseñar la interfaz accesible (UX/UI)

**Milestone:** H3 - Arquitectura y diseño aprobados · **Labels:** actividad · **Start date:** 2027-02-04 · **Target date:** 2027-02-16

### Descripción de la actividad

Prototipos por rol conforme a WCAG 2.1 AA y primera prueba de usabilidad con prototipo.

- **Predecesoras:** [ACT-05]
- **Semana de inicio:** 3
- **Semana de fin:** 5
- **Fechas (Start date / Target date):** 2027-02-04 / 2027-02-16
- **Roles y dedicación:** FU 100 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 6
- **Más probable (M):** 8
- **Pesimista (P):** 11
- **Tiempo Esperado (TE):** 8,17
- **Desviación Estándar (σ):** 0,83

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 13,50
- **Fin más temprano (EF):** 21,67
- **Inicio más tardío (LS):** 21,17
- **Fin más tardío (LF):** 29,33
- **Holgura:** 7,67

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-09] Prueba técnica: API contable y 10.000 transacciones

**Milestone:** H3 - Arquitectura y diseño aprobados · **Labels:** actividad, ruta-critica · **Start date:** 2027-02-16 · **Target date:** 2027-02-25

### Descripción de la actividad

Spike que prueba la integración con un software contable real y el objetivo de menos de 5 s antes de construir.

- **Predecesoras:** [ACT-06]
- **Semana de inicio:** 5
- **Semana de fin:** 6
- **Fechas (Start date / Target date):** 2027-02-16 / 2027-02-25
- **Roles y dedicación:** AB 100 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 4
- **Más probable (M):** 6
- **Pesimista (P):** 10
- **Tiempo Esperado (TE):** 6,33
- **Desviación Estándar (σ):** 1,00

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 21,83
- **Fin más temprano (EF):** 28,17
- **Inicio más tardío (LS):** 21,83
- **Fin más tardío (LF):** 28,17
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-10] Preparar la infraestructura en la nube y CI/CD

**Milestone:** H3 - Arquitectura y diseño aprobados · **Labels:** actividad · **Start date:** 2027-02-16 · **Target date:** 2027-02-24

### Descripción de la actividad

Entornos de desarrollo, pruebas y producción, base de datos SQL, copias de respaldo y monitoreo.

- **Predecesoras:** [ACT-06], [ACT-07]
- **Semana de inicio:** 5
- **Semana de fin:** 6
- **Fechas (Start date / Target date):** 2027-02-16 / 2027-02-24
- **Roles y dedicación:** DS 100 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 4
- **Más probable (M):** 6
- **Pesimista (P):** 9
- **Tiempo Esperado (TE):** 6,17
- **Desviación Estándar (σ):** 0,83

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 21,83
- **Fin más temprano (EF):** 28,00
- **Inicio más tardío (LS):** 23,17
- **Fin más tardío (LF):** 29,33
- **Holgura:** 1,33

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-11] Construir MOD-01: usuarios, roles, 2FA y bitácora

**Milestone:** H4 - Incremento 1: usuarios, roles y auditorías · **Labels:** actividad · **Start date:** 2027-02-25 · **Target date:** 2027-03-12

### Descripción de la actividad

RF-01, RF-02, RF-03, RF-17 y RF-18, con pruebas unitarias.

- **Predecesoras:** [ACT-07], [ACT-08], [ACT-10]
- **Semana de inicio:** 6
- **Semana de fin:** 8
- **Fechas (Start date / Target date):** 2027-02-25 / 2027-03-12
- **Roles y dedicación:** DS 100 %, FU 100 %, QA 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 8
- **Más probable (M):** 11
- **Pesimista (P):** 16
- **Tiempo Esperado (TE):** 11,33
- **Desviación Estándar (σ):** 1,33

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 28,00
- **Fin más temprano (EF):** 39,33
- **Inicio más tardío (LS):** 29,33
- **Fin más tardío (LF):** 40,67
- **Holgura:** 1,33

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-12] Construir MOD-02: gestión de auditorías

**Milestone:** H4 - Incremento 1: usuarios, roles y auditorías · **Labels:** actividad · **Start date:** 2027-03-12 · **Target date:** 2027-03-31

### Descripción de la actividad

RF-04, RF-05, RF-06, RF-19 y RF-22, con pruebas unitarias.

- **Predecesoras:** [ACT-11]
- **Semana de inicio:** 8
- **Semana de fin:** 11
- **Fechas (Start date / Target date):** 2027-03-12 / 2027-03-31
- **Roles y dedicación:** DS 100 %, FU 100 %, QA 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 8
- **Más probable (M):** 10
- **Pesimista (P):** 14
- **Tiempo Esperado (TE):** 10,33
- **Desviación Estándar (σ):** 1,00

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 39,33
- **Fin más temprano (EF):** 49,67
- **Inicio más tardío (LS):** 40,67
- **Fin más tardío (LF):** 51,00
- **Holgura:** 1,33

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-13] Construir la extensión: retiro y bloqueo de usuarios

**Milestone:** H4 - Incremento 1: usuarios, roles y auditorías · **Labels:** actividad · **Start date:** 2027-03-31 · **Target date:** 2027-04-08

### Descripción de la actividad

RF-20 y RF-21: bloqueo en menos de 10 s, aviso en la sesión activa y conservación de aportes.

- **Predecesoras:** [ACT-12]
- **Semana de inicio:** 11
- **Semana de fin:** 12
- **Fechas (Start date / Target date):** 2027-03-31 / 2027-04-08
- **Roles y dedicación:** DS 100 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 4
- **Más probable (M):** 6
- **Pesimista (P):** 10
- **Tiempo Esperado (TE):** 6,33
- **Desviación Estándar (σ):** 1,00

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 49,67
- **Fin más temprano (EF):** 56,00
- **Inicio más tardío (LS):** 65,50
- **Fin más tardío (LF):** 71,83
- **Holgura:** 15,83

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-14] Construir la importación CSV/Excel con mapeo y validación

**Milestone:** H5 - Incremento 2: importación y gestión de datos financieros · **Labels:** actividad, ruta-critica · **Start date:** 2027-02-25 · **Target date:** 2027-03-16

### Descripción de la actividad

RF-07, RF-08, RF-09, RF-23, RF-24 y RF-25; transacción única sin cargas parciales (RNF-13).

- **Predecesoras:** [ACT-09]
- **Semana de inicio:** 6
- **Semana de fin:** 9
- **Fechas (Start date / Target date):** 2027-02-25 / 2027-03-16
- **Roles y dedicación:** AB 100 %, QA 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 10
- **Más probable (M):** 13
- **Pesimista (P):** 18
- **Tiempo Esperado (TE):** 13,33
- **Desviación Estándar (σ):** 1,33

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 28,17
- **Fin más temprano (EF):** 41,50
- **Inicio más tardío (LS):** 28,17
- **Fin más tardío (LF):** 41,50
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-15] Construir la integración por API con software contable

**Milestone:** H5 - Incremento 2: importación y gestión de datos financieros · **Labels:** actividad, ruta-critica · **Start date:** 2027-03-16 · **Target date:** 2027-04-01

### Descripción de la actividad

RF-10 sobre el modelo canónico de transacción, con reintentos y conciliación de totales.

- **Predecesoras:** [ACT-14]
- **Semana de inicio:** 9
- **Semana de fin:** 11
- **Fechas (Start date / Target date):** 2027-03-16 / 2027-04-01
- **Roles y dedicación:** AB 100 %, QA 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 6
- **Más probable (M):** 9
- **Pesimista (P):** 15
- **Tiempo Esperado (TE):** 9,50
- **Desviación Estándar (σ):** 1,50

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 41,50
- **Fin más temprano (EF):** 51,00
- **Inicio más tardío (LS):** 41,50
- **Fin más tardío (LF):** 51,00
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-16] Construir el motor de análisis y sus reglas

**Milestone:** H6 - Incremento 3: análisis, hallazgos e informes · **Labels:** actividad, ruta-critica · **Start date:** 2027-04-02 · **Target date:** 2027-04-20

### Descripción de la actividad

RF-11 y RF-26: materialidad, duplicados y desbalances configurables por auditoría.

- **Predecesoras:** [ACT-12], [ACT-15]
- **Semana de inicio:** 11
- **Semana de fin:** 14
- **Fechas (Start date / Target date):** 2027-04-02 / 2027-04-20
- **Roles y dedicación:** AB 100 %, QA 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 9
- **Más probable (M):** 12
- **Pesimista (P):** 18
- **Tiempo Esperado (TE):** 12,50
- **Desviación Estándar (σ):** 1,50

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 51,00
- **Fin más temprano (EF):** 63,50
- **Inicio más tardío (LS):** 51,00
- **Fin más tardío (LF):** 63,50
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-17] Construir la gestión de hallazgos

**Milestone:** H6 - Incremento 3: análisis, hallazgos e informes · **Labels:** actividad · **Start date:** 2027-03-31 · **Target date:** 2027-04-12

### Descripción de la actividad

RF-12, RF-13, RF-27 y RF-28, con soportes adjuntos y notificación.

- **Predecesoras:** [ACT-12]
- **Semana de inicio:** 11
- **Semana de fin:** 13
- **Fechas (Start date / Target date):** 2027-03-31 / 2027-04-12
- **Roles y dedicación:** FU 100 %, QA 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 6
- **Más probable (M):** 8
- **Pesimista (P):** 11
- **Tiempo Esperado (TE):** 8,17
- **Desviación Estándar (σ):** 0,83

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 49,67
- **Fin más temprano (EF):** 57,83
- **Inicio más tardío (LS):** 55,33
- **Fin más tardío (LF):** 63,50
- **Holgura:** 5,67

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-18] Construir los informes y la exportación a Excel

**Milestone:** H6 - Incremento 3: análisis, hallazgos e informes · **Labels:** actividad, ruta-critica · **Start date:** 2027-04-20 · **Target date:** 2027-04-30

### Descripción de la actividad

RF-14 y RF-15, con RNF-02 (3 s o menos en el 95 % de los casos).

- **Predecesoras:** [ACT-16], [ACT-17]
- **Semana de inicio:** 14
- **Semana de fin:** 15
- **Fechas (Start date / Target date):** 2027-04-20 / 2027-04-30
- **Roles y dedicación:** AB 100 %, QA 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 6
- **Más probable (M):** 8
- **Pesimista (P):** 12
- **Tiempo Esperado (TE):** 8,33
- **Desviación Estándar (σ):** 1,00

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 63,50
- **Fin más temprano (EF):** 71,83
- **Inicio más tardío (LS):** 63,50
- **Fin más tardío (LF):** 71,83
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-19] Construir los paneles, gráficos y comparativas

**Milestone:** H6 - Incremento 3: análisis, hallazgos e informes · **Labels:** actividad · **Start date:** 2027-04-20 · **Target date:** 2027-04-30

### Descripción de la actividad

RF-16, RF-29 y RF-30, con alternativa tabular accesible.

- **Predecesoras:** [ACT-16], [ACT-17]
- **Semana de inicio:** 14
- **Semana de fin:** 15
- **Fechas (Start date / Target date):** 2027-04-20 / 2027-04-30
- **Roles y dedicación:** FU 100 %, QA 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 6
- **Más probable (M):** 8
- **Pesimista (P):** 11
- **Tiempo Esperado (TE):** 8,17
- **Desviación Estándar (σ):** 0,83

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 63,50
- **Fin más temprano (EF):** 71,67
- **Inicio más tardío (LS):** 63,67
- **Fin más tardío (LF):** 71,83
- **Holgura:** 0,17

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-20] Preparar casos de prueba y datos contables sintéticos

**Milestone:** H7 - Sistema verificado y validado · **Labels:** actividad · **Start date:** 2027-02-04 · **Target date:** 2027-02-12

### Descripción de la actividad

Casos por RF/RNF y lotes sintéticos con errores sembrados (duplicados, desbalances, separador decimal).

- **Predecesoras:** [ACT-05]
- **Semana de inicio:** 3
- **Semana de fin:** 4
- **Fechas (Start date / Target date):** 2027-02-04 / 2027-02-12
- **Roles y dedicación:** QA 100 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 4
- **Más probable (M):** 6
- **Pesimista (P):** 9
- **Tiempo Esperado (TE):** 6,17
- **Desviación Estándar (σ):** 0,83

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 13,50
- **Fin más temprano (EF):** 19,67
- **Inicio más tardío (LS):** 65,67
- **Fin más tardío (LF):** 71,83
- **Holgura:** 52,17

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-21] Ejecutar pruebas de integración y regresión

**Milestone:** H7 - Sistema verificado y validado · **Labels:** actividad, ruta-critica · **Start date:** 2027-04-30 · **Target date:** 2027-05-13

### Descripción de la actividad

Flujo completo: crear auditoría, importar, analizar, registrar hallazgos e informar.

- **Predecesoras:** [ACT-13], [ACT-18], [ACT-19], [ACT-20]
- **Semana de inicio:** 15
- **Semana de fin:** 17
- **Fechas (Start date / Target date):** 2027-04-30 / 2027-05-13
- **Roles y dedicación:** QA 100 %, DS 50 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 5
- **Más probable (M):** 7
- **Pesimista (P):** 11
- **Tiempo Esperado (TE):** 7,33
- **Desviación Estándar (σ):** 1,00

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 71,83
- **Fin más temprano (EF):** 79,17
- **Inicio más tardío (LS):** 71,83
- **Fin más tardío (LF):** 79,17
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-22] Ejecutar pruebas de rendimiento, carga y disponibilidad

**Milestone:** H7 - Sistema verificado y validado · **Labels:** actividad · **Start date:** 2027-05-13 · **Target date:** 2027-05-20

### Descripción de la actividad

RNF-01, RNF-02, RNF-03, RNF-07 y RNF-10.

- **Predecesoras:** [ACT-21]
- **Semana de inicio:** 17
- **Semana de fin:** 18
- **Fechas (Start date / Target date):** 2027-05-13 / 2027-05-20
- **Roles y dedicación:** AB 50 %, DS 50 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 4
- **Más probable (M):** 5
- **Pesimista (P):** 8
- **Tiempo Esperado (TE):** 5,33
- **Desviación Estándar (σ):** 0,67

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 79,17
- **Fin más temprano (EF):** 84,50
- **Inicio más tardío (LS):** 79,83
- **Fin más tardío (LF):** 85,17
- **Holgura:** 0,67

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-23] Ejecutar pruebas de seguridad y penetración

**Milestone:** H7 - Sistema verificado y validado · **Labels:** actividad · **Start date:** 2027-05-13 · **Target date:** 2027-05-20

### Descripción de la actividad

RNF-08, RNF-09 y RNF-14; aislamiento entre auditorías y bloqueo por retiro.

- **Predecesoras:** [ACT-21]
- **Semana de inicio:** 17
- **Semana de fin:** 18
- **Fechas (Start date / Target date):** 2027-05-13 / 2027-05-20
- **Roles y dedicación:** DS 50 %, QA 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 4
- **Más probable (M):** 5
- **Pesimista (P):** 8
- **Tiempo Esperado (TE):** 5,33
- **Desviación Estándar (σ):** 0,67

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 79,17
- **Fin más temprano (EF):** 84,50
- **Inicio más tardío (LS):** 79,83
- **Fin más tardío (LF):** 85,17
- **Holgura:** 0,67

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-24] Evaluar usabilidad, aprendizaje y accesibilidad

**Milestone:** H7 - Sistema verificado y validado · **Labels:** actividad, ruta-critica · **Start date:** 2027-05-13 · **Target date:** 2027-05-21

### Descripción de la actividad

RNF-04 (2 h o menos), RNF-05 (SUS de 80 o más), RNF-06 (WCAG 2.1 AA) y RNF-12.

- **Predecesoras:** [ACT-21]
- **Semana de inicio:** 17
- **Semana de fin:** 18
- **Fechas (Start date / Target date):** 2027-05-13 / 2027-05-21
- **Roles y dedicación:** FU 100 %, QA 50 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 4
- **Más probable (M):** 6
- **Pesimista (P):** 8
- **Tiempo Esperado (TE):** 6,00
- **Desviación Estándar (σ):** 0,67

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 79,17
- **Fin más temprano (EF):** 85,17
- **Inicio más tardío (LS):** 79,17
- **Fin más tardío (LF):** 85,17
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-25] Corregir defectos y ejecutar la regresión final

**Milestone:** H7 - Sistema verificado y validado · **Labels:** actividad, ruta-critica · **Start date:** 2027-05-21 · **Target date:** 2027-06-01

### Descripción de la actividad

Corrección priorizada por severidad y cierre de los RNF no conformes.

- **Predecesoras:** [ACT-22], [ACT-23], [ACT-24]
- **Semana de inicio:** 18
- **Semana de fin:** 20
- **Fechas (Start date / Target date):** 2027-05-21 / 2027-06-01
- **Roles y dedicación:** AB 100 %, FU 100 %, QA 100 %, DS 50 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 4
- **Más probable (M):** 6
- **Pesimista (P):** 10
- **Tiempo Esperado (TE):** 6,33
- **Desviación Estándar (σ):** 1,00

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 85,17
- **Fin más temprano (EF):** 91,50
- **Inicio más tardío (LS):** 85,17
- **Fin más tardío (LF):** 91,50
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-26] Elaborar manuales y material de capacitación

**Milestone:** H8 - AuditTrack en producción y cierre · **Labels:** actividad · **Start date:** 2027-04-30 · **Target date:** 2027-05-11

### Descripción de la actividad

Manual por rol y guía de integración; soporta la meta de aprendizaje de 2 h.

- **Predecesoras:** [ACT-18], [ACT-19]
- **Semana de inicio:** 15
- **Semana de fin:** 17
- **Fechas (Start date / Target date):** 2027-04-30 / 2027-05-11
- **Roles y dedicación:** DP 50 %, FU 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 4
- **Más probable (M):** 6
- **Pesimista (P):** 8
- **Tiempo Esperado (TE):** 6,00
- **Desviación Estándar (σ):** 0,67

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 71,83
- **Fin más temprano (EF):** 77,83
- **Inicio más tardío (LS):** 88,67
- **Fin más tardío (LF):** 94,67
- **Holgura:** 16,83

### ¿Pertenece a la Ruta Crítica?

No

---

## [ACT-27] Desplegar en producción y ejecutar pruebas de humo

**Milestone:** H8 - AuditTrack en producción y cierre · **Labels:** actividad, ruta-critica · **Start date:** 2027-06-01 · **Target date:** 2027-06-04

### Descripción de la actividad

Migraciones SQL, despliegue, verificación y plan de reversión.

- **Predecesoras:** [ACT-25]
- **Semana de inicio:** 20
- **Semana de fin:** 20
- **Fechas (Start date / Target date):** 2027-06-01 / 2027-06-04
- **Roles y dedicación:** DS 100 %, AB 50 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 2
- **Más probable (M):** 3
- **Pesimista (P):** 5
- **Tiempo Esperado (TE):** 3,17
- **Desviación Estándar (σ):** 0,50

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 91,50
- **Fin más temprano (EF):** 94,67
- **Inicio más tardío (LS):** 91,50
- **Fin más tardío (LF):** 94,67
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-28] Ejecutar el piloto y medirlo contra la línea base

**Milestone:** H8 - AuditTrack en producción y cierre · **Labels:** actividad, ruta-critica · **Start date:** 2027-06-04 · **Target date:** 2027-06-16

### Descripción de la actividad

Auditoría piloto con usuarios reales; comprobar -30 % de tiempo y -20 % de errores.

- **Predecesoras:** [ACT-04], [ACT-26], [ACT-27]
- **Semana de inicio:** 20
- **Semana de fin:** 22
- **Fechas (Start date / Target date):** 2027-06-04 / 2027-06-16
- **Roles y dedicación:** DP 75 %, QA 50 %, DS 25 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 5
- **Más probable (M):** 7
- **Pesimista (P):** 10
- **Tiempo Esperado (TE):** 7,17
- **Desviación Estándar (σ):** 0,83

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 94,67
- **Fin más temprano (EF):** 101,83
- **Inicio más tardío (LS):** 94,67
- **Fin más tardío (LF):** 101,83
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí

---

## [ACT-29] Cerrar y transferir el proyecto

**Milestone:** H8 - AuditTrack en producción y cierre · **Labels:** actividad, ruta-critica · **Start date:** 2027-06-16 · **Target date:** 2027-06-18

### Descripción de la actividad

Acta de aceptación, transferencia de código y lecciones aprendidas.

- **Predecesoras:** [ACT-28]
- **Semana de inicio:** 22
- **Semana de fin:** 22
- **Fechas (Start date / Target date):** 2027-06-16 / 2027-06-18
- **Roles y dedicación:** DP 75 %, AB 50 %

### Análisis PERT (Valores en días)

- **Optimista (O):** 1
- **Más probable (M):** 2
- **Pesimista (P):** 3
- **Tiempo Esperado (TE):** 2,00
- **Desviación Estándar (σ):** 0,33

### Análisis de Ruta Crítica - CPM (Valores en días)

- **Inicio más temprano (ES):** 101,83
- **Fin más temprano (EF):** 103,83
- **Inicio más tardío (LS):** 101,83
- **Fin más tardío (LF):** 103,83
- **Holgura:** 0,00

### ¿Pertenece a la Ruta Crítica?

Sí
