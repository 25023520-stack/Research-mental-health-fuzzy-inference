# Phân lớp mức độ phổ biến của rối loạn trầm cảm ở cấp quốc gia bằng hệ suy diễn mờ Mamdani

**Lớp học phần:** Trí tuệ nhân tạo (`UET.CS2046 6`)  
**Nhóm thực hiện:** Nhóm 6 — Research Track  

---

## 1. Tên đề tài và mô tả ngắn

* **Tên đề tài:** Phân lớp mức độ phổ biến của rối loạn trầm cảm ở cấp quốc gia bằng hệ suy diễn mờ Mamdani.
* **Mô tả bài toán:** Nghiên cứu này xây dựng hệ suy diễn mờ Mamdani nhằm phân lớp mức độ phổ biến của rối loạn trầm cảm ở cấp độ quốc gia thành 3 mức: **Thấp**, **Vừa**, và **Cao**. Mô hình sử dụng đầu vào là tỉ lệ mắc của 4 rối loạn tâm thần còn lại trong bộ dữ liệu, với đơn vị quan sát là **quốc gia–năm** trong giai đoạn **1990–2019**.
* **Phạm vi nghiên cứu:** Đây là nghiên cứu cắt ngang (cross-sectional study) ở cấp độ quần thể/quốc gia, **không phải** công cụ chẩn đoán hay đánh giá sức khỏe tâm thần cho cá nhân.

---

## 2. Thành viên và phân công

| STT | Họ và tên | Mã sinh viên | Phần phụ trách |
| :-: | :--- | :---: | :--- |
| 1 | `Đỗ Quốc Huy` | `25023482` | `Khảo sát bài báo, lựa chọn phương pháp, làm SP1, SP2, Slide` |
| 2 | `Nguyễn Duy Hưng` | `25023484` | `Kiến thức hệ mờ, Làm Notebook 3, SP2, Slide` |
| 3 | `Đỗ Văn Phúc` | `25023514` | `Khảo sát bài báo, lựa chọn phương pháp, làm SP1, SP2, Slide` |
| 4 | `Trần Anh Quân` | `25023520` | `Notebook 1 2 4, src, Làm SP2, Slide` |

---

## 3. Cấu trúc repository

```text
.
├── data/               # Chứa dữ liệu gốc tải từ Kaggle (không commit lên repo, đã .gitignore)
├── notebooks/          # Các notebook thực nghiệm 01 -> 04
├── outputs/            # Chứa các file kết quả và cấu hình đóng băng (countries_train.csv, countries_test.csv, cv_folds.csv, thresholds.json, rules_crisp.json, test_results.csv,...)
├── src/                # Mã nguồn lõi đã tách module (luật mờ, hệ suy diễn Mamdani)
├── ai_log/             # Nhật ký sử dụng AI 
├── Requirement.txt    # Danh sách thư viện Python cần thiết
└── README.md           # Tài liệu hướng dẫn
```

> **Lưu ý về `outputs/`:** Thư mục này lưu trữ các file đóng băng bao gồm `countries_train.csv`, `countries_test.csv`, `cv_folds.csv`, `thresholds.json`, và `rules_crisp.json` nhằm đảm bảo tính nhất quán và khả năng tái lập chính xác giữa các bước thực nghiệm.

---

## 4. Dữ liệu và cách tải

