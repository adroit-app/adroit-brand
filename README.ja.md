# adroit-brand

[English](README.md) | 日本語

<img src="docs/brand-overview.svg" alt="明るい背景と暗い背景での Adroit の横組み・縦組みロゴとアプリアイコン" width="960">

Adroit のロゴと、その使い方の決まり。

Adroit の名前とロゴは、オープンソースのライセンスではない。使ってよい場面は [Adroit 商標ポリシー](TRADEMARKS.ja.md) が決める。要するに、Adroit そのものを指すためには使えるが、ほかのものの名前や看板には使えない。この文書は、ロゴそのものと表示のしかたを説明する。日本語版の文書はどれも翻訳で、英語版が優先する。

## ロゴ

ロゴは、A をペインに切り分けたマークと、「Adroit」のワードマークでできている。ワードマークの文字はアウトライン化してあるので、書体を入れていない環境でも同じ形で表示される。

`logo/` の SVG は、[Adroit のリポジトリ](https://github.com/adroit-app/Adroit/tree/main/assets/logo) にある SVG の正確なコピーである。向こうの `scripts/logo.ts` が、各アプリのアイコンと一緒に描いている。形の定義を向こうだけに置くのは、ここのロゴとアプリのロゴが食い違わないようにするためである。コピーには `scripts/sync_logo.py` を使う。

`png/` には、それぞれを背景が透明な PNG にいくつかの大きさで書き出したものを `<名前>-<幅>x<高さ>.png` として置いてある。PNG は `scripts/png.sh` が SVG から作る。`adroit-icon-square-*.png` は、アプリアイコンの背景を端まで広げたものである。GitHub のように、アバターの角を自分で丸めるサービスに使う。

### 意味

- A の形：Adroit の頭文字。
- 切り分けたペイン：Adroit のウィンドウに並ぶセッション。
- Vermilion のペイン（アプリアイコンでは White）：いま使っているセッション。

### 種類

| 種類                 | 明るい背景用 | 暗い背景用 | 用途 |
| -------------------- | ------------ | ---------- | ---- |
| マーク               | <img src="logo/adroit-mark.svg" alt="マーク（明るい背景用）" width="64"> | <img src="logo/adroit-mark-light.svg" alt="マーク（暗い背景用）" width="64"> | 48px 以上のシンボル |
| マーク（32px 版）    | <img src="logo/adroit-mark-32.svg" alt="32px のマーク" width="32"> | <img src="logo/adroit-mark-32-light.svg" alt="暗い背景での 32px のマーク" width="32"> | 32px 前後のシンボル |
| マーク（16px 版）    | <img src="logo/adroit-mark-16.svg" alt="16px のマーク" width="16"> | <img src="logo/adroit-mark-16-light.svg" alt="暗い背景での 16px のマーク" width="16"> | favicon など 16px 前後のシンボル |
| アプリアイコン       | <img src="logo/adroit-icon.svg" alt="アプリアイコン" width="64"> | | 48px 以上の、アプリやアバターのアイコン |
| 縦組みロゴ           | <img src="logo/adroit-logo-vertical.svg" alt="縦組みロゴ（明るい背景用）" width="100"> | <img src="logo/adroit-logo-vertical-light.svg" alt="縦組みロゴ（暗い背景用）" width="100"> | 表紙 |
| 横組みロゴ           | <img src="logo/adroit-logo-horizontal.svg" alt="横組みロゴ（明るい背景用）" width="200"> | <img src="logo/adroit-logo-horizontal-light.svg" alt="横組みロゴ（暗い背景用）" width="200"> | ヘッダー、バナー |

アプリアイコンは背景を自分で持っているので、明るい背景にも暗い背景にも同じファイルを使う。

横組みでは、マークの下端をワードマークのベースラインに揃える。マークの高さは、大文字の高さの 1.18 倍である。縦組みでは、マークをワードマークの上に中央揃えで置く。マークの幅は、ワードマークの幅の 68% である。PNG の縦組み・横組みロゴは、高さを指定し、縦横比を保って書き出す。

[使用ガイド](output/brand-guide.html) に、完成形の一覧・配置・小サイズ・使用例をまとめている。`concepts/` と `output/` のその他の比較ページは検討用の資料であり、現在の正式素材ではない。

### 色

| 名前  | 値      | 用途 |
| ----- | ------- | ---- |
| Vermilion | #F2542D | いま使っているペイン（背景を問わない）、アプリアイコンの背景 |
| Ink       | #1B1014 | 明るい背景でのほかのペインとワードマーク、アプリアイコンの中のほかのペイン |
| Paper     | #F5F5F2 | 暗い背景でのほかのペインとワードマーク |
| White     | #FFFFFF | アプリアイコンの中の、いま使っているペイン |

### 書体

ワードマーク「Adroit」の書体は、サンセリフの [Instrument Sans](https://github.com/google/fonts/tree/main/ofl/instrumentsans) SemiBold（ウェイト 600）で、ライセンスは SIL Open Font License 1.1 である。ファイルに入っているのは文字の輪郭だけなので、フォントは必要なく、同梱もしていない。`fonts/` のフォントは検討用の資料で使うものである。

### ファイルの更新

ロゴの変更は Adroit のリポジトリで行う。そのあと、`origin/main` を最新にした Adroit のクローンを用意して、次のコマンドを実行する。

```sh
python3 scripts/sync_logo.py <Adroit のクローンのパス>
nix develop -c scripts/png.sh
nix develop -c python3 scripts/brand_guide.py
```

`scripts/sync_logo.py --check` は、`logo/` に違いがあるかどうかだけを報告する。ロゴの形と、この文書に書いた大きさ・比率・色は、`nix develop -c python3 -m unittest discover -s tests` で検証できる。

## 表示するときの決まり

そもそもロゴを使ってよいかは [Adroit 商標ポリシー](TRADEMARKS.ja.md) が決める。使うときは、それに加えて次の決まりに従う。

- 16px・32px 前後では、それぞれのサイズ用のマークを使う。縦と横の輪郭をピクセルの位置に合わせてあり、ペインの隙間がぼやけない。
- 周囲には、色の付いたペインの高さの半分以上の余白を、絵の端から測って確保する。ファイルに含まれる余白は、それより狭い。
- 横組みは幅 120px 以上、縦組みは幅 80px 以上を目安に使う。それより狭いとペインの隙間と文字が小さくなりすぎるので、マークだけを使う。
- 縦横比を変えて伸縮させない。
- ここにない色に変えない。
- マークとワードマークの位置関係や比率を変えない。
