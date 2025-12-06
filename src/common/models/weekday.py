from odoo import models, fields


class Weekday(models.Model):
    _name = "common.weekday"
    _description = "Weekday"

    name = fields.Char(string="Name", required=True)
    code = fields.Integer(string="Code", required=True)
