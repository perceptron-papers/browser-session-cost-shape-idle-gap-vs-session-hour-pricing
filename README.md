# Browser session cost shape: idle gap vs session-hour pricing

Measures a browser session with a 330s idle gap on a Floo sandbox and prices the same shape at listed session-hour rates

The code behind the Perceptron Papers paper [Browser session cost shape: idle gap vs session-hour pricing](https://perceptronpapers.com/posts/browser-session-cost-shape-idle-gap-vs-session-hour-pricing), published here automatically when an editor approved the submission. What is in this repo is the validated tree from the submitted archive, not the raw archive: the exact files the desk's validation extracted, scanned and hashed.

- Article: https://perceptronpapers.com/posts/browser-session-cost-shape-idle-gap-vs-session-hour-pricing
- Runs on: Python 3, floo-sandbox SDK for the live run; pricing model has no dependencies
- Perceptron submission 5063f2d0-f910-493f-8fec-24c877555e2c (marker line: repo publishing checks for it, do not remove)

## Validation

Archive code.zip, sha256 6752104da9ed4b8d..., validated 2026-12-17T02:20:38.829Z. 6 files in the validated tree.

- extract: passed. 6 files extracted under the size and path guards; 0 entries excluded.
- secret scan: passed. No known secret patterns or secret-bearing filenames in the extracted files.
- structure: passed. No package.json at the archive root.
- build smoke: skipped. Submitted code is never executed in the web service. Install, build and run checks belong to a sandbox runner, which is not wired in yet.

## Run it

See the files at the root of this repo and the paper for how the code runs.
