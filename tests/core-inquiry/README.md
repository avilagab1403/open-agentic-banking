# Core inquiry domain checks / Comprobaciones del dominio de consultas

With the .NET 10 SDK, run from the repository root:

```sh
dotnet run --project tests/core-inquiry/Banking.Core.Inquiry.Tests.csproj
```

No test framework package is required. The harness fails on any violated assertion.
Both fixtures are fictional and use an implicit opening balance of zero; their initial
credit movement and subsequent signed movements sum exactly to the available balance.
The internal scope `accounts:read` is preliminary and each operation requires matching
account-specific consent. It is not an externally published identity contract.
The service expects an independently verified principal, channel and agent, trusted time,
and a freshly obtained consent snapshot. It does not implement token validation, persisted
consents, live revocation, audit, HTTP routes, or other security controls.

Con el SDK .NET 10, ejecutar el comando desde la raíz. Las pruebas no precisan paquetes
adicionales. Los clientes, cuentas y movimientos son ficticios y reconcilian exactamente;
el ámbito interno preliminar `accounts:read` no sustituye el consentimiento específico.
La capa de autorización de confianza deberá verificar identidades y tokens,
proporcionar hora y consentimiento actualizados y registrar auditoría.
No hay validación JWT, persistencia, revocación en vivo, auditoría ni rutas HTTP.
