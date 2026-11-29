"""Command line interface."""

import argparse
import sys
from .organizer import FileOrganizer


def main():
    parser = argparse.ArgumentParser(description="Organize files by extension or date.")
    parser.add_argument("directory", help="Directory to organize")
    parser.add_argument("--by", choices=["extension", "date"], default="extension", help="Organization method")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without moving files")
    args = parser.parse_args()

    try:
        organizer = FileOrganizer(args.directory, dry_run=args.dry_run)
        if args.by == "extension":
            results = organizer.organize_by_extension()
        else:
            results = organizer.organize_by_date()

        print(f"Organized {len(results)} files{' (dry run)' if args.dry_run else ''}:")
        for line in results:
            print(f"  {line}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
