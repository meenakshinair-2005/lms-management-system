import frappe


def get_context(context):

    course = frappe.form_dict.get("course")
    context.course = course

    if frappe.request.method == "POST":

        student_name = frappe.form_dict.get("student_name")
        email = frappe.form_dict.get("email")
        phone = frappe.form_dict.get("phone")
        department = frappe.form_dict.get("department")

        # Check existing LMS Student
        student = frappe.db.exists(
            "LMS Student",
            {"email": email}
        )

        if not student:

            student_doc = frappe.get_doc({
                "doctype": "LMS Student",
                "student_name": student_name,
                "email": email,
                "phone": phone,
                "department": department,
                "status": "Active"
            })

            student_doc.insert(ignore_permissions=True)

            student = student_doc.name

        # Create LMS Enrollment
        enrollment = frappe.get_doc({
            "doctype": "LMS Enrollment",
            "student": student,
            "course": course,
            
        })

        enrollment.insert(ignore_permissions=True)

        context.message = "Enrollment submitted successfully!"

    return context