* **Nguồn dữ liệu:** Kaggle — [`imtkaggleteam/mental-health`](https://www.kaggle.com/datasets/imtkaggleteam/mental-health).
* **Cách thiết lập:** Tải dataset từ link trên, chỉ sử dụng duy nhất file `1- mental-illnesses-prevalence.csv` và đặt trực tiếp vào thư mục `data/`:
  ```text
  data/1- mental-illnesses-prevalence.csv
  ```
* **Quản lý dữ liệu:** Repository không chứa file dữ liệu gốc (thư mục `data/` đã được cấu hình trong `.gitignore`), nhưng nếu nộp dưới dạng file zip thì dữ liệu đã có sẵn trong data/.
* **Bản chất dữ liệu:** Dữ liệu là số liệu ước lượng từ mô hình GBD (Global Burden of Disease) được tổng hợp qua *Our World in Data*, không phải số liệu thu thập từ khảo sát trực tiếp.

---

## 5. Cài đặt môi trường

* **Phiên bản Python:** Python `3.13.14`
* **Cài đặt thư viện:** Cài đặt các thư viện phụ thuộc (`pandas`, `numpy`, `scikit-learn`, `matplotlib`) bằng lệnh:

```bash
pip install -r Requirement.txt
```

---

## 6. Cách chạy lại và kiểm tra tái lập

### Thứ tự chạy các notebook
Mở thư mục gốc repo bằng VS Code và chạy từng notebook (Run All).

1. **Notebook `1` (EDA — Khám phá dữ liệu):**
   * *Đọc:* `data/1- mental-illnesses-prevalence.csv`
   * *Ghi:* Không thay đổi các file đóng băng trong `outputs/` (chỉ thống kê và trực quan hóa dữ liệu).
2. **Notebook `2` (Chia dữ liệu, mô hình baseline và luật cứng):**
   * *Đọc:* `data/1- mental-illnesses-prevalence.csv`
   * *Ghi ra outputs/* các file đóng băng: `countries_train.csv`, `countries_test.csv`, `cv_folds.csv`, `thresholds.json`, `rules_crisp.json` và kết quả các mô hình baseline.
3. **Notebook `4` (Hệ suy diễn mờ Mamdani chính):**
   * *Đọc:* Chỉ đọc các file đóng băng do notebook `2` tạo ra trong `outputs/`.
   * *Ghi ra outputs/*: `test_results.csv`, `fuzzy_cv_results.csv` và các bảng, hình đánh giá khác của hệ mờ.

> **Lưu ý về Notebook `3`:** Notebook `3` chỉ dùng để minh họa hàm thuộc (membership functions) và quá trình giải mờ (defuzzification), không cần chạy để tạo hoặc tái lập kết quả cuối cùng.

### Cấu hình cố định (Reproducibility)
* Seed cố định: `random_state=42`
* Chia tập train/test theo nhóm quốc gia: `GroupShuffleSplit` với tỉ lệ `test_size=0.2`
* Kiểm định chéo (Cross-Validation): `GroupKFold(5)`

### Lưu ý về môi trường chạy
* Toàn bộ quá trình tái lập được kiểm thử bằng Visual Studio Code (mở thư mục gốc của repository, giữ thư mục làm việc mặc định của notebook).
* Notebook `1` và `2` chạy độc lập (không import từ `src/`). Riêng Notebook `3` và `4` có import module trong src/: hai notebook tự xác định thư mục gốc của repo rồi thêm vào sys.path, nên không cần chỉnh thêm cấu hình nào, miễn là các notebook vẫn nằm trong notebooks/ và repo giữ nguyên cấu trúc thư mục.

### Cách kiểm tra tái lập (Verification)
Sau khi chạy lại hoàn chỉnh theo đúng thứ tự `1` → `2` → `4`, chạy lệnh sau tại thư mục gốc của repo:

```bash
git diff outputs/
```

Kết quả đầu ra **phải rỗng** (không phát sinh thay đổi nào trong `outputs/`). Đây là bằng chứng xác nhận kết quả được tái lập chính xác tuyệt đối và việc tách mã nguồn sang `src/` không làm thay đổi số liệu.

---

## 7. Kết quả chính

Kết quả đánh giá chi tiết trên tập test (41 quốc gia) được lưu tại `outputs/test_results.csv` và phân tích đầy đủ trong báo cáo **SP2**:

| Mô hình | Test Accuracy | Test Macro-F1 | Lỗi lệch 2 bậc |
| :--- | :---: | :---: | :---: |
| `Majority` | 0.3374 | 0.1682 | 394 |
| `LogReg` | 0.6033 | 0.6037 | 68 |
| `Tree (depth=3)` | 0.6203 | 0.6207 | 34 |
| **Hệ mờ Mamdani (`Centroid`, $k=0.1$)** | **0.6203** | **0.6207** | **34** |
*Chú thích:* lỗi lệch 2 bậc là số dòng (quốc gia - năm) bị xếp sai giữa hai lớp ở hai đầu (Thấp ↔ Cao).
*Nhận xét:* hệ mờ cho kết quả trùng tree3 trên test (0 dòng đổi nhãn), nên test không phân biệt được hai mô hình.

---

## 8. Nhật ký sử dụng AI

Mỗi lần sử dụng công cụ AI trong quá trình thực hiện bài tập lớn đều được ghi nhận thành một file riêng trong thư mục `ai_log/` tuân thủ đúng mẫu quy định của đề bài.

---

## 9. Hạn chế và lưu ý

* Dữ liệu sử dụng là ước lượng từ mô hình GBD chứ không phải số liệu khảo sát trực tiếp ngoài thực tế.
* Tập test chỉ bao gồm 41 quốc gia, do đó độ mạnh thống kê khi so sánh hiệu năng giữa các mô hình còn hạn chế.
* Mô hình chỉ phục vụ mục đích phân tích thống kê ở cấp độ quốc gia, tuyệt đối không dùng để chẩn đoán hay đánh giá cho cá nhân.
* Dữ liệu gốc không được commit lên repository; cần tải riêng file từ Kaggle theo hướng dẫn ở Mục 4 trước khi chạy lại mã nguồn.