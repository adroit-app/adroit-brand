# adroit-brand

English | [日本語](README.ja.md)

The Adroit logo and the rules for using it.

The Adroit name and logo are **not** under an open source license. How you may use them is set out in the [Adroit Trademark Policy](TRADEMARKS.md); in short, you may use them to refer to Adroit itself, but not to name or brand anything else. This README describes the logo and how to display it. The Japanese versions of these documents are translations; the English versions govern.

## Logo

The logo is a crest — three arrows bound by one band inside a ring — and the wordmark "adroit". The SVG files in `logo/` are the originals. Every shape in them is merged into a single flattened path, so no renderer can show seams between shapes, and the wordmark is outlined so it renders the same without the typeface. `scripts/build.py` draws them from their geometry.

`png/` has each of them rendered at several sizes with a transparent background, named `<name>-<width>x<height>.png`; `scripts/png.sh` makes them from the SVGs.

### Meaning

- Three arrows: the many Claude Code sessions you work with at once.
- The band: one hand holding them together.
- Arrows pointing the same way: sending them all forward.

### Variants

| Variant          | On light backgrounds | On dark backgrounds | Use |
| ---------------- | -------------------- | ------------------- | --- |
| Mark             | <img src="logo/adroit-mark.svg" alt="Mark, for light backgrounds" width="64"> | <img src="logo/adroit-mark-light.svg" alt="Mark, for dark backgrounds" width="64"> | Symbols at 48px and above |
| Mark (32px)      | <img src="logo/adroit-mark-32.svg" alt="Mark drawn for 32px" width="32"> | — | Symbols around 32px |
| Mark (16px)      | <img src="logo/adroit-mark-16.svg" alt="Mark drawn for 16px" width="16"> | — | Symbols around 16px, such as favicons |
| App icon         | <img src="logo/adroit-icon.svg" alt="App icon" width="64"> | | Application and avatar icons |
| Vertical logo    | <img src="logo/adroit-logo-vertical.svg" alt="Vertical logo, for light backgrounds" width="100"> | <img src="logo/adroit-logo-vertical-light.svg" alt="Vertical logo, for dark backgrounds" width="100"> | Covers |
| Horizontal logo  | <img src="logo/adroit-logo-horizontal.svg" alt="Horizontal logo, for light backgrounds" width="200"> | <img src="logo/adroit-logo-horizontal-light.svg" alt="Horizontal logo, for dark backgrounds" width="200"> | Headers, banners |

The app icon carries its own background, so the same file serves on light and dark backgrounds.

### Colors

| Name  | Value   | Use |
| ----- | ------- | --- |
| Ink   | #1A1A1A | The logo on light backgrounds; the app icon's background |
| Paper | #F3EEE2 | The logo on dark backgrounds; the mark in the app icon |

### Typeface

The wordmark "adroit" is set in [Zen Old Mincho](https://github.com/google/fonts/tree/main/ofl/zenoldmincho) Medium, which is under the SIL Open Font License 1.1 and may be used for logo lettering. To redraw the SVGs, pass its file to `scripts/build.py`:

```sh
nix develop -c python3 scripts/build.py logo path/to/ZenOldMincho-Medium.ttf
```

## Rules for display

These rules apply on top of the [Adroit Trademark Policy](TRADEMARKS.md), which says when you may use the logo at all.

- Around 32px, use the 32px mark, and around 16px, the 16px mark. The fine arrows and vanes of the regular mark blur at small sizes.
- Do not stretch or squash it; keep the aspect ratio.
- Do not recolor it with colors not listed here.
- Do not change the placement or proportions of the mark and the wordmark.
