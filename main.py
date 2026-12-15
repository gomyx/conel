"""conel - apt cache for Dockerfiles, in Python"""
import sys

def run(args: list[str]) -> int:
    print("conel: apt-cache ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
