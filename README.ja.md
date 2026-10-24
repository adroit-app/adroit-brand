# adroit-brand

[English](README.md) | 日本語

<img src="docs/brand-overview.svg" alt="明るい背景と暗い背景での Adroit の横組み・縦組みロゴとアプリアイコン" width="960">

Adroit のロゴと、その使い方の決まり。

Adroit の名前とロゴは、オープンソースのライセンスではない。使ってよい場面は [Adroit 商標ポリシー](TRADEMARKS.ja.md) が決める。要するに、Adroit そのものを指すためには使えるが、ほかのものの名前や看板には使えない。この文書は、ロゴそのものと表示のしかたを説明する。日本語版の文書はどれも翻訳で、英語版が優先する。

## ロゴ

ロゴは、A の形をした作業台のマークと、「Adroit」のワードマークでできている。元になるのは `logo/` の SVG である。マークは 1 つのパスに統合してある。ワードマークの文字はアウトライン化してあるので、書体を入れていない環境でも同じ形で表示される。`scripts/build.py` が形の定義から SVG を描く。

`png/` には、それぞれを背景が透明な PNG にいくつかの大きさで書き出したものを `<名前>-<幅>x<高さ>.png` として置いてある。PNG は `scripts/png.sh` が SVG から作る。

### 意味

- A の形をしたフレーム：Adroit の頭文字と、開かれた作業空間。
- 中央の作業面：複数のエージェントと、その仕事が集まる共通の場所。
- 作業台全体：エージェントとの仕事を支えるワークスペース。

### 種類

| 種類                 | 明るい背景用 | 暗い背景用 | 用途 |
| -------------------- | ------------ | ---------- | ---- |
| マーク               | <img src="logo/adroit-mark.svg" alt="マーク（明るい背景用）" width="64"> | <img src="logo/adroit-mark-light.svg" alt="マーク（暗い背景用）" width="64"> | 48px 以上のシンボル |
| マーク（32px 版）    | <img src="logo/adroit-mark-32.svg" alt="32px のマーク" width="32"> | <img src="logo/adroit-mark-32-light.svg" alt="暗い背景での 32px のマーク" width="32"> | 32px 前後のシンボル |
| マーク（16px 版）    | <img src="logo/adroit-mark-16.svg" alt="16px のマーク" width="16"> | <img src="logo/adroit-mark-16-light.svg" alt="暗い背景での 16px のマーク" width="16"> | favicon など 16px 前後のシンボル |
| アプリアイコン       | <img src="logo/adroit-icon.svg" alt="アプリアイコン" width="64"> | | アプリやアバターのアイコン |
| 縦組みロゴ           | <img src="logo/adroit-logo-vertical.svg" alt="縦組みロゴ（明るい背景用）" width="100"> | <img src="logo/adroit-logo-vertical-light.svg" alt="縦組みロゴ（暗い背景用）" width="100"> | 表紙 |
| 横組みロゴ           | <img src="logo/adroit-logo-horizontal.svg" alt="横組みロゴ（明るい背景用）" width="200"> | <img src="logo/adroit-logo-horizontal-light.svg" alt="横組みロゴ（暗い背景用）" width="200"> | ヘッダー、バナー |

アプリアイコンは背景を自分で持っているので、明るい背景にも暗い背景にも同じファイルを使う。

横組みは Outfit SemiBold の文字の横に 60% のマークを置く。縦組みは 130% のマークを専用の正方形エリアに中央配置し、その下に 10 単位の余白を取って文字を置く。縦組みの文字幅は、正方形の幅の 84% に揃えている。マーク比率の基準は、通常のマークの 100 単位のキャンバスである。文字には書体本来のカーニングを使い、見えている輪郭を基準に位置を合わせる。PNG の縦組み・横組みロゴは、高さを指定し、縦横比を保って書き出す。

[使用ガイド](output/brand-guide.html) に、完成形の一覧・配置・小サイズ・使用例をまとめている。`concepts/` と `output/` のその他の比較ページは検討用の資料であり、現在の正式素材ではない。

### 色

| 名前  | 値      | 用途 |
| ----- | ------- | ---- |
| Charcoal | #3B3D38 | 明るい背景でのロゴ、アプリアイコンの背景 |
| Ivory    | #F1EDE2 | 暗い背景でのロゴ、アプリアイコンの中のマーク |

### 書体

ワードマーク「Adroit」の書体は、サンセリフの [Outfit](https://github.com/google/fonts/tree/main/ofl/outfit) SemiBold（ウェイト 600）である。可変フォントと SIL Open Font License 1.1 を `fonts/Outfit/` に同梱している。生成スクリプトがウェイト 600 を選び、文字をアウトライン化する。SVG は次のコマンドで描き直せる。

```sh
nix develop -c python3 scripts/build.py logo
nix develop -c scripts/png.sh
python3 scripts/brand_guide.py
```

文字の配置は `nix develop -c python3 -m unittest discover -s tests` で検証できる。

## 表示するときの決まり

そもそもロゴを使ってよいかは [Adroit 商標ポリシー](TRADEMARKS.ja.md) が決める。使うときは、それに加えて次の決まりに従う。

- 16px・32px 前後では、それぞれのサイズ用のマークを使う。縦の輪郭と作業面をピクセルの位置に合わせている。
- 周囲には、マークの中央の横棒の高さ以上の余白を確保する。
- 横組みは幅 120px 以上、縦組みは幅 80px 以上を目安に使う。それより狭い場所ではマークだけを使う。
- 縦横比を変えて伸縮させない。
- ここにない色に変えない。
- マークとワードマークの位置関係や比率を変えない。
