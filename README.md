# Mamdani Fuzzy Controller – Fan-Speed Recommendation

Bài tập nhóm môn Trí tuệ nhân tạo (S10): thiết kế và đánh giá bộ điều khiển logic mờ Mamdani
cho lệnh tốc độ quạt từ nhiệt độ T (0–40 °C) và độ ẩm tương đối H (0–100%).
Suy diễn min–max, giải mờ **centroid rời rạc** trên lưới u = 0, 1, …, 100 (9 luật, 3×3).

## Cấu trúc

```
mamdani-fan-controller/
├── README.md
├── requirements.txt      # numpy, matplotlib
├── src/
│   ├── controller.py     # hàm thuộc, 9 luật, suy luận, trọng tâm
│   └── baseline.py       # mô hình ngưỡng cứng
├── experiments/
│   ├── common.py         # tiện ích dùng chung (đường dẫn, lưu hình/CSV)
│   ├── verify_example.py # (24 °C, 55%) → 62.90%, Bảng 4.1–4.4, Hình 4.1
│   ├── simulation.py     # Bảng 4.5, Hình 4.2–4.3
│   ├── compare_baseline.py # Bảng 5.2–5.3, Hình 5.1
│   ├── sensitivity_r3.py # Bảng 5.4, Hình 5.2
│   ├── coverage.py       # Bảng 5.5
│   └── run_all.py        # chạy tất cả script có sẵn
└── results/              # hình và CSV do code sinh ra
```

## Cài đặt và chạy

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python experiments/run_all.py              # chạy tất cả
python experiments/sensitivity_r3.py       # hoặc chạy riêng một mục
python experiments/compare_baseline.py --show   # --show: mở cửa sổ hình
```

Chạy file trong `experiments/` (không chạy `src/`). Kết quả lưu trong `results/`.
Kết quả mong đợi: u* = 62,9036% tại (T, H) = (24, 55).

## Phân công

| File | Mục báo cáo | Người phụ trách |
|---|---|---|
| `src/controller.py`, `src/baseline.py` | 3.3–3.6 (cài đặt), 4.6 | Nhi (bản hiện tại); Duyên đối chiếu độc lập (4.6–4.7) |
| `experiments/verify_example.py` | 4.1–4.4, 4.7 | Nhi (4.3, 4.4); Nhã (4.1, 4.2); Duyên (4.5, 4.7) |
| `experiments/simulation.py` | 4.8 | Nhã |
| `experiments/compare_baseline.py` | 5.2, 5.3 | Nhã (5.2); Nhi (5.3) |
| `experiments/sensitivity_r3.py` | 5.4 | Nhi |
| `experiments/coverage.py` | 5.5 | Nhi |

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

Baseline ngưỡng cứng: T < 15 / 15–25 / > 25; H < 37,5 / 37,5–62,5 / > 62,5.
Mức đầu ra baseline là centroid rời rạc của các tập đầu ra đầy đủ: **19,18 / 50,00 / 80,82%**
(cùng phương pháp giải mờ với Mamdani).
Nếu đổi tham số hoặc luật, cập nhật code, hình, bảng và báo cáo cùng lúc.

## Quy trình Git

- Không đẩy trực tiếp lên `main`. Mỗi người làm trên nhánh riêng (`nhi/…`, `nha/…`, `duyen/…`) rồi mở Pull Request.
- Cần ít nhất một người khác review trước khi merge.
- Sửa `src/` hoặc `experiments/common.py` thì báo cả nhóm, vì mọi script dùng chung.
- Commit nhỏ, thông điệp rõ, ví dụ: `Add sensitivity analysis for R3`.


