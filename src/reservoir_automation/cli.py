from __future__ import annotations

import argparse
import logging

from .processor import process_file


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Clean and report reservoir gauge data.")
    parser.add_argument("--input", required=True, help="Path to raw gauge CSV file")
    parser.add_argument("--config", default="config/settings.yaml", help="Path to YAML config")
    parser.add_argument("--output", default="output", help="Output directory")
    return parser.parse_args()


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )
    args = parse_args()
    result = process_file(args.input, args.config, args.output)

    print("Processing completed successfully")
    print(f"CSV output: {result['csv']}")
    print(f"Excel output: {result['excel']}")
    print(f"Summary output: {result['summary']}")


if __name__ == "__main__":
    main()
