frappe.ui.form.on("Dzion Room Type", {
	refresh(frm) {
		if (!frm.is_new()) {
			frm.add_web_link(`/${frm.doc.route}`, __("View on Website"));
		}
	},
	title(frm) {
		if (frm.doc.title && !frm.doc.slug) {
			frm.set_value("slug", frappe.scrub(frm.doc.title));
		}
	},
	slug(frm) {
		if (frm.doc.slug) {
			frm.set_value("route", `rooms/${frm.doc.slug}`);
		}
	},
});
