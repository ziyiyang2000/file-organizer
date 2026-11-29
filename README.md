# File Organizer 📁

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

A lightweight, well-structured Python CLI tool to organize files in a directory by file extension or modification date.

## Features
- Organize by extension (e.g. images/, documents/, code/)
- Organize by date (year/month folders)
- Dry-run mode to preview changes
- Configurable ignore patterns
- Clear logging and error handling

## Installation
```bash
git clone https://github.com/ziyiyang2000/file-organizer.git
cd file-organizer
pip install -e .
```

Or just run the script directly.

## Usage
```bash
# Organize by extension
python -m file_organizer /path/to/folder --by extension

# Organize by date
python -m file_organizer /path/to/folder --by date

# Dry run (preview only)
python -m file_organizer /path/to/folder --by extension --dry-run
```

## Project Structure
```
file_organizer/
├── __init__.py
├── organizer.py
├── cli.py
└── utils.py
tests/
└── test_organizer.py
```

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). PRs and issues welcome!

## License
MIT © Ziyi Yang
