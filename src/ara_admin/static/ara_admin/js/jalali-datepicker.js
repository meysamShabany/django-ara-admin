/* Ara Admin — Jalali datepicker (vanilla JS, no library). */
(function () {
    "use strict";

    function g2j(gy, gm, gd) {
        var g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334];
        var jy, gy2, days;
        if (gy > 1600) { jy = 979; gy -= 1600; } else { jy = 0; gy -= 621; }
        gy2 = gm > 2 ? gy + 1 : gy;
        days = 365 * gy + Math.floor((gy2 + 3) / 4) - Math.floor((gy2 + 99) / 100)
            + Math.floor((gy2 + 399) / 400) - 80 + gd + g_d_m[gm - 1];
        jy += 33 * Math.floor(days / 12053); days %= 12053;
        jy += 4 * Math.floor(days / 1461); days %= 1461;
        if (days > 365) { jy += Math.floor((days - 1) / 365); days = (days - 1) % 365; }
        var jm, jd;
        if (days < 186) { jm = 1 + Math.floor(days / 31); jd = 1 + (days % 31); }
        else { jm = 7 + Math.floor((days - 186) / 30); jd = 1 + ((days - 186) % 30); }
        return [jy, jm, jd];
    }
    function j2g(jy, jm, jd) {
        var gy;
        if (jy > 979) { gy = 1600; jy -= 979; } else { gy = 621; }
        var days = 365 * jy + Math.floor(jy / 33) * 8 + Math.floor(((jy % 33) + 3) / 4)
            + 78 + jd + (jm < 7 ? (jm - 1) * 31 : ((jm - 7) * 30 + 186));
        gy += 400 * Math.floor(days / 146097); days %= 146097;
        if (days > 36524) {
            days -= 1; gy += 100 * Math.floor(days / 36524); days %= 36524;
            if (days >= 365) days += 1;
        }
        gy += 4 * Math.floor(days / 1461); days %= 1461;
        if (days > 365) { gy += Math.floor((days - 1) / 365); days = (days - 1) % 365; }
        var gd = days + 1;
        var leap = (gy % 4 === 0 && gy % 100 !== 0) || (gy % 400 === 0);
        var sal_a = [0, 31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
        var gm = 0;
        while (gm < 13 && gd > sal_a[gm]) { gd -= sal_a[gm]; gm++; }
        return [gy, gm, gd];
    }

    var MONTHS = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور",
                  "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"];
    var WEEKDAYS = ["ش", "ی", "د", "س", "چ", "پ", "ج"];
    var DIGITS = "۰۱۲۳۴۵۶۷۸۹";

    function pad2(n) { return n < 10 ? "0" + n : "" + n; }
    function fa(s) { return String(s).replace(/\d/g, function (d) { return DIGITS[+d]; }); }
    function en(s) { return String(s).replace(/[۰-۹]/g, function (c) { return String(DIGITS.indexOf(c)); }); }
    function parse(s) {
        if (!s) return null;
        var parts = en(s).trim().replace(/-/g, "/").split("/");
        if (parts.length < 3) return null;
        var jy = parseInt(parts[0], 10), jm = parseInt(parts[1], 10), jd = parseInt(parts[2], 10);
        if (!jy || !jm || !jd || jm < 1 || jm > 12 || jd < 1 || jd > 31) return null;
        return [jy, jm, jd];
    }
    function leapJ(jy) {
        var r = (jy + 12) % 33;
        return r === 1 || r === 5 || r === 9 || r === 13 || r === 17 || r === 22 || r === 26 || r === 30;
    }
    function daysInMonth(jy, jm) {
        if (jm <= 6) return 31;
        if (jm <= 11) return 30;
        return leapJ(jy) ? 30 : 29;
    }
    function weekdayJ(jy, jm, jd) {
        var g = j2g(jy, jm, jd);
        var d = new Date(g[0], g[1] - 1, g[2]);
        return (d.getDay() + 1) % 7;
    }
    function today() {
        var now = new Date();
        return g2j(now.getFullYear(), now.getMonth() + 1, now.getDate());
    }

    function Picker(input, mode) {
        this.input = input;
        this.mode = mode || "date";
        this.pop = null;
        this.cy = null; this.cm = null;
        this.sy = null; this.sm = null; this.sd = null;
        this._build();
        this._bind();
    }
    Picker.prototype._build = function () {
        var pop = document.createElement("div");
        pop.className = "ara-jdp";
        pop.setAttribute("dir", "rtl");
        pop.innerHTML =
            '<div class="ara-jdp-head">' +
            '<button type="button" class="ara-jdp-nav" data-act="prev-year">«</button>' +
            '<button type="button" class="ara-jdp-nav" data-act="prev-month">‹</button>' +
            '<span class="ara-jdp-title"></span>' +
            '<button type="button" class="ara-jdp-nav" data-act="next-month">›</button>' +
            '<button type="button" class="ara-jdp-nav" data-act="next-year">»</button>' +
            '</div>' +
            '<div class="ara-jdp-weekdays"></div>' +
            '<div class="ara-jdp-grid"></div>' +
            '<div class="ara-jdp-foot">' +
            '<button type="button" class="ara-jdp-btn" data-act="today">امروز</button>' +
            '<button type="button" class="ara-jdp-btn" data-act="clear">پاک کردن</button>' +
            '</div>';
        var wd = pop.querySelector(".ara-jdp-weekdays");
        WEEKDAYS.forEach(function (w) { var s = document.createElement("span"); s.textContent = w; wd.appendChild(s); });
        pop.style.display = "none";
        document.body.appendChild(pop);
        this.pop = pop;
    };
    Picker.prototype._bind = function () {
        var self = this;
        this.input.addEventListener("focus", function () { self.open(); });
        this.input.addEventListener("click", function () { self.open(); });
        this.pop.addEventListener("mousedown", function (e) { e.preventDefault(); });
        this.pop.addEventListener("click", function (e) {
            var t = e.target.closest("[data-act]");
            if (t) self._handle(t.getAttribute("data-act"));
        });
        document.addEventListener("mousedown", function (e) {
            if (self.pop.style.display === "none") return;
            if (self.pop.contains(e.target) || e.target === self.input) return;
            self.close();
        });
        document.addEventListener("keydown", function (e) {
            if (e.key === "Escape" && self.pop.style.display !== "none") { self.close(); self.input.focus(); }
        });
    };
    Picker.prototype._handle = function (act) {
        if (act === "prev-month") this._shift(-1);
        else if (act === "next-month") this._shift(1);
        else if (act === "prev-year") { this.cy -= 1; this._render(); }
        else if (act === "next-year") { this.cy += 1; this._render(); }
        else if (act === "today") { var t = today(); this._select(t[0], t[1], t[2]); }
        else if (act === "clear") { this.input.value = ""; this.close(); }
    };
    Picker.prototype._shift = function (delta) {
        var m = this.cm + delta, y = this.cy;
        if (m < 1) { m = 12; y -= 1; }
        if (m > 12) { m = 1; y += 1; }
        this.cy = y; this.cm = m; this._render();
    };
    Picker.prototype.open = function () {
        var p = parse(this.input.value);
        if (p) { this.cy = p[0]; this.cm = p[1]; this.sy = p[0]; this.sm = p[1]; this.sd = p[2]; }
        else { var t = today(); this.cy = t[0]; this.cm = t[1]; this.sy = null; this.sm = null; this.sd = null; }
        this._render();
        this.pop.style.display = "";
        this._position();
    };
    Picker.prototype.close = function () { this.pop.style.display = "none"; };
    Picker.prototype._position = function () {
        var r = this.input.getBoundingClientRect();
        var pop = this.pop, w = pop.offsetWidth || 280;
        var left = r.left + window.scrollX;
        var top = r.bottom + window.scrollY + 4;
        if (left + w > window.scrollX + document.documentElement.clientWidth - 8) {
            left = window.scrollX + document.documentElement.clientWidth - w - 8;
        }
        if (left < window.scrollX + 8) left = window.scrollX + 8;
        pop.style.left = left + "px";
        pop.style.top = top + "px";
    };
    Picker.prototype._render = function () {
        var y = this.cy, m = this.cm, self = this;
        this.pop.querySelector(".ara-jdp-title").textContent = MONTHS[m - 1] + " " + fa(y);
        var grid = this.pop.querySelector(".ara-jdp-grid");
        grid.innerHTML = "";
        var first = weekdayJ(y, m, 1), count = daysInMonth(y, m);
        for (var i = 0; i < first; i++) {
            var e = document.createElement("span"); e.className = "ara-jdp-empty"; grid.appendChild(e);
        }
        var t = today();
        for (var d = 1; d <= count; d++) {
            var c = document.createElement("button");
            c.type = "button"; c.className = "ara-jdp-day"; c.textContent = fa(d);
            if (y === t[0] && m === t[1] && d === t[2]) c.classList.add("ara-jdp-today");
            if (y === this.sy && m === this.sm && d === this.sd) c.classList.add("ara-jdp-selected");
            c.dataset.day = String(d);
            c.addEventListener("click", (function (yy, mm, dd) {
                return function () { self._select(yy, mm, dd); };
            })(y, m, d));
            grid.appendChild(c);
        }
    };
    Picker.prototype._select = function (jy, jm, jd) {
        this.sy = jy; this.sm = jm; this.sd = jd;
        if (this.mode === "datetime") {
            var mt = (this.input.value || "").match(/\s(\d{1,2}:\d{2}(?::\d{2})?)$/);
            this.input.value = jy + "/" + pad2(jm) + "/" + pad2(jd) + " " + (mt ? mt[1] : "00:00");
        } else {
            this.input.value = jy + "/" + pad2(jm) + "/" + pad2(jd);
        }
        this.input.dispatchEvent(new Event("change", { bubbles: true }));
        this.close();
    };

    function bind() {
        document.querySelectorAll("[data-ara-jalali]").forEach(function (el) {
            if (el._araJdp) return;
            el._araJdp = true;
            new Picker(el, el.getAttribute("data-ara-jalali"));
        });
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", bind);
    else bind();
    document.addEventListener("formset:added", bind);
})();