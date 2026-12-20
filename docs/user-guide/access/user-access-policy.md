---
tags:
  - Access
  - Policy
---

# User Access Policy

## 1. Purpose and scope

The User Access Policy (UAP) defines the access levels of Wattnet: what each one allows and the limits that apply to it. It covers the whole of Wattnet. Today the only service that needs an account is the [API](../api/api-access.md), so most limits are API limits.

It is read together with the [Wattnet terms](https://wattnet.eu/terms). Where the terms add a restriction, the terms prevail.

## 2. Access levels

| | Public | Free | Research | Evaluation | Enterprise |
| --- | :---: | :---: | :---: | :---: | :---: |
| Account | Not required | Required | Required | Required | Required |
| Active API credentials | 0 | 1 | 10 | 2 | 20 |
| Zones of the account | - | 1, you choose it | All | Up to 5, you choose them | Those of the countries of the contract |
| Maximum range of a query | - | 7 days | 31 days | 7 days | 365 days |
| Historical data | - | Last 7 days | All available | Last 14 days | All available |
| Forecasts | - | No | Yes | Yes | Yes |
| Shares | - | No | Yes | Yes | Yes |
| Requests per minute | - | 60 | 300 | 120 | 1,200 |
| Burst | - | 20 | 100 | 40 | 400 |
| Concurrent requests | - | 5 | 10 | 5 | 20 |
| Requests per day | - | No limit | No limit | 5,000 | No limit |

`-` means that it does not apply or is not available at that level. The **range** is the time a single query may ask for, the **historical data** is how far back from today it may reach, the **burst** is the extra requests let through for a short time above the rate, and the requests per day are counted over 24 hours. The shares are the `flow-share`, `mix-share`, `footprint-share` and `impact-share` endpoints: every other endpoint is available from Free.

Each account has one level, however many credentials it has. Disabled or revoked credentials do not count as active. Wattnet may also grant **Custom** access by agreement.

## 3. The levels

### Public

No account needed. It covers this documentation, the [dashboard](../dashboard-walkthrough.md), the public pages and the status endpoints. It has no API credentials: to use the API, register for a Free account.

### Free

The level of every registered account, free of charge and with no approval. It gives access to one zone of your choice, see [Zones of an account](#4-zones-of-an-account).

- **Allowed**: personal, educational and non-commercial use, including your own applications and dashboards with a visible credit.
- **Not allowed**: commercial use, production use for a commercial service, redistributing or bulk extracting Wattnet data, and sharing your credentials with other people.

### Research

For research, academic and institutional users who need broader access: every zone, the full history, forecasts and the shares. It is free of charge, subject to eligibility and approval. It is granted by affiliation (members of an organisation that Wattnet recognises for research), by research activity or by other criteria that Wattnet determines, and it may need verification.

- **Allowed**: academic and scientific research and other approved non-commercial research, including publications.
- **Not allowed**: commercial use, redistributing Wattnet data, using Wattnet as a commercial production data service, and sharing your credentials with other people.

### Evaluation

Temporary access to try Wattnet before a contract. It lasts 14 days unless another length is agreed, and to extend it you ask the team before it ends, through [wattnet.eu/contact](https://wattnet.eu/contact). It is free of charge, subject to eligibility and approval. It has limits on the rate and on the volume: requests per day, concurrent requests and query range. It gives access to up to 5 zones of your choice, see [Zones of an account](#4-zones-of-an-account).

- **Allowed**: testing and evaluating Wattnet for a limited time, nothing else.
- **Not allowed**: production use, customer-facing or revenue-generating services, standing in for an Enterprise service, bulk extraction or redistribution of the data, and sharing your credentials with other people.

When the end date passes, the account goes back to Free: tokens get the Free limits at once and you choose your Free zone again. Only one credential stays active, your oldest one: the others are disabled, not deleted, and you can swap which one is active.

### Enterprise

For organisations that use Wattnet commercially or build it into products or services. It is a paid service, given by contract only. The geographic scope is contracted by countries, see [Zones of an account](#4-zones-of-an-account). A contract may cover several accounts: they share the countries, and each account has its own limits and credentials.

- **Allowed**: commercial and production use, in the countries of the contract.
- **Not allowed**: zones of countries outside the contract, and sharing credentials outside your organisation.

### Custom

For needs that the standard levels do not cover: higher limits, longer ranges, more data or history, or a commitment such as a response time. Each agreement is assessed individually and its conditions are those of the agreement. It is not granted automatically: get in touch through [wattnet.eu/contact](https://wattnet.eu/contact).

Support is the same at every level: the levels differ in capacity and data, not in the help you get.

## 4. Zones of an account

Free, Evaluation and Enterprise accounts can query only their zones. An account with no zone gets an error in every data query until it has one. Research accounts can query every zone.

| Level | Zones | Who chooses | How they change |
| --- | --- | --- | --- |
| Free | 1 | You | Once every 30 days, or by request |
| Evaluation | Up to 5 | You | You add zones until you have 5. To replace or remove one, ask the team |
| Enterprise | All the zones of the countries of the contract, also the ones Wattnet adds later | The contract | By asking the team, which may need a change of the agreement |

Free and Evaluation accounts choose them in the developer portal, see [Account Management](account-management.md#your-zones).


- A query without `zone` or `lat` and `lon` answers for all the zones of your account.
- `imports` and `exports` are allowed when either end of the exchange is one of your zones.
- `flow-share` is read by the zone of origin, and `mix-share`, `footprint-share` and `impact-share` by the zone of destination.
- The list of zones, the factors and the status are open to every account.

A new zone reaches your credentials the next time they get a token, within an hour.

## 5. Credentials

Credentials belong to an account. How many you can have depends on the level, and you create them in the [developer portal](https://developers.wattnet.eu), see [Account Management](account-management.md#credentials). Credentials are personal to the account: they must not be shared in a way that gets around the limits or the security controls.

The limits are counted **per account**: all the credentials of an account share them, so more credentials do not give more capacity.

## 6. How the limits work

A query beyond a limit is refused with an error that says which one, and a request over the rate is answered `429 Too Many Requests` with the time to wait. [Querying the API](../api/api-usage.md#limits-of-your-access-level) lists the errors and what to do.

On top of the limits of the level, Wattnet protects the service against excessive, abusive or automated traffic, for example with request filtering, concurrency limits and controls by network. These protections do not replace the limits of an account, and a shared institutional network is not treated as one account. A level is therefore not an unconditional quota.

## 7. Fair use

Use Wattnet so that you do not harm its availability or performance for others. You must not get around the limits by:

- opening several accounts for the same purpose;
- creating several credentials to multiply the limits of an account;
- sharing credentials between unrelated people or organisations;
- spreading requests over accounts to avoid a limit;
- bypassing the technical protections;
- generating traffic that is abusive or out of proportion to the use you describe.

Wattnet may apply further measures when they are needed to keep the service available and fair.

## 8. Attribution

Attribution is mandatory at every level: whenever you show, publish or share Wattnet data, or results based on it, credit the source visibly, with the text of the [Wattnet terms](https://wattnet.eu/terms).

## 9. Changing your level

Ask for a higher level in the **Access** page of the [developer portal](https://developers.wattnet.eu), as explained in [Account Management](account-management.md#your-access-level). Wattnet may ask for more information to decide, or to protect the service. Evaluation is offered to Free accounts. For Enterprise, the request starts a conversation about the contract: the level applies once the contract is set up.

If a level goes down, the credentials you already have are not revoked, unless security, compliance or the terms require it. You cannot create more while you are above the new allowance.

## 10. Changes to this policy

Wattnet may add, change or retire levels and their limits. When a change affects existing users in a material way, Wattnet gives notice as the terms say.

Last reviewed: December 2026.
