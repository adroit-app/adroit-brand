#!/usr/bin/env bash
# Renders every SVG in logo/ into png/ as <name>-<width>x<height>.png.
# Needs rsvg-convert and oxipng; the Nix dev shell has both:
#   nix develop -c scripts/png.sh
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
out="$root/png"
rm -rf "$out"
mkdir -p "$out"

# render <svg> <width> <height>
render() {
  local name
  name="$(basename "$1" .svg)"
  rsvg-convert -w "$2" -h "$3" -o "$out/$name-$2x$3.png" "$1"
}

# The small marks at the size they are drawn for and at twice that.
for size in 16 32; do
  render "$root/logo/adroit-mark-16.svg" "$size" "$size"
done
for size in 32 64; do
  render "$root/logo/adroit-mark-32.svg" "$size" "$size"
done

for svg in "$root"/logo/adroit-mark.svg "$root"/logo/adroit-mark-light.svg "$root"/logo/adroit-icon.svg; do
  for size in 64 128 256 512 1024; do
    render "$svg" "$size" "$size"
  done
done

# The wordmark logos at one, two, four and eight times their SVG size.
for svg in "$root"/logo/adroit-logo-horizontal*.svg; do
  for size in 277x100 555x200 1109x400 2219x800; do
    render "$svg" "${size%x*}" "${size#*x}"
  done
done
for svg in "$root"/logo/adroit-logo-vertical*.svg; do
  for size in 103x133 206x266 411x532 823x1064; do
    render "$svg" "${size%x*}" "${size#*x}"
  done
done

# Lossless; keeps the files the same pixels, only smaller.
oxipng --quiet --opt max --strip safe "$out"/*.png
