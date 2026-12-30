var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

// Process liveness only: this endpoint does not attest to database, banking,
// authentication, authorization or production readiness.
app.MapGet("/health", () => Results.Ok(new { status = "ok" }));

app.Run();
