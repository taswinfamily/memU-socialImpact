import sys
import argparse
from impactmind import _rust_entry

def main():
    parser = argparse.ArgumentParser(description="ImpactMind CLI")
    parser.add_argument("--version", action="store_true", help="Show version information")
    parser.add_argument("--info", action="store_true", help="Show ImpactMind information")

    args = parser.parse_args()

    if args.version:
        print(_rust_entry())
        sys.exit(0)

    if args.info:
        print("ImpactMind: 24/7 Always-On Proactive Memory for AI Agents")
        print("Package: impactmind")
        print("Version: 1.4.0")
        print("For more information, visit: https://github.com/ImpactMind/ImpactMind")
        sys.exit(0)

    parser.print_help()

if __name__ == "__main__":
    main()
