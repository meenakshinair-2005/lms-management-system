import frappe
from frappe.model.document import Document


class LMSAttendance(Document):

    def on_update(self):

        old_doc = self.get_doc_before_save()

        if old_doc:

            if old_doc.status != self.status:

                frappe.msgprint(
                    f"Attendance changed from {old_doc.status} to {self.status}"
                )