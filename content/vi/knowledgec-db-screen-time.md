---
title: knowledgeC.db và dữ liệu Thời gian sử dụng trên Mac
description: knowledgeC.db là cơ sở dữ liệu SQLite ghi hoạt động ứng dụng trên macOS. Bạn có thể đọc bản sao bằng sqlite3, nhưng dữ liệu chỉ có khoảng vài tuần.
question: knowledgeC.db là gì và làm sao đọc dữ liệu Thời gian sử dụng từ đó?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db là cơ sở dữ liệu SQLite nơi macOS ghi lại hoạt động, chẳng hạn ứng dụng nào được dùng vào lúc nào.** Bản dành riêng cho mỗi người dùng nằm tại `~/Library/Application Support/Knowledge/knowledgeC.db` và là một trong các nguồn dữ liệu của Thời gian sử dụng. Khi Terminal có quyền truy cập đầy đủ vào ổ đĩa, bạn có thể đọc bằng công cụ `sqlite3` có sẵn, tốt nhất là đọc bản sao. Cơ sở dữ liệu này không có tài liệu chính thức, chỉ bao phủ khoảng bốn tuần tương tự báo cáo Thời gian sử dụng; trên các phiên bản macOS gần đây, nhiều dữ liệu sử dụng đã chuyển sang kho mới tên Biome.

## Tệp nằm ở đâu và chứa những gì?

Tệp nằm trong thư mục Library của người dùng, cạnh các tệp có đuôi `-wal` và `-shm` chứa những lần ghi gần đây. Bảng chính là `ZOBJECT`. Mỗi dòng là một sự kiện có thời điểm bắt đầu, kết thúc và tên “stream” cho biết loại sự kiện. Những stream liên quan đến Thời gian sử dụng gồm:

- `/app/usage`: ứng dụng nào ở phía trước, với `ZVALUESTRING` chứa mã định danh gói (ví dụ `com.apple.Safari`).
- `/app/webUsage`: thời gian dùng trang web được ghi lại cho trình duyệt.

`ZSTARTDATE` và `ZENDDATE` dùng thời gian tuyệt đối của Mac: số giây kể từ ngày 1 tháng 1 năm 2001. Cộng 978307200 để chuyển sang thời gian Unix. Cột `ZSOURCE` trỏ đến bảng `ZSOURCE`, trong đó có mã định danh thiết bị, giúp phân biệt các dòng đồng bộ từ thiết bị khác.

Còn có một bản dùng chung cho toàn hệ thống trong `/private/var/db/CoreDuet/Knowledge/`, được bảo vệ chặt hơn. Để xem dữ liệu sử dụng của chính bạn, hãy dùng bản trong Library của mình.

## Cách đọc an toàn

1. Mở **menu Apple > Cài đặt hệ thống > Quyền riêng tư & Bảo mật > Quyền truy cập đầy đủ vào ổ đĩa** rồi bật cho **Terminal**. Thoát và mở lại Terminal.
2. Sao chép cơ sở dữ liệu cùng các tệp đi kèm vào thư mục riêng: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Mở bản sao: `sqlite3 ~/kc/knowledgeC.db`
4. Liệt kê các stream Mac đang ghi: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Kiểm tra khoảng ngày: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Gõ `.quit` khi xong và tắt quyền truy cập đầy đủ vào ổ đĩa của Terminal nếu không còn cần.

Vì sao nên sao chép trước: hệ thống đang sử dụng tệp gốc. Đọc bản sao không ảnh hưởng đến nó và tránh vô tình thay đổi dữ liệu. Nhớ sao chép cả tệp `-wal`, nếu không có thể thiếu những bản ghi mới nhất.

Muốn có truy vấn sẵn theo từng ứng dụng, từng ngày để xuất ra tệp bảng tính, xem [xuất Thời gian sử dụng ra CSV](/screen-time-csv-export/).

## Những giới hạn cần nhớ

- **Vẫn chỉ là khoảng thời gian ngắn.** Các bản ghi được dọn theo lịch gần giống Thời gian sử dụng, khoảng bốn tuần. Đây không phải kho lưu trữ dài hạn ẩn, và không thể khôi phục ngày đã xóa từ đó.
- **Biome.** Từ macOS 13 và iOS 16, Apple ghi nhiều dữ liệu sử dụng vào Biome, trong `~/Library/Biome`, theo định dạng không được công bố. Tùy phiên bản, `knowledgeC.db` có thể chứa ít hơn báo cáo Thời gian sử dụng, hoặc một số stream có thể trống.
- **Không có tài liệu và luôn có thể thay đổi.** Apple có thể đổi tên bảng và stream trong bất kỳ bản cập nhật nào. Truy vấn hôm nay chạy được có thể không trả về gì sau khi cập nhật.
- **Tổng số không phải lúc nào cũng khớp.** Thời gian sử dụng áp dụng quy tắc riêng cho các phiên chồng lấn hoặc rất ngắn, nên tổng bạn tính có thể khác báo cáo của Apple.
- **Dữ liệu iPhone.** Dữ liệu sử dụng iPhone chỉ đến Mac khi bật Chia sẻ trên các thiết bị; nơi lưu tùy thuộc phiên bản macOS.

## Câu hỏi thường gặp

### Có thể mở knowledgeC.db mà không cấp quyền truy cập đầy đủ vào ổ đĩa không?

Không. macOS bảo vệ thư mục Knowledge, nên Terminal (hay bất kỳ ứng dụng nào) sẽ báo “Operation not permitted” cho đến khi được cấp quyền truy cập đầy đủ vào ổ đĩa. Đây là cách duy nhất macOS cho phép đọc dữ liệu Thời gian sử dụng.

### knowledgeC.db có dữ liệu Thời gian sử dụng cũ hơn Cài đặt hệ thống không?

Trên thực tế là không. Nó được dọn theo lịch gần như tương tự, nên bạn thường chỉ thấy vài tuần chứ không phải nhiều tháng.

### iPhone có knowledgeC.db không?

iOS có các cơ sở dữ liệu tương tự, nhưng không thể truy cập trên iPhone thông thường. Ứng dụng và người dùng không mở được chúng, nên Mac là nơi thực tế để đọc dữ liệu này.

### Có thể xóa hoặc sửa tệp không?

Đừng làm vậy. Sửa cơ sở dữ liệu hệ thống có thể làm hỏng Thời gian sử dụng hoặc tính năng khác, mà không có lợi ích gì. Chỉ thao tác trên bản sao.

## Screen Time History giúp được gì?

[Screen Time History](/) là ứng dụng Mac đọc dữ liệu Thời gian sử dụng bằng quyền truy cập đầy đủ vào ổ đĩa, giúp bạn không phải tự viết truy vấn hay theo dõi thay đổi định dạng. Ứng dụng lưu từng ngày kể từ khi cài đặt, bao gồm iPhone khi bật Chia sẻ trên các thiết bị, và không thể lấy lại những ngày hệ thống đã xóa.
