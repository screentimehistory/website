---
title: スクリーンタイムのAuthKitUIServiceとは？何時間も表示される原因と対処法
description: AuthKitUIServiceは、Apple Accountへのサインイン画面を表示するiPhoneのシステムプロセスです。自分で入れたアプリではなく、表示されるだけで不正ログインを意味するものでもありません。スクリーンタイムで何時間も記録される原因や、iOSの更新・再起動などの対処法を解説します。
question: iPhoneのスクリーンタイムに出るAuthKitUIServiceとは？
updated: 2026-12-11
related: user-authentication-screen-time, screen-time-24-hours, is-screen-time-accurate, why-is-my-screen-time-so-high, screen-time-not-adding-up, imasdk-googleapis-screen-time
faq: true
---
**AuthKitUIServiceはiOSの一部で、誰かがインストールしたアプリではありません。名前が示すのはAppleのサインインの仕組みで、Apple Accountのパスワード入力や確認などの画面を表示します。** スクリーンタイムに出る理由をAppleは説明していませんが、iOS 18以降、数分から数時間の使用時間が表示されるという報告が多数あります（[Apple Community](https://discussions.apple.com/thread/255827083)）。数分なら正常です。何時間も表示される場合は、スクリーンタイムが別の使用時間を誤って計上していることが多く、通常はiOSの更新や再起動で対処します。

## どこに表示されるか

スクリーンタイムのアプリ一覧に、アイコンが空白、または汎用アイコンの項目として表示されます。

- **iOS 27：** 設定 > スクリーンタイム > **1日の平均** を開き、アプリ一覧までスクロールします。
- **iOS 26以前：** 設定 > スクリーンタイム > **すべてのアプリとWebサイトのアクティビティを確認する** を開きます。

**Authentication Services UI** や **FamilyControlsAuthenticationUI** など、似た名前の項目が出ることもあります。これらもシステムの画面で、隠しアプリではありません。

## 関連する項目は何を表しているのか

| 項目 | 含まれると考えられるもの |
|---|---|
| AuthKitUIService | Apple Accountのサインイン画面やパスワード入力画面 |
| Authentication Services UI | 「Appleでサインイン」やパスキーなど、アプリがiOSを通じて開くサインイン画面 |
| FamilyControlsAuthenticationUI | アプリにスクリーンタイムの管理機能の利用を許可するときの確認画面。ある開発者は、アプリにこの権限を許可した後、個人のアカウントでも表示されたと報告しています（[Apple Developer Forums](https://developer.apple.com/forums/thread/719587)）。 |
| User Authentication | Face ID、Touch ID、パスコードの画面。[スクリーンタイムのUser Authentication](/user-authentication-screen-time/) を参照してください。 |

Appleが一覧を公開しているわけではありません。この表は、名前と利用者の報告から読み取れる範囲の説明であり、公式な定義ではありません。

## 何時間も表示される理由

利用者からは、次のような状況が報告されています。

- **ほかのアプリと使用時間が重なっている。** AuthKitUIServiceと別のアプリの時間がほぼ一致していたという報告があります（[Apple Community](https://discussions.apple.com/thread/256039077)）。サインイン画面を何時間も開いていたのではなく、別の項目に時間が誤って割り当てられている可能性があります。
- **確認画面の処理が残っている。** 閉じたはずのApple Accountのパスワード要求など、サインイン画面がバックグラウンドに残り、時間を記録し続けることがあります。
- **特定のiOSバージョンの不具合。** Apple Communityには、不具合の可能性が高いとしてiOSの更新を勧める回答があります（[Apple Community](https://discussions.apple.com/thread/255827083)）。「バッテリー」でも使用量が多く表示されるという報告もあります（[Apple Community](https://discussions.apple.com/thread/256059429)）。

## 対処法

1. 設定 > 一般 > ソフトウェアアップデートで **iOSを更新します**。
2. **iPhoneを再起動します**。
3. **保留中のサインイン要求を確認します。** 設定で自分の名前をタップし、Apple Accountのパスワードを求められたら入力します。「Apple Account設定をアップデート」などの案内が出ていないかも確認してください。
4. **ほかのアプリの時間と比べます。** AuthKitUIServiceと同じ時間のアプリがあれば、本来はそのアプリの使用時間である可能性があります。
5. **更新後も何時間も表示される場合は、** **デバイス間で共有** を一度オフにしてからオンにすると改善したという報告があります。ただし、全員に効果が続いたわけではありません。

この項目だけを非表示にしたり削除したりすることはできません。スクリーンタイムにはアプリ単位の削除機能がありません。[特定のアプリだけスクリーンタイムから削除できるか](/delete-screen-time-one-app/) を参照してください。

## ウイルスや他人のログインではないのか

それを示すものではありません。もともと組み込まれているプロセスの名前なので、表示されただけで誰かがアカウントにサインインしているとはいえません。心配なら、設定 > 自分の名前でデバイス一覧を確認し、見覚えのないものがあればApple Accountのパスワードを変更してください。

## よくある質問

### AuthKitUIServiceはスクリーンタイムの合計に含まれる?

はい。ほかの項目と同じように、その日の合計に加算されます。何時間も表示されていれば、その分だけ合計も多くなります。[スクリーンタイムの合計が合わない理由](/screen-time-not-adding-up/) を参照してください。

### Macにも表示されるのはなぜ?

「デバイス間で共有」がオンだと、あるデバイスの項目が合算レポートにも表示されます。表示対象を1台に絞ると、どのデバイスの記録か確認できます。

### Appleは修正する予定?

Appleからの公式な発表はありません。更新後に報告が減ることもあれば、別の更新後に再び増えることもあります。

## Screen Time Historyでできること

システムの項目によって一部の日の合計が膨らむ場合、直近数週間だけでなく、数ヶ月分を見てどの日に影響したかを確認できると役立ちます。[Screen Time History](/) は、インストールした日からMacのスクリーンタイムを毎日保存する無料のMacアプリです。「デバイス間で共有」がオンならiPhoneの分も保存し、アプリごとの合計をエクスポートできます。Appleの数値を修正したり、インストール前の日の記録を復元したりすることはできません。
