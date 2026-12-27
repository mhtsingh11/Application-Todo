"""Turn any supported screenshot source into an RGBA Pillow image."""
import io
import os

from PIL import Image


def load(source) -> Image.Image:
    """Accepts a file path, PNG bytes, PIL image, Selenium driver/element,
    Playwright (sync) page/locator, a zero-argument callable, or "desktop"."""
    if isinstance(source, Image.Image):
        return source.convert("RGBA")
    if isinstance(source, str) and source == "desktop":
        return _desktop()
    if isinstance(source, (str, os.PathLike)):
        with Image.open(source) as img:
            return img.convert("RGBA")
    if isinstance(source, (bytes, bytearray)):
        return load(Image.open(io.BytesIO(source)))
    if hasattr(source, "get_screenshot_as_png"):  # Selenium / Appium driver
        return load(source.get_screenshot_as_png())
    if hasattr(source, "screenshot_as_png"):  # Selenium element
        return load(source.screenshot_as_png)
    if hasattr(source, "screenshot"):  # Playwright page or locator
        return load(source.screenshot())
    if callable(source):
        return load(source())
    raise TypeError(f"Unsupported screenshot source: {type(source).__name__}")


def _desktop() -> Image.Image:
    try:
        import mss
    except ImportError as exc:
        raise RuntimeError("Desktop capture needs: pip install 'screencompare[desktop]'") from exc
    with mss.mss() as sct:
        shot = sct.grab(sct.monitors[1])  # primary monitor
        return Image.frombytes("RGB", shot.size, shot.rgb).convert("RGBA")
