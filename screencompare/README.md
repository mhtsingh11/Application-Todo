# screencompare

Pixel-by-pixel screenshot comparison with a self-contained HTML report.

## Install
    pip install .                 # or: pip install ".[desktop]" / ".[selenium]" / ".[playwright]"

From another project: `pip install /path/to/screencompare` or a Git URL (`pip install git+https://...`).

## Python
```python
from screencompare import compare, assert_screenshot

compare("baseline.png", "current.png")          # two files
compare("baseline.png", driver)                 # live Selenium/Appium
compare("baseline.png", page)                   # live Playwright (sync API)
compare("baseline.png", "desktop")              # live desktop (primary monitor)

result = compare("baseline.png", driver, name="login",
                 tolerance=5, max_diff_percent=0.1,
                 ignore_regions=[(0, 0, 200, 40)])   # e.g. a clock
print(result.passed, result.message, result.report_path)

assert_screenshot("baseline.png", driver)       # raises on failure
```
Record or refresh a baseline with `update_baseline=True`. A missing baseline is an error, never a silent pass.

## Command line (and Java)
    screencompare baseline.png current.png --tolerance 5 --ignore 0,0,200,40

Exit code: 0 passed, 1 failed, 2 error. From Java:
```java
Process p = new ProcessBuilder("screencompare", "baseline.png", "current.png")
        .inheritIO().start();
boolean passed = p.waitFor() == 0;
```

## Tips
Capture baselines on the same OS, browser, window size and display scaling as your test runs.

## Tests
    pip install ".[test]" && pytest
