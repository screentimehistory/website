---
title: Cách xem lịch sử Thời gian sử dụng trên Mac
description: Xem lịch sử tại Cài đặt hệ thống > Thời gian sử dụng > Hoạt động ứng dụng & web, rồi chọn ngày hoặc tuần. Mac chỉ lưu khoảng bốn tuần gần nhất.
question: Làm sao để xem lịch sử Thời gian sử dụng trên Mac?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Mở Cài đặt hệ thống > Thời gian sử dụng > Hoạt động ứng dụng & web, rồi lùi về trước bằng mũi tên hoặc menu bật lên Ngày.** Bạn có thể xem từng ngày hoặc cả tuần, riêng Mac hoặc tất cả thiết bị. Lịch sử chỉ có khoảng bốn tuần: macOS xóa những ngày cũ hơn và không có cài đặt, tệp xuất hay bản sao iCloud nào giữ chúng lâu hơn.

## Xem các ngày và tuần trước trên Mac

1. Chọn **menu Apple** > **Cài đặt hệ thống** rồi bấm **Thời gian sử dụng** trong thanh bên.
2. Bấm **Hoạt động ứng dụng & web**.
3. Dùng menu bật lên **Thiết bị** để chọn máy Mac này, iPhone hoặc **Tất cả thiết bị**.
4. Dùng **mũi tên trái và phải** để chuyển từng ngày, hoặc mở **menu bật lên Ngày** và chọn một tuần, chẳng hạn **Tuần trước**.
5. Dưới biểu đồ, dùng menu bật lên **Hiển thị** để chuyển giữa ứng dụng và danh mục, rồi bấm một ứng dụng để xem thời gian trong kỳ đó.
6. Bấm **Hôm nay** để quay ngay về ngày hiện tại.

Để xem lịch sử mở máy và thông báo, quay lại khung Thời gian sử dụng rồi mở **Mở máy** hoặc **Thông báo**; các mục này có bộ chọn ngày tương tự.

Nếu iPhone không có trong menu bật lên **Thiết bị**, hãy bật **Chia sẻ trên các thiết bị** trên cả iPhone và Mac. Xem cách thiết lập tại [Thời gian sử dụng trên Mac](/screen-time-on-mac/).

## Xem lại được bao lâu, và vì sao?

Apple không công bố con số, nhưng báo cáo trên Mac giữ khoảng bốn tuần tương tự iPhone. Khi một ngày hết thời hạn lưu, dữ liệu biến mất khỏi cả Cài đặt hệ thống lẫn cơ sở dữ liệu bên dưới. Không có chế độ xem tháng hay năm, nên chỉ riêng báo cáo của Apple không thể trả lời câu hỏi như “tháng Ba tôi dùng Mac bao lâu?”. Xem chi tiết tại [Thời gian sử dụng xem lại được bao lâu](/see-screen-time-from-months-ago/).

## Lịch sử nằm ở đâu trên ổ đĩa?

Dữ liệu Thời gian sử dụng trên Mac được lưu trong cơ sở dữ liệu hệ thống, không phải một tệp bạn có thể mở trực tiếp. Trước đây, nguồn chính là `knowledgeC.db` trong `~/Library/Application Support/Knowledge/`, với hoạt động ứng dụng trong bảng `ZOBJECT` dưới các tên stream như `/app/usage`. Từ macOS 13, Apple còn ghi nhiều dữ liệu này vào Biome (`~/Library/Biome`), với định dạng không được công bố và thay đổi giữa các phiên bản.

Đọc các tệp này đòi hỏi cấp quyền truy cập đầy đủ vào ổ đĩa cho Terminal hoặc công cụ khác. Nếu thử, hãy sao chép tệp trước rồi truy vấn bản sao. Các bản ghi cũng chỉ bao phủ khoảng thời gian ngắn đó, nên cách này không tìm ra lịch sử cũ hơn. Xem [knowledgeC.db và Thời gian sử dụng](/knowledgec-db-screen-time/).

## Câu hỏi thường gặp

### Có thể xuất lịch sử Thời gian sử dụng từ Mac không?

Không xuất được từ Cài đặt hệ thống vì không có nút xuất. Các lựa chọn là chụp màn hình, tự chép số liệu, tự truy vấn cơ sở dữ liệu hoặc dùng ứng dụng đọc dữ liệu. Xem [xuất dữ liệu Thời gian sử dụng trên Mac](/export-screen-time-data-mac/).

### Vì sao Mac hiển thị ít ngày hơn iPhone?

Mỗi thiết bị giữ khoảng dữ liệu riêng tính từ lúc Thời gian sử dụng được bật trên đó. Nếu Thời gian sử dụng hoặc Chia sẻ trên các thiết bị mới được bật trên Mac, hay Mac đã bị đặt lại hoặc đăng nhập Tài khoản Apple khác, dữ liệu hiển thị sẽ ít hơn.

### Bản sao lưu Time Machine có giữ Thời gian sử dụng cũ không?

Bản sao lưu Time Machine có thể chứa bản sao các cơ sở dữ liệu hệ thống này, nhưng Apple không cung cấp cách khôi phục lịch sử Thời gian sử dụng từ đó, và tự thay thế cơ sở dữ liệu hệ thống có thể gây lỗi. Đừng dựa vào nó để lưu lịch sử.

## Screen Time History giúp được gì?

[Screen Time History](/) là ứng dụng Mac đọc cùng dữ liệu này khi được bạn cấp quyền (quyền truy cập đầy đủ vào ổ đĩa) và lưu từng ngày kể từ khi cài đặt. Nhờ đó, bạn có chế độ xem tháng và năm, mức trung bình mỗi ngày, thời gian theo từng ứng dụng và khả năng xuất toàn bộ lịch sử. Khi bật Chia sẻ trên các thiết bị, iPhone cũng được bao gồm. Ứng dụng không thể khôi phục những ngày macOS đã xóa trước khi được cài đặt.
