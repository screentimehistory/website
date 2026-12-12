---
title: Macのスクリーンタイムのデータはどこ？BiomeとknowledgeC.dbの保存場所
description: 最近のmacOSでは、スクリーンタイムの使用状況はknowledgeC.dbだけでなく、~/Library/Biome以下のストリームにも保存されます。ファイルの場所、SQLiteとは異なる形式、読み取りに必要なフルディスクアクセス、数週間という保存期間と、調べる際の注意点を説明します。
question: Macのスクリーンタイムのデータはどこに保存される？
updated: 2026-12-02
related: knowledgec-db-screen-time, screen-time-csv-export, export-screen-time-data-mac, see-screen-time-from-months-ago, screen-time-shortcuts-automation
faq: true
---
**Macのスクリーンタイムは、従来のSQLiteデータベースknowledgeC.dbと、`~/Library/Biome` 以下にある新しいBiomeストリームの2種類のローカルデータから作られます。** macOS 13以降、Appleはより多くの使用状況データをBiomeに移しています。BiomeはSQLiteではなく、仕様が公開されていないバイナリ形式（一般にSEGBと呼ばれます）を使います。どちらもmacOSで保護されており、読み取りにはフルディスクアクセスが必要です。残る期間も、スクリーンタイムのレポートと同じく数週間程度です。

## 2つの保存先

**knowledgeC.db**（`~/Library/Application Support/Knowledge/knowledgeC.db`）：`ZOBJECT` テーブルに `/app/usage` や `/app/webUsage` などのイベントを保存するSQLiteデータベースです。`sqlite3` ツールで読み取ることができ、デジタルフォレンジックの解説記事でも詳しく紹介されています。[knowledgeC.dbの解説](/knowledgec-db-screen-time/) を参照してください。

**Biome**（`~/Library/Biome/`）：Appleがさまざまなデバイス内イベントに使っている、比較的新しいフレームワークです。アプリの使用状況は、`~/Library/Biome/streams/` 以下の `App.InFocus` というストリームに記録されます。各ストリームは1つのデータベースではなく、セグメントファイルをまとめたフォルダです。また、`~/Library/Biome/sync/` には、このMacと同期するほかのデバイスの情報があります。

## 何が変わり、どんな影響があるのか

研究者やオープンソースツールの開発者が、この移行を報告しています。最近のmacOSでは、「デバイス間で共有」でiPhoneから同期された使用状況はknowledgeC.dbではなくBiomeに書き込まれます。保存先は `App.InFocus` ストリームの `remote` サブフォルダで、同期するデバイスごとにフォルダがあります。例として、Magnet Forensicsの [SEGBとBiomeの解説](https://www.magnetforensics.com/blog/event-snapshots-in-magnet-axiom/Context) や、[スクリーンタイムのデータにアクセスするための調査メモ](https://gist.github.com/0xdevalias/38cfc92278f85ae89a46f0c156208fd5) があります。

実際には、次のような違いが出ます。

- 以前はiPhoneの使用状況を取得できたknowledgeC.dbのクエリが、Macの分しか返さなくなったり、何も返さなくなったりします。
- Biomeのファイルは `sqlite3` では開けません。セグメント形式に対応したパーサーが必要です。
- どのストリームに何が入り、どこに保存されるかは、macOSのバージョンによって異なります。

## 自分でファイルを確認する方法

1. **アップルメニュー > システム設定 > プライバシーとセキュリティ > フルディスクアクセス** を開き、**ターミナル** をオンにします。ターミナルを終了して開き直します。
2. ストリームの一覧を表示します。`ls ~/Library/Biome/streams/restricted/ ~/Library/Biome/streams/public/ 2>/dev/null`
3. `App.InFocus` フォルダを探し、その中の `local`（このMac）と `remote`（同期されたデバイス）を確認します。
4. 試す前に、自分用の別の場所にフォルダをコピーします。`cp -R ~/Library/Biome/streams/restricted/App.InFocus ~/biome-copy/`
5. 作業が終わったら、ターミナルのフルディスクアクセスをオフにします。

レコードのデコードには、サードパーティ製のSEGBパーサーが必要です。出力は概算として扱ってください。ツールの開発者も、フォアグラウンドでの使用時間は再構成したもので、スクリーンタイムのレポートと完全には一致しない場合があると説明しています。

`~/Library/Biome` やKnowledgeフォルダ内のファイルは、絶対に編集・削除しないでください。スクリーンタイムや、ほかのシステム機能が壊れるおそれがあります。

## Biomeにスクリーンタイムのデータが残る期間

スクリーンタイム本体とほぼ同じ、数週間程度です。Biomeは長期保管用ではなく、古いセグメントは自動で削除されます。数ヶ月・数年分の履歴が必要なら、削除される前に定期的に外へコピーする必要があります。[スクリーンタイムはどこまで遡れるか](/see-screen-time-from-months-ago/) を参照してください。

## iPhoneにもスクリーンタイムのデータベースはある？

あります。iOSも同様の保存先を使いますが、通常のiPhoneからはアクセスできません。iPhoneの使用状況を扱う現実的な方法は、「デバイス間で共有」でMacに同期してから、そのMacで読み取ることです。

## よくある質問

### Macのスクリーンタイムを読み取るのにフルディスクアクセスが必要なのはなぜ?

knowledgeC.dbもBiomeも、保護された場所にあるためです。macOSでアプリやターミナルがこれらを読み取るには、フルディスクアクセスを許可する必要があります。

### BiomeのデータはAppleに送られる?

Biomeはデバイス内のローカルストレージです。Appleの [iCloudのデータセキュリティの概要](https://support.apple.com/102651) によると、自分のデバイス間でのスクリーンタイムの同期にはエンドツーエンド暗号化が使われます。[スクリーンタイムを誰が見られるか](/screen-time-privacy-who-can-see/) も参照してください。

### BiomeからCSVに書き出せる?

サードパーティ製のパーサーやスクリプトを使う場合に限られます。Appleが形式を変えると、それらも更新が必要です。[スクリーンタイムのCSV書き出し](/screen-time-csv-export/) ではknowledgeC.dbを使う方法を紹介しています。

## Screen Time Historyでできること

[Screen Time History](/) は、フルディスクアクセスを使ってスクリーンタイムのデータを読み取り、こうした保存方法の変更にも対応するMacアプリです。インストールした日から毎日のデータを残し、「デバイス間で共有」がオンならiPhoneも含めます。アプリ別・日別のデータを書き出せますが、システムがすでに削除した日は復元できません。
