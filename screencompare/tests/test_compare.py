import pytest
from PIL import Image

from screencompare import ScreenshotMismatch, assert_screenshot, compare
from screencompare.cli import main


def img(size=(20, 10), dot=None, color=(255, 255, 255)):
    image = Image.new("RGB", size, color)
    if dot:
        image.putpixel(dot, (0, 0, 0))
    return image


def test_identical_passes(tmp_path):
    result = compare(img(), img(), output_dir=tmp_path)
    assert result.passed and result.diff_pixels == 0 and result.report_path.exists()


def test_one_pixel_fails(tmp_path):
    result = compare(img(), img(dot=(3, 3)), output_dir=tmp_path)
    assert not result and result.diff_pixels == 1
    with pytest.raises(ScreenshotMismatch):
        assert_screenshot(img(), img(dot=(3, 3)), output_dir=tmp_path)


def test_thresholds_and_ignore(tmp_path):
    changed = img(dot=(3, 3))
    assert compare(img(), changed, output_dir=tmp_path, max_diff_percent=1)
    assert compare(img(), changed, output_dir=tmp_path, ignore_regions=[(2, 2, 3, 3)])
    assert compare(img(), img(color=(250, 250, 250)), output_dir=tmp_path, tolerance=5)


def test_size_mismatch_always_fails(tmp_path):
    assert not compare(img(), img((21, 10)), output_dir=tmp_path, max_diff_percent=100)


def test_cli_exit_codes(tmp_path):
    a, b = tmp_path / "a.png", tmp_path / "b.png"
    img().save(a)
    img(dot=(1, 1)).save(b)
    out = ["--output-dir", str(tmp_path)]
    assert main([str(a), str(a), *out]) == 0
    assert main([str(a), str(b), *out]) == 1
    assert main([str(tmp_path / "missing.png"), str(a), *out]) == 2
