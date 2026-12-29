# Hướng Dẫn Sử Dụng Bộ Công Cụ Vai C (`docs/report_src/`)

Thư mục này chứa mã nguồn tự động hóa việc dựng `Report.pdf`, highlight ảnh và kiểm tra QA cho **Đàng Minh Hạo (`25127325`)**.

## 1. Dựng lại `Report.pdf`
```bash
python3 docs/report_src/generate_report.py
```
- Tự động đọc số liệu mới nhất từ `docs/notes/raw_tables.md`.
- Tự động nhúng ảnh từ `docs/screenshots_highlighted/` (nếu đã có) hoặc hiển thị khung chờ ghi rõ trường cần khoanh đỏ.
- Xuất trực tiếp ra `submission/25127279_25127325_25127527/Report.pdf`.

## 2. Khoanh đỏ / Highlight ảnh (`highlight_tool.py`)
```bash
python3 docs/report_src/highlight_tool.py part1/p1_r1_brief.png p1_r1_brief.png --box 40,120,520,165 --label "Fa1/0 up/up"
```
Hoặc dùng chế độ hàng loạt `--batch highlights.json`.

## 3. Kiểm tra QA & Đóng gói `.zip` (`qa_check.py`)
```bash
# Chạy kiểm tra QA
python3 docs/report_src/qa_check.py

# Chạy QA và đóng gói thành submission/25127279_25127325_25127527.zip
python3 docs/report_src/qa_check.py --package
```
