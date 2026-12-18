import argparse
def format_duration(seconds):
    seconds = int(round(float(seconds)))
    sign = "-" if seconds < 0 else ""
    seconds = abs(seconds)
    h, rem = divmod(seconds, 3600); m, s = divmod(rem, 60)
    return f"{sign}{h}:{m:02d}:{s:02d}" if h else f"{sign}{m}:{s:02d}"
def parse_duration(text):
    parts = str(text).strip().split(":")
    if len(parts) == 1: return float(parts[0])
    total = 0.0
    for part in parts: total = total * 60 + float(part)
    return total
def main(argv=None):
    p = argparse.ArgumentParser(description="Convert seconds <-> duration")
    p.add_argument("value"); a = p.parse_args(argv)
    if ":" in a.value: print(parse_duration(a.value))
    else: print(format_duration(float(a.value)))
    return 0
if __name__ == "__main__": raise SystemExit(main())
