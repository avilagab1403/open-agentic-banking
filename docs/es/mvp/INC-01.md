# INC-01 — Preparación técnica

[English](../../en/mvp/INC-01.md) · [Plan MVP](MVP.05.md)

**Estado:** implementación inicial en revisión. Vinculado al issue #11.

## Alcance

Tres componentes mínimos: core .NET, servicio agéntico Python y shell de canal React. La estructura constituye una base de arranque, no un caso bancario implementado. Las rutas de salud verifican únicamente que el proceso responde; no certifican identidad, autorización, acceso a datos ni aptitud productiva. No hay APIs financieras, clientes ni fondos reales.

## Ejecución prevista

Requisitos: Docker y Docker Compose con acceso autorizado a las imágenes y dependencias. Desde la raíz del repositorio:

```sh
docker compose config
docker compose up --build -d
python3 scripts/smoke.py
docker compose down
```

| Componente | Dirección local |
|---|---|
| Core | http://127.0.0.1:8081/health |
| Plataforma agéntica | http://127.0.0.1:8082/health |
| Canal de prueba | http://127.0.0.1:8083/ |

Los puertos se vinculan solamente a loopback. No publicar el entorno en Internet.

## Verificación y próximos pasos

CI propone construir los contenedores y ejecutar pruebas HTTP de arranque y ausencia de endpoints financieros. La ejecución local de .NET y Docker no estuvo disponible durante la preparación inicial; no se acredita una compilación ni una prueba integral hasta disponer de evidencia.

El servicio Python superó dos pruebas unitarias y una consulta HTTP local. La compilación de frontend no pudo ejecutarse por falta de dependencias; el lockfile de npm y la verificación de resolución limpia quedan pendientes antes de aceptar el incremento. Las imágenes base todavía usan etiquetas de versión y requieren evaluación de fijación y reproducibilidad.

INC-02 incorporará PostgreSQL, Keycloak, autenticación, autorización por recurso y consentimiento revocable antes de exponer información bancaria sintética. Se mantienen pendientes la validación del entorno y del piloto Codex de Issues #1 y #2. La aceptación requiere revisión independiente y decisión humana.

## Evidencia de ingeniería multiagente

Se realizaron tres tareas independientes de construcción (core, servicio agéntico y canal) y una revisión separada mediante agentes de la sesión de desarrollo. A07 comprobó las dos pruebas Python, la sintaxis de archivos, los puertos loopback y el alcance sin operaciones financieras. Se incorporaron las pruebas unitarias a CI y reintentos para el canal. La validación integral y el lockfile de npm siguen pendientes. Este ejercicio no acredita todavía el piloto específico de Codex Cloud ni una orquestación persistente.
