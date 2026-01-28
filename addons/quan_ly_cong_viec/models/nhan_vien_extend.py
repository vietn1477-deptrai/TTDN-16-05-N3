# -*- coding: utf-8 -*-
from odoo import models, fields

class NhanVienExtend(models.Model):
    """Mở rộng model nhan_vien với quan hệ tới dự án và công việc"""
    _inherit = 'nhan_vien'
    
    # Liên kết với dự án và công việc
    du_an_ids = fields.Many2many(
        'du_an', 
        'nhan_vien_du_an_rel', 
        'nhan_vien_id', 
        'du_an_id', 
        string='Dự Án Đang Tham Gia',
        help="Các dự án mà nhân viên này đang tham gia"
    )
    cong_viec_ids = fields.Many2many(
        'cong_viec', 
        'nhan_vien_cong_viec_rel', 
        'nhan_vien_id', 
        'cong_viec_id', 
        string='Công Việc Tham Gia',
        help="Các công việc mà nhân viên này đang thực hiện"
    )
