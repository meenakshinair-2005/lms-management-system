frappe.query_reports["Attendance Report"] = {

    filters: [

        {
            fieldname: "course",
            label: "Course",
            fieldtype: "Link",
            options: "LMS Course"
        },

        {
            fieldname: "student",
            label: "Student",
            fieldtype: "Link",
            options: "LMS Student"
        },

        {
            fieldname: "from_date",
            label: "From Date",
            fieldtype: "Date"
        },

        {
            fieldname: "to_date",
            label: "To Date",
            fieldtype: "Date"
        }

    ]
};
