# MVP.05 — Criterios de aceptación y primer plan de construcción

[English](../../en/mvp/MVP.05.md) · [Índice](README.md)

**Estado:** Aprobada · **Opción:** C · **Registro inicial:** diciembre de 2026

## Decisión

Construir incrementos de extremo a extremo, comenzando por una capacidad bancaria de consulta que atraviese el canal externo, la plataforma agéntica, identidad, autorización, servicios, core y auditoría. Paralelizar componentes cuando sus dependencias y contratos lo permitan. Mantener abierto el diseño de referencia.

## Alternativas consideradas

| Opción | Estrategia |
|---|---|
| A | Core First, con controles obligatorios desde el inicio. |
| B | Experience First, interfaces con servicios simulados inicialmente. |
| C | Construcción incremental de extremo a extremo. |
| D | Construcción simultánea por componentes con contratos acordados. |

La opción C permite validar la premisa central mediante entregables pequeños y verificables, reducir riesgo de integración y aprender de la construcción. Incorpora el paralelismo de D donde sea compatible.

## Plan aprobado

| Incremento | Entregable |
|---|---|
| 01 | Preparación técnica: repositorio, estructura, Docker, CI/CD y entorno multiagente. |
| 02 | Consulta autorizada de cuentas, saldos y movimientos ficticios desde un asistente externo. |
| 03 | Transferencias internas simuladas, confirmación y partida doble. |
| 04 | ERP simulado: consultas y preparación de pagos. |
| 05 | Detección y explicación de posibles déficits de liquidez. |
| 06 | Consolidación: pruebas integrales, seguridad, documentación, demostración y publicación. |

## Criterios de aceptación

| Dimensión | Evidencia requerida |
|---|---|
| Funcional | Caso de uso ejecutado de extremo a extremo. |
| Seguridad | Rechazo de accesos no autorizados, vencidos y revocados. |
| Integridad financiera | Saldos y movimientos consistentes; no duplicación y asientos balanceados cuando corresponda. |
| IA | Capacidades autorizadas; ninguna invención de información financiera ni modificación directa de registros. |
| Calidad | Pruebas automatizadas aprobadas y revisión independiente. |
| Trazabilidad | Identificación de usuario, canal, agente y operación. |
| Reproducibilidad | Ejecución local documentada mediante Docker. |
| Documentación | Código, arquitectura, instrucciones, resultados y limitaciones publicados. |
| Multiagente | Evidencia real de asignación, ejecución, revisión y coordinación. |

La aplicación de cada criterio depende del incremento. Un entorno de preparación no acredita un caso bancario completo. El primer incremento funcional requiere validar una consulta autorizada y enfrentar escenarios de rechazo deliberado.

## Reglas complementarias

- Incrementos funcionales y demostrables; la preparación técnica tendrá pruebas de instalación y arranque.
- Datos, clientes y fondos exclusivamente sintéticos o simulados.
- Seguridad desde la primera capacidad; fallas críticas de seguridad o integridad bloquean la aceptación.
- Las pruebas automatizadas podrán utilizar un adaptador de IA determinístico; la demostración agéntica deberá validar la integración con un modelo real.
- Resolver definiciones adicionales cuando sean necesarias, sin omitir dependencias bloqueantes.
- Publicar avances parciales y aprendizajes curados.
- Separar implementación, revisión independiente y aceptación humana, conforme a MVP.04 y P00.14.

## Transición

MVP.01–MVP.05 quedan aprobadas. Se inicia la construcción experimental con preparación técnica, backlog, piloto multiagente, estructura y primera consulta bancaria. Los pendientes de Issues #1 y #2 se integrarán a la preparación. P01 y los demás bloques siguen abiertos.

La aprobación autoriza iniciar el trabajo experimental, no acredita código ejecutable, entornos validados, operación bancaria real ni aptitud productiva.
