(function () {
	"use strict";

	function initNav() {
		var nav = document.getElementById("dzion-nav");
		var toggle = document.getElementById("dzion-nav-toggle");
		var drawer = document.getElementById("dzion-nav-drawer");
		if (!nav) return;

		window.addEventListener(
			"scroll",
			function () {
				nav.classList.toggle("is-scrolled", window.scrollY > 40);
			},
			{ passive: true }
		);

		if (!toggle || !drawer) return;

		toggle.addEventListener("click", function () {
			var open = toggle.getAttribute("aria-expanded") === "true";
			toggle.setAttribute("aria-expanded", open ? "false" : "true");
			drawer.hidden = open;
		});
	}

	function initRoomFilter() {
		var buttons = document.querySelectorAll(".dzion-filter-btn");
		var cards = document.querySelectorAll(".dzion-room-card[data-category]");
		if (!buttons.length || !cards.length) return;

		buttons.forEach(function (btn) {
			btn.addEventListener("click", function () {
				var filter = btn.getAttribute("data-filter");
				buttons.forEach(function (b) {
					b.classList.toggle("is-active", b === btn);
				});
				cards.forEach(function (card) {
					var cat = card.getAttribute("data-category");
					var show = filter === "all" || cat === filter;
					card.classList.toggle("is-hidden", !show);
				});
			});
		});
	}

	function initLightbox() {
		var box = document.getElementById("dzion-lightbox");
		if (!box || box.dataset.bound === "1") return;
		box.dataset.bound = "1";

		if (box.parentElement !== document.body) {
			document.body.appendChild(box);
		}

		var img = box.querySelector(".dzion-lightbox__img");
		var prevBtn = box.querySelector("[data-lightbox-prev]");
		var nextBtn = box.querySelector("[data-lightbox-next]");
		var counter = box.querySelector(".dzion-lightbox__counter");
		if (!img) return;

		var state = { slides: [], index: 0 };

		function normalizeUrl(url) {
			try {
				return new URL(url, window.location.origin).href;
			} catch (err) {
				return url || "";
			}
		}

		function slideFromTrigger(el) {
			var src = el.getAttribute("data-full") || "";
			if (!src) {
				var thumb = el.querySelector("img");
				src = thumb ? thumb.currentSrc || thumb.src : "";
			}
			var inner = el.querySelector("img");
			return { src: normalizeUrl(src), alt: inner ? inner.alt : "" };
		}

		function collectSlides(scope) {
			return Array.from(scope.querySelectorAll("[data-full]"))
				.map(slideFromTrigger)
				.filter(function (slide) {
					return slide.src;
				});
		}

		function resolveScope(trigger) {
			var path = (document.body.getAttribute("data-path") || "").toLowerCase();
			if (path === "gallery") {
				return document.querySelector(".dzion-site-main") || document;
			}
			return (
				trigger.closest("#room-gallery") ||
				trigger.closest(".dzion-room-gallery") ||
				trigger.closest(".dzion-gallery-section") ||
				trigger.closest(".dzion-gallery-grid") ||
				document
			);
		}

		function updateNav() {
			var multi = state.slides.length > 1;
			if (prevBtn) prevBtn.hidden = !multi;
			if (nextBtn) nextBtn.hidden = !multi;
			if (counter) {
				counter.hidden = !multi;
				counter.textContent = state.index + 1 + " / " + state.slides.length;
			}
		}

		function showIndex(index) {
			if (!state.slides.length) return;
			state.index = (index + state.slides.length) % state.slides.length;
			var slide = state.slides[state.index];
			img.src = slide.src;
			img.alt = slide.alt || "";
			updateNav();
		}

		function reveal() {
			box.hidden = false;
			box.setAttribute("aria-hidden", "false");
			box.classList.add("is-open");
			document.body.classList.add("dzion-lightbox-open");
		}

		function openFromTrigger(trigger) {
			var scope = resolveScope(trigger);
			state.slides = collectSlides(scope);
			var clicked = slideFromTrigger(trigger);
			state.index = state.slides.findIndex(function (slide) {
				return slide.src === clicked.src;
			});
			if (state.index < 0) {
				state.slides = [clicked];
				state.index = 0;
			}
			showIndex(state.index);
			reveal();
		}

		function shut() {
			box.classList.remove("is-open");
			box.hidden = true;
			box.setAttribute("aria-hidden", "true");
			img.removeAttribute("src");
			img.alt = "";
			state.slides = [];
			state.index = 0;
			updateNav();
			document.body.classList.remove("dzion-lightbox-open");
		}

		function step(delta) {
			if (!box.classList.contains("is-open") || state.slides.length < 2) return;
			showIndex(state.index + delta);
		}

		document.addEventListener(
			"click",
			function (e) {
				if (box.classList.contains("is-open")) return;

				var trigger = e.target.closest("[data-full]");
				if (!trigger || trigger.closest("#dzion-lightbox")) return;

				e.preventDefault();
				e.stopPropagation();
				openFromTrigger(trigger);
			},
			true
		);

		box.addEventListener("click", function (e) {
			if (e.target.closest("[data-lightbox-close]")) {
				e.preventDefault();
				e.stopPropagation();
				shut();
				return;
			}
			if (e.target.closest("[data-lightbox-prev]")) {
				e.preventDefault();
				e.stopPropagation();
				step(-1);
				return;
			}
			if (e.target.closest("[data-lightbox-next]")) {
				e.preventDefault();
				e.stopPropagation();
				step(1);
			}
		});

		document.addEventListener("keydown", function (e) {
			if (!box.classList.contains("is-open")) return;
			if (e.key === "Escape") {
				e.preventDefault();
				shut();
			} else if (e.key === "ArrowLeft") {
				e.preventDefault();
				step(-1);
			} else if (e.key === "ArrowRight") {
				e.preventDefault();
				step(1);
			}
		});
	}

	function init() {
		initNav();
		initRoomFilter();
		initLightbox();
	}

	if (document.readyState === "loading") {
		document.addEventListener("DOMContentLoaded", init);
	} else {
		init();
	}
})();
