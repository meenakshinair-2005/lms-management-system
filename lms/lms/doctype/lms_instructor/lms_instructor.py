import frappe
from frappe.model.document import Document


class LMSInstructor(Document):
    pass


@frappe.whitelist()
def create_user(instructor):
    doc = frappe.get_doc("LMS Instructor", instructor)

    # Check if user already exists
    if frappe.db.exists("User", doc.email):
        frappe.throw(f"User {doc.email} already exists")

    # Create User
    user = frappe.get_doc({
        "doctype": "User",
        "email": doc.email,
        "first_name": doc.instructor_name,
        "enabled": 1,
        "send_welcome_email": 0
    })

    user.insert(ignore_permissions=True)

    # Get password from LMS Instructor form
    password = doc.get_password("password")

    # Set password
    user.set_new_password(password)

    # Assign Instructor role
    user.add_roles("Instructor")

    frappe.db.commit()

    frappe.msgprint(
        f"User {doc.email} created successfully with password: {password}"
    )

    return user.name
