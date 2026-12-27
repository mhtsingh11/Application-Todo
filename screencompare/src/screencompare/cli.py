"""Exit codes: 0 passed, 1 failed, 2 could not run. Lets Java or any CI call the tool."""
import argparse
import sys

from .core import compare


def main(argv=None):
    p = argparse.ArgumentParser(prog="screencompare")
    p.add_argument("baseline")
    p.add_argument("actual", help='image path, or "desktop" for a live capture')
    p.add_argument("--name", default="screenshot")
    p.add_argument("--output-dir", default="screenshot-reports")
    p.add_argument("--tolerance", type=int, default=0)
    p.add_argument("--max-diff-percent", type=float, default=0.0)
    p.add_argument("--ignore", action="append", default=[], metavar="X,Y,W,H")
    p.add_argument("--update-baseline", action="store_true")
    args = vars(p.parse_args(argv))
    try:
        regions = []
        for text in args.pop("ignore"):
            values = tuple(int(v) for v in text.split(","))
            if len(values) != 4:
                raise ValueError("--ignore needs X,Y,W,H")
            regions.append(values)
        result = compare(ignore_regions=regions, **args)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(f"{'PASSED' if result else 'FAILED'}: {result.message}\nReport: {result.report_path}")
    return 0 if result else 1


if __name__ == "__main__":
    sys.exit(main())
