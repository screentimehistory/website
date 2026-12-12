---
title: スクリーンタイムのcom.apple.finderとは？iPhoneにも表示される理由
description: スクリーンタイムのFinderやcom.apple.finderは、Macのファイル管理アプリです。iPhoneに表示されるのは、デバイス間で共有によってMacの使用状況が含まれているためと考えられます。iPhoneだけの表示に切り替える方法、Macで長時間になる理由、異常に多いときの確認点を紹介します。
question: スクリーンタイムに表示されるcom.apple.finderとは？
updated: 2026-12-11
related: iphone-vs-mac-screen-time, share-across-devices-screen-time, mac-screen-time-too-high, total-screen-time-all-devices, mac-screen-time-by-app, screen-time-not-adding-up
faq: true
---
**com.apple.finderは、Macのファイル管理やデスクトップを担当するFinderです。iPhoneのスクリーンタイムに表示されるなら、その時間はほぼ確実にMacから来たものです。「デバイス間で共有」がオンだと、同じApple Accountでサインインした各デバイスの使用状況が合算され、Macアプリが通常の名前ではなくバンドル名（com.apple.finder）で表示されることがあります。** iPhone上で動いているものではありません。Macでは、デスクトップを見ているだけの場合も含め、Finderがアクティブなアプリになっている間は時間が加算されます。

## iPhoneに表示される理由

iPhoneのスクリーンタイムでは、**すべてのデバイス** または1台のデバイスを表示できます。合算表示では、MacのアプリもiPhoneのアプリと一緒に並びます。この仕組みでFinder、ディスクユーティリティ、コンソールなどMac専用のアプリがiPhoneに表示されたという報告があり、同じApple Accountを使う両デバイス間の同期によるものと説明されています（[Apple Community](https://discussions.apple.com/thread/256097001)）。iPhoneにそのMacアプリのアイコンや表示名がないと、com.apple.finderという識別名がそのまま出ることがあります。

次の手順で確認できます。

1. iPhoneで **設定 > スクリーンタイム** を開きます。
2. 詳しいレポートを開きます。iOS 27では **1日の平均**、iOS 26以前では **すべてのアプリとWebサイトのアクティビティを確認する** をタップします。
3. 上部の **デバイス** をタップし、自分の **iPhone** を選びます。com.apple.finderが消えたなら、Macの使用時間だったと分かります。

2台の集計の仕組みは、[iPhoneとMacのスクリーンタイム](/iphone-vs-mac-screen-time/) と [デバイス間で共有](/share-across-devices-screen-time/) で説明しています。

## MacでFinderが何時間にもなる理由

Macのスクリーンタイムは、手前にあるアプリの時間を数えます。Finderが手前になる場面は、意外に多くあります。

- **デスクトップをクリックする** と、Finderがアクティブになります。
- 別のアプリの **最後のウィンドウを閉じる** と、Finderが手前に残ることがよくあります。
- **ファイルの移動やコピー**、フォルダの閲覧中。
- **Finderを手前にしたまま、Macを起動した状態で放置する** 場合。ディスプレイがスリープしないと、スクリーンタイムの加算が続くことがあります。

数時間しか使っていないMacで、Finderが1日18〜24時間になったという報告もあります（[Apple Community](https://discussions.apple.com/thread/255946296)）。これは実際の使用ではなく、集計が止まらなくなったか、Macが待機状態にならなかった可能性を示します。確認項目は [Macのスクリーンタイムが多すぎる場合](/mac-screen-time-too-high/) を参照してください。

## Finderの時間がおかしいときにすること

1. **ディスプレイをスリープさせます。** 「システム設定 > ロック画面」で、画面が消えるまでの時間を短くします。[Macの画面が消えるまでの時間](/mac-screen-timeout/) を参照してください。
2. **Macを再起動** し、macOSをアップデートします。
3. 「アクティビティモニタ > エネルギー > スリープを妨げる」で、**Macのスリープを防いでいるアプリを確認します**。
4. 合計を比較する前に、iPhoneでもMacでも **1台ずつの表示に切り替えます**。

Finderをレポートから削除したり、記録対象から外したりすることはできません。iPhoneのレポートにiPhoneの時間だけを表示したい場合は、デバイスで絞り込みます。「デバイス間で共有」をオフにしてもMacのアプリは表示されなくなりますが、合算表示は使えなくなります。

## よくある質問

### com.apple.finderはスパイウェアや隠しアプリ?

いいえ。Apple自身のFinderです。iPhoneに表示されるのは、Macの使用状況がレポートに共有されているためです。

### Finderではなくcom.apple.finderと表示されるのはなぜ?

iPhoneにはFinderがインストールされていないため、分かりやすい名前やアイコンの代わりに識別名が表示されることがあります。ほかのMacアプリも同じように表示されることがあります。

### Finderの時間はiPhoneの合計に含まれる?

「すべてのデバイス」表示の場合だけ含まれます。iPhoneだけの表示には含まれません。

## Screen Time Historyでできること

Screen Time HistoryはMac上で動き、MacとiPhoneを並べて表示するので、Finderの大きな数字がどちらのデバイスのものか分かりやすくなります。[Screen Time History](/) は **無料** のMacアプリです。インストールした日から、Macと、「デバイス間で共有」がオンのiPhoneのスクリーンタイムを毎日保存し、Appleの約4週間を超えて残します。macOS 14以降とフルディスクアクセスが必要です。
