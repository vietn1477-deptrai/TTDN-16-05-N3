from odoo import models, fields, api
from datetime import date

class NhanVien(models.Model):
    _name = 'nhan_vien'
    _description = 'Bảng chứa thông tin nhân viên'
    _rec_name = 'display_name'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Thông tin cơ bản
    ma_dinh_danh = fields.Char("Mã Định Danh", tracking=True)
    ngay_sinh = fields.Date("Ngày Sinh", tracking=True)  
    que_quan = fields.Char("Quê Quán", tracking=True)  
    email = fields.Char("Email", tracking=True) 
    gioi_tinh = fields.Selection(
        selection=[
            ('nam','Nam'),
            ('nu', 'Nữ'),
            ('khac', 'Khác'),
        ], 
        string="Giới Tính",
        tracking=True
    )
    so_dien_thoai = fields.Char("Số Điện Thoại", tracking=True)
    
    # Trường ảnh
    avatar = fields.Binary("Ảnh Đại Diện", attachment=True, help="Ảnh đại diện của nhân viên")
    avatar_128 = fields.Image("Avatar 128", related='avatar', max_width=128, max_height=128, store=True)
    
    # Thông tin công việc cơ bản
    ngay_vao_lam = fields.Date("Ngày Vào Làm", tracking=True)
    trang_thai_lam_viec = fields.Selection([
        ('dang_lam', 'Đang Làm Việc'),
        ('nghi_viec', 'Đã Nghỉ Việc'),
        ('nghi_phep', 'Nghỉ Phép'),
    ], string="Trạng Thái", default='dang_lam', tracking=True)
    
    # Tính toán
    tuoi = fields.Integer("Tuổi", compute='_compute_tuoi', store=True)
    thoi_gian_lam_viec = fields.Integer("Thời Gian Làm Việc (Năm)", compute='_compute_thoi_gian_lam_viec', store=True)  
    
    # Quan hệ nội bộ
    lich_su_lam_viec_ids = fields.One2many('lich_su_lam_viec', 'nhan_vien_id', string="Lịch Sử Làm Việc")
    nhom_du_an_ids = fields.Many2many('nhom_du_an', string='Nhóm Dự Án')
    
    # NOTE: Các quan hệ với module khác sẽ được thêm bởi các module tương ứng
    # - du_an_ids sẽ được thêm bởi quan_ly_cong_viec
    # - cong_viec_ids sẽ được thêm bởi quan_ly_cong_viec  
    # - khach_hang_phu_trach_ids sẽ được thêm bởi quan_ly_khach_hang
    # - khach_hang_ho_tro_ids sẽ được thêm bởi quan_ly_khach_hang

    ho_va_ten = fields.Char("Họ và Tên", compute='_tinh_ho_va_ten', store=True)
    display_name = fields.Char(string='Tên Hiển Thị', compute='_compute_display_name', store=True)
    ho_ten_dem = fields.Char("Họ Tên Đệm", required=True)
    ten = fields.Char("Tên", required=True)
    chuc_vu_id = fields.Many2one("chuc_vu", string="Chức vụ", ondelete="set null", tracking=True) 
       
    _sql_constraints = [
        ('unique_email', 'UNIQUE(email)', 'Email đã tồn tại, vui lòng chọn email khác!'),
        ('unique_ma_dinh_danh', 'UNIQUE(ma_dinh_danh)', 'Mã định danh đã tồn tại, vui lòng chọn mã khác!'),
    ]

    @api.depends("ngay_sinh")
    def _compute_tuoi(self):
        """Tính tuổi dựa trên ngày sinh"""
        for record in self:
            if record.ngay_sinh:
                today = date.today()
                record.tuoi = today.year - record.ngay_sinh.year - ((today.month, today.day) < (record.ngay_sinh.month, record.ngay_sinh.day))
            else:
                record.tuoi = 0

    @api.depends("ngay_vao_lam")
    def _compute_thoi_gian_lam_viec(self):
        """Tính thời gian làm việc tính theo năm"""
        for record in self:
            if record.ngay_vao_lam:
                today = date.today()
                delta = today.year - record.ngay_vao_lam.year
                record.thoi_gian_lam_viec = delta
            else:
                record.thoi_gian_lam_viec = 0

    @api.depends("ho_ten_dem", "ten")
    def _tinh_ho_va_ten(self):
        for record in self:
            if record.ho_ten_dem and record.ten:
                record.ho_va_ten = f"{record.ho_ten_dem} {record.ten}".strip()
            else:
                record.ho_va_ten = ""

    @api.onchange("ten", "ho_ten_dem")
    def _onchange_tinh_ma_dinh_danh(self):
        for record in self:
            if record.ho_ten_dem and record.ten:
                chu_cai_dau = ''.join([tu[0] for tu in record.ho_ten_dem.lower().split()])
                record.ma_dinh_danh = record.ten.lower() + chu_cai_dau
            else:
                record.ma_dinh_danh = False

    @api.depends('ho_va_ten', 'ma_dinh_danh')
    def _compute_display_name(self):
        for record in self:
            if record.ma_dinh_danh and record.ho_va_ten:
                record.display_name = f"{record.ho_va_ten} ({record.ma_dinh_danh})"
            elif record.ho_va_ten:
                record.display_name = record.ho_va_ten
            else:
                record.display_name = "Nhân viên mới"