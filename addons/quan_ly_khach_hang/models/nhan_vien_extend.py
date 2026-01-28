# -*- coding: utf-8 -*-
from odoo import models, fields

class NhanVienExtend(models.Model):
    """Mở rộng model nhan_vien với quan hệ tới khách hàng"""
    _inherit = 'nhan_vien'
    
    # Liên kết với khách hàng (nhân viên phụ trách khách hàng)
    khach_hang_phu_trach_ids = fields.One2many(
        'customer', 
        'nhan_vien_phu_trach_id', 
        string='Khách Hàng Phụ Trách', 
        help="Các khách hàng mà nhân viên này phụ trách chính"
    )
    khach_hang_ho_tro_ids = fields.Many2many(
        'customer', 
        'nhan_vien_customer_support_rel', 
        'nhan_vien_id', 
        'customer_id', 
        string='Khách Hàng Hỗ Trợ', 
        help="Các khách hàng mà nhân viên này hỗ trợ"
    )
