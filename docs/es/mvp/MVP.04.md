# MVP.04 — Organización del desarrollo multiagente con Codex

[English](../../en/mvp/MVP.04.md) · [Índice](README.md)

**Estado:** Aprobada · **Opción:** C · **Registro inicial:** diciembre de 2026

## Decisión

Adoptar una organización de orquestación jerárquica y equipos especializados bajo dirección humana, aplicando P00.07 y P01.10. Un coordinador organiza tareas, dependencias, revisiones e integración; los agentes especializados ejecutan tareas delimitadas. Se comenzará con pocos agentes activos y se ampliará el equipo de acuerdo con las necesidades y la evidencia del piloto.

## Alternativas consideradas

| Opción | Modelo |
|---|---|
| A | Un agente generalista bajo supervisión humana. |
| B | Agentes especializados con coordinación humana manual. |
| C | Orquestación jerárquica y equipos especializados. |
| D | Equipos multiagente autónomos por dominio. |

## Fundamentación

La opción C busca aprovechar especialización y paralelismo sin perder trazabilidad, control de dependencias ni supervisión humana. Los roles son responsabilidades activables, no ocho agentes permanentes ni una afirmación de disponibilidad técnica.

## Estructura de responsabilidades

| Rol | Responsabilidad |
|---|---|
| Product Owner (humano) | Visión, prioridades, decisiones funcionales y aceptación. |
| A01 | Arquitectura, coordinación técnica, dependencias e integración. |
| A02 | Core bancario, modelo de datos y contabilidad. |
| A03 | APIs, contratos e integraciones. |
| A04 | Identidad, autorización y seguridad. |
| A05 | Plataforma agéntica, IA e inteligencia financiera. |
| A06 | Frontend, asistente externo, ERP y backoffice. |
| A07 | Calidad, pruebas y revisión independiente. |
| A08 | Documentación y contenido técnico publicable. |

## Circuito de trabajo

1. El Product Owner aprueba la definición funcional y prioridad.
2. A01 descompone el trabajo, registra dependencias, alcance, permisos, archivos afectados y criterios de aceptación.
3. Los agentes especializados ejecutan tareas independientes en paralelo cuando el entorno lo permita, con ramas o espacios aislados.
4. Se presentan cambios en pull requests con pruebas automatizadas y evidencias reproducibles.
5. A07 realiza revisión independiente, con pruebas funcionales, técnicas, contables y de seguridad según el alcance.
6. A01 coordina la integración y el Product Owner acepta los resultados conforme a los controles aprobados.
7. A08 documenta avances, resultados, limitaciones y aprendizajes curados.

## Reglas complementarias

- Registrar instrucciones y límites de agentes en AGENTS.md y, cuando proceda, instrucciones específicas por componente.
- GitHub será la fuente oficial del código, documentación, backlog y evidencias.
- Aislar cambios y resolver dependencias antes de ejecutar tareas concurrentes.
- Ningún agente aprobará cambios críticos que haya desarrollado; conservar revisión independiente y aceptación humana.
- Mantener decisiones estratégicas y funcionales bajo control humano.
- Registrar tiempos, costos cuando sean observables, errores, retrabajo y calidad.
- Publicar avances y fallas relevantes de manera curada, sin exponer discusiones privadas ni información sensible.
- Ampliar autonomía solamente según la evidencia obtenida.
- Mantener las restricciones de P00.11, los controles de MVP.03 y las reglas de P00.14.

## Validación pendiente

El piloto de coordinación multiagente (Issue #1) deberá comprobar disponibilidad, aislamiento, paralelismo, límites y evidencias reales de Codex antes de asumir una orquestación automatizada. Si una capacidad no está disponible, se declarará la limitación y se coordinarán las tareas mediante los mecanismos efectivamente verificados, sin simular resultados. MVP.05 establecerá el plan inicial y los criterios de aceptación; P23 profundizará esta metodología.

La aprobación es organizacional y no acredita agentes desplegados, entorno preparado ni flujos de trabajo validados.
