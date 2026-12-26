# MVP.02 — Arquitectura tecnológica inicial

[English](../../en/mvp/MVP.02.md) · [Índice](README.md)

**Estado:** Aprobada · **Opción:** C · **Registro inicial:** diciembre de 2026

## Decisión

Adoptar una arquitectura híbrida y evolutiva: core bancario modular, capa de servicios financieros con contratos definidos, plataforma agéntica independiente y canales externos desacoplados. La separación futura en microservicios se evaluará cuando exista una necesidad demostrada.

## Alternativas consideradas

| Opción | Arquitectura |
|---|---|
| A | Monolito modular que incluye core, operaciones, seguridad e inteligencia artificial. |
| B | Microservicios por dominio desde el inicio. |
| C | Arquitectura híbrida y evolutiva con core modular y plataforma agéntica independiente. |
| D | Serverless, basado en funciones, servicios gestionados y eventos. |
| E | Integración de un core bancario Open Source existente. |

## Fundamentación

La opción C equilibra velocidad de construcción, independencia de componentes y complejidad operativa. Permite implementar el dominio bancario de forma determinística, experimentar con modelos de IA sin acoplarlos al core y distribuir las tareas de desarrollo entre agentes Codex mediante contratos comunes. También preserva la posibilidad de conectar un core existente mediante adaptadores.

## Arquitectura lógica

- Canales: asistente conversacional externo, ERP simulado y backoffice operativo.
- Acceso e integración: APIs, identidad, autorización y políticas.
- Plataforma agéntica: interpretación de solicitudes, orquestación, herramientas autorizadas y adaptadores de modelos.
- Servicios financieros: contratos, validación de permisos, reglas de negocio y adaptación al core.
- Core bancario modular: clientes, cuentas, saldos, movimientos, transferencias y contabilidad.
- Persistencia: PostgreSQL, bajo control del core para los registros financieros.
- Controles transversales: seguridad, auditoría, observabilidad y pruebas.

Los canales y la plataforma agéntica consumen capacidades financieras autorizadas. La plataforma agéntica no accede directamente a la base de datos del core. Las operaciones financieras y contables se ejecutan exclusivamente a través del dominio bancario.

## Stack tecnológico

| Componente | Tecnología aprobada |
|---|---|
| Core y APIs bancarias | .NET 10 / C# |
| Plataforma agéntica | Python / FastAPI |
| Frontend | React + TypeScript + Vite |
| Base de datos | PostgreSQL |
| Identidad | Keycloak, sujeto a MVP.03 |
| Contratos | REST / OpenAPI |
| Integración de agentes | Herramientas mediante APIs y MCP cuando corresponda |
| Contenedores | Docker / Docker Compose |
| Repositorio y CI/CD | GitHub / GitHub Actions |
| Desarrollo multiagente | OpenAI Codex |
| Modelos de IA | Adaptadores intercambiables para modelos locales o remotos |

Las versiones de dependencias, proveedores de modelos, topología concreta y configuración de entornos se validarán durante la preparación e implementación. Keycloak permanece sujeto a la decisión de identidad de MVP.03.

## Reglas complementarias

- Core independiente de modelos de IA y canales.
- Sin acceso directo de los agentes a la base de datos del core.
- Lógica financiera y contable determinística.
- Repositorio único organizado por componentes.
- Ejecución experimental local sin dependencia obligatoria de servicios cloud.
- Adaptadores para una futura integración con cores existentes.
- Pruebas automatizadas y contratos versionados desde el inicio.
- Sin Kubernetes, Kafka ni infraestructura distribuida adicional hasta que exista una necesidad justificada.

## Dependencias y validación pendiente

[MVP.01](MVP.01.md) establece el alcance funcional; MVP.03–MVP.05 definirán identidad, seguridad, organización multiagente y criterios de aceptación. La arquitectura deberá verificarse mediante incrementos integrados, con datos y fondos simulados según P00.11. No se afirma que el stack esté instalado, que los servicios estén implementados ni que la arquitectura sea apta para producción.
