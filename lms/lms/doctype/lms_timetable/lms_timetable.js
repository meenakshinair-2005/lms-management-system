frappe.ui.form.on("LMS Timetable", {

    subject: function(frm) {
        frm.set_value("instructor", "");

        frm.set_query("instructor", function() {
            return {
                filters: {
                    subject: frm.doc.subject
                }
            };
        });
    },

    period: function(frm) {

        if (frm.doc.period == "1") {
            frm.set_value("start_time", "09:00:00");
            frm.set_value("end_time", "09:50:00");
        }
        else if (frm.doc.period == "2") {
            frm.set_value("start_time", "09:50:00");
            frm.set_value("end_time", "10:40:00");
        }
        else if (frm.doc.period == "3") {
            frm.set_value("start_time", "10:50:00");
            frm.set_value("end_time", "11:40:00");
        }
        else if (frm.doc.period == "4") {
            frm.set_value("start_time", "11:40:00");
            frm.set_value("end_time", "12:30:00");
        }
        else if (frm.doc.period == "5") {
            frm.set_value("start_time", "13:30:00");
            frm.set_value("end_time", "14:20:00");
        }
        else if (frm.doc.period == "6") {
            frm.set_value("start_time", "14:20:00");
            frm.set_value("end_time", "15:10:00");
        }
    }
});