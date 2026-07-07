import frappe
from frappe.model.document import Document
from frappe.utils import today


class LMSEnrollment(Document):

    def validate(self):
        self.check_duplicate_enrollment()

        # Auto-fill Enrollment Date
        if not self.enrollment_date:
            self.enrollment_date = today()

    def on_update(self):

        # When enrollment becomes Approved
        if self.status == "Approved":

            # Auto-fill Approved By
            if not self.approved_by:
                self.db_set("approved_by", frappe.session.user)

            # Auto-fill Approved Date
            if not self.approved_date:
                self.db_set("approved_date", today())

            # Reduce seat only once
            if not self.seat_reduced:

                course = frappe.get_doc("LMS Course", self.course)

                if course.available_seats <= 0:
                    frappe.throw(
                        f"No seats available for {self.course}"
                    )

                course.available_seats -= 1
                course.save(ignore_permissions=True)

                self.db_set("seat_reduced", 1)

    def check_duplicate_enrollment(self):

        duplicate = frappe.db.exists(
            "LMS Enrollment",
            {
                "student": self.student,
                "course": self.course,
                "name": ["!=", self.name]
            }
        )

        if duplicate:
            frappe.throw(
                f"Student {self.student} is already enrolled in {self.course}"
            )