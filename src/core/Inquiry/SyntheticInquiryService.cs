using System.Globalization;

namespace OpenAgenticBanking.Core.Inquiry;

// Preliminary internal contract, not a JWT validation or HTTP authorization layer.
internal enum InquiryOperation
{
    Balance,
    Movements
}

// These values must be supplied by a trusted internal authorization boundary, never
// assembled directly from customer/agent input or unverified token claims.
internal sealed record AccountConsent(
    string PrincipalId,
    string ChannelId,
    string AgentId,
    string AccountId,
    string Scope,
    InquiryOperation Operation,
    DateTimeOffset ValidFrom,
    DateTimeOffset ExpiresAt,
    bool Revoked);

internal sealed record TrustedInquiryContext(
    string PrincipalId,
    string ChannelId,
    string AgentId,
    string Scope,
    IReadOnlyCollection<AccountConsent> ConsentSnapshot);

internal sealed record BalanceView(string AccountId, string Currency, string AvailableBalance);
internal sealed record MovementView(string MovementId, string BookedAt, string Amount);
internal sealed record MovementsView(string AccountId, string Currency, IReadOnlyList<MovementView> Movements);

// Internal educational domain only. A null result means denial; it must not disclose whether
// the target account exists. The future authorization boundary must validate identities/tokens,
// provide a fresh consent snapshot, a trusted clock, and record audit events.
internal sealed class SyntheticInquiryService
{
    internal const string ReadScope = "accounts:read";

    private sealed record Movement(string Id, DateTimeOffset BookedAt, decimal Amount);
    private sealed record Account(string Id, string OwnerId, string Currency, decimal Balance,
        IReadOnlyList<Movement> Movements);

    private static readonly IReadOnlyList<Account> Accounts = Array.AsReadOnly(new[]
    {
        new Account("account-demo-1", "customer-demo-1", "ARS", 850000.00m,
            Array.AsReadOnly(new[]
            {
                new Movement("movement-demo-1a", Utc(1), 900000.00m),
                new Movement("movement-demo-1b", Utc(2), -50000.00m)
            })),
        new Account("account-demo-2", "customer-demo-2", "ARS", 52500.25m,
            Array.AsReadOnly(new[]
            {
                new Movement("movement-demo-2a", Utc(1), 50000.00m),
                new Movement("movement-demo-2b", Utc(2), 12500.50m),
                new Movement("movement-demo-2c", Utc(3), -10000.25m)
            }))
    });

    internal BalanceView? ReadBalance(string accountId, TrustedInquiryContext? context,
        DateTimeOffset now)
    {
        var account = Authorize(accountId, context, now, InquiryOperation.Balance);
        return account is null
            ? null
            : new BalanceView(account.Id, account.Currency, Money(account.Balance));
    }

    internal MovementsView? ReadMovements(string accountId, TrustedInquiryContext? context,
        DateTimeOffset now)
    {
        var account = Authorize(accountId, context, now, InquiryOperation.Movements);
        if (account is null)
        {
            return null;
        }

        var movements = Array.AsReadOnly(account.Movements
            .Select(m => new MovementView(m.Id, Timestamp(m.BookedAt), Money(m.Amount)))
            .ToArray());
        return new MovementsView(account.Id, account.Currency, movements);
    }

    private static Account? Authorize(string accountId, TrustedInquiryContext? context,
        DateTimeOffset now, InquiryOperation operation)
    {
        if (context is null
            || string.IsNullOrWhiteSpace(accountId)
            || string.IsNullOrWhiteSpace(context.PrincipalId)
            || string.IsNullOrWhiteSpace(context.ChannelId)
            || string.IsNullOrWhiteSpace(context.AgentId)
            || context.Scope != ReadScope
            || context.ConsentSnapshot is null)
        {
            return null;
        }

        // Scope alone is insufficient: the principal must own the requested resource.
        var account = Accounts.SingleOrDefault(a =>
            a.Id == accountId && a.OwnerId == context.PrincipalId);
        if (account is null)
        {
            return null;
        }

        // A trusted, current, exact-match consent is required for the operation.
        var matches = context.ConsentSnapshot.Where(c =>
            c is not null
            && c.PrincipalId == context.PrincipalId
            && c.ChannelId == context.ChannelId
            && c.AgentId == context.AgentId
            && c.AccountId == account.Id
            && c.Scope == ReadScope
            && c.Operation == operation).Take(2).ToArray();

        // Conflicting snapshots must not silently select an older active grant.
        // The persistence/authorization boundary must supply one current record.
        if (matches.Length != 1)
        {
            return null;
        }

        var consent = matches[0];
        return consent.ValidFrom <= now && consent.ExpiresAt > now && !consent.Revoked
            ? account
            : null;
    }

    private static DateTimeOffset Utc(int day) =>
        new(2026, 1, day, 12, 0, 0, TimeSpan.Zero);

    private static string Money(decimal value) =>
        value.ToString("F2", CultureInfo.InvariantCulture);

    private static string Timestamp(DateTimeOffset value) =>
        value.UtcDateTime.ToString("yyyy-MM-dd'T'HH:mm:ss'Z'", CultureInfo.InvariantCulture);
}
