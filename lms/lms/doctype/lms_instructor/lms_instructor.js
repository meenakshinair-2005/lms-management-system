frappe.ui.form.on('LMS Instructor', {
    refresh: function(frm) {

        if (!frm.is_new()) {

            frm.add_custom_button('Create User', function() {

                frappe.call({
                    method: 'lms.lms.doctype.lms_instructor.lms_instructor.create_user',
                    args: {
                        instructor: frm.doc.name
                    },
                    callback: function(r) {
                        frappe.msgprint(r.message);
                    }
                });

            });

        }
    }
});
