# adroit-brand

English | [日本語](README.ja.md)

<img src="docs/brand-overview.svg" alt="Adroit horizontal and vertical logos on light and dark backgrounds, and the app icon" width="960">

The Adroit logo and the rules for using it.

The Adroit name and logo are **not** under an open source license. How you may use them is set out in the [Adroit Trademark Policy](TRADEMARKS.md); in short, you may use them to refer to Adroit itself, but not to name or brand anything else. This README describes the logo and how to display it. The Japanese versions of these documents are translations; the English versions govern.

## Logo

The logo combines an A-shaped workbench mark with the wordmark "Adroit". The SVG files in `logo/` are the originals. The mark is flattened into a single path, and the wordmark is outlined so it renders the same without the typeface. `scripts/build.py` draws them from their geometry.

`png/` has each of them rendered at several sizes with a transparent background, named `<name>-<width>x<height>.png`; `scripts/png.sh` makes them from the SVGs.

### Meaning

- The A-shaped frame: the initial of Adroit and an open workspace.
- The central work surface: a shared place for multiple agents and their work.
- The workbench as a whole: a workspace that supports working with agents.

### Variants

| Variant          | On light backgrounds | On dark backgrounds | Use |
| ---------------- | -------------------- | ------------------- | --- |
| Mark             | <img src="logo/adroit-mark.svg" alt="Mark, for light backgrounds" width="64"> | <img src="logo/adroit-mark-light.svg" alt="Mark, for dark backgrounds" width="64"> | Symbols at 48px and above |
| Mark (32px)      | <img src="logo/adroit-mark-32.svg" alt="Mark at 32px" width="32"> | <img src="logo/adroit-mark-32-light.svg" alt="Mark at 32px on dark backgrounds" width="32"> | Symbols around 32px |
| Mark (16px)      | <img src="logo/adroit-mark-16.svg" alt="Mark at 16px" width="16"> | <img src="logo/adroit-mark-16-light.svg" alt="Mark at 16px on dark backgrounds" width="16"> | Symbols around 16px, such as favicons |
| App icon         | <img src="logo/adroit-icon.svg" alt="App icon" width="64"> | | Application and avatar icons |
| Vertical logo    | <img src="logo/adroit-logo-vertical.svg" alt="Vertical logo, for light backgrounds" width="100"> | <img src="logo/adroit-logo-vertical-light.svg" alt="Vertical logo, for dark backgrounds" width="100"> | Covers |
| Horizontal logo  | <img src="logo/adroit-logo-horizontal.svg" alt="Horizontal logo, for light backgrounds" width="200"> | <img src="logo/adroit-logo-horizontal-light.svg" alt="Horizontal logo, for dark backgrounds" width="200"> | Headers, banners |

The app icon carries its own background, so the same file serves on light and dark backgrounds.

The horizontal logo uses a 60% mark beside Outfit SemiBold lettering. The vertical logo uses a 130% mark centered in its own square, with a 10-unit gap below the square before the lettering. The vertical wordmark spans 84% of the square's width. Mark proportions refer to the regular mark's 100-unit canvas. Lettering uses the typeface's kerning and is aligned by its visible outlines. PNG lockups are rendered by height to preserve their aspect ratio.

The [usage guide](output/brand-guide.html) shows the finished identity, construction, small sizes, and application examples. The files under `concepts/` and the other comparison pages under `output/` are design studies, not the current logo assets.

### Colors

| Name  | Value   | Use |
| ----- | ------- | --- |
| Charcoal | #3B3D38 | The logo on light backgrounds; the app icon's background |
| Ivory    | #F1EDE2 | The logo on dark backgrounds; the mark in the app icon |

### Typeface

The wordmark "Adroit" is set in [Outfit](https://github.com/google/fonts/tree/main/ofl/outfit) SemiBold (weight 600), a sans-serif typeface. The variable font and its SIL Open Font License 1.1 are included in `fonts/Outfit/`. The generator selects weight 600 and outlines the lettering. To redraw the SVGs:

```sh
nix develop -c python3 scripts/build.py logo
nix develop -c scripts/png.sh
python3 scripts/brand_guide.py
```

Check lettering geometry with `nix develop -c python3 -m unittest discover -s tests`.

## Rules for display

These rules apply on top of the [Adroit Trademark Policy](TRADEMARKS.md), which says when you may use the logo at all.

- Use the 16px and 32px marks at their intended sizes. Their upright edges and work surfaces are aligned to the output grid.
- Leave clear space at least as large as the height of the mark's central work surface.
- Keep the horizontal logo at least 120px wide and the vertical logo at least 80px wide. Use the mark alone when less space is available.
- Do not stretch or squash it; keep the aspect ratio.
- Do not recolor it with colors not listed here.
- Do not change the placement or proportions of the mark and the wordmark.
