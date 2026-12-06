---
title: Mac의 knowledgeC.db와 스크린타임 데이터 읽는 법
description: knowledgeC.db는 macOS의 앱 사용 기록용 SQLite 데이터베이스이며 스크린 타임의 데이터 출처 중 하나입니다. 터미널에 전체 디스크 접근 권한을 부여한 뒤 복사본을 읽을 수 있습니다. 보관 범위는 약 4주이며, 최근 macOS에서는 Biome에도 데이터가 저장됩니다.
question: knowledgeC.db란 무엇이며 스크린타임 데이터를 어떻게 읽나요?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db는 어떤 앱을 언제 사용했는지 등의 활동을 macOS가 기록하는 SQLite 데이터베이스입니다.** 사용자별 파일은 `~/Library/Application Support/Knowledge/knowledgeC.db`에 있으며, 스크린 타임의 데이터 출처 중 하나입니다. 터미널에 전체 디스크 접근 권한을 부여하면 기본 제공 `sqlite3` 도구로 읽을 수 있고, 복사본을 읽는 것이 좋습니다. 구조는 공개되어 있지 않고 기록도 스크린 타임 리포트와 비슷한 약 4주뿐입니다. 최근 macOS에서는 많은 사용 데이터가 Biome이라는 새 저장소로 옮겨졌습니다.

## 위치와 저장 내용

파일은 사용자 라이브러리에 있고, 옆에는 최근 쓰기 내용을 담는 `-wal`, `-shm` 파일이 있습니다. 기본 테이블은 `ZOBJECT`입니다. 각 행은 시작 시각, 종료 시각, 이벤트 종류를 나타내는 ‘스트림’ 이름이 있는 이벤트입니다. 스크린 타임과 관련된 스트림은 다음과 같습니다.

- `/app/usage`: 화면 전면에서 사용한 앱입니다. `ZVALUESTRING`에 번들 식별자(예: `com.apple.Safari`)가 들어 있습니다.
- `/app/webUsage`: 브라우저에서 기록한 웹사이트 사용 시간입니다.

`ZSTARTDATE`와 `ZENDDATE`는 Mac 절대 시간, 즉 2001년 1월 1일 이후의 초 단위 값입니다. 978307200을 더하면 유닉스 시간이 됩니다. `ZSOURCE` 열은 기기 식별자가 포함된 `ZSOURCE` 테이블을 가리키므로 다른 기기에서 동기화된 행을 구분할 수 있습니다.

`/private/var/db/CoreDuet/Knowledge/` 아래에는 더 엄격하게 보호되는 시스템 전체용 파일도 있습니다. 자신의 사용 기록을 보려면 사용자 라이브러리의 파일을 확인하세요.

## 안전하게 읽는 법

1. **Apple 메뉴 > 시스템 설정 > 개인정보 보호 및 보안 > 전체 디스크 접근 권한**을 열고 **터미널**의 권한을 켭니다. 터미널을 종료했다가 다시 엽니다.
2. 데이터베이스와 관련 파일을 별도 폴더로 복사합니다. `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. 복사본을 엽니다. `sqlite3 ~/kc/knowledgeC.db`
4. Mac이 기록하는 스트림을 나열합니다. `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. 날짜 범위를 확인합니다. `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. 끝나면 `.quit`을 입력하고, 더 이상 필요하지 않다면 터미널의 전체 디스크 접근 권한을 끕니다.

먼저 복사하는 이유는 원본을 시스템이 사용 중이기 때문입니다. 복사본을 읽으면 시스템에 방해가 되지 않고 실수로 원본을 바꾸지도 않습니다. 최근 기록이 빠지지 않도록 `-wal` 파일도 복사하세요.

앱별·일별 시간을 스프레드시트 파일로 저장하는 완성된 쿼리는 [스크린 타임 CSV 내보내기](/screen-time-csv-export/)에 있습니다.

## 알아 둘 한계

- **짧은 보관 기간.** 스크린 타임과 비슷한 주기로 약 4주 뒤 정리됩니다. 숨겨진 장기 보관소가 아니며 삭제된 날짜를 복구할 수도 없습니다.
- **Biome.** macOS 13과 iOS 16부터 Apple은 많은 사용 데이터를 `~/Library/Biome` 아래 Biome에 비공개 형식으로 기록합니다. 버전에 따라 `knowledgeC.db`에는 리포트보다 적은 데이터만 있거나 일부 스트림이 비어 있을 수 있습니다.
- **공개되지 않고 바뀌는 구조.** Apple은 업데이트에서 테이블과 스트림 이름을 바꿀 수 있습니다. 지금 작동하는 쿼리가 업데이트 뒤에는 아무 결과도 반환하지 않을 수 있습니다.
- **일치하지 않을 수 있는 합계.** 스크린 타임은 겹치는 세션이나 매우 짧은 세션에 자체 기준을 적용하므로 직접 합산한 값과 리포트가 다를 수 있습니다.
- **아이폰 데이터.** 모든 기기에서 공유가 켜져 있어야 Mac에 도착하며, 저장 위치는 macOS 버전에 따라 다릅니다.

## 자주 묻는 질문

### 전체 디스크 접근 권한 없이 knowledgeC.db를 열 수 있나요?

아니요. macOS가 Knowledge 폴더를 보호하므로 터미널이나 다른 앱에 전체 디스크 접근 권한이 없으면 ‘Operation not permitted’ 오류가 납니다. macOS에서 스크린 타임 데이터를 읽을 수 있도록 허용하는 유일한 방법입니다.

### knowledgeC.db에는 시스템 설정보다 오래된 기록이 있나요?

실제로는 그렇지 않습니다. 비슷한 주기로 정리되므로 보통 몇 달이 아닌 몇 주의 기록만 나옵니다.

### 아이폰에도 knowledgeC.db가 있나요?

iOS에도 비슷한 데이터베이스가 있지만 일반적인 아이폰에서는 접근할 수 없습니다. 앱이나 사용자가 열 수 없으므로 이 데이터를 읽으려면 Mac을 이용하는 것이 현실적인 방법입니다.

### 삭제하거나 수정해도 되나요?

하지 마세요. 시스템 데이터베이스를 수정하면 스크린 타임이나 다른 기능에 문제가 생길 수 있고 얻는 이점도 없습니다. 반드시 복사본에서만 작업하세요.

## Screen Time History가 도움이 되는 경우

Mac 앱 [Screen Time History](/)는 전체 디스크 접근 권한으로 스크린 타임을 읽습니다. 직접 쿼리를 작성하거나 형식 변경을 따라갈 필요가 없습니다. 설치한 날부터 매일 저장하며 모든 기기에서 공유를 켜면 아이폰도 포함됩니다. 시스템이 이미 삭제한 날짜는 되살릴 수 없습니다.
