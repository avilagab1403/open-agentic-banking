# Construcción incremental — Primer MVP experimental

[English](../../en/mvp/README.md) · [Estrategia P01](../strategy/README.md) · [Roadmap](../../../ROADMAP.md)

**Decisión metodológica aprobada:** opción C — Diseño y construcción incremental en paralelo. **Fecha:** 22 de diciembre de 2026.

## Decisión y fundamento

Activar la construcción experimental sin esperar el cierre de todos los bloques del banco de referencia. Resolver cinco definiciones habilitantes para el primer MVP y comenzar la implementación, con criterios de aceptación y controles desde el primer incremento. Es una aplicación de [P00.12](../foundations/P00.12.md), no una sustitución de las decisiones fundacionales. P01 y los demás bloques estratégicos permanecen abiertos y se profundizarán en paralelo, según las necesidades y dependencias de cada incremento.

| Alternativa | Enfoque |
|---|---|
| A | Completar el diseño conceptual antes de construir. |
| B | Suspender temporalmente el diseño estratégico y concentrarse en el MVP. |
| C | Combinar diseño integral y construcción incremental en paralelo. |
| D | Experimentar técnicamente primero y utilizar los resultados para definir el MVP. |

La opción C permite validar hipótesis mediante entregables visibles, aprender de la implementación y conservar la ambición de diseñar un banco realista tanto desde cero como mediante la transformación de uno existente.

## Frentes de trabajo

- Diseño conceptual: negocio, estrategia, organización y ecosistema.
- Construcción tecnológica: capacidades reutilizables y casos de uso de extremo a extremo.
- Experimentación con Codex: coordinación de agentes especializados, revisión independiente y supervisión humana.
- Divulgación y aprendizaje: código, avances, demostraciones, evidencias, limitaciones y lecciones curadas.

## Definiciones habilitantes

| ID | Definición | Estado |
|---|---|---|
| MVP.01 | [Alcance del primer MVP](MVP.01.md) | Aprobada (C) |
| MVP.02 | [Arquitectura tecnológica inicial](MVP.02.md) | Aprobada (C) |
| MVP.03 | [Identidad, seguridad y autorización mínima](MVP.03.md) | Aprobada (C) |
| MVP.04 | [Organización del desarrollo multiagente con Codex](MVP.04.md) | Aprobada (C) |
| MVP.05 | [Criterios de aceptación y primer plan de construcción](MVP.05.md) | Aprobada (C) |

La numeración MVP identifica decisiones habilitantes y no reemplaza los bloques P00–P23. Los detalles de implementación se resolverán cuando sean necesarios; los riesgos o controles bloqueantes no se postergarán.

## Secuencia propuesta de entregables

| Incremento | Demostración prevista |
|---|---|
| 1 | Consultar saldos y movimientos simulados desde un agente externo autorizado. |
| 2 | Preparar y confirmar una transferencia simulada con autorización del cliente. |
| 3 | Integrar pagos y cobranzas en un ERP de prueba. |
| 4 | Integrar financiación en un ecommerce de prueba. |
| 5 | Detectar oportunidades financieras y generar recomendaciones explicadas. |
| 6 | Ejecutar actividades simuladas bajo mandatos autorizados. |

La secuencia es una orientación aprobada para planificar; el alcance del primer MVP está aprobado en [MVP.01](MVP.01.md) y las definiciones habilitantes están aprobadas; el [plan inicial](MVP.05.md) guía la construcción. No constituye un calendario ni implica capacidades construidas.

## Condiciones

Se mantienen [P00.11](../foundations/P00.11.md), [P00.14](../foundations/P00.14.md), [P00.15](../foundations/P00.15.md), [P00.16](../foundations/P00.16.md) y [P01.10](../strategy/P01.10.md): exclusivamente datos sintéticos y fondos simulados, entornos aislados, permisos delimitados, gestión de riesgos, revisión independiente, aceptación humana y cambios trazables. Ninguna implementación experimental equivale a un banco autorizado o apto para producción.

Los pendientes de [piloto multiagente](https://github.com/avilagab1403/open-agentic-banking/issues/1) y [controles experimentales](https://github.com/avilagab1403/open-agentic-banking/issues/2) deberán atenderse dentro de la preparación de los incrementos que los requieran. El sitio y la difusión no bloquean el diseño ni la preparación del MVP.
