# Đề xuất và phân tích giải pháp: đối soát giỏ hàng

## 1. Input / Output

| Hàm              | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                                                         | Trả về trong các bẫy                                                                                                                                       |
| ----------------- | ---------------------------- | ----------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `same_items_v1` | list                         | True nếu hai giỏ có cùng mã và số lần xuất hiện; ngược lại False | Khác thứ tự: True; khác số lần: False ; hai giỏ rỗng: True ; khác độ dài: False                                                                   |
| `same_items_v2` | list                         | Giống v1                                                                     | Giống v1                                                                                                                                                      |
| `compare_carts` | list                         | Trả về chuỗi thông báo kết quả                                         | Khác độ dài: "Lệch số món: ứng dụng X, web Y"; hai giỏ rỗng: "Khớp 0 món"; cùng độ dài nhưng khác món: "Lệch món: cần đồng bộ lại"  |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước, lưu đồ

- B1: Nhận hai giỏ hàng cart_a, cart_b.
- B2: Nếu độ dài hai giỏ khác nhau, trả về False.
- B3: Duyệt từng phần tử trong cart_a.
- B4: Đếm số lần phần tử đang xét xuất hiện trong cart_a.
- B5: Đếm số lần phần tử đó xuất hiện trong cart_b.
- B6: Nếu hai số đếm khác nhau, trả về False.
- B7: Nếu duyệt hết mà không phát hiện sai lệch, trả về True.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước, lưu đồ

- B1: Nhận hai giỏ hàng
- B2: Kiểm tra độ dài. Nếu khác nhau, trả về False
- B3: Sao chép hai giỏ hàng
- B4: Sắp xếp bản sao thứ nhất bằng Insertion Sort
- B5: Sắp xếp bản sao thứ hai bằng Insertion Sort
- B6: Duyệt hai danh sách đã sắp xếp
- B7: Nếu có vị trí chứa hai mã khác nhau, trả về False
- B8: Nếu tất cả vị trí đều giống nhau, trả về True

## 4. Số phép so sánh và số đo

Phiên bản Python, máy đo:

| Loại giỏ | n     | Giải pháp 1 | Giải pháp 2 |
| ---------- | ----- | ------------- | ------------- |
| Gần xếp  | 500   | 0,017520 s    | 0,000094 s    |
| Gần xếp  | 1.000 | 0,068087 s    | 0,000325 s    |
| Gần xếp  | 2.000 | 0,285523 s    | 0,000418 s    |
| Xáo trộn | 500   | 0,015076 s    | 0,012830 s    |
| Xáo trộn | 1.000 | 0,061217 s    | 0,052942 s    |
| Xáo trộn | 2.000 | 0,256747 s    | 0,209160 s    |

## 5. So sánh theo 5 tiêu chí



| Tiêu chí               | Giải pháp 1: đếm tần suất                                                                     | Giải pháp 2: Insertion Sort                                                                                                       |
| ------------------------ | --------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| Thời gian (Big-O)       | Tốt nhất`O(n)`, xấu nhất`O(n²)`                                                            | Tốt nhất`O(n)`, xấu nhất`O(n²)`                                                                                            |
| Bộ nhớ phụ (Big-O)    | `O(1)`                                                                                            | `O(n)`do sao chép hai giỏ                                                                                                       |
| Kết quả đo            | Gần xếp hay xáo trộn đều cần khoảng`2n²`phép so sánh; chậm rõ rệt ở n lớn         | Gần xếp chỉ khoảng`3n`phép so sánh; xáo trộn có thể tăng lên`O(n²)`. Nhanh hơn rõ rệt trong dữ liệu gần xếp |
| Dễ đọc, dễ bảo trì | Ý tưởng đếm trực tiếp dễ hiểu; nhưng phải cẩn thận để không bỏ qua số lần trùng | Có thêm hàm Insertion Sort và thao tác sao chép; dễ kiểm thử từng bước, cách đối chiếu sau sắp xếp rõ ràng      |
| Phù hợp bối cảnh     | Không phù hợp hàng triệu lượt đối soát giỏ lớn vì luôn quét lặp nhiều lần         | Phù hợp hơn vì dữ liệu kho phần lớn gần có thứ tự và bài kiểm tra 3.000 món/20 lần đạt dưới 1 giây            |

## 6. Lựa chọn và lý do

1. Dữ liệu thực tế được mô tả là phần lớn đã gom theo mã, nên Insertion Sort tận dụng được đặc điểm gần có thứ tự.
2. Ở n = 2.000, trường hợp gần xếp theo mã, giải pháp 2 chỉ cần khoảng 6.000 phép so sánh, trong khi giải pháp 1 cần 8.000.000 phép.
3. Bài đo 3.000 món, gọi 20 lần đạt khoảng 0,0190 giây, đáp ứng giới hạn 1 giây.
4. Sao chép trước khi sắp xếp giúp giữ nguyên thứ tự khách đã thêm trong hai giỏ gốc.
   Nếu giỏ luôn xáo trộn thì lựa chọn có thể thay đổi. Insertion Sort có độ phức tạp xấu nhất O(n²) và trong thử nghiệm xáo trộn, giải pháp 2 chỉ nhanh hơn giải pháp 1 một mức nhỏ ở các cỡ đo. Nếu dữ liệu luôn xáo trộn và được phép dùng thêm cấu trúc dữ liệu phù hợp, nên cân nhắc thuật toán sắp xếp O(n log n) tự cài đặt (ví dụ Merge Sort) thay vì Insertion Sort. Trong phạm vi hai giải pháp đang so sánh, giải pháp 2 vẫn có kết quả đo tốt hơn ở các mẫu xáo trộn này, nhưng lợi thế không lớn và tốn thêm bộ nhớ

## 7. Chạy tay
