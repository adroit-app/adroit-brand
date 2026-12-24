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

# Lockups have different aspect ratios; render by height without stretching.
render_lockup() {
  local name temporary width
  name="$(basename "$1" .svg)"
  temporary="$out/$name-render.png"
  rsvg-convert -h "$2" -o "$temporary" "$1"
  width="$(python3 -c 'import struct, sys; print(struct.unpack(">II", open(sys.argv[1], "rb").read(24)[16:24])[0])' "$temporary")"
  mv "$temporary" "$out/$name-${width}x$2.png"
}

# The small marks at the size they are drawn for and at twice that.
for size in 16 32; do
  render "$root/logo/adroit-mark-16.svg" "$size" "$size"
  render "$root/logo/adroit-mark-16-light.svg" "$size" "$size"
done
for size in 32 64; do
  render "$root/logo/adroit-mark-32.svg" "$size" "$size"
  render "$root/logo/adroit-mark-32-light.svg" "$size" "$size"
done

for svg in "$root"/logo/adroit-mark.svg "$root"/logo/adroit-mark-light.svg "$root"/logo/adroit-icon.svg; do
  for size in 64 128 256 512 1024; do
    render "$svg" "$size" "$size"
  done
done

# GitHub and others round an avatar themselves, so its ground runs to the edges.
square="$(mktemp -d)"
trap 'rm -rf "$square"' EXIT
perl -pe 's/ rx="[0-9.]+"//' "$root/logo/adroit-icon.svg" >"$square/adroit-icon-square.svg"
for size in 512 1024; do
  render "$square/adroit-icon-square.svg" "$size" "$size"
done

# Preserve each lockup's proportions at the existing export heights.
for svg in "$root"/logo/adroit-logo-horizontal*.svg; do
  for height in 100 200 400 800; do
    render_lockup "$svg" "$height"
  done
done
for svg in "$root"/logo/adroit-logo-vertical*.svg; do
  for height in 133 266 532 1064; do
    render_lockup "$svg" "$height"
  done
done

# Lossless; keeps the files the same pixels, only smaller.
oxipng --quiet --opt max --strip safe "$out"/*.png
