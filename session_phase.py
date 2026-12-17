"""One phase of a browser session, run inside a Floo sandbox.

Phase 1: launch Chromium, load two pages, extract, screenshot, save
extracted data and Playwright storage state to /session/out.
Phase 2: relaunch Chromium from the saved storage state, load a page,
extract, screenshot, and check the phase 1 artifacts are still there.
No model calls. Prints one RESULT_JSON line.
"""
import json, os, sys, time
from playwright.sync_api import sync_playwright

phase = sys.argv[1]
outdir = "/session/out"
os.makedirs(outdir, exist_ok=True)
result = {"phase": phase}
t0 = time.time()
try:
    with sync_playwright() as pw:
        t = time.time()
        browser = pw.chromium.launch()
        result["browser_launch_s"] = round(time.time() - t, 3)
        ctx_kwargs = {"viewport": {"width": 1280, "height": 800}}
        state_path = f"{outdir}/storage_state.json"
        if phase == "2" and os.path.exists(state_path):
            ctx_kwargs["storage_state"] = state_path
            result["storage_state_loaded"] = True
        ctx = browser.new_context(**ctx_kwargs)
        page = ctx.new_page()
        if phase == "1":
            t = time.time()
            page.goto("https://getfloo.com", wait_until="load", timeout=60000)
            result["nav1_s"] = round(time.time() - t, 3)
            result["title1"] = page.title()
            result["h1"] = page.locator("h1").first.inner_text(timeout=15000)
            result["link_count"] = page.locator("a").count()
            t = time.time()
            page.goto("https://getfloo.com/pricing", wait_until="load", timeout=60000)
            result["nav2_s"] = round(time.time() - t, 3)
            result["title2"] = page.title()
            body = page.locator("body").inner_text(timeout=15000)
            result["pricing_mentions_sandbox_cpu"] = "Sandbox CPU" in body
            shot = f"{outdir}/phase1_screenshot.png"
            page.screenshot(path=shot)
            ctx.storage_state(path=state_path)
            extracted = {k: result[k] for k in
                         ["title1", "h1", "link_count", "title2",
                          "pricing_mentions_sandbox_cpu"]}
            with open(f"{outdir}/extracted.json", "w") as f:
                json.dump(extracted, f, indent=2)
            result["screenshot_bytes"] = os.path.getsize(shot)
            result["storage_state_bytes"] = os.path.getsize(state_path)
        else:
            prior = json.load(open(f"{outdir}/extracted.json"))
            result["prior_h1"] = prior["h1"]
            result["phase1_screenshot_bytes"] = os.path.getsize(
                f"{outdir}/phase1_screenshot.png")
            t = time.time()
            page.goto("https://getfloo.com/pricing", wait_until="load", timeout=60000)
            result["nav_s"] = round(time.time() - t, 3)
            result["title"] = page.title()
            result["h2_count"] = page.locator("h2").count()
            shot = f"{outdir}/phase2_screenshot.png"
            page.screenshot(path=shot)
            result["screenshot_bytes"] = os.path.getsize(shot)
        browser.close()
    result["ok"] = True
except Exception as e:
    result["ok"] = False
    result["error"] = f"{type(e).__name__}: {e}"
result["total_s"] = round(time.time() - t0, 3)
print("RESULT_JSON:" + json.dumps(result))
