# adroit-brand

[English](README.md) | 日本語

Adroit のロゴと、その使い方の決まり。

Adroit の名前とロゴは、オープンソースのライセンスではない。使ってよい場面は [Adroit 商標ポリシー](TRADEMARKS.ja.md) が決める。要するに、Adroit そのものを指すためには使えるが、ほかのものの名前や看板には使えない。この文書は、ロゴそのものと表示のしかたを説明する。日本語版の文書はどれも翻訳で、英語版が優先する。

## ロゴ

ロゴは、輪の中で 3 本の矢を 1 本の帯で束ねた紋章と、「adroit」のワードマークでできている。元になるのは `logo/` の SVG である。どの SVG も形をすべて 1 つのパスに統合してあるので、どの描画系でも形の継ぎ目が見えない。ワードマークの文字はアウトライン化してあるので、書体を入れていない環境でも同じ形で表示される。`scripts/build.py` が形の定義から SVG を描く。

`png/` には、それぞれを背景が透明な PNG にいくつかの大きさで書き出したものを `<名前>-<幅>x<高さ>.png` として置いてある。PNG は `scripts/png.sh` が SVG から作る。

### 意味

- 3 本の矢：同時に扱ういくつもの Claude Code セッション。
- 帯：それらを束ねる一つの手。
- 同じ向きを指す矢：束ねたものをまとめて前へ送り出すこと。

### 種類

| 種類                 | 明るい背景用 | 暗い背景用 | 用途 |
| -------------------- | ------------ | ---------- | ---- |
| マーク               | <img src="logo/adroit-mark.svg" alt="マーク（明るい背景用）" width="64"> | <img src="logo/adroit-mark-light.svg" alt="マーク（暗い背景用）" width="64"> | 48px 以上のシンボル |
| マーク（32px 版）    | <img src="logo/adroit-mark-32.svg" alt="32px 用に描いたマーク" width="32"> | — | 32px 前後のシンボル |
| マーク（16px 版）    | <img src="logo/adroit-mark-16.svg" alt="16px 用に描いたマーク" width="16"> | — | favicon など 16px 前後のシンボル |
| アプリアイコン       | <img src="logo/adroit-icon.svg" alt="アプリアイコン" width="64"> | | アプリやアバターのアイコン |
| 縦組みロゴ           | <img src="logo/adroit-logo-vertical.svg" alt="縦組みロゴ（明るい背景用）" width="100"> | <img src="logo/adroit-logo-vertical-light.svg" alt="縦組みロゴ（暗い背景用）" width="100"> | 表紙 |
| 横組みロゴ           | <img src="logo/adroit-logo-horizontal.svg" alt="横組みロゴ（明るい背景用）" width="200"> | <img src="logo/adroit-logo-horizontal-light.svg" alt="横組みロゴ（暗い背景用）" width="200"> | ヘッダー、バナー |

アプリアイコンは背景を自分で持っているので、明るい背景にも暗い背景にも同じファイルを使う。

### 色

| 名前  | 値      | 用途 |
| ----- | ------- | ---- |
| Ink   | #1A1A1A | 明るい背景でのロゴ、アプリアイコンの背景 |
| Paper | #F3EEE2 | 暗い背景でのロゴ、アプリアイコンの中のマーク |

### 書体

ワードマーク「adroit」の書体は [Zen Old Mincho](https://github.com/google/fonts/tree/main/ofl/zenoldmincho) の Medium である。SIL Open Font License 1.1 で、ロゴの文字として使える。SVG を描き直すときは、その書体のファイルを `scripts/build.py` に渡す。

```sh
nix develop -c python3 scripts/build.py logo path/to/ZenOldMincho-Medium.ttf
```

## 表示するときの決まり

そもそもロゴを使ってよいかは [Adroit 商標ポリシー](TRADEMARKS.ja.md) が決める。使うときは、それに加えて次の決まりに従う。

- 32px 前後では 32px 版を、16px 前後では 16px 版を使う。通常のマークの細い矢と矢羽は、小さく表示すると潰れる。
- 縦横比を変えて伸縮させない。
- ここにない色に変えない。
- マークとワードマークの位置関係や比率を変えない。
