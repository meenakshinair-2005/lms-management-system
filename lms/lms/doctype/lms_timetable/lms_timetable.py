import frappe
from frappe.model.document import Document


class LMSTimetable(Document):

    def validate(self):

        existing = frappe.get_all(
            "LMS Timetable",
            filters={
                "day": self.day,
                "period": self.period,
                "instructor": self.instructor,
                "name": ["!=", self.name]
            }
        )

        if existing:
            frappe.throw(
                f"Instructor {self.instructor} is already assigned on {self.day} Period {self.period}"
            )

    def after_insert(self):
        self.update_course_timetable()

    def on_update(self):
        self.update_course_timetable()

    def update_course_timetable(self):

        if not self.course:
            return

        course = frappe.get_doc("LMS Course", self.course)

        # Avoid duplicate entries
        for row in course.timetable:
            if (
                row.day == self.day
                and row.period == self.period
                and row.subject == self.subject
            ):
                return

        course.append("timetable", {
            "day": self.day,
            "period": self.period,
            "subject": self.subject,
            "instructor": self.instructor,
            "start_time": self.start_time,
            "end_time": self.end_time
        })

        course.save(ignore_permissions=True)