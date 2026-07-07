import frappe
from frappe.model.document import Document


class LMSStudent(Document):
    pass


@frappe.whitelist()
def create_user(student):
    doc = frappe.get_doc("LMS Student", student)

    # Check if user already exists
    if frappe.db.exists("User", doc.email):
        frappe.throw(f"User {doc.email} already exists")

    # Create User
    user = frappe.get_doc({
        "doctype": "User",
        "email": doc.email,
        "first_name": doc.student_name,
        "enabled": 1,
        "send_welcome_email": 0
    })

    user.insert(ignore_permissions=True)

    # Get actual password from Password field
    password = doc.get_password("password")

    # Set password
    user.set_new_password(password)

    # Assign Student role
    user.add_roles("Student")

    frappe.db.commit()

    frappe.msgprint(
        f"User {doc.email} created successfully with password: {password}"
    )

    return user.name