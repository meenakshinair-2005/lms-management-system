import frappe


def execute(filters=None):

    columns = [
        {
            "label": "Student",
            "fieldname": "student",
            "fieldtype": "Link",
            "options": "LMS Student",
            "width": 180
        },
        {
            "label": "Course",
            "fieldname": "course",
            "fieldtype": "Link",
            "options": "LMS Course",
            "width": 180
        },
        {
            "label": "Date",
            "fieldname": "date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": "Status",
            "fieldname": "status",
            "fieldtype": "Data",
            "width": 120
        }
    ]

    conditions = {}

    if filters.get("course"):
        conditions["course"] = filters.get("course")

    if filters.get("student"):
        conditions["student"] = filters.get("student")

    data = frappe.get_all(
        "LMS Attendance",
        filters=conditions,
        fields=[
            "student",
            "course",
            "date",
            "status"
        ]
    )

    if filters.get("from_date") and filters.get("to_date"):

        data = [
            row for row in data
            if filters.get("from_date")
            <= str(row.date)
            <= filters.get("to_date")
        ]

    return columns, data
