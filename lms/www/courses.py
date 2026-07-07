import frappe
from frappe.utils import today


def get_context(context):

    context.courses = frappe.get_all(
        "LMS Course",
        filters={
            "available_seats": [">", 0],
            "enrollment_end_date": [">=", today()]
        },
        fields=[
            "name",
            "course_name",
            "available_seats",
            "academic_year",
            "enrollment_end_date"
        ]
    )

    return context