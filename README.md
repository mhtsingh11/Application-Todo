# screencompare

Pixel-by-pixel screenshot testing for Python automation scripts. It compares a saved
baseline with an image file or a live capture, returns pass or fail, and writes a
self-contained HTML report.

## Requirements
- Python 3.8 or newer
- Pillow and NumPy (installed automatically)

## Installation
Run from the project folder:

```bash
pip install .                  # image files only
pip install ".[selenium]"      # Selenium
pip install ".[playwright]"    # Playwright (then: playwright install)
pip install ".[desktop]"       # live desktop capture
```

To use it as a dependency of another project, add its path or Git URL to that
project's `requirements.txt`.

## Quick start
```python
from screencompare import assert_screenshot

# First run: record the baseline, then check the image looks right
assert_screenshot("baselines/login.png", driver, name="login", update_baseline=True)

# Later runs: compare against it
assert_screenshot("baselines/login.png", driver, name="login")
```
Remove `update_baseline=True` after recording. If left in, the test always overwrites
the baseline and passes.

## Screenshot sources
| Source | Value to pass as `actual` |
|---|---|
| Image file | `"current.png"` |
| PNG bytes or Pillow image | the object |
| Selenium / Appium driver or element | `driver`, `element` |
| Playwright (sync API) page or locator | `page`, `locator` |
| Primary monitor | `"desktop"` |
| Custom capture | a function with no arguments that returns any of the above |

## API
- `compare(baseline, actual, ...)` returns a `CompareResult`.
- `assert_screenshot(baseline, actual, ...)` raises `ScreenshotMismatch` on failure.

| Option | Default | Meaning |
|---|---|---|
| `name` | `"screenshot"` | Report file name |
| `output_dir` | `"screenshot-reports"` | Report folder |
| `tolerance` | `0` | Allowed difference per colour channel (0–255) |
| `max_diff_percent` | `0.0` | Allowed share of changed pixels (0–100) |
| `ignore_regions` | `()` | List of `(x, y, width, height)` in image pixels |
| `update_baseline` | `False` | Overwrite the baseline with the actual image |

Use a different `name` for each check, or later reports overwrite earlier ones.

`CompareResult` has `name`, `passed`, `message`, `diff_pixels`, `total_pixels`,
`diff_percent` and `report_path`.

## pytest example
```python
from screencompare import assert_screenshot

def test_home(page):  # "page" fixture comes from pytest-playwright
    page.goto("https://example.com")
    assert_screenshot("baselines/home.png", page, name="home")
```

## Command line
```bash
screencompare baseline.png current.png --name home --tolerance 5 \
    --max-diff-percent 0.1 --ignore 0,0,200,40
```
`--ignore` can be repeated. Other options: `--output-dir`, `--update-baseline`.

Exit codes: `0` passed, `1` failed, `2` could not run.

## Calling from Java
`screencompare` must be installed and on the PATH.

```java
Process p = new ProcessBuilder("screencompare", "baseline.png", "current.png")
        .inheritIO()
        .start();
boolean passed = p.waitFor() == 0;
```

## HTML report
Shows pass or fail, the baseline, actual and difference images (red = changed,
blue = ignored) and an overlay slider. Click an image to download it.

## Troubleshooting
| Problem | Fix |
|---|---|
| `FileNotFoundError` for the baseline | Record it with `update_baseline=True` |
| Size mismatch | Use the same window size and display scaling as the baseline |
| Small differences between machines | Record baselines on the test machine, or raise `tolerance` |
| Clocks, ads or animations cause failures | Add `ignore_regions` or disable animations |

## Running the tests
```bash
pip install ".[test]"
pytest
```
