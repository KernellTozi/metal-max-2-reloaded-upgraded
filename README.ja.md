# Metal Max 2 Reloaded Upgraded

[English](README.md) · **日本語** · [Português](README.pt-BR.md)

![非公式ゲームプレイMOD](images/cover-ja.png)

『**メタルマックス2: リローデッド**』（ニンテンドーDS）の非公式ゲームプレイMODです。オリジナルの日本語版、英語版、ブラジル・ポルトガル語版に対応しています。

## ダウンロード

次の2つの方法から、どちらかを選んでください。

- **インストーラーを使う（Windows、おすすめ）:** [インストーラーをダウンロード](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/latest/download/METAL_MAX_2_RELOADED_UPGRADED_Installer.exe)（15 MB）。ROMを判別して対応するパッチを適用し、エミュレータの設定もできます。
- **パッチのみ、インストーラーなし（すべての環境）:** [3つのパッチをまとめてダウンロード](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/latest/download/METAL_MAX_2_RELOADED_UPGRADED_Patches.zip)（1.6 MB）。または、お使いのROMに合うものだけ: [日本語版](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/download/v1.0.0/METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_JP.bps) · [英語版](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/download/v1.0.0/METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_ENG.bps) · [ブラジル・ポルトガル語版](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/download/v1.0.0/METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_BR.bps)。[適用方法](#パッチのみインストーラーなし)

[すべてのファイル](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/latest)

![インストーラーの画面](images/installer-ja.png)

## 変更点

**新しい仲間**
- 『メタルマックス3』の**ドラムカン**が、ヌッカの酒場で仲間になる。レベル5で加わり、専用の特技とブレードトゥースへの変身を使う

**操作**
- Bボタンを押している間、走る（徒歩・クルマ）
- Lボタンを押している間、戦闘と会話を早送り
- 戦闘中にRボタンで3倍速をオン・オフ
- クルマに乗れる距離が2倍に

**画面**
- メニュー、店、文字表示が3倍の速さに
- 戦闘で、選んだ相手のHPを表示
- 特技メニューが、最後に使った特技を仲間ごとに記憶
- 何もない場所を調べたときの待ち時間が半分に
- 自動販売機はボタン1回で購入。抽選は3倍速
- 洗車屋の確認は1回だけ

**成長と改造**
- 経験値だけでレベル999まで上がる
- エンジンの改造1回ごとに、積載量+0.10t、重量は+0.01tだけ。オリジナル版では重量が増えるだけだった

![ドラムカン、相手のHP表示、3倍速（ブラジル・ポルトガル語版）](images/battle.jpg)

![ブレードトゥースに変身したドラムカン](images/bladetooth.jpg)

## インストーラーを使う場合

64ビット版のWindowsと、ご自身のROMが必要です。**ゲーム本体は含まれていません。**

1. インストーラーを開きます。右上の国旗で、プログラム全体の言語が変わります。
2. `.nds` ファイルを選びます。バージョンを自動で判別し、対応するパッチを使います。
3. **新規インストール**のまま、保存先と、次のどちらかを選びます。
   - **Windows用フルインストール（おすすめ）:** 公式ページからmelonDSをダウンロードして設定し、デスクトップにショートカットを作成します。
   - **MOD適用済みのゲーム（.nds）だけを作成:** ほかのエミュレータや環境で遊ぶ場合に。インターネット接続は不要です。

元のROMは変更されません。デジタル署名がないため、Windowsが警告を表示することがあります。公開している[SHA-256](SHA256.txt)とファイルを照合できます。

## 対応しているROM

ファイル名は関係ありません。内容が次のどれかと完全に一致する必要があります。

| バージョン | サイズ（バイト） | CRC32 | SHA-256 |
| --- | --- | --- | --- |
| 日本語版（オリジナル） | 67,108,864 | `4416E3EC` | `72bc78befd3005901fce222ab10d30171ef0757ed87f05509a16b78823f1c528` |
| 英語版（Metal Dreamers v1.0） | 69,011,968 | `5D1A9686` | `ec19e439fa3734a4cc9ef7defb2c7298e39e4f5525ae426e62a8342866c18047` |
| ブラジル・ポルトガル語版（[Kernell Tozi v1.0.0](https://github.com/KernellTozi/metal-max-2-reloaded-pt-br)） | 67,223,672 | `D3CAF715` | `5030aaa8141c6a71e5ef400698d018fd604f9a2423358f26df5a0cce0c82bb8e` |

## パッチのみ（インストーラーなし）

インストーラーと同じパッチを、BPS形式で配布しています。

1. お使いのROMに合うパッチをダウンロードします。
2. BPS対応のツールを開きます。ブラウザで使える[Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/)か、Windows・Linux用の[Flips](https://github.com/Alcaro/Flips/releases)がおすすめです。
3. ROM（`.nds`）とパッチ（`.bps`）を選んで適用し、新しい `.nds` ファイルとして保存します。元のROMは残しておいてください。
4. 新しいファイルをエミュレータで開きます。[melonDS](https://melonds.kuribo64.net/)をおすすめします。

ROMが合わないと表示された場合は、[対応しているROM](#対応しているrom)と照合してください。警告を無視して適用すると、ゲームが正しく動きません。

| パッチ | 適用するROM | 適用後のSHA-256 |
| --- | --- | --- |
| [`METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_JP.bps`](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/download/v1.0.0/METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_JP.bps) | 日本語版 | `61af440ccaa6883fecf96af08c391eea6df99482e43fcdb25aaf73bd3d2f5698` |
| [`METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_ENG.bps`](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/download/v1.0.0/METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_ENG.bps) | 英語版 | `4c590e20d5eb7cb5fe963226a832026fab885ad133d7587b2032da4196f16c86` |
| [`METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_BR.bps`](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/releases/download/v1.0.0/METAL_MAX_2_RELOADED_UPGRADED_v1.0.0_BR.bps) | ブラジル・ポルトガル語版 | `3cbb898e9e991c3ecca9782fba313893dc0dc82e1ca9d08daf29d3b0902ebb4a` |

## 注意点

- MODなしのセーブデータを引き継ぐには、`.sav` ファイルを新しいフォルダにコピーし、ゲームと同じ名前に変えてください。元のファイルは残しておいてください。
- ドラムカンを仲間にしたあとのセーブデータは、MOD版でしか使えません。
- melonDS 1.1でテストしました。MOD適用後のゲームは64 MBを超えます。フラッシュカードと実機ではテストしていません。

問題を見つけたら、[Issue](https://github.com/KernellTozi/metal-max-2-reloaded-upgraded/issues)でお知らせください。画面の画像と、お使いのバージョンがあると助かります。

## ソースコード

インストーラーは[GPL-3.0](LICENSE)のフリーソフトウェアです。コードは[`installer/`](installer)にあります。[ビルド方法](installer/README.md) · [第三者ライセンス](installer/licencas/THIRD_PARTY_NOTICES.md)

このライセンスの対象はインストーラーのコードです。MODとパッチには[利用条件](#利用条件)が適用されます。ゲームの商標と画像の権利は、各権利者に帰属します。

## 利用条件

以下のことは、下の条件を守る限り、事前の許可なく自由に行えます。

- このMODを改変し、自分のバージョンを公開すること。
- 翻訳プロジェクトに組み込むこと。
- 他のゲームのMODの土台として使うこと。
- ウェブサイト、フォーラム、SNSで無料で共有すること。
- インストーラーを自分のプロジェクトで使うこと。コードはGPL-3.0のオープンソースなので、研究、改変、他のゲームへの応用ができます。

**条件**

1. **非営利目的に限ります。** このMOD、その派生版、これを含むROMの販売は、直接・間接を問わず固く禁止します。ミニゲーム機、メモリーカード、物理メディア、有料サービス、商用のセット販売も含みます。このMODは、必ず無料でプレイヤーに届けられなければなりません。この条件は譲れません。
2. **AIの使用を明記してください。** このプロジェクトは人工知能の助けを借りて制作しました。他のプロジェクトで使う場合は、説明書や告知にそのことをはっきり書いてください。その部分をすべて手作業で作ったものとして紹介しないでください。
3. **共同開発を大切にしてください。** このMODを基にしたバージョンを公開する場合は、他の人が研究や改良をできるように、編集可能なファイル、スクリプト、説明書をGitHubで公開してください。ROMやゲームから抽出したファイルは含めないでください。派生版にも同じ条件が適用されます。
4. **クレジットを表記してください。** Metal Max 2 Reloaded Upgraded、制作：Kernell Tozi、人工知能の助けを借りて開発。
5. **第三者の権利を尊重してください。** この許可の対象は、このプロジェクト独自の部分だけです。元のゲーム、その商標や素材、他の人の作品は対象外です。公開を許可されたパッチとファイルだけを共有してください。

インストーラーのコードには、この条件ではなく[GPL-3.0](LICENSE)が適用されます。ただし、同梱のMODにはこの条件が適用されます。

## クレジット

- **Kernell Tozi:** MODの制作指揮、テスト、ブラジル・ポルトガル語翻訳。プログラムとインストーラーは人工知能（Claude）を使って制作しました。
- **Metal Dreamers:** ゲームの英語翻訳。同チームの著作物です。このMODとは関係ありません。
- **[melonDS](https://melonds.kuribo64.net/):** 独自のチームが開発しています。

ファンによる非営利の作品です。『メタルマックス2: リローデッド』『メタルマックス3』とその登場人物の権利は、各権利者に帰属します。販売や、ROMと一緒の配布はしないでください。
