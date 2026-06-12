/* GSAP safety net — if CDN fails, hero/footer must not stay invisible */
(function () {
	var GSAP_TIMEOUT = 2500;

	function revealAll() {
		document.querySelectorAll(".gsap-fade-up, .gsap-scale-x, .footer-col").forEach(function (el) {
			el.style.transition = "opacity 0.8s ease, transform 0.8s ease";
			el.style.opacity = "1";
			el.style.transform = "none";
		});
	}

	window.__dzionRevealAll = revealAll;

	var safetyTimer = setTimeout(function () {
		if (typeof gsap === "undefined") {
			console.warn("[Dzion] GSAP not loaded — revealing elements via fallback");
			revealAll();
		}
	}, GSAP_TIMEOUT);

	window.__dzionGsapSafetyTimer = safetyTimer;

	if (typeof gsap !== "undefined") {
		clearTimeout(safetyTimer);
	}

	document.addEventListener("DOMContentLoaded", function () {
		if (typeof gsap !== "undefined") {
			clearTimeout(safetyTimer);
		}
	});
})();

(function () {
	"use strict";

	function clearGsapSafety() {
		if (window.__dzionGsapSafetyTimer) {
			clearTimeout(window.__dzionGsapSafetyTimer);
			window.__dzionGsapSafetyTimer = null;
		}
	}

	function runDzionAnimations() {
		if (typeof gsap !== "undefined" && typeof ScrollTrigger !== "undefined") {
			clearGsapSafety();
			gsap.registerPlugin(ScrollTrigger);

			document.querySelectorAll(".gsap-fade-up").forEach(function (el) {
				var delay = parseFloat(el.getAttribute("data-delay") || "0");
				gsap.to(el, {
					opacity: 1,
					y: 0,
					duration: 1.2,
					delay: delay,
					ease: "power3.out",
				});
			});

			document.querySelectorAll(".gsap-scale-x").forEach(function (el) {
				var delay = parseFloat(el.getAttribute("data-delay") || "0");
				gsap.to(el, {
					opacity: 1,
					scaleX: 1,
					duration: 0.9,
					delay: delay,
					ease: "power2.out",
				});
			});

			var footerCols = document.querySelectorAll(".footer-col");
			if (footerCols.length) {
				footerCols.forEach(function (col, i) {
					gsap.fromTo(
						col,
						{ opacity: 0, y: 30 },
						{
							opacity: 1,
							y: 0,
							duration: 1,
							delay: i * 0.15,
							ease: "power2.out",
							scrollTrigger: {
								trigger: col,
								start: "top 88%",
								once: true,
							},
						}
					);
				});
			}
		} else {
			if (typeof window.__dzionRevealAll === "function") {
				window.__dzionRevealAll();
			} else {
				document.querySelectorAll(".gsap-fade-up, .gsap-scale-x, .footer-col").forEach(function (el) {
					el.style.opacity = "1";
					el.style.transform = "none";
				});
			}
		}
	}

	function setupCursor() {
		if (!window.matchMedia("(pointer: fine)").matches) {
			return;
		}
		document.addEventListener(
			"mousemove",
			function (e) {
				document.body.style.setProperty("--cx", e.clientX + "px");
				document.body.style.setProperty("--cy", e.clientY + "px");
			},
			{ passive: true }
		);
	}

	function setupCountdown() {
		var countdownEl = document.getElementById("countdown");
		if (!countdownEl || !window.DZION || !window.DZION.showCountdown) {
			return;
		}
		var launchDate = new Date(window.DZION.launchDate);
		if (Number.isNaN(launchDate.getTime())) {
			return;
		}

		function pad(n) {
			return String(n).padStart(2, "0");
		}

		function updateCountdown() {
			var now = new Date();
			var diff = launchDate - now;

			if (diff <= 0) {
				countdownEl.innerHTML =
					'<p class="hero-tagline">We are open. Welcome.</p>';
				clearInterval(timer);
				return;
			}

			var days = Math.floor(diff / (1000 * 60 * 60 * 24));
			var hours = Math.floor((diff % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
			var mins = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
			var secs = Math.floor((diff % (1000 * 60)) / 1000);

			var elD = document.getElementById("cd-days");
			var elH = document.getElementById("cd-hours");
			var elM = document.getElementById("cd-mins");
			var elS = document.getElementById("cd-secs");
			if (elD) elD.textContent = pad(days);
			if (elH) elH.textContent = pad(hours);
			if (elM) elM.textContent = pad(mins);
			if (elS) elS.textContent = pad(secs);
		}

		updateCountdown();
		var timer = setInterval(updateCountdown, 1000);
	}

	function setupScrollIndicator() {
		var scrollIndicator = document.getElementById("scroll-indicator");
		if (!scrollIndicator) {
			return;
		}
		window.addEventListener(
			"scroll",
			function () {
				if (window.scrollY > 60) {
					scrollIndicator.style.opacity = "0";
					scrollIndicator.style.pointerEvents = "none";
				} else {
					scrollIndicator.style.opacity = "";
					scrollIndicator.style.pointerEvents = "";
				}
			},
			{ passive: true }
		);
	}

	function setupHeroMuteToggle() {
		var video = document.querySelector(".hero-video--mp4");
		var muteBtn = document.getElementById("muteToggle");
		var muteIcon = document.getElementById("muteIcon");
		if (!video || !muteBtn || !muteIcon || muteBtn.dataset.muteBound === "1") {
			return;
		}
		muteBtn.dataset.muteBound = "1";

		function syncMuteState() {
			var muted = video.muted;
			muteIcon.textContent = muted ? "🔇" : "🔊";
			muteBtn.setAttribute("aria-label", muted ? "Unmute video" : "Mute video");
			muteBtn.setAttribute("aria-pressed", muted ? "false" : "true");
		}

		muteBtn.classList.add("pulse");
		window.setTimeout(function () {
			muteBtn.classList.remove("pulse");
		}, 3200);

		muteBtn.addEventListener("click", function () {
			var willUnmute = video.muted;
			video.muted = !willUnmute;
			if (willUnmute) {
				video.volume = 1;
				video.play().catch(function () {
					/* ignore autoplay follow-up failures */
				});
			}
			syncMuteState();
		});

		video.addEventListener("volumechange", syncMuteState);
		syncMuteState();
	}

	window.dzionHandleNotifySubmit = function (e) {
		e.preventDefault();
		if (!document.body.classList.contains("dzion-body")) {
			return false;
		}

		var form = e.target;
		var input = form.querySelector('input[type="email"]');
		var email = input ? input.value.trim() : "";
		var btn = form.querySelector(".email-btn");
		var errEl = document.getElementById("email-error");
		var okEl = document.getElementById("email-success");

		if (!email) {
			return false;
		}

		function showErr(msg) {
			if (errEl) {
				errEl.textContent = msg;
				errEl.style.display = "block";
			}
		}

		function submit() {
			if (typeof frappe === "undefined" || !frappe.call) {
				showErr("Unable to connect. Please try again later.");
				if (btn) btn.disabled = false;
				if (btn && btn.querySelector(".btn-text")) {
					btn.querySelector(".btn-text").textContent = "NOTIFY ME";
				}
				return;
			}

			frappe.call({
				method: "dzion_resort.api.subscribe_newsletter",
				args: { email: email },
				callback: function (r) {
					if (r.exc) {
						if (btn) btn.disabled = false;
						if (btn && btn.querySelector(".btn-text")) {
							btn.querySelector(".btn-text").textContent = "NOTIFY ME";
						}
						showErr("Something went wrong. Please try again.");
						return;
					}
					form.style.display = "none";
					if (okEl) okEl.style.display = "block";
					if (errEl) errEl.style.display = "none";
				},
			});
		}

		if (btn) btn.disabled = true;
		if (btn && btn.querySelector(".btn-text")) {
			btn.querySelector(".btn-text").textContent = "...";
		}
		if (errEl) errEl.style.display = "none";

		submit();

		return false;
	};

	document.addEventListener("DOMContentLoaded", function () {
		if (!document.body.classList.contains("dzion-body") || window.__dzionPageInit) {
			return;
		}
		window.__dzionPageInit = true;
		setupCursor();
		runDzionAnimations();
		setupCountdown();
		setupScrollIndicator();
		setupHeroMuteToggle();
	});
})();
