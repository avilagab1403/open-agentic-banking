using System.Globalization;
using OpenAgenticBanking.Core.Inquiry;

var now = new DateTimeOffset(2026, 1, 4, 12, 0, 0, TimeSpan.Zero);
const string channel = "channel-demo-assistant";
const string agent = "agent-demo-inquiry";
const string principal = "customer-demo-1";
const string account = "account-demo-1";
const string scope = SyntheticInquiryService.ReadScope;

var service = new SyntheticInquiryService();
var count = 0;

void Check(bool expected, string name)
{
    if (!expected)
    {
        throw new InvalidOperationException($"FAILED: {name}");
    }

    count++;
    Console.WriteLine($"PASS: {name}");
}

AccountConsent Consent(string ownerId = principal, string accountId = account,
    InquiryOperation operation = InquiryOperation.Balance) =>
    new(ownerId, channel, agent, accountId, scope, operation,
        now.AddHours(-1), now.AddHours(1), false);

TrustedInquiryContext Context(params AccountConsent[] consents) =>
    new(principal, channel, agent, scope, Array.AsReadOnly(consents));

var balanceConsent = Consent();
var movementConsent = Consent(operation: InquiryOperation.Movements);
var valid = Context(balanceConsent, movementConsent);

var balance = service.ReadBalance(account, valid, now);
Check(balance is { AccountId: account, Currency: "ARS", AvailableBalance: "850000.00" },
    "authorized balance");
var movements = service.ReadMovements(account, valid, now);
Check(movements is { AccountId: account, Currency: "ARS" }, "authorized movements");
Check(movements!.Movements.Count == 2, "all fixture movements returned");
Check(movements.Movements.Sum(m => decimal.Parse(m.Amount, CultureInfo.InvariantCulture))
    == decimal.Parse(balance!.AvailableBalance, CultureInfo.InvariantCulture),
    "exact balance reconciles to movements");
Check(movements.Movements[1].Amount == "-50000.00", "signed movement amount");
Check(movements.Movements[0].BookedAt == "2026-01-01T12:00:00Z", "UTC RFC3339 date");
Check(service.ReadBalance(account, Context(), now) is null, "no consent");
Check(service.ReadBalance(account, null, now) is null, "no trusted context");
Check(service.ReadBalance("", valid, now) is null, "blank account");
Check(service.ReadBalance("account-does-not-exist", valid, now) is null, "unknown account");
Check(service.ReadBalance(account, valid with { PrincipalId = "" }, now) is null, "blank principal");
Check(service.ReadBalance(account, valid with { PrincipalId = "another-owner" }, now) is null,
    "wrong principal");
Check(service.ReadBalance(account, valid with { ChannelId = " " }, now) is null, "blank channel");
Check(service.ReadBalance(account, valid with { ChannelId = "channel-other" }, now) is null,
    "wrong channel");
Check(service.ReadBalance(account, valid with { AgentId = "" }, now) is null, "blank agent");
Check(service.ReadBalance(account, valid with { AgentId = "agent-other" }, now) is null, "wrong agent");
Check(service.ReadBalance(account, valid with { Scope = "" }, now) is null, "blank scope");
Check(service.ReadBalance(account, valid with { Scope = "accounts:write" }, now) is null,
    "wrong scope");
Check(service.ReadBalance(account, Context(balanceConsent with { Scope = "accounts:write" }),
    now) is null, "wrong consent scope");
Check(service.ReadBalance(account, Context(balanceConsent with { ExpiresAt = now }), now) is null,
    "expired at boundary");
Check(service.ReadBalance(account, Context(balanceConsent with { ValidFrom = now.AddSeconds(1) }),
    now) is null, "not yet valid");
Check(service.ReadBalance(account, Context(balanceConsent with { Revoked = true }), now) is null,
    "revoked");
Check(service.ReadBalance(account, Context(balanceConsent, balanceConsent with { Revoked = true }), now)
    is null, "conflicting revoked snapshot denied");
Check(service.ReadBalance(account, Context(balanceConsent, balanceConsent), now) is null,
    "duplicate consent snapshot denied");
Check(service.ReadMovements(account, Context(balanceConsent), now) is null,
    "balance consent does not authorize movements");
Check(service.ReadBalance(account, Context(movementConsent), now) is null,
    "movement consent does not authorize balance");
Check(service.ReadBalance("account-demo-2", Context(Consent(accountId: "account-demo-2")), now)
    is null, "cross-account access denied even with matching consent");
Check(service.ReadBalance(account, Context(balanceConsent with { AccountId = "account-demo-2" }), now)
    is null, "consent scoped to another account");

var second = new TrustedInquiryContext("customer-demo-2", channel, agent, scope,
    Array.AsReadOnly(new[]
    {
        Consent("customer-demo-2", "account-demo-2"),
        Consent("customer-demo-2", "account-demo-2", InquiryOperation.Movements)
    }));
var secondBalance = service.ReadBalance("account-demo-2", second, now);
var secondMovements = service.ReadMovements("account-demo-2", second, now);
Check(secondBalance is { AvailableBalance: "52500.25" }, "second owner has own fractional balance");
Check(secondMovements!.Movements.Sum(m => decimal.Parse(m.Amount, CultureInfo.InvariantCulture))
    == decimal.Parse(secondBalance!.AvailableBalance, CultureInfo.InvariantCulture),
    "second balance reconciles exactly");
Check(service.ReadMovements(account, second, now) is null, "second owner cannot read first account");

// Rendering must not depend on the machine's locale.
var previousCulture = CultureInfo.CurrentCulture;
try
{
    CultureInfo.CurrentCulture = CultureInfo.GetCultureInfo("es-AR");
    Check(service.ReadBalance("account-demo-2", second, now)!.AvailableBalance == "52500.25",
        "invariant decimal projection");
}
finally
{
    CultureInfo.CurrentCulture = previousCulture;
}

Console.WriteLine($"PASS: {count} core inquiry checks.");
