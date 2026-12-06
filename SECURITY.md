# Security policy

## Reporting a vulnerability

Email **support@shiprocket.in** with "Security: shiprocket-sdk" in the subject. Describe the issue, the affected
package (`@shiprocket/sdk` or `shiprocket-python`) and version, and steps to reproduce.

Please do not open a public GitHub issue for a security problem.

**Never include an API token, password, or any seller or customer data** in a report, issue, pull request or log
you share. If a token has been exposed, sign in to Shiprocket and rotate the API user's password straight away;
revoke the old token with `revokeAuthToken` (`POST /auth/logout`).

## How the SDK handles your token

- It is held in memory only and sent as `Authorization: Bearer <token>` to `apiv2.shiprocket.in` and
  `serviceability.shiprocket.in` (or the base URLs you configure), never to any other host.
- The sign-in operation (`generateAuthToken`, `POST /auth/login`) is sent without it.
- Redirects are not followed.
- Errors, `repr()` / `toJSON()` and debug events never contain it; debug headers show `[redacted]`.

## Supported versions

The SDKs are in preview (0.x). Fixes go into the latest release of each package.
