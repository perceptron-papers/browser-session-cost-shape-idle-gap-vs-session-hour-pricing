"""Price one browser-session shape two ways.

Session providers bill the whole wall clock the session exists,
including idle gaps, at a listed per-browser-hour rate. Floo bills a
sandbox only while its VM is attached, so the idle gap bills nothing.
The Floo figure below is the recorded billing-ledger cost of the
measured run, not a model. Competitor figures are listed prices
checked Dec 16, 2026, never measured. No competitor account was used.
"""

RATES = {  # listed, dollars per browser hour
    "browserbase_developer_overage": 0.12,
    "browserbase_startup_overage": 0.10,
    "steel_launch": 0.10,
    "steel_scale": 0.08,
    "hyperbrowser_small": 0.10,
}

# Measured Dec 16, 2026 on a medium Floo sandbox (2 vCPU, 2 GiB):
ACTIVE_S = 5.382 + 3.219   # host wall of phase 1 + phase 2 execs
IDLE_S = 330               # gap with no commands, agent waiting
FLOO_RECORDED_USD = 0.000283669  # billing ledger, provisional


def session_cost(active_s, idle_s, rate_per_hour):
    """The session exists for active + idle. That whole span is the meter."""
    return (active_s + idle_s) / 3600 * rate_per_hour


def report(active_s=ACTIVE_S, idle_s=IDLE_S, floo_usd=FLOO_RECORDED_USD):
    wall = active_s + idle_s
    print(f"active {active_s:.1f}s, idle {idle_s:.0f}s, wall {wall:.1f}s, "
          f"idle is {idle_s / wall:.1%} of the session")
    print(f"floo recorded cost: ${floo_usd:.6f}")
    for name, rate in RATES.items():
        cost = session_cost(active_s, idle_s, rate)
        print(f"{name:34s} listed ${rate:.2f}/hr  "
              f"session ${cost:.5f}  ratio {cost / floo_usd:.1f}x")
    print()
    print("Same active work, longer waits, at the $0.10 listed rate:")
    for wait_min in (5.5, 30, 120):
        cost = session_cost(active_s, wait_min * 60, 0.10)
        print(f"  wait {wait_min:>5} min: session ${cost:.4f} "
              f"vs floo ${floo_usd:.6f}  ratio {cost / floo_usd:.0f}x")
    print()
    per_1000 = session_cost(active_s, idle_s, 0.10) * 1000
    print(f"1,000 sessions like this: ${per_1000:.2f} at $0.10/hr listed, "
          f"${floo_usd * 1000:.2f} recorded on floo")


if __name__ == "__main__":
    report()
