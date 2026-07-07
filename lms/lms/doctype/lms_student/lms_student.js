frappe.ui.form.on('LMS Student', {
    refresh: function(frm) {

        if (!frm.is_new()) {

            frm.add_custom_button('Create User', function() {

                frappe.call({
                    method: 'lms.lms.doctype.lms_student.lms_student.create_user',
                    args: {
                        student: frm.doc.name
                    },
                    callback: function(r) {
                        frappe.msgprint(r.message);
                    }
                });

            });

        }
    }
});