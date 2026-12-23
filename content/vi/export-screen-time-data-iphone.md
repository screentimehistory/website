---
title: Cách xuất dữ liệu Thời gian sử dụng từ iPhone
description: iPhone không có nút xuất Thời gian sử dụng. Bạn có thể chụp màn hình, ghi lại thủ công hoặc đồng bộ dữ liệu sang Mac để xuất từ đó.
question: Làm sao để xuất dữ liệu Thời gian sử dụng từ iPhone?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**iPhone không có tùy chọn xuất dữ liệu.** Thời gian sử dụng của Apple trên iOS không có nút xuất, chia sẻ hay tải về, và ứng dụng không thể đọc dữ liệu thô của tính năng này trên điện thoại. Có hai cách thực tế: tự sao chép báo cáo (chụp màn hình hoặc ghi lại), hoặc bật **Chia sẻ trên các thiết bị** để đồng bộ dữ liệu sử dụng iPhone sang Mac rồi xuất từ Mac. Dù dùng cách nào, bạn cũng chỉ lấy được khoảng bốn tuần gần nhất, vì Apple chỉ giữ chừng đó.

## Cách 1: tự sao chép báo cáo

1. Mở **Cài đặt > Thời gian sử dụng** rồi chạm **Trung bình hàng ngày** (trên iOS 26 trở về trước: **Xem Hoạt động ứng dụng & web**).
2. Chạm **Tuần** (hoặc **Ngày** để xem từng ngày).
3. Chụp màn hình biểu đồ có tổng thời gian và mức trung bình mỗi ngày.
4. Cuộn xuống và chụp các mục **Dùng nhiều nhất**, **Mở máy**, **First Used after Pickup** (ứng dụng dùng đầu tiên sau khi mở máy) và **Thông báo** tùy nhu cầu. Trước tiên, chạm **Show More** dưới mục Dùng nhiều nhất để xem toàn bộ danh sách ứng dụng.
5. Vuốt về các tuần trước và lặp lại với từng tuần bạn muốn lưu.
6. Nếu cần số liệu trong bảng tính, hãy nhập lại từ ảnh chụp màn hình. Tính năng Văn bản trực tiếp cho phép chọn và sao chép chữ trong ảnh chụp màn hình, giúp làm nhanh hơn.

Cách này dùng được trên mọi iPhone, không cần máy tính và bạn có thể chia sẻ ảnh chụp ngay từ Ảnh. Tuy nhiên, sẽ khá mất công nếu cần chi tiết từng ứng dụng trong nhiều ngày.

## Cách 2: đồng bộ sang Mac rồi xuất tại đó

Nếu có máy Mac đăng nhập cùng Tài khoản Apple, bạn có thể xem Thời gian sử dụng của iPhone trên máy đó:

1. Trên iPhone, mở **Cài đặt > Thời gian sử dụng > Quản lý Thời gian sử dụng** rồi bật **Chia sẻ trên các thiết bị** (trên iOS 26 trở về trước, tùy chọn này nằm ngay trong **Cài đặt > Thời gian sử dụng**).
2. Trên Mac, mở **menu Apple > Cài đặt hệ thống > Thời gian sử dụng** rồi bật **Chia sẻ trên các thiết bị** ở phần dưới của khung cài đặt.
3. Chờ một lúc để đồng bộ, sau đó trên Mac, mở **Hoạt động ứng dụng & web** và chọn iPhone từ menu bật lên **Thiết bị**.

Khi dữ liệu iPhone đã có trên Mac, bạn có thêm lựa chọn: đọc dữ liệu từ cơ sở dữ liệu hệ thống bằng `sqlite3`, hoặc dùng ứng dụng Mac có khả năng đọc dữ liệu Thời gian sử dụng. Xem [xuất dữ liệu Thời gian sử dụng trên Mac](/export-screen-time-data-mac/) và hướng dẫn từng bước [xuất Thời gian sử dụng ra CSV](/screen-time-csv-export/).

Nếu iPhone không xuất hiện trong menu Thiết bị, xem [Chia sẻ trên các thiết bị không hoạt động](/share-across-devices-not-working/).

## Những cách không hiệu quả

- **Bản sao lưu iPhone.** Bản sao lưu Finder hay iCloud không phải là tệp xuất Thời gian sử dụng có thể đọc được, và khôi phục từ đó cũng không mang lại các báo cáo cũ.
- **Ứng dụng trên App Store.** Các API Thời gian sử dụng của Apple cho phép ứng dụng đặt giới hạn và hiển thị một phần dữ liệu sử dụng trong giao diện riêng, nhưng không cung cấp lịch sử sử dụng thô để ứng dụng xuất ra.

## Câu hỏi thường gặp

### Có thể xuất Thời gian sử dụng thành tệp CSV từ iPhone không?

Không. Thời gian sử dụng trên iOS không hỗ trợ xuất CSV hay bất kỳ loại tệp nào khác. Cách gần nhất có thể làm trên điện thoại là nhập số liệu từ ảnh chụp màn hình vào bảng tính.

### Có thể xuất dữ liệu cũ đến mức nào?

Chỉ xuất được đến ngày cũ nhất Thời gian sử dụng vẫn hiển thị, tức khoảng bốn tuần. Dữ liệu ngày cũ hơn đã bị xóa và không có cách nào xuất được.

### Có nhất thiết phải có Mac không?

Chỉ cách 2 mới cần Mac. Bạn có thể chụp màn hình và ghi chép thủ công ngay trên iPhone.

### Dữ liệu iPhone của con có đồng bộ sang Mac của tôi không?

Không thể trông cậy vào cách này. Chia sẻ trên các thiết bị đồng bộ các thiết bị đăng nhập cùng Tài khoản Apple, còn trẻ dùng tài khoản riêng. Chia sẻ trong gia đình cho phép xem báo cáo của con, nhưng muốn giữ lại số liệu thì chụp màn hình báo cáo đó là cách đáng tin cậy.

## Screen Time History giúp được gì?

[Screen Time History](/) là ứng dụng Mac nên dùng cách 2: khi bật Chia sẻ trên các thiết bị, ứng dụng đọc dữ liệu Thời gian sử dụng của iPhone đã đồng bộ sang Mac, lưu từng ngày kể từ khi cài đặt và có thể xuất thời gian theo từng ứng dụng, từng ngày cho toàn bộ lịch sử. Ứng dụng không thể xuất những ngày Apple đã xóa trước khi được cài đặt.
