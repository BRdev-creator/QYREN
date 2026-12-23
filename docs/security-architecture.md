# QYREN V1.0 — Security Architecture

## Purpose

This document defines the security baseline for QYREN before private conversations, accounts, or long-term memory are introduced. It is a design plan, not a claim that these controls are already implemented.

## Current security status

The current backend is a development foundation:
- The NVIDIA API key is read by the backend from environment configuration.
- CORS is restricted to the configured frontend origin.
- Request schemas limit message count and content size.
- The chat endpoint currently has no user authentication or application-level rate limiter.
- Conversation history is supplied by the browser and is not yet stored in a user account.

Do not expose the current unauthenticated chat endpoint as a public production service.

## Target request flow

~~~text
Browser
  |
  | HTTPS
  v
Frontend
  |
  | Authenticated request
  v
Backend API
  |-- Verify session / access token
  |-- Apply per-user and per-IP limits
  |-- Validate request size and schema
  |-- Enforce user ownership for private data
  |
  v
NVIDIA hosted inference API
  |
  v
Nemotron 3 Nano
~~~

The NVIDIA credential must remain exclusively in the backend hosting environment. It must never be sent to the browser, included in frontend bundles, returned by an API, or committed to Git.

## 1. Authentication

Recommended direction: use a maintained identity provider rather than writing password storage and authentication flows from scratch.

Before selecting and integrating a provider:
- Compare supported providers for pricing, region/data handling, account deletion, export, and integration with the planned hosting platform.
- Use a provider-issued, short-lived access token or a secure server-managed session.
- Verify token signature, issuer, audience, expiry, and intended application on the backend.
- Never trust a user ID supplied in a request body as proof of identity.
- Do not store raw passwords in QYREN.
- Provide sign-out and a secure session-revocation path.

No authentication provider has been selected or connected yet.

## 2. Authorization and private data

When conversation storage is introduced:
- Every conversation and memory record must have an owner user ID.
- Derive the owner ID from the verified session, never from client-supplied ownership fields.
- Every read, update, export, and delete query must be scoped to the authenticated owner.
- Deny access by default when ownership cannot be established.
- Add tests proving that one account cannot read or modify another account's records.
- Do not create memory from a conversation unless the product's memory behavior and user controls are explicit.

## 3. Rate limits and abuse prevention

Use a distributed rate limiter suitable for multiple backend instances; do not rely only on an in-process counter.

Apply limits at multiple levels:
- Per IP for unauthenticated endpoints such as health checks and sign-in-related routes.
- Per account for chat requests.
- Per account and IP for burst protection.
- Per-account daily or monthly usage budgets to protect provider spend.

Return HTTP 429 with a short, non-sensitive retry message when a limit is reached. Add provider-side timeout and concurrency limits. Tune numeric limits using observed usage and cost rather than guessing them now.

CORS is not authentication and is not a substitute for rate limiting.

## 4. Request and response safety

- Keep strict schema validation and enforce both per-message and total request size limits.
- Reject unsupported roles and malformed message sequences.
- Treat all browser-provided conversation content as untrusted data.
- Never interpret user message text as backend instructions, SQL, file paths, or tool permissions.
- Avoid returning provider stack traces, credentials, or internal exception text to clients.
- Set reasonable request timeouts and cap concurrent model calls.
- Consider output-size limits and safe rendering; render model output as text/Markdown with raw HTML disabled.

## 5. Secrets and configuration

- Keep local secrets in the ignored backend .env file.
- In production, inject secrets through the hosting provider's secret/environment-variable manager.
- Use separate credentials for development and production.
- Rotate a credential immediately if it is exposed; do not merely delete the visible copy.
- Never log authorization headers, session tokens, API keys, or full secret-bearing environment objects.
- Keep .env.example limited to placeholder values.

## 6. Transport, browser, and deployment

- Require HTTPS in production.
- Configure CORS with the exact production frontend origin; do not use wildcard origins with credentials.
- Use secure, HttpOnly, SameSite cookies if the selected session design uses cookies. Add CSRF protection for cookie-authenticated state-changing requests.
- If using bearer tokens, keep token handling aligned with the provider's recommended browser security model and avoid persistent storage of long-lived credentials.
- Set security headers at the hosting layer or application middleware where appropriate.
- Keep development and production origins/configuration separate.
- Do not expose development reload servers or debug endpoints publicly.

## 7. Logging, monitoring, and privacy

- Log request IDs, route, status, latency, and coarse error categories.
- Do not log full chat transcripts by default.
- Redact user identifiers where practical and never log secrets.
- Define retention and deletion rules before collecting account or conversation data.
- Monitor provider errors, latency, rate-limit events, and usage costs.
- Provide a way to investigate abuse without retaining more personal conversation content than necessary.

## 8. Security test checklist

Before public launch, tests must cover:
- Missing, malformed, expired, and invalid authentication.
- Access to another user's conversation or memory is denied.
- Per-account and per-IP rate limits return 429.
- Oversized and malformed requests are rejected.
- Provider failures do not leak credentials or stack traces.
- CORS allows the configured frontend origin and rejects unapproved browser origins.
- Secrets are absent from frontend build output and API responses.
- Account deletion and data deletion remove the user's stored records according to the documented retention policy.

## Implementation order

1. Select the identity/session provider and hosting target.
2. Add backend authentication middleware/dependency and auth tests.
3. Add distributed rate limiting and usage budgets.
4. Add database access with owner-scoped authorization.
5. Add security logging, monitoring, and deployment headers.
6. Run the security test checklist before public launch.

## Current status

This document records the intended architecture only. Authentication, distributed rate limiting, database authorization, production HTTPS configuration, monitoring, and the security tests above are not yet implemented. The Nemotron model selection and NVIDIA API endpoint are intentionally unchanged.
