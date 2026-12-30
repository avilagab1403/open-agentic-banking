# INC-02 — Preparación de consultas bancarias

[English](../../en/mvp/INC-02-PREPARATION.md) · [MVP.05](MVP.05.md)

**Estado:** propuesta técnica en revisión; no habilita consultas externas.

El PR #13 de INC-01 está integrado a main, pero ello no demuestra la aceptación técnica. Las ejecuciones de CI del PR y de la integración permanecían en cola al revisar. INC-01, #1 y #2 continúan abiertos. No se habilitarán consultas financieras hasta validar los controles bloqueantes.

## Alcance aislado

- Contrato de lectura propuesto, sin ruta HTTP: balance y movements, con identificador de cuenta, ARS y cantidades decimales serializadas como texto con dos decimales.
- Dominio determinístico en .NET con datos ficticios y controles de consentimiento/propiedad internos, no validados contra identidad externa.
- Adaptador Python que consume el contrato con un backend inyectado en pruebas; sin acceso directo a datos bancarios ni modelo remoto.
- Ningún endpoint financiero nuevo, transferencia, secreto, cliente o fondo real. El contrato no es una API pública disponible.

La identidad, canal, agente y permisos provendrán de un contexto autenticado y verificado por los servicios bancarios, nunca de texto generado por el modelo. El core verificará autorización por recurso y vigencia de consentimiento; la capa agéntica devolverá datos solo de la respuesta del servicio. La auditoría, identidad Keycloak, PostgreSQL, revocación persistida, pruebas de integración y un modelo real son dependencias de la entrega funcional.

## Próximo paso

Completar CI y reproducibilidad de INC-01; integrar identidad y persistencia en un entorno aislado; implementar la frontera HTTP con verificación de tokens y autorización por recurso, y validar pruebas de rechazo antes de conectar el canal. No se acepta ni se despliega este trabajo sin revisión independiente y aprobación humana.

## Evidencia de preparación

Dos agentes de construcción y un revisor independiente participaron en la sesión. Las 12 pruebas nuevas de Python y las 2 anteriores pasaron localmente (14/14); se verificó el esquema y se reconciliaron independientemente ambos saldos ficticios. El dominio incluye 32 comprobaciones .NET pendientes de ejecución por ausencia del SDK. El contrato se valida seleccionando una definición de $defs; el adaptador añade validación de fechas, correspondencia de cuenta y unicidad de movimientos. Los consentimientos ambiguos o duplicados se deniegan en el dominio aislado; el origen de la información debe ser una fuente actual de confianza. Se amplió CI para ejecutar el proyecto .NET y se incluyó el dominio en el Dockerfile. No se acredita una compilación, conexión bancaria, entorno integrado ni piloto Codex Cloud.
