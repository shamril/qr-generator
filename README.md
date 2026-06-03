# QR Code Generator

A simple Python CLI tool to generate QR codes from any URL or text and save them as image files.

## Clone the Repository

```bash
git clone https://github.com/shamril/qr-generator.git
cd qr-generator
```

## Setup

**1. Create and activate a virtual environment (recommended)**

```bash
python -m venv venv
source venv/bin/activate
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

## Run & Generate a QR Code

```bash
python qr_generator.py
```

You will be prompted for:

1. **Link** — the URL or text to encode (e.g. `https://example.com`)
2. **Output file name** — the filename to save the image (e.g. `my_qr.png`), or press **Enter** to use the default `qrcode.png`

### Example

```
Enter the link you want to convert to a QR code: https://github.com
Enter the output file name (e.g., my_qr.png) or press Enter to use default: github_qr
Success! QR code for 'https://github.com' has been saved as 'github_qr.png'.
```

The generated QR code image will be saved in the current directory.

## Requirements

- Python 3.7+
- [qrcode](https://pypi.org/project/qrcode/) 8.2
- [Pillow](https://pypi.org/project/Pillow/) 12.2.0
