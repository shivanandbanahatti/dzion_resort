frappe.ui.form.on("Resort Settings", {
	refresh(frm) {
		if (!frm.doc.site_launched && !frappe.boot.sysdefaults.staging_site) {
			frm.set_intro(
				__(
					"Production is in Coming Soon mode. Marketing pages are hidden until you enable Site Launched."
				),
				"blue"
			);
		}
		frm.add_custom_button(__("Sync Rooms from Djubo"), () => {
			frappe.call({
				method: "dzion_resort.api.resort_admin.sync_djubo_rooms",
				freeze: true,
				callback(r) {
					const msg = r.message || {};
					if (msg.ok) {
						frappe.show_alert({ message: msg.message, indicator: "green" });
						frm.reload_doc();
					} else {
						frappe.msgprint({
							title: __("Djubo Sync"),
							message: msg.message || __("Sync failed"),
							indicator: "orange",
						});
					}
				},
			});
		}).addClass("btn-primary");
	},
	site_launched(frm) {
		if (frm.doc.site_launched) {
			frappe.confirm(
				__(
					"Enable the full public website on production? The homepage and all marketing pages will go live immediately."
				),
				() => {},
				() => {
					frm.set_value("site_launched", 0);
				}
			);
		}
	},
});
