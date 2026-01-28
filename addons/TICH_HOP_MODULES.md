# TÍCH HỢP VÀ NÂNG CẤP 3 MODULE ODOO

## Tổng Quan
Dự án đã được nâng cấp và tích hợp hoàn chỉnh 3 module chính:
1. **Quản Lý Nhân Sự** (quan_ly_nhan_su)
2. **Quản Lý Khách Hàng** (quan_ly_khach_hang)
3. **Quản Lý Công Việc** (quan_ly_cong_viec)

## Các Thay Đổi Chính

### 1. Module Quản Lý Nhân Sự (quan_ly_nhan_su)

#### Tính Năng Mới:
- **Ảnh đại diện (Avatar)**: 
  - Trường `avatar` cho phép upload ảnh nhân viên
  - Trường `avatar_128` tự động resize cho hiển thị nhanh
  - Hiển thị ảnh trong tree view và form view

- **Thông tin mở rộng**:
  - CMND/CCCD (số, ngày cấp, nơi cấp)
  - Địa chỉ thường trú và tạm trú
  - Tình trạng hôn nhân
  - Thông tin ngân hàng (số tài khoản, tên ngân hàng)

- **Thông tin công việc**:
  - Ngày vào làm, ngày nghỉ việc
  - Trạng thái làm việc (Đang làm, Nghỉ việc, Nghỉ phép)
  - Mức lương
  - Loại hợp đồng (Thử việc, Xác định, Vô thời hạn)

- **Tính toán tự động**:
  - Tuổi (computed từ ngày sinh)
  - Thời gian làm việc (computed từ ngày vào làm)

- **Tích hợp tracking**:
  - Sử dụng `mail.thread` để theo dõi lịch sử thay đổi
  - Chatter box để thảo luận và ghi chú

- **Liên kết với Khách Hàng**:
  - `khach_hang_phu_trach_ids`: Danh sách khách hàng mà nhân viên phụ trách
  - `khach_hang_ho_tro_ids`: Danh sách khách hàng mà nhân viên hỗ trợ

#### Dependencies:
```python
'depends': ['base', 'mail']
```

### 2. Module Quản Lý Khách Hàng (quan_ly_khach_hang)

#### Tính Năng Mới:
- **Tích hợp với Nhân Sự**:
  - `nhan_vien_phu_trach_id`: Nhân viên chịu trách nhiệm chính
  - `nhan_vien_ho_tro_ids`: Các nhân viên hỗ trợ (Many2many)
  
- **Tích hợp với Công Việc**:
  - `du_an_ids`: Các dự án liên quan đến khách hàng (Many2many)

- **Cải tiến UI**:
  - Hiển thị nhân viên phụ trách và hỗ trợ trong form view
  - Hiển thị dự án liên quan
  - Tracking thay đổi nhân viên phụ trách

#### Dependencies:
```python
'depends': ['base', 'mail', 'quan_ly_nhan_su']
```

### 3. Module Quản Lý Công Việc (quan_ly_cong_viec)

#### Model: Dự Án (du_an)
**Tính Năng Mới**:
- **Hình ảnh**:
  - `anh_du_an`: Ảnh minh họa cho dự án
  - `logo_du_an`: Logo của dự án

- **Tích hợp Khách Hàng**:
  - `khach_hang_ids`: Các khách hàng liên quan (Many2many)

- **Tracking**:
  - Người phụ trách được tracking

#### Model: Công Việc (cong_viec)
**Tính Năng Mới**:
- **Hình ảnh và tài liệu**:
  - `anh_cong_viec`: Ảnh minh họa
  - `tai_lieu_dinh_kem`: Tài liệu đính kèm
  - `ten_tai_lieu`: Tên file tài liệu

- **Độ ưu tiên**:
  - Thấp, Trung Bình, Cao, Khẩn Cấp
  - Tracking thay đổi
  - Hiển thị với badge colors

- **Cải tiến UI**:
  - Hiển thị ảnh công việc
  - Upload/download tài liệu đính kèm
  - Badge màu cho độ ưu tiên

#### Dependencies:
```python
'depends': ['base', 'quan_ly_nhan_su', 'quan_ly_khach_hang']
```

## Sơ Đồ Tích Hợp

