# MVP.01 — Alcance del primer MVP

[English](../../en/mvp/MVP.01.md) · [Índice](README.md)

**Estado:** Aprobada · **Opción:** C · **Fecha:** 26 de diciembre de 2026

## Decisión

Construir un banco agéntico integral reducido, con consultas, transferencias simuladas, una primera capacidad de inteligencia financiera y dos canales externos de prueba: un asistente conversacional y un ERP simulado. La entrega será progresiva y demostrará que el cliente puede acceder a capacidades bancarias sin utilizar una aplicación del banco.

## Alternativas consideradas

| Opción | Alcance |
|---|---|
| A | Consultas autorizadas de cuentas, saldos y movimientos, sin operaciones monetarias. |
| B | Consultas y transferencias simuladas con autorización, confirmación y contabilidad. |
| C | Banco integral reducido: consultas, transferencias, inteligencia financiera y dos canales externos. |
| D | Embedded Finance: integración financiera en ERP y ecommerce. |
| E | Delegación: agentes que ejecutan actividades bajo permisos y mandatos. |

## Fundamentación

La opción C valida la independencia de canales, la integridad financiera, el uso de agentes y la generación de valor para el cliente sin construir un core completo. Permite separar entregables y reutilizar capacidades, tanto para una entidad nueva como para una futura integración con un core existente.

## Alcance funcional

| Componente | Capacidad inicial |
|---|---|
| Core bancario | Clientes ficticios, cuentas, saldos y movimientos. |
| Contabilidad | Registro de operaciones mediante partida doble. |
| Operaciones | Transferencias internas simuladas. |
| Seguridad | Identidad, autenticación, permisos y autorización. |
| Agente bancario | Interpretación de solicitudes y ejecución controlada mediante servicios autorizados. |
| Inteligencia financiera | Detección de posibles déficits de liquidez a partir de saldos y vencimientos simulados. |
| Canal externo 1 | Asistente conversacional. |
| Canal externo 2 | ERP simulado. |
| Backoffice | Consultas operativas y auditoría. |
| Desarrollo | Construcción y revisión mediante agentes Codex. |

## Secuencia de entrega

1. Consultas autorizadas desde el asistente externo.
2. Transferencias internas simuladas con confirmación explícita y registro contable.
3. Integración de consulta y preparación de pagos desde el ERP simulado.
4. Primera detección explicable de posibles déficits de liquidez.

Los controles de identidad, autorización y auditoría se incorporarán desde el primer incremento. El orden y las dependencias concretas se precisarán en MVP.02–MVP.05.

## Reglas complementarias

- Utilizar exclusivamente clientes, datos, fondos y operaciones simulados.
- No depender de una aplicación bancaria para operar.
- Mantener el core independiente de los canales y modelos de IA.
- La IA no podrá modificar saldos ni registros contables directamente; las operaciones se procesarán mediante capacidades bancarias controladas.
- Incorporar seguridad y auditoría desde el primer incremento.
- Construir entregas pequeñas, reutilizables y demostrables.
- Publicar código, documentación, pruebas y aprendizajes curados de cada entrega.

## Exclusiones y dependencias

No se incluyen inicialmente préstamos, tarjetas, inversiones, transferencias interbancarias reales, conexiones a bancos reales ni integraciones productivas con WhatsApp u otros terceros. La arquitectura, los controles específicos, el modelo multiagente y los criterios de aceptación se definirán en MVP.02–MVP.05. Se mantienen las restricciones de [P00.11](../foundations/P00.11.md) y el modelo de control de [P01.05](../strategy/P01.05.md) y [P01.10](../strategy/P01.10.md).

El alcance aprobado es un objetivo experimental, no una implementación existente ni una solución apta para producción.
