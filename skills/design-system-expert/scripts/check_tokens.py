#!/usr/bin/env python3
"""Check explicitly declared WCAG contrast pairs in a resolved hex token manifest."""
import argparse
import json
import math
import re
import sys
from pathlib import Path


def luminance(value):
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise ValueError(f"expected opaque #RRGGBB, got {value!r}")
    channels = [int(value[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return sum(c * w for c, w in zip(linear, (0.2126, 0.7152, 0.0722)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("manifest must be an object")
        colors, pairs = data.get("colors"), data.get("contrast")
        if not isinstance(colors, dict) or not colors or not isinstance(pairs, list) or not pairs:
            raise ValueError("nonempty colors object and contrast array required")
        values = {name: luminance(value) for name, value in colors.items()}
        failures = 0
        for pair in pairs:
            if not isinstance(pair, dict):
                raise ValueError("each contrast pair must be an object")
            fg, bg, minimum = pair["foreground"], pair["background"], pair["minimum"]
            if not isinstance(fg, str) or not isinstance(bg, str):
                raise ValueError("foreground and background must be token names")
            if isinstance(minimum, bool) or not isinstance(minimum, (float, int)) or not math.isfinite(minimum) or not 1 <= minimum <= 21:
                raise ValueError("minimum must be a finite contrast ratio from 1 to 21")
            a, b = sorted((values[fg], values[bg]))
            ratio = (b + 0.05) / (a + 0.05)
            passed = ratio >= minimum
            failures += not passed
            print(f"{'PASS' if passed else 'FAIL'} {fg}/{bg}: {ratio:.2f}:1 (minimum {minimum}:1)")
        return int(bool(failures))
    except (OSError, ValueError, KeyError) as error:
        print(f"Invalid manifest: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
