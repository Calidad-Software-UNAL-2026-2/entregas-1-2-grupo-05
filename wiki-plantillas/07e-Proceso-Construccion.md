# Paso 7 — Caracterización del proceso: Construcción y Desarrollo

> **Líder del ejercicio de *tailoring*:** `andresaris1` (ver [[Home]]). Esta página se creó a partir de [[07b-Molde-Caracterizacion-Proceso]]; las secciones 2 a 4 las completa el líder.

---

## 1. Identificación del proceso

- **Nombre del proceso:** Construcción y Desarrollo
- **Procesos de la ISO/IEC/IEEE 12207:2017 que lo representan (punto de partida sugerido):** 6.4.7 Implementation y 6.4.8 Integration
- **Relacionado con (de la tabla de selección de 07a):** Calidad / Riesgos / Ruta crítica
- **Justificación de la selección:** Concentra el 42 % de la duración de la ruta crítica (ACT-14, ACT-15, ACT-16 y ACT-18) y los riesgos técnicos de mayor exposición (RSG-01 y RSG-17). Un retraso en la API o en el motor de análisis desplaza el cierre del proyecto. Incidencias: 7 RNF, 7 riesgos y 4 actividades de la ruta crítica.

## 2. Caracterización según ISO/IEC/IEEE 12207:2017

Se toman como punto de partida los procesos 6.4.7, implementación, y 6.4.8, integración. Las actividades siguientes son **adaptaciones propuestas**, no citas literales de la norma.

| Actividad adaptada | Decisión | Justificación |
|---|---|---|
| Preparar la implementación a partir del diseño y los requisitos | Se aplica: DS y AB revisan el diseño, los criterios de aceptación y las dependencias antes de comenzar cada paquete. | Evita construir la importación o la API sobre una interpretación diferente de los requisitos. |
| Construir y verificar cada componente | Se aplica: implementar Python, JavaScript y SQL; ejecutar pruebas automatizadas y revisión por pares antes de integrar. | Los errores de conversión de montos pueden permanecer ocultos hasta el informe (RSG-17). |
| Preparar la integración | Se aplica: definir componentes, orden, interfaces, datos sintéticos y condiciones de entrada en cada incremento. | La importación CSV/Excel y el conector contable deben producir datos compatibles con el motor de análisis (ACT-14 a ACT-16). |
| Integrar componentes y resolver incompatibilidades | Se aplica: integrar por incrementos en un entorno de pruebas y registrar los defectos encontrados para su corrección y regresión. | Una incompatibilidad con la API puede retrasar la ruta crítica (RSG-01). |
| Operación y mantenimiento posteriores al cierre | Se excluyen del alcance de este proceso del proyecto; cualquier servicio posterior se contrata por separado. | La declaración de alcance excluye la operación y el mantenimiento posteriores al cierre. |

**Brecha normativa:** contrastar estas adaptaciones con un ejemplar autorizado de ISO/IEC/IEEE 12207:2017 y completar las citas textuales y los identificadores precisos de actividades y tareas que exige la rúbrica. No se afirma que estas filas sean transcripciones verificadas.

## 3. Caracterización según CMMI

Se propone la siguiente adaptación de CMMI para Desarrollo v1.3. Las descripciones son paráfrasis y se deben verificar contra la edición utilizada en clase.

| Área / práctica de referencia | Decisión | Justificación |
|---|---|---|
| TS, SG 3 / SP 3.1: implementación del diseño | Se aplica: convertir el diseño aprobado en componentes versionados, con pruebas y revisión de código. | Asegura que la construcción siga la arquitectura y las restricciones del dominio. |
| TS, SG 3 / SP 3.2: documentación de soporte del producto | Se aplica: mantener instrucciones técnicas de configuración, interfaces y uso de los componentes entregados. | Facilita la integración y la transferencia de AuditTrack. |
| PI, SG 1: preparación de la integración | Se aplica: acordar la secuencia, el entorno y los criterios para integrar los componentes de cada incremento. | Reduce incompatibilidades entre importación, análisis e informes. |
| PI, SG 2: compatibilidad de interfaces | Se aplica: revisar contratos y dependencias de las interfaces antes y durante la integración. | Acota el riesgo de cambios o incompatibilidad del proveedor contable (RSG-01). |
| PI, SG 3: ensamblaje del producto | Se aplica: ensamblar los componentes en el orden acordado, verificar su interacción y entregar el incremento a QA. | Permite detectar conversiones o pérdidas de datos antes de la verificación final. |
| GG 2 / GP 2.2, 2.3 y 2.4: plan, recursos y responsabilidades | Se aplica: DP mantiene el plan; AB, FU, DS y QA disponen de recursos y responsabilidades asignadas. | Hace ejecutable el proceso dentro del cronograma y de la capacidad prevista. |
| GG 2 / GP 2.6, 2.7 y 2.8: control, participación y seguimiento | Se aplica: versionar los productos, involucrar a QA y al cliente según corresponda y revisar el avance y las desviaciones. | Mantiene trazabilidad y permite reaccionar ante retrasos y defectos. |
| GG 2 / GP 2.9 y 2.10: evaluación y revisión con dirección | Se aplica: QA revisa la adherencia al proceso y DP analiza con el equipo las desviaciones que afectan hitos o riesgos. | Evita declarar un incremento listo sin evidencia de revisión. |

**Brecha normativa:** confirmar objetivos y prácticas específicos y genéricos en la fuente autorizada e incorporar las citas textuales exigidas por la rúbrica. La selección anterior es una propuesta para revisión del equipo.

## 4. Narrativa de implementación consolidada

DP mantiene el plan de construcción, asegura los recursos y asigna las responsabilidades a AB, FU, DS y QA. Para ACT-14, AB y DS revisan el diseño de importación, los criterios de aceptación y los formatos previstos; después implementan la lectura, el mapeo, la validación y la reversión de lotes, y actualizan la documentación técnica. Cada cambio queda versionado y pasa por pruebas automatizadas y revisión de otra persona antes de integrarse.

Antes de ACT-15, el equipo acuerda el orden de integración, prepara el entorno y los datos sintéticos y revisa la interfaz con el software contable. Los componentes de importación y del conector se ensamblan y se verifica su interacción con el motor de análisis; los defectos, como un monto convertido incorrectamente, se corrigen y se someten a regresión. QA recibe el incremento y verifica la adherencia al proceso; DP revisa el avance y los riesgos con los interesados y eleva cualquier desviación de alcance o cronograma. La entrega a QA no sustituye la aceptación del cliente. El mantenimiento y la operación posteriores al cierre quedan fuera de alcance.
