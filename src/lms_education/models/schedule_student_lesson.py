from odoo import models,fields,api

class ScheduleStudentLesson(models.Model):
    _name = "le.schedule.student.lesson"
    _description = "Schedule Student Lesson"

    schedule_lesson_id = fields.Many2one("le.schedule.lesson",string="Schedule lesson")
    student_id = fields.Many2one("res.users",string="student")
    attended = fields.Boolean(string="Attended",default=False)

    lesson_date = fields.Date(string="Date")

    def _compute_display_name(self):
        self.display_name = self.student_id.name