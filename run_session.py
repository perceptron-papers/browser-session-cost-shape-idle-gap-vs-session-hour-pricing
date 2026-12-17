"""Measure one browser/computer-use session shape on a Floo sandbox.

Create, phase 1 (navigate, extract, screenshot), a 330 second idle gap
with no commands, list artifacts through the filesystem, phase 2
(resume in a fresh browser), terminate. Zero model calls.
"""
import json, os, time
from datetime import datetime
from zoneinfo import ZoneInfo

# Set FLOO_API_KEY in your environment. Set FLOO_ORG_ID too if you
# belong to more than one org and want a specific one.
import floo_sandbox as floo

ET = ZoneInfo("America/New_York")
HERE = os.path.dirname(os.path.abspath(__file__))
LOG = {"events": [], "phases": []}
GAP_S = 330

def now_et():
    return datetime.now(ET).strftime("%Y-%m-%d %H:%M:%S %Z")

def log(event, **kw):
    entry = {"t": now_et(), "event": event, **kw}
    LOG["events"].append(entry)
    print(entry, flush=True)

def run_phase(sb, phase):
    t0 = time.time()
    p = sb.exec("python3", "/session/session_phase.py", phase, timeout=900)
    out = p.stdout.read()
    err = p.stderr.read() if p.stderr else ""
    wall = round(time.time() - t0, 3)
    res = None
    for line in out.splitlines():
        if line.startswith("RESULT_JSON:"):
            res = json.loads(line[len("RESULT_JSON:"):])
    rec = {"phase": phase, "host_wall_s": wall, "result": res,
           "stderr_tail": err[-800:] if not res or not res.get("ok") else ""}
    LOG["phases"].append(rec)
    log("phase_done", **rec)
    return rec

def main():
    session_t0 = time.time()
    log("start", gap_s=GAP_S)
    app = floo.App.lookup("perceptron-browser-session", create_if_missing=True)
    image = (floo.Image.debian_slim()
             .run_commands("pip install -q playwright && python3 -m playwright install --with-deps chromium"))
    t0 = time.time()
    sb = floo.Sandbox.create(app=app, image=image, cpu=2, memory=2048, timeout=1800)
    LOG["sandbox_id"] = sb.object_id
    LOG["create_wall_s"] = round(time.time() - t0, 3)
    log("sandbox_created", sandbox_id=sb.object_id, create_wall_s=LOG["create_wall_s"])
    try:
        sb.filesystem.write_text(open(os.path.join(HERE, "session_phase.py")).read(),
                                 "/session/session_phase.py")
        log("phase_script_written")
        run_phase(sb, "1")
        log("gap_start", gap_s=GAP_S)
        gap_t0 = time.time()
        time.sleep(GAP_S)
        LOG["gap_actual_s"] = round(time.time() - gap_t0, 3)
        try:
            files = sb.filesystem.list_files("/session/out")
            names = [getattr(f, "path", str(f)) for f in files]
            LOG["files_after_gap"] = names
            log("files_listed_after_gap", files=names)
        except Exception as e:
            log("list_after_gap_failed", error=f"{type(e).__name__}: {e}")
        log("gap_end")
        run_phase(sb, "2")
        for name in ["phase1_screenshot.png", "phase2_screenshot.png", "extracted.json"]:
            try:
                data = sb.filesystem.read_bytes(f"/session/out/{name}")
                with open(os.path.join(HERE, name), "wb") as f:
                    f.write(data)
                log("artifact_saved_locally", file=name, bytes=len(data))
            except Exception as e:
                log("artifact_readback_failed", file=name, error=f"{type(e).__name__}: {e}")
    finally:
        LOG["session_wall_s"] = round(time.time() - session_t0, 3)
        sb.terminate()
        log("terminate_called", sandbox_id=sb.object_id,
            session_wall_s=LOG["session_wall_s"])
    time.sleep(3)
    try:
        remaining = [s.object_id for s in floo.Sandbox.list()]
        LOG["target_present_after_terminate"] = sb.object_id in remaining
        log("list_after_terminate", target_present=LOG["target_present_after_terminate"])
    except Exception as e:
        log("list_after_terminate_failed", error=f"{type(e).__name__}: {e}")
    log("done")
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(LOG, f, indent=2, default=str)

if __name__ == "__main__":
    main()
