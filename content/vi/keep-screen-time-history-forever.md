---
title: Cách lưu lịch sử Thời gian sử dụng lâu dài
description: Thời gian sử dụng xóa dữ liệu sau khoảng bốn tuần. Muốn lưu lâu dài, hãy chụp màn hình, ghi chép mỗi tuần hoặc dùng ứng dụng tự lưu hằng ngày.
question: Làm sao để giữ lịch sử Thời gian sử dụng mãi mãi?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Hãy lưu trước khi Apple xóa.** Thời gian sử dụng của Apple chỉ giữ khoảng bốn tuần và không có cài đặt nào để giữ nhiều hơn. Vì vậy, giữ “mãi mãi” nghĩa là sao chép dữ liệu sang nơi khác ít nhất một lần mỗi vài tuần: chụp màn hình, ghi lại hoặc dùng ứng dụng tự lưu. Không cách nào giữ được những ngày đã mất, nên bắt đầu càng sớm thì lịch sử càng dài.

## Thói quen hằng tuần không cần thêm ứng dụng

1. Chọn một ngày cố định, chẳng hạn thứ Hai hằng tuần, rồi đặt lời nhắc lặp lại.
2. Trên iPhone, mở **Cài đặt > Thời gian sử dụng > Trung bình hàng ngày** (trên iOS 26 trở về trước: **Xem Hoạt động ứng dụng & web**).
3. Chạm **Tuần** rồi vuốt về tuần vừa kết thúc.
4. Chụp màn hình biểu đồ có tổng thời gian và mức trung bình mỗi ngày.
5. Cuộn xuống và chụp **Dùng nhiều nhất**, cùng **Mở máy** và **Thông báo** nếu bạn quan tâm.
6. Chép tổng thời gian và mức trung bình mỗi ngày của tuần vào bảng tính hoặc ghi chú: mỗi tuần một dòng.
7. Chuyển ảnh chụp màn hình vào album Ảnh tên “Thời gian sử dụng” để dễ tìm.

Trên Mac, báo cáo tương tự nằm trong **menu Apple > Cài đặt hệ thống > Thời gian sử dụng > Hoạt động ứng dụng & web**. Chọn thiết bị từ menu bật lên **Thiết bị** để các lần ghi chép nhất quán.

Do Apple giữ khoảng bốn tuần, bỏ lỡ một thứ Hai không sao. Bỏ lỡ cả tháng sẽ để lại khoảng trống vĩnh viễn.

## So sánh các lựa chọn

### Chụp màn hình

Nhanh và lưu đầy đủ những gì trên màn hình, nhưng khó tìm kiếm hoặc cộng số liệu về sau. Phù hợp làm bản dự phòng cho sổ theo dõi.

### Ghi chép thủ công

Một bảng tính có ngày, tổng thời gian theo tuần, mức trung bình mỗi ngày và ba ứng dụng dùng nhiều nhất. Dễ cộng theo tháng, năm và vẽ biểu đồ. Bảng chỉ có những gì bạn nhập, nên thường ít chi tiết theo từng ứng dụng.

### Tự đọc cơ sở dữ liệu (Mac, nâng cao)

Trên Mac, dữ liệu Thời gian sử dụng nằm trong cơ sở dữ liệu hệ thống như [knowledgeC.db](/knowledgec-db-screen-time/). Khi Terminal có quyền truy cập đầy đủ vào ổ đĩa, bạn có thể sao chép và truy vấn bằng `sqlite3`, rồi lưu kết quả. Cơ sở dữ liệu cũng chỉ có vài tuần đó, nên phải lặp lại thường xuyên, và Apple thay đổi cách lưu trữ giữa các phiên bản macOS mà không báo trước. [Xuất Thời gian sử dụng ra CSV](/screen-time-csv-export/) hướng dẫn từng bước.

### Ứng dụng lưu từng ngày

Một ứng dụng Mac có quyền truy cập đầy đủ vào ổ đĩa có thể đọc cùng dữ liệu Thời gian sử dụng và lưu lại từng ngày khi dữ liệu phát sinh. Cách này giúp bạn không phải nhớ mỗi thứ Hai, đồng thời giữ được chi tiết từng ứng dụng.

## Những việc có thể làm gián đoạn lịch sử

- **Tắt Thời gian sử dụng.** **Tắt Hoạt động ứng dụng & web** sẽ xóa lịch sử trên thiết bị đó. Hãy lưu những gì cần trước.
- **Thiết bị mới.** iPhone hoặc Mac mới thường bắt đầu Thời gian sử dụng từ số không, kể cả sau khi khôi phục.
- **Đổi Tài khoản Apple.** Đăng xuất hoặc dùng Thời gian sử dụng bằng tài khoản khác có thể đặt lại báo cáo.
- **Tắt Chia sẻ trên các thiết bị.** Khi tắt, Mac không thấy dữ liệu sử dụng iPhone, nên mọi cách lưu trên Mac chỉ bao gồm Mac.

Đồng bộ Thời gian sử dụng qua iCloud không phải sao lưu. Nó chia sẻ cùng khoảng dữ liệu gần đây giữa các thiết bị và xóa ngày cũ theo cùng lịch.

## Những gì không thể có trong lịch sử “mãi mãi”

Bạn không thể thêm những ngày trước khi bắt đầu lưu. Nếu cần số liệu cũ hơn, hãy tìm ảnh chụp màn hình cũ trong Ảnh và Tin nhắn. Để biết những gì có thể và không thể khôi phục, xem [Thời gian sử dụng từ nhiều tháng trước](/see-screen-time-from-months-ago/).

## Screen Time History giúp được gì?

[Screen Time History](/) là ứng dụng Mac (macOS 14 trở lên) đọc cùng dữ liệu Thời gian sử dụng và lưu từng ngày kể từ khi cài đặt, bao gồm iPhone khi bật Chia sẻ trên các thiết bị. Lịch sử được sao lưu vào iCloud của riêng bạn, và bạn có thể xuất thời gian theo từng ứng dụng, từng ngày cho toàn bộ giai đoạn. Ứng dụng cần quyền truy cập đầy đủ vào ổ đĩa và không thể khôi phục những ngày đã bị xóa trước khi cài đặt.
