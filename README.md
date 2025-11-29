# PDF Compressor

A fast and efficient Python tool to compress PDF files while maintaining quality. Built with pikepdf for reliable compression.

## Prerequisites

- **Python 3.9 or higher**
- **Poetry** (Python dependency manager)
  - Install Poetry: https://python-poetry.org/docs/#installation
- **pip** (usually comes with Python)

## Installation

### 1. Clone or navigate to the project directory

```bash
cd /Users/dominikhahn/dev/workspace/pdf-compressor
```

### 2. Install dependencies with Poetry

```bash
poetry install
```

This will create a virtual environment and install all required packages.

## Usage

### Basic compression with default settings

```bash
poetry run pdf-compress input.pdf
```

This creates `input_compressed.pdf` in the same directory with medium quality compression.

### Specify output file

```bash
poetry run pdf-compress input.pdf --output output.pdf
```

or

```bash
poetry run pdf-compress input.pdf -o output.pdf
```

### Set compression quality

```bash
poetry run pdf-compress input.pdf --quality high
```

Compression quality options:
- **low** - Maximum compression, fastest processing
- **medium** - Balanced compression and quality (default)
- **high** - Best quality, slower processing

### Combined example

```bash
poetry run pdf-compress large_document.pdf -o compressed_document.pdf -q high
```

### View help

```bash
poetry run pdf-compress --help
```

## Features

- ✓ Multiple compression quality levels
- ✓ Batch processing support
- ✓ Displays compression statistics (original size, compressed size, reduction percentage)
- ✓ Simple CLI interface
- ✓ Cross-platform (Windows, macOS, Linux)

## Development

### Run tests

```bash
poetry run pytest
```

### Format code with Black

```bash
poetry run black pdf_compressor/
```

### Lint code with Flake8

```bash
poetry run flake8 pdf_compressor/
```

## Project Structure

```
pdf-compressor/
├── pyproject.toml              # Poetry configuration
├── README.md                   # This file
├── .gitignore                  # Git ignore rules
├── pdf_compressor/
│   ├── __init__.py            # Package initialization
│   └── main.py                # CLI entry point and compression logic
└── tests/
    ├── __init__.py            # Tests package
    └── test_compressor.py     # Unit tests
```

## Dependencies

- **pikepdf** (^8.0.0) - PDF manipulation and compression
- **click** (^8.1.0) - CLI framework
- **pytest** (^7.4.0) - Testing framework
- **black** (^23.0.0) - Code formatter
- **flake8** (^6.0.0) - Code linter

## Troubleshooting

### Poetry command not found

Make sure Poetry is installed and added to your PATH:
```bash
pip install poetry
```

### Permission denied on macOS/Linux

Make sure you have execution permissions:
```bash
chmod +x /Users/dominikhahn/dev/workspace/pdf-compressor
```

### PDF file not found

Ensure the PDF file path is correct and the file exists.

## License

MIT

## Support

For issues and feature requests, please create an issue in the project repository.