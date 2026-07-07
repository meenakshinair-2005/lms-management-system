import frappe

@frappe.whitelist(allow_guest=True)
def get_students():
    return frappe.get_all(
        "LMS Student",
        fields=[
            "name",
            "student_name",
            "email",
            "phone",
            "course"
        ]
    )