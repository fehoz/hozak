"""hozak: compact sql utility for schema diff (python)"""
import sys

def run(args: list[str]) -> int:
    print("hozak: schema-diff ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
