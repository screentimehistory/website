---
title: MacでRescueTimeの代わりに使えるアプリ：ローカル保存とiPhone連携
description: RescueTimeはアカウントにデータを送る生産性管理ツールで、iPhoneの使用時間はMacと合算されません。端末内だけで記録したいならActivityWatchやmacOSのスクリーンタイム、MacとiPhoneをまとめて見たいならAppleのデバイス間で共有が選択肢になります。乗り換えの目的別に紹介します。
question: MacでRescueTimeの代わりに使えるものは？
updated: 2026-12-02
related: timing-app-alternative, activitywatch-alternative-mac, screen-time-tracker-mac-no-subscription, mac-screen-time-history, screen-time-not-syncing
faq: true
---
**乗り換えたい理由に合わせて選びましょう。** 使用状況をオンラインアカウントではなく自分のMacに残したいなら、オープンソースのActivityWatchやmacOSのスクリーンタイムが近い選択肢です。MacとiPhoneを1つの画面で見たいなら、Appleのスクリーンタイムは「デバイス間で共有」で合算できますが、RescueTimeのiPhoneアプリではできません。RescueTimeの集中セッションや仕事のレポートを重視しているなら、Mac専用ツールではTimingが近い選択肢になります。

## RescueTimeの機能を整理する

[RescueTime](https://www.rescuetime.com/) は、生産性の把握を目的とした自動の時間記録ツールです。

- **Mac・Windows用のデスクトップアプリ** がアプリやウェブサイトごとの使用時間を記録し、RescueTimeのアカウントに送ります。ウェブ上でレポート、目標、集中セッションを利用できます（[インストールガイド](https://help.rescuetime.com/article/445-install-on-windows-and-mac)）。
- **提供形態**：無料のLiteプランに加え、個人・チーム向けの月額・年額プランがあり、無料トライアルも用意されています（[プラン一覧](https://www.rescuetime.com/pricing)）。
- **iPhoneアプリ**：Appleのスクリーンタイムのフレームワークを使い、有料プランが必要です。データはiPhone内に保存されます。RescueTimeの [iOSガイド](https://help.rescuetime.com/article/436-rescuetime-for-ios-features) によると、iPhoneの時間はデスクトップの時間と合算できず、ウェブレポートにも表示できません。

生産性スコア、集中セッション、チーム向けのレポートを1つのアカウントで使いたい人に向いています。

## よくある乗り換え理由と選択肢

### 「使用状況をオンラインアカウントに送りたくない」

- **ActivityWatch**：無料のオープンソースアプリで、すべてローカルに保存します。アクティブなアプリ、ウィンドウ名、拡張機能を使ったブラウザのタブを記録します（[activitywatch.net](https://activitywatch.net/)）。iPhoneアプリはありません。不足する機能は [ActivityWatchの代替ツール](/activitywatch-alternative-mac/) で説明しています。
- **macOSのスクリーンタイム**：標準搭載で、データは自分のデバイスに保存されます。ウィンドウ名などの細かな情報は記録しませんが、追加ツールの準備は不要です。

### 「MacとiPhoneの使用時間をまとめて見たい」

Appleのスクリーンタイムなら、標準機能で対応できます。

1. iPhoneで **設定 > スクリーンタイム** を開き、**デバイス間で共有** をオンにします。
2. Macで **システム設定 > スクリーンタイム** を開き、同じApple Accountで **デバイス間で共有** をオンにします。
3. Macで **アプリとWebサイトのアクティビティ** を開き、デバイスメニューから **すべてのデバイス** または特定のデバイスを選びます。

iPhoneが表示されない場合は、[デバイス間で共有できない場合](/screen-time-not-syncing/) を確認してください。ただし、Appleが残す履歴は約4週間分です。

### 「プロジェクトやクライアント別のレポートが必要」

- **Timing**：プロジェクト、ルール、タイムシートに対応したMac用時間記録ツールです。サブスクリプション型で無料トライアルがあり、上位エディションではスクリーンタイムからiPhoneの使用状況を取り込めます（[プラン一覧](https://timingapp.com/pricing)）。詳しくは [Timingの代替ツール](/timing-app-alternative/) を参照してください。

### 「ブロックと集中セッションだけ使いたい」

Appleのスクリーンタイムのスケジュールと許容時間（iOS 26以前では休止時間とアプリ使用時間の制限）は、MacとiPhoneで使えます。より強いブロックが必要なら、記録ツールより専用のブロッカーが向いています。[Opalとスクリーンタイムの違い](/opal-vs-screen-time-tracking/) を参照してください。

## RescueTimeを解約する前に

- 過去のレポートを残せるよう、RescueTimeのアカウントから **履歴を書き出しておきましょう**。現在の書き出し方法はヘルプセンターで確認してください。
- **iPhoneのデータはウェブアカウントにはありません**。そのため、その書き出しにも含まれません。
- 2つの記録ツールを同時に動かさないよう、**デスクトップアプリをアンインストールします**。

## よくある質問

### macOSのスクリーンタイムはRescueTimeと同じ内容を記録する?

アプリ・ウェブサイト別の時間、持ち上げ/再開、通知を記録します。ウィンドウ名や書類の記録、生産性スコアの算出、仕事用レポートの作成は行いません。

### MacアプリでiPhoneのスクリーンタイムを読み取れる?

はい。「デバイス間で共有」がオンなら、iPhoneのスクリーンタイムはMacに同期され、フルディスクアクセスを許可したMacアプリがそのデータを読み取れます。iPhone上でAppleのスクリーンタイム履歴を直接読み取ることは、サードパーティ製アプリにはできません。

### アカウントがまったく不要な代替ツールはある?

ActivityWatchとmacOSのスクリーンタイムは、別のアカウントを作る必要がありません。

## Screen Time Historyでできること

[Screen Time History](/) は、アカウント作成や解析機能なしで、インストールした日からAppleのスクリーンタイムを毎日保存するMacアプリです。「デバイス間で共有」を通じてiPhoneとMacの使用状況を並べて表示します。履歴は自分のiCloudにバックアップされ、アプリ別・日別のデータを書き出せます。生産性スコアや集中セッションはありません。
