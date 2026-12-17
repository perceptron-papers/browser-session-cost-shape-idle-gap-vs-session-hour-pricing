# Competitor listed pricing, checked Dec 16, 2026

Listed prices only. No competitor account was created and no competitor
session was run. All figures below are the vendors' own published rates.

## Browserbase

- Developer $20/month includes 100 browser hours, then $0.12 per browser
  hour, billed per millisecond. Startup $99/month includes 500 hours,
  then $0.10 per browser hour.
  Source: https://www.browserbase.com/pricing and
  https://docs.browserbase.com/account/billing/plans (docs updated
  Dec 3, 2026), read Dec 16, 2026.
- Sessions terminate on disconnect or at timeout by default. keepAlive
  (paid plans) preserves a session after disconnect until its timeout or
  explicit release, and the docs warn you may be charged for unneeded
  browser minutes if you do not stop keep-alive sessions. Maximum
  session duration 6 hours.
  Source: https://docs.browserbase.com/platform/browser/long-sessions/overview
  and https://docs.browserbase.com/platform/browser/long-sessions/timeouts
  (updated Nov 7-13, 2026), read Dec 16, 2026.

## Steel

- Launch $0/month plus usage: $0.10 per browser hour. Scale $250/month
  plus usage: $0.08 per browser hour. Browser hours billed by the
  second, rounded up per session, from session start until release or
  timeout.
  Source: https://steel.dev/pricing and https://steel.dev/docs/platform/pricing
  (docs updated Nov 12, 2026), read Dec 16, 2026.
- Default session timeout 5 minutes via API/SDK, maximum 15 minutes on
  Launch, 1 hour on Scale, up to 24 hours on Enterprise.
  inactivityTimeout is optional and has no default via API/SDK; without
  it an idle session runs and bills until its timeout. Closing the
  Playwright connection does not release the session.
  Source: https://steel.dev/docs/sessions/timeouts and
  https://steel.dev/docs/sessions/lifecycle (updated Nov 12, 2026),
  read Dec 16, 2026.

## Hyperbrowser

- Browser usage 100 credits per hour, 1 credit = $0.001, so $0.10 per
  browser hour on Free, Startup ($30/month) and Scale ($100/month);
  plan fees return as usage credits. Small browser is 4 GiB; medium
  8 GiB is $0.20/hour, large 16 GiB is $0.40/hour.
  Source: https://www.hyperbrowser.ai/pricing and
  https://www.hyperbrowser.ai/docs/pricing (docs updated Dec 12, 2026),
  read Dec 16, 2026.
- Session timeout configurable 1 to 720 minutes (12 hours max);
  sessions bill while running, stop them to avoid idle billing.
  Source: https://www.hyperbrowser.ai/docs/mcp/tools (updated Dec 8,
  2026) and https://www.hyperbrowser.ai/docs/llms.txt, read Dec 16, 2026.

## Floo listed sandbox rates (for the model, not a measured bill)

- Sandbox CPU 0.045 credits per vCPU-hour, sandbox memory 0.015 credits
  per GiB-hour, extra credits $1 each, rates effective Dec 15, 2026.
  Compute bills by the second while the VM is attached. A medium
  sandbox (2 vCPU, 2 GiB) is 2*0.045 + 2*0.015 = 0.12 credits/hour,
  i.e. $0.12/hour while attached, $0 while detached.
  Source: https://getfloo.com/pricing, read Dec 16, 2026.
