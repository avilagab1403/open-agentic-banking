# MVP.03 — Identidad, seguridad y autorización mínima

[English](../../en/mvp/MVP.03.md) · [Índice](README.md)

**Estado:** Aprobada · **Opción:** C · **Fecha:** 30 de diciembre de 2026

## Decisión

Adoptar seguridad integral, granular y progresiva desde el primer incremento. La identidad bancaria, la autenticación y la autorización serán independientes del homebanking y de los modelos de IA. Se combinarán MFA, permisos granulares, consentimiento revocable, autorización transaccional, identidad independiente de agentes y auditoría.

## Alternativas consideradas

| Opción | Modelo |
|---|---|
| A | Autorización individual por operación. |
| B | Seguridad basada en roles y permisos predefinidos. |
| C | Seguridad integral, granular y progresiva. |
| D | Seguridad bancaria avanzada desde el inicio, con controles e infraestructura de mayor complejidad. |

## Fundamentación

La opción C preserva la premisa de operar desde canales externos sin entregarles credenciales bancarias ni acceso irrestricto. Permite incorporar controles verificables desde las consultas iniciales y ampliarlos según riesgo y complejidad, sin confundir un entorno experimental con infraestructura bancaria productiva.

## Controles iniciales

| Componente | Implementación prevista |
|---|---|
| Identidad | Keycloak. |
| Autenticación | OpenID Connect y MFA. |
| Autorización de APIs | OAuth 2.0. |
| Permisos | Roles, alcances y validaciones por recurso. |
| Consentimiento | Específico, temporal y revocable. |
| Agentes | Identidad y permisos independientes. |
| Transferencias | Confirmación expresa vinculada a la operación concreta. |
| Auditoría | Registro de solicitudes, decisiones y operaciones. |
| Credenciales y secretos | Almacenamiento seguro fuera del código. |
| Comunicaciones | Cifrado y validación de conexiones. |
| Seguridad de IA | Restricción de herramientas y validación de instrucciones. |

Keycloak queda aprobado como componente de identidad de MVP.02; su configuración concreta deberá validarse.

## Flujo ilustrativo: pago desde ERP

1. El usuario solicita preparar un pago simulado desde un ERP externo.
2. Se autentica en una interfaz bancaria segura en el navegador, sin necesidad de instalar una aplicación ni abrir el homebanking.
3. Los servicios de autorización validan la identidad, los permisos, la cuenta, el destinatario y el importe.
4. El cliente confirma expresamente los datos de la operación concreta en una interfaz de confianza, independiente de las instrucciones del agente.
5. El core vuelve a comprobar las condiciones de autorización y ejecuta la transferencia simulada con registro contable y auditoría.
6. Se informa al ERP del resultado autorizado.

## Reglas complementarias

- Denegación por defecto y mínimo privilegio.
- No entregar credenciales bancarias del cliente a plataformas externas.
- Ningún agente podrá concederse o ampliar sus propios permisos.
- Las decisiones de seguridad serán independientes de los modelos de IA.
- El cliente podrá consultar y revocar sus autorizaciones.
- Proteger las operaciones contra ejecuciones duplicadas.
- Las instrucciones maliciosas dirigidas a agentes no podrán modificar sus permisos.
- Probar accesos indebidos, vencimiento de credenciales, revocación y manipulación de operaciones.
- Evitar la exposición de datos sensibles, credenciales y tokens en registros de auditoría.

## Dependencias y validación pendiente

Los controles se implementarán y verificarán incrementalmente, conforme a MVP.01, MVP.02 y los criterios de MVP.05. Se mantienen P00.11, P00.14, P01.05 y P01.10. El proyecto utilizará datos sintéticos y fondos simulados. Los controles avanzados de producción, los requisitos regulatorios y la configuración detallada se profundizarán en P13–P18.

La aprobación conceptual no acredita controles implementados, pruebas superadas ni aptitud productiva.
