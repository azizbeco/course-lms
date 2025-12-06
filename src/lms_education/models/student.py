from odoo import models,fields

class Student(models.Model):
    _inherit = "res.users"

    group_student_ids = fields.One2many("le.group.student","student_id")
    schedule_student_lesson = fields.One2many("le.schedule.student.lesson","student_id")

