import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import numpy as np
from PIL import Image

from .capture import load
from .report import write_report


@dataclass
class CompareResult:
    name: str
    passed: bool
    message: str
    diff_pixels: int
    total_pixels: int
    diff_percent: float
    report_path: Path

    def __bool__(self):
        return self.passed


class ScreenshotMismatch(AssertionError):
    pass


def _pad(img, size):
    canvas = np.zeros((size[1], size[0], 4), dtype=np.int16)
    canvas[: img.height, : img.width] = np.asarray(img)
    return canvas


def compare(baseline, actual, name="screenshot", output_dir="screenshot-reports",
            tolerance=0, max_diff_percent=0.0, ignore_regions=(),
            update_baseline=False) -> CompareResult:
    """Compare two screenshots pixel by pixel and write an HTML report.

    tolerance: allowed difference per colour channel, 0-255.
    max_diff_percent: allowed share of differing pixels, 0-100.
    ignore_regions: [(x, y, width, height), ...] in image pixels.
    update_baseline: save `actual` over the baseline file and pass.
    """
    if not 0 <= tolerance <= 255:
        raise ValueError("tolerance must be between 0 and 255")
    if not 0 <= max_diff_percent <= 100:
        raise ValueError("max_diff_percent must be between 0 and 100")

    act = load(actual)
    if update_baseline:
        if not isinstance(baseline, (str, Path)):
            raise ValueError("update_baseline needs a baseline file path")
        Path(baseline).parent.mkdir(parents=True, exist_ok=True)
        act.save(baseline)
    base = load(baseline)  # a missing baseline raises FileNotFoundError

    size = (max(base.width, act.width), max(base.height, act.height))
    a, b = _pad(base, size), _pad(act, size)
    changed = (np.abs(a - b) > tolerance).any(axis=2)

    # Pixels present in only one image always count as different
    for img in (base, act):
        outside = np.ones(changed.shape, dtype=bool)
        outside[: img.height, : img.width] = False
        changed |= outside

    ignored = np.zeros(changed.shape, dtype=bool)
    for x, y, w, h in ignore_regions:
        ignored[max(y, 0): max(y + h, 0), max(x, 0): max(x + w, 0)] = True
    changed &= ~ignored

    total = int((~ignored).sum())
    if total == 0:
        raise ValueError("ignore_regions cover the whole image; nothing to compare")
    count = int(changed.sum())
    percent = 100.0 * count / total

    same_size = base.size == act.size
    passed = same_size and percent <= max_diff_percent
    if not same_size:
        message = f"Size mismatch: baseline {base.width}x{base.height}, actual {act.width}x{act.height}"
    else:
        message = f"{count} of {total} pixels differ ({percent:.4f}%)"

    # Diff image: faded actual, changed pixels red, ignored areas blue
    diff = np.asarray(act.convert("L").crop((0, 0) + size), dtype=np.float32)
    diff = np.repeat((diff * 0.3 + 178)[:, :, None], 3, axis=2).astype(np.uint8)
    diff[ignored] = (150, 180, 255)
    diff[changed] = (255, 0, 60)

    safe = re.sub(r"[^\w.-]+", "_", name)
    report = Path(output_dir) / f"{safe}.html"
    result = CompareResult(name, passed, message, count, total, percent, report)
    write_report(result, base, act, Image.fromarray(diff))
    return result


def assert_screenshot(baseline, actual, **kwargs) -> CompareResult:
    """Like compare(), but raises ScreenshotMismatch on failure (for test frameworks)."""
    result = compare(baseline, actual, **kwargs)
    if not result:
        raise ScreenshotMismatch(f"{result.name}: {result.message}. Report: {result.report_path}")
    return result
