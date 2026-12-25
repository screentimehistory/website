---
title: スクリーンタイムをCSVで書き出す方法はある？
description: Appleのスクリーンタイムには、CSVへの書き出し機能はありません。MacならknowledgeC.dbからsqlite3でCSVを作れます。iPhoneはスクリーンショットと手入力の記録で対応します。
question: スクリーンタイムのデータをCSVファイルに書き出すには？
updated: 2026-12-01
related: export-screen-time-data-mac, knowledgec-db-screen-time, keep-screen-time-history-forever, screen-time-by-app
schema: howto
---
**Appleのスクリーンタイムからはできません。CSVに限らず、書き出し機能そのものがありません。** Macなら、ターミナルにフルディスクアクセスを許可したうえで、標準の `sqlite3` ツールでシステムのデータベース `knowledgeC.db` を読み出せば、自分でCSVを作れます。ただし対象はおおむね直近4週間分だけで、数字がAppleのレポートと完全には一致しないこともあります。Macがない場合は、スクリーンショットの数字を表計算シートに手で入力するしかありません。

## MacでknowledgeC.dbからCSVを作る

1. **アップルメニュー > システム設定 > プライバシーとセキュリティ > フルディスクアクセス** を開き、**ターミナル** をオンにします（一覧にない場合は **+** ボタンで追加します）。そのあとターミナルを終了して開き直します。
2. 作業用のフォルダを作ります: `mkdir -p ~/Desktop/screentime-copy`
3. 使用中のデータベースに触れないよう、データベースと付随ファイルをコピーします: `cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/Desktop/screentime-copy/`
4. コピーが開けるか確認します: `sqlite3 ~/Desktop/screentime-copy/knowledgeC.db ".tables"` を実行して、`ZOBJECT` や `ZSOURCE` を含むテーブルの一覧が出ればOKです。
5. 下のクエリをCSV出力で実行し、デスクトップのファイルに保存します。
6. `screen-time.csv` をNumbersかExcelで開きます。
7. もう必要なければ、ターミナルのフルディスクアクセスをオフに戻します。

このクエリは、日ごと・アプリごとの使用時間を合計します。このデータベースのタイムスタンプはMacの絶対時間（2001年1月1日からの秒数）なので、978307200を足すと通常のUnix時間になります。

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

`app` は `com.apple.Safari` のようなバンドルIDです。ほかのデバイスのデータが入っている場合は、`device` で行がデバイスごとに分かれます。Webサイトの時間は別のストリーム `/app/webUsage` に入っていて、同じ方法で取り出せます。

## 結果を見るときの注意

- **期間は短い。** データベースはレポートとほぼ同じタイミングで古いデータが消されるので、取れるのはおおむね4週間分です。もっと長い履歴が欲しいなら、定期的に実行して毎回のCSVを残しておきましょう。
- **スクリーンタイムと一致しないことがある。** macOS 13以降、Appleは多くの使用データをBiome（`~/Library/Biome`）という新しい保存先にも記録していて、その形式は公開されていません。macOSのバージョンによっては `knowledgeC.db` に一部の使用が入っていなかったり、重なったセッションやごく短いセッションの数え方がAppleのレポートと違ったりします。
- **使えなくなることがある。** これらのテーブルはAppleが公開しているものではなく、アップデートで名前が変わったり空になったりすることがあります。クエリが何も返さないときは、`SELECT DISTINCT ZSTREAMNAME FROM ZOBJECT;` でお使いのバージョンにどんなストリームがあるか確認してください。
- **「Operation not permitted」** と出る場合は、ターミナルにまだフルディスクアクセスがないか、許可したあとにターミナルを再起動していません。

このファイルについて詳しくは [knowledgeC.dbとスクリーンタイム](/knowledgec-db-screen-time/) を参照してください。

## Macがない場合: スクリーンショットと手入力の記録

iPhoneには読み出せるファイルがありません。代わりに次の方法をとります。

- **設定 > スクリーンタイム > 1日の平均**（iOS 26以前は **すべてのアプリとWebサイトのアクティビティを確認する**）を開き、**週** や **日** の表示と **よく使われたもの** の一覧をスクリーンショットします。
- 日付・アプリ・分数の列がある表計算シートを作り、数字を入力します。テキスト認識表示を使えば、スクリーンショットから数字をそのままコピーできます。
- Numbers（**ファイル > 書き出す > CSV**）かGoogleスプレッドシートでCSVとして保存します。

日ごと・アプリごとのデータを毎日やるのは大変ですが、週の合計くらいなら現実的です。**デバイス間で共有** をオンにしてiPhoneの使用状況をMacに送り、上の方法を使うこともできます。[iPhoneからの書き出し](/export-screen-time-data-iphone/) を参照してください。

## Screen Time Historyでできること

[Screen Time History](/) は、フルディスクアクセスで同じスクリーンタイムのデータを読み取るMacアプリなので、ターミナルやSQLは必要ありません。インストールした日からの毎日を保存し、「デバイス間で共有」がオンならiPhoneの分も含めて、保存した全期間の日ごと・アプリごとの時間を書き出せます。インストール前にAppleが削除した日は書き出せません。
