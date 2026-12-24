# adroit-brand

English | [日本語](README.ja.md)

<img src="docs/brand-overview.svg" alt="Adroit horizontal and vertical logos on light and dark backgrounds, and the app icon" width="960">

The Adroit logo and the rules for using it.

The Adroit name and logo are **not** under an open source license. How you may use them is set out in the [Adroit Trademark Policy](TRADEMARKS.md); in short, you may use them to refer to Adroit itself, but not to name or brand anything else. This README describes the logo and how to display it. The Japanese versions of these documents are translations; the English versions govern.

## Logo

The logo combines a mark, an A cut into panes, with the wordmark "Adroit". The wordmark is outlined so it renders the same without the typeface.

The SVG files in `logo/` are exact copies of the ones in the [Adroit repository](https://github.com/adroit-app/Adroit/tree/main/assets/logo), where `scripts/logo.ts` draws them together with the icons of each app. The geometry is kept only there, so that the logo here and the logo in the app cannot differ; `scripts/sync_logo.py` copies the files.

`png/` has each of them rendered at several sizes with a transparent background, named `<name>-<width>x<height>.png`; `scripts/png.sh` makes them from the SVGs. `adroit-icon-square-*.png` is the app icon with its background running to the edges, for services such as GitHub that round the corners of an avatar themselves.

### Meaning

- The A: the initial of Adroit.
- The panes: sessions side by side in splits, as they stand in the Adroit window.
- The pane in vermilion, or in white on the app icon: the session at hand.

### Variants

| Variant          | On light backgrounds | On dark backgrounds | Use |
| ---------------- | -------------------- | ------------------- | --- |
| Mark             | <img src="logo/adroit-mark.svg" alt="Mark, for light backgrounds" width="64"> | <img src="logo/adroit-mark-light.svg" alt="Mark, for dark backgrounds" width="64"> | Symbols at 48px and above |
| Mark (32px)      | <img src="logo/adroit-mark-32.svg" alt="Mark at 32px" width="32"> | <img src="logo/adroit-mark-32-light.svg" alt="Mark at 32px on dark backgrounds" width="32"> | Symbols around 32px |
| Mark (16px)      | <img src="logo/adroit-mark-16.svg" alt="Mark at 16px" width="16"> | <img src="logo/adroit-mark-16-light.svg" alt="Mark at 16px on dark backgrounds" width="16"> | Symbols around 16px, such as favicons |
| App icon         | <img src="logo/adroit-icon.svg" alt="App icon" width="64"> | | Application and avatar icons at 48px and above |
| Vertical logo    | <img src="logo/adroit-logo-vertical.svg" alt="Vertical logo, for light backgrounds" width="100"> | <img src="logo/adroit-logo-vertical-light.svg" alt="Vertical logo, for dark backgrounds" width="100"> | Covers |
| Horizontal logo  | <img src="logo/adroit-logo-horizontal.svg" alt="Horizontal logo, for light backgrounds" width="200"> | <img src="logo/adroit-logo-horizontal-light.svg" alt="Horizontal logo, for dark backgrounds" width="200"> | Headers, banners |

The app icon carries its own background, so the same file serves on light and dark backgrounds.

In the horizontal logo, the mark stands on the baseline of the wordmark and is 1.18 times as tall as its capitals. In the vertical logo, the mark is centered above the wordmark and is 68% as wide. PNG lockups are rendered by height to preserve their aspect ratio.

The [usage guide](output/brand-guide.html) shows the finished identity, construction, small sizes, and application examples. The files under `concepts/` and the other comparison pages under `output/` are design studies, not the current logo assets.

### Colors

| Name  | Value   | Use |
| ----- | ------- | --- |
| Vermilion | #F2542D | The current pane on any background; the app icon's background |
| Ink       | #1B1014 | The other panes and the wordmark on light backgrounds; the other panes in the app icon |
| Paper     | #F5F5F2 | The other panes and the wordmark on dark backgrounds |
| White     | #FFFFFF | The current pane in the app icon |

### Typeface

The wordmark "Adroit" is set in [Instrument Sans](https://github.com/google/fonts/tree/main/ofl/instrumentsans) SemiBold (weight 600), a sans-serif typeface under the SIL Open Font License 1.1. The files hold its outlines only, so the font is not needed and not included. The fonts in `fonts/` belong to the design studies.

### Updating the files

Change the logo in the Adroit repository. Then, with a clone of it whose `origin/main` is up to date:

```sh
python3 scripts/sync_logo.py <path to the Adroit clone>
nix develop -c scripts/png.sh
nix develop -c python3 scripts/brand_guide.py
```

`scripts/sync_logo.py --check` only reports whether `logo/` differs. Check the drawings, and the sizes, proportions and colors stated here, with `nix develop -c python3 -m unittest discover -s tests`.

## Rules for display

These rules apply on top of the [Adroit Trademark Policy](TRADEMARKS.md), which says when you may use the logo at all.

- Use the 16px and 32px marks at their intended sizes. Their upright and level edges fall on whole pixels, which keeps the gaps between the panes sharp.
- Leave clear space of at least half the height of the colored pane, measured from the drawing. The margin inside the files is narrower than that.
- Keep the horizontal logo at least 120px wide and the vertical logo at least 80px wide. Below that, the gaps between the panes and the lettering become too small; use the mark alone.
- Do not stretch or squash it; keep the aspect ratio.
- Do not recolor it with colors not listed here.
- Do not change the placement or proportions of the mark and the wordmark.
