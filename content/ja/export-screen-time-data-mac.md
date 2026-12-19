---
title: Macのスクリーンタイムのデータを書き出す方法（CSV・手入力）
description: Macのスクリーンタイムには書き出しボタンがありません。手作業で写す、フルディスクアクセスを許可してsqlite3でシステムのデータベースを読む、アプリを使う、の3つの方法があります。
question: Macでスクリーンタイムのデータを書き出すにはどうすればいいですか？
updated: 2026-12-19
related: knowledgec-db-screen-time, keep-screen-time-history-forever
faq: true
---
**システム設定からスクリーンタイムを書き出すことはできません。** Macのスクリーンタイムの画面には、書き出し・共有・保存のどれもありません。データを取り出すには、レポートを手作業で写すか、ターミナルで元のデータベースを自分で読むか、スクリーンタイムのデータを読めるアプリを使います。どの方法でも、取り出せるのはAppleがまだ残している直近4週間ほどだけです。

## 方法1: システム設定のレポートを写す

1. **アップルメニュー > システム設定** を選び、サイドバーの **スクリーンタイム** をクリックします。
2. **アプリとウェブサイトのアクティビティ** をクリックします。
3. **デバイス** ポップアップメニューでデバイス、または **すべてのデバイス** を選びます。
4. 日付ポップアップメニューで日と週を切り替え、矢印ボタンで前に戻ります。
5. グラフの下の **表示** ポップアップメニューで、アプリ別かカテゴリ別の一覧にします。
6. スクリーンショットを撮る（**Shift＋Command＋4** を押してからウインドウの上をドラッグ）か、数字をスプレッドシートに入力します。

スクリーンタイムの **通知** と **持ち上げ/再開** の画面も同じように写せます。各項目の説明はAppleのページ [Macのスクリーンタイムで「アプリとウェブサイトのアクティビティ」設定を表示する](https://support.apple.com/guide/mac-help/view-app-website-activity-settings-screen-mchle37ec855/mac) にあります。

週の合計をいくつか残すだけならこれで十分です。何日分ものアプリ別の数字となると手間がかかります。

## 方法2: データベースを自分で読む（上級者向け）

macOSはアプリの使用状況をシステムのデータベースに記録しています。よく知られているのが `~/Library/Application Support/Knowledge/knowledgeC.db` にある `knowledgeC.db` です。これはSQLiteのファイルで、macOSには `sqlite3` コマンドが入っているので、クエリを実行して結果を保存できます。

**システム設定 > プライバシーとセキュリティ > フルディスクアクセス** でターミナルを許可し、終了して開き直します。元のデータベースを変更しないよう、付随する `-wal`・`-shm` ファイルもコピーします。

```
mkdir -p ~/Desktop/screentime-copy
cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/Desktop/screentime-copy/
sqlite3 ~/Desktop/screentime-copy/knowledgeC.db ".tables"
```

`ZOBJECT` や `ZSOURCE` があれば、日別・アプリ別・デバイス別のCSVを作れます。タイムスタンプは2001年1月1日からの秒数で、978307200を足してUnix時間へ変換します。

```
sqlite3 -header -csv ~/Desktop/screentime-copy/knowledgeC.db "
SELECT
  date(o.ZSTARTDATE + 978307200, 'unixepoch', 'localtime') AS day,
  o.ZVALUESTRING AS app,
  ROUND(SUM(o.ZENDDATE - o.ZSTARTDATE) / 60.0, 1) AS minutes,
  s.ZDEVICEID AS device
FROM ZOBJECT o
LEFT JOIN ZSOURCE s ON o.ZSOURCE = s.Z_PK
WHERE o.ZSTREAMNAME = '/app/usage'
GROUP BY day, app, device
ORDER BY day, minutes DESC;
" > ~/Desktop/screen-time.csv
```

CSVはNumbersやExcelで開けます。`app` は `com.apple.Safari` のようなバンドルID、`device` はデバイスです。Webサイトは別ストリームの `/app/webUsage` にあります。テーブルの意味は [knowledgeC.dbとスクリーンタイム](/knowledgec-db-screen-time/) を参照してください。

何も返らない場合は `SELECT DISTINCT ZSTREAMNAME FROM ZOBJECT;` で利用できるストリームを確認します。`Operation not permitted` なら、フルディスクアクセスとターミナルの再起動を確認してください。

始める前に限界を知っておいてください。Appleはこれらのデータベースの仕様を公開していません。macOS 13以降は、使用状況の多くがBiomeという新しい保存場所（`~/Library/Biome` の下）にも記録されるため、`knowledgeC.db` にスクリーンタイムのレポートの内容がすべて入っているとは限らず、合計がAppleの数字とぴったり合わないこともあります。形式はmacOSのアップデートでいつ変わってもおかしくなく、記録されている期間もレポートと同じく短いままです。

## 方法3: スクリーンタイムのデータを読めるアプリ

フルディスクアクセスを許可したアプリなら、読み取りを代わりにやってくれて、毎日分を保存し、あとで書き出すこともできます。macOSがアプリにスクリーンタイムのデータを読ませる方法はフルディスクアクセスしかないので、この許可は必須です。

## iPhoneの分も含めるには

MacにiPhoneの使用状況が届くのは、iPhone（**設定 > スクリーンタイム**）とMac（**システム設定 > スクリーンタイム**）の両方で **デバイス間で共有** がオンになっていて、同じApple Accountを使っている場合だけです。そうすれば **デバイス** ポップアップメニューにiPhoneが現れ、その使用状況をMacで扱えます。[iPhoneから書き出す](/export-screen-time-data-iphone/) も参照してください。

## Macがない場合のCSV作成

iPhoneのレポートをスクリーンショットし、日付・アプリ・分数を表に入力します。テキスト認識表示で数字をコピーする方法もあります。Numbersなら **ファイル > 書き出す > CSV** で保存できます。

## よくある質問

### ターミナルにフルディスクアクセスを与えても安全？

ターミナルで実行するものすべてが保護されたファイルを読めるようになるので、必要なあいだだけ許可し、終わったら **プライバシーとセキュリティ > フルディスクアクセス** でオフに戻しましょう。データベースのコピーにクエリを実行しても、スクリーンタイムのデータ自体は変わりません。

### 1つのアプリだけ書き出せる？

はい。データベースを使う方法なら、アプリのバンドルIDでクエリを絞り込めます。システム設定では、**表示** ポップアップメニューでそのアプリを選び、数字を写します。

## Screen Time Historyでできること

[Screen Time History](/) はmacOS 14以降のMacアプリです。フルディスクアクセスでスクリーンタイムのデータを読み、インストールした日以降の毎日を保存し（「デバイス間で共有」がオンならiPhoneも）、全期間のアプリ別・日別の時間を書き出せます。インストール前にAppleが削除した日は書き出せません。
