# Intro

A very simple image dithering tool to get that "vintage digital" look with a splash of color (WIP). Here is an example (command: `./main.py input.png -o output.png`):

![input.jpg](input.jpg)

![output.jpg](output.jpg)

# Installation

Make sure that you have installed [imagemagick](https://imagemagick.org/index.php).

```bash
sudo apt update
sudo apt install imagemagick
```

Then, you're good to run the script.

# Usage

```bash
usage: main.py [-h] [-o OUTPUT] [-c COLOR] [-d DITHER] input

Apply halftone dithering to an image using ImageMagick.

positional arguments:
  input                Path to input image

options:
  -h, --help           show this help message and exit
  -o, --output OUTPUT  Path to output image
  -c, --color COLOR    Monochrome tint color (default: teal)
  -d, --dither DITHER  Ordered dither pattern (e.g. o8x8, o4x4, h8x8a)
```

For more information on settings for the `--dither` option, visit [this site.](https://legacy.imagemagick.org/Usage/bugs/ordered-dither/)