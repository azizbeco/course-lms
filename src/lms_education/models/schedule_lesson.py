from odoo import models, fields,api
from datetime import timedelta



class ScheduleLesson(models.Model):
    _name = "le.schedule.lesson"
    _description = "Schedule Lesson"

    name = fields.Char(string="Name", required=True)
    schedule_table_id = fields.Many2one("le.schedule.table", string="Schedule",ondelete="cascade")
    teacher_id = fields.Many2one("res.users",string="Teacher")
    schedule_student_lesson_ids = fields.One2many("le.schedule.student.lesson", "schedule_lesson_id", string="Student Lessons")

    lesson_date = fields.Date(string="Lesson Date", required=True)
    lesson_start_time = fields.Float(string="Start Time", required=True)
    lesson_end_time = fields.Float(string="End Time", required=True)
    next_lesson_date = fields.Date(string="Next Lesson Date")

    skip_or_move_lesson = fields.Selection([
        ('skip','Skip Lesson'),
        ('move','Move Lesson'),
    ],default="skip")

    skip_lesson_date = fields.Date(string="Lesson Date")
    skip_lesson_start_time = fields.Float(string="Start Time")
    skip_lesson_end_time = fields.Float(string="End Time")

    def schedule_lesson_move_button(self):
        return {
            'type':'ir.actions.act_window',
            'name':f'{self.name} lesson',
            'res_model':'le.schedule.lesson',
            'view_mode':'form',
            'target':'new',
            'view_id':self.env.ref('lms_education.move_schedule_lesson_form').id,
            'context':{
                'default_name': self.name,
                'default_lesson_date': self.lesson_date,
                'default_schedule_table_id': self.schedule_table_id,
                'default_lesson_start_time': self.lesson_start_time,
                'default_lesson_end_time': self.lesson_end_time,
            }
        }

    def skip_schedule_lesson(self):
        for record in self:
            record.sudo().write({
                'lesson_date': record.skip_lesson_date,
                'lesson_start_time': record.skip_lesson_start_time,
                'lesson_end_time': record.skip_lesson_end_time,
            })


    def move_schedule_lesson(self):
        return None


    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for record in records:

            students = self.env["le.group.student"].search([
                ("group_id","=",record.schedule_table_id.group_id.id),
            ])
            for student in students:

                vals = {
                    'schedule_lesson_id':record.id,
                    'student_id':student.student_id.id,
                    'lesson_date':record.lesson_date,
                }
                self.env["le.schedule.student.lesson"].create(vals)

        return records


    @api.constrains("lesson_start_time", "lesson_end_time", "lesson_date", "teacher_id")
    def _check_conflict(self):
        """
        Joriy dars kuni joriy o'qituvchiga dars vaqti konflikt bo'lib qolmasligi tekshirildi
        """

        for record in self:
            if self.env["le.schedule.lesson"].sudo().search_count([
                "&",
                ("lesson_date", "=", record.lesson_date),
                "&",
                ("teacher_id", "=", record.teacher_id.id),
                "|",
                "&",
                ("lesson_start_time", "<", record.lesson_start_time),
                ("lesson_end_time", ">", record.lesson_start_time),
                "&",
                ("lesson_start_time", "<", record.lesson_end_time),
                ("lesson_end_time", ">", record.lesson_end_time),
            ]) > 0:
                raise ValueError("Lesson Conflict")