```
┌─────────────────────┐
│   NHÂN VIÊN         │
│  (nhan_vien)        │
├─────────────────────┤
│ - Avatar/Ảnh        │
│ - Thông tin mở rộng │
│ - Tracking          │
└──────┬──────────────┘
       │
       │ Phụ trách/Hỗ trợ
       │
       ▼
┌─────────────────────┐         ┌─────────────────────┐
│   KHÁCH HÀNG        │◄────────┤    DỰ ÁN           │
│  (customer)         │ Liên kết│   (du_an)          │
├─────────────────────┤         ├─────────────────────┤
│ - Nhân viên phụ trách│        │ - Logo/Ảnh dự án   │
│ - Nhân viên hỗ trợ  │         │ - Khách hàng       │
│ - Dự án liên quan   │         │ - Nhân viên        │
└─────────────────────┘         └──────┬──────────────┘
                                       │
                                       │ Thuộc về
                                       │
                                       ▼
                               ┌─────────────────────┐
                               │   CÔNG VIỆC        │
                               │  (cong_viec)       │
                               ├─────────────────────┤
                               │ - Ảnh công việc    │
                               │ - Tài liệu đính kèm│
                               │ - Độ ưu tiên       │
                               │ - Nhân viên        │
                               └─────────────────────┘
```

## Hướng Dẫn Sử Dụng

### 1. Quản Lý Nhân Viên
- Vào menu **Nhân Sự** > **Nhân Viên**
- Tạo nhân viên mới:
  - Upload ảnh đại diện
  - Điền đầy đủ thông tin cá nhân
  - Nhập thông tin công việc và lương
  - Xem tab "Khách Hàng" để thấy khách hàng được phân công

### 2. Quản Lý Khách Hàng
- Vào menu **Khách Hàng** > **Khách Hàng**
- Tạo/Sửa khách hàng:
  - Chọn **Nhân Viên Phụ Trách** (bắt buộc cho mỗi khách hàng)
  - Thêm **Nhân Viên Hỗ Trợ** nếu cần
  - Liên kết với **Dự Án** nếu có
  
### 3. Quản Lý Dự Án
- Vào menu **Công Việc** > **Dự Án**
- Tạo dự án mới:
  - Upload logo và ảnh dự án
  - Chọn người phụ trách và nhân viên tham gia
  - Thêm khách hàng liên quan (nếu có)
  - Tạo công việc trong tab "Công Việc"

### 4. Quản Lý Công Việc
- Vào menu **Công Việc** > **Công Việc**
- Tạo công việc mới:
  - Chọn dự án
  - Upload ảnh minh họa
  - Đính kèm tài liệu (nếu có)
  - Chọn độ ưu tiên
  - Phân công nhân viên

## Thứ Tự Cài Đặt Module

Do có dependencies, cần cài đặt theo thứ tự:
1. **quan_ly_nhan_su** (không phụ thuộc module nào khác)
2. **quan_ly_khach_hang** (phụ thuộc quan_ly_nhan_su)
3. **quan_ly_cong_viec** (phụ thuộc cả quan_ly_nhan_su và quan_ly_khach_hang)

## Lệnh Cài Đặt/Nâng Cấp

```bash
# Cài đặt/Nâng cấp tất cả 3 module
python3 odoo-bin.py -c odoo.conf -u quan_ly_nhan_su,quan_ly_khach_hang,quan_ly_cong_viec

# Hoặc nâng cấp tất cả
python3 odoo-bin.py -c odoo.conf -u all
```

## Các Ràng Buộc SQL Mới

### Module Nhân Sự:
- `unique_email`: Email phải duy nhất
- `unique_ma_dinh_danh`: Mã định danh phải duy nhất
- `unique_cmnd_cccd`: CMND/CCCD phải duy nhất

## Lưu Ý Quan Trọng

1. **Quyền truy cập**: Đảm bảo file `ir.model.access.csv` đã được cấu hình đúng cho tất cả models
2. **Migration**: Khi nâng cấp từ version cũ, có thể cần migration script cho dữ liệu ảnh
3. **Performance**: Với nhiều ảnh, nên cấu hình attachment storage đúng cách
4. **Backup**: Luôn backup database trước khi nâng cấp module

## Tính Năng Sẽ Được Bổ Sung

- [ ] Dashboard tổng hợp hiển thị thống kê 3 module
- [ ] Báo cáo kết hợp (nhân viên - khách hàng - dự án)
- [ ] Workflow tự động phân công công việc
- [ ] Notification khi thay đổi nhân viên phụ trách
- [ ] Export/Import dữ liệu tích hợp

## Liên Hệ & Hỗ Trợ

Nếu có vấn đề khi sử dụng, vui lòng tạo issue hoặc liên hệ team phát triển.

---
**Ngày cập nhật**: 28/01/2026
**Version**: 1.0.0
**Tác giả**: Team TTDN-15-03-N6
