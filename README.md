# Mamdani Fuzzy Controller – Fan-Speed Recommendation

Bài tập nhóm môn Trí tuệ nhân tạo (S10): thiết kế và đánh giá bộ điều khiển logic mờ Mamdani
cho lệnh tốc độ quạt từ nhiệt độ T (0–40 °C) và độ ẩm tương đối H (0–100%).
Suy diễn min–max, giải mờ centroid trên lưới u = 0, 1, …, 100 (9 luật, 3×3).

## Cài đặt

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Chạy code của Nhi

```bash
python nhi/Nhi_Mamdani_Analysis.py            # in kết quả, lưu hình và CSV
python nhi/Nhi_Mamdani_Analysis.py --show     # thêm: mở cửa sổ hình
```

Kết quả lưu trong `nhi/results/` (hình PNG và bảng CSV). Kết quả mong đợi: u* = 62,9036% tại (T, H) = (24, 55).

## Phân công code

| Thư mục | Người phụ trách | Mục báo cáo |
|---|---|---|
| `nhi/` | Nhi | 4.3, 4.4, 5.3, 5.4, 5.5 |
| `nha/` | Nhã | 4.1, 4.2, 4.8, 5.1, 5.2 |
| `duyen/` | Duyên | 4.5, 4.6, 4.7 |

Các mục khác (Chương 1, 2, 3, 6, 7, 8) là nội dung báo cáo, theo Task Tracker của nhóm.

## Tham số dùng chung (Bảng 3.2)

| Biến | Low | Medium | High |
|---|---|---|---|
| T (°C) | trap(0,0,10,20) | tri(10,20,30) | trap(20,30,40,40) |
| H (%) | trap(0,0,25,50) | tri(25,50,75) | trap(50,75,100,100) |
| u (%) | trap(0,0,25,50) | tri(25,50,75) | trap(50,75,100,100) |

Bảng luật (hàng: T, cột: H):

| T \ H | Low | Medium | High |
|---|---|---|---|
| Low | Fan Low | Fan Low | Fan Medium |
| Medium | Fan Low | Fan Medium | Fan High |
| High | Fan Medium | Fan High | Fan High |

Baseline ngưỡng cứng: T < 15 / 15–25 / > 25; H < 37,5 / 37,5–62,5 / > 62,5; đầu ra 19,4 / 50 / 80,6%.
Nếu đổi tham số hoặc luật, mọi người phải cập nhật code, hình, bảng và báo cáo cùng lúc.

## Quy trình Git

- Không đẩy trực tiếp lên `main`. Mỗi người làm trên nhánh riêng (`nhi/…`, `nha/…`, `duyen/…`) rồi mở Pull Request.
- Cần ít nhất một người khác review trước khi merge.
- Chỉ sửa file trong thư mục của mình để tránh xung đột.
- Commit nhỏ, thông điệp rõ, ví dụ: `Add sensitivity analysis for R3`.

## Đối chiếu chéo (mục 4.7)

Code của Duyên (mục 4.6) và code của Nhi cài đặt độc lập; cả hai phải cho 62,9036% tại (24, 55).

## Khai báo công cụ AI

Ghi tại đây công cụ AI đã dùng (nếu có) và cách nhóm tự kiểm chứng, theo yêu cầu của đề (đưa vào Phụ lục báo cáo).
