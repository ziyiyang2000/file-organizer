"""Command line interface."""

import argparse
import sys

from .organizer import FileOrganizer


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Organize files by extension or date.")
    parser.add_argument("directory", help="Directory to organize")
    parser.add_argument("--by", choices=["extension", "date"], default="extension", help="Organization method")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without moving files")
    parser.add_argument(
        "--include-hidden",
        action="store_true",
        help="Also organize dotfiles (skipped by default)",
    )
    args = parser.parse_args(argv)

    try:
        organizer = FileOrganizer(
            args.directory, dry_run=args.dry_run, include_hidden=args.include_hidden
        )
        if args.by == "extension":
            results = organizer.organize_by_extension()
        else:
            results = organizer.organize_by_date()

        if not results:
            print("No files to organize.")
            return 0
        print(f"Organized {len(results)} files{' (dry run)' if args.dry_run else ''}:")
        for line in results:
            print(f"  {line}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
