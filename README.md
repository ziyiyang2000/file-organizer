# File Organizer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)

A lightweight Python CLI that organizes files in a directory by file extension or modification date.

## Features

- Organize by extension (for example `pdf/`, `png/`, `no_extension/`)
- Organize by date (`year/month` folders based on modification time)
- Dry-run mode to preview moves without changing anything

## Installation

```bash
git clone https://github.com/ziyiyang2000/file-organizer.git
cd file-organizer
pip install -e .
```

## Usage

```bash
# Organize by extension
file-organizer /path/to/folder --by extension

# Organize by date
file-organizer /path/to/folder --by date

# Preview only
file-organizer /path/to/folder --by extension --dry-run

# Without installing the entry point
python -m file_organizer.cli /path/to/folder --by extension --dry-run
```

## Project structure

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

See [CONTRIBUTING.md](CONTRIBUTING.md). Issues and pull requests are welcome.

## License

MIT © Ziyi Yang
