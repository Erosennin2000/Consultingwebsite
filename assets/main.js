// Put your public inbox here, e.g. "hello@yourdomain.com"
const CONTACT_EMAIL = "";

const $ = (s, el = document) => el.querySelector(s);
const still = matchMedia("(prefers-reduced-motion: reduce)").matches;

const menu = $(".menu"), nav = $("nav");
menu.addEventListener("click", () => menu.setAttribute("aria-expanded", nav.classList.toggle("open")));
addEventListener("keydown", e => { if (e.key === "Escape") { nav.classList.remove("open"); menu.setAttribute("aria-expanded", false); } });

const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: .08 });
document.querySelectorAll(".reveal").forEach(el => io.observe(el));

document.querySelectorAll("a.card").forEach(c => c.addEventListener("pointermove", e => {
  const r = c.getBoundingClientRect();
  c.style.setProperty("--x", e.clientX - r.left + "px");
  c.style.setProperty("--y", e.clientY - r.top + "px");
}));

// Contact form: no server, so it prepares an email
const form = $("#enquiry");
if (form) {
  const KEY = "sennin-enquiry", fields = [...form.querySelectorAll("input,select,textarea")];
  try { const saved = JSON.parse(localStorage.getItem(KEY) || "{}"); fields.forEach(f => { if (saved[f.id]) f.value = saved[f.id]; }); } catch {}
  const topic = new URLSearchParams(location.search).get("topic");
  if (topic && [...form.topic.options].some(o => o.value === topic)) form.topic.value = topic;
  form.addEventListener("input", () => { try { localStorage.setItem(KEY, JSON.stringify(Object.fromEntries(fields.map(f => [f.id, f.value])))); } catch {} });
  form.addEventListener("submit", e => {
    e.preventDefault();
    const v = id => form.querySelector("#" + id).value.trim();
    const subject = `${form.topic.selectedOptions[0].text}: ${v("name")}`;
    const body = `${v("message")}\n\n${v("name")}\n${v("email")}\n${v("company")}`.trim();
    $("#draft").textContent = `Subject: ${subject}\n\n${body}`;
    $("#status").textContent = CONTACT_EMAIL
      ? `Your email app should open. Press send there. If nothing opens, copy the message and email it to ${CONTACT_EMAIL}.`
      : "Our contact inbox isn't set up yet, so nothing has been sent. You can copy your message below.";
    $("#result").style.display = "block"; form.style.display = "none"; $("#result").focus();
    if (CONTACT_EMAIL) location.href = `mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  });
  $("#copy").addEventListener("click", async e => {
    try { await navigator.clipboard.writeText($("#draft").textContent); e.target.textContent = "Message copied"; }
    catch { e.target.textContent = "Select the text above to copy it"; }
  });
  $("#edit").addEventListener("click", () => { form.style.display = ""; $("#result").style.display = "none"; });
}

// Generative art: original particle drawings, one shape per topic
const SHAPES = {
  rings: (i, n) => { const r = .14 + (i % 4) * .09, a = i / n * 25.13; return [.5 + Math.cos(a) * r, .5 + Math.sin(a) * r * 1.5]; },
  bars: (i, n) => { const c = i % 13, h = .15 + .5 * Math.abs(Math.sin(c * .9 + 1)); return [.1 + c * .066, .85 - (Math.floor(i / 13) / (n / 13)) * h]; },
  flow: (i, n) => { const x = i / n, l = i % 5; return [x, .5 + (l - 2) * .17 * (1 - x) + Math.sin(x * 9 + l) * .05 * (1 - x)]; },
  grid: (i, n) => { const c = Math.ceil(Math.sqrt(n * 1.6)), r = Math.ceil(n / c); return [.08 + (i % c) / c * .86, .1 + Math.floor(i / c) / r * .82]; },
  merge: (i, n) => { const a = i / n * 62.8, s = i % 2 ? .62 : .42, r = .1 + (i % 7) * .025; return [s + Math.cos(a) * r, .5 + Math.sin(a) * r * 1.5]; },
  orbit: (i, n) => { const a = i / n * 31.4, k = i % 3, x = Math.cos(a) * (.34 - k * .05), y = Math.sin(a) * .13, t = k * 1.05; return [.5 + x * Math.cos(t) - y * Math.sin(t), .5 + (x * Math.sin(t) + y * Math.cos(t)) * 1.5]; }
};
let held = still;
const arts = [...document.querySelectorAll("canvas.art")].map(cv => {
  const n = cv.classList.contains("bg") ? 520 : 220, g = cv.getContext("2d");
  const o = { cv, g, n, on: false, hover: 0, shape: cv.dataset.shape, pts: Array.from({ length: n }, (_, i) => SHAPES[cv.dataset.shape](i, n)) };
  cv.closest("a")?.addEventListener("pointerenter", () => o.hover = 1);
  cv.closest("a")?.addEventListener("pointerleave", () => o.hover = 0);
  return o;
});
function paint(o, t) {
  const { cv, g, n, pts } = o, w = cv.clientWidth, h = cv.clientHeight, d = Math.min(devicePixelRatio || 1, 2);
  if (cv.width !== Math.round(w * d)) { cv.width = Math.round(w * d); cv.height = Math.round(h * d); }
  g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, w, h);
  const wide = cv.classList.contains("bg") && w > 860, amp = o.hover ? 12 : 4;
  for (let i = 0; i < n; i++) {
    const to = SHAPES[o.shape](i, n), p = pts[i], k = held ? 1 : .06;
    p[0] += (to[0] - p[0]) * k; p[1] += (to[1] - p[1]) * k;
    const x = (wide ? .42 + p[0] * .58 : p[0]) * w + Math.sin(t * .0011 + i) * amp, y = p[1] * h + Math.cos(t * .0013 + i * 1.7) * amp;
    g.fillStyle = i % 9 === 0 ? "#ff6a3d" : i % 3 === 0 ? "#fff" : "#7f93d6";
    g.beginPath(); g.arc(x, y, i % 9 === 0 ? 3.2 : 1.8, 0, 7); g.fill();
  }
}
const seen = new IntersectionObserver(es => es.forEach(e => arts.find(o => o.cv === e.target).on = e.isIntersecting));
arts.forEach(o => { seen.observe(o.cv); paint(o, 0); });
addEventListener("resize", () => arts.forEach(o => paint(o, 0)));

// Featured carousel
const feature = $("#feature");
let at = 0, elapsed = 0, last = 0, hovering = false;
const slides = [...document.querySelectorAll(".slide")], tabs = [...document.querySelectorAll(".tabs button:not(#hold)")];
function show(i) {
  at = i; elapsed = 0;
  slides.forEach((s, k) => s.classList.toggle("on", k === i));
  tabs.forEach((b, k) => { b.setAttribute("aria-pressed", k === i); b.firstElementChild.style.setProperty("--p", 0); });
  const bg = arts.find(o => o.cv.classList.contains("bg")); bg.shape = slides[i].dataset.shape; paint(bg, last);
}
if (feature) {
  tabs.forEach((b, i) => b.addEventListener("click", () => show(i)));
  const hold = $("#hold"), label = () => hold.textContent = held ? "Play" : "Pause";
  hold.addEventListener("click", () => { held = !held; document.body.classList.toggle("held", held); label(); }); label();
  feature.addEventListener("pointerenter", e => { if (e.pointerType === "mouse") hovering = true; });
  feature.addEventListener("pointerleave", () => hovering = false);
}
requestAnimationFrame(function tick(t) {
  const dt = Math.min(t - last, 50); last = t;
  if (!held) {
    arts.forEach(o => o.on && paint(o, t));
    if (feature && !hovering && !feature.querySelector(":focus-visible")) {
      elapsed += dt; tabs[at].firstElementChild.style.setProperty("--p", elapsed / 7000);
      if (elapsed > 7000) show((at + 1) % slides.length);
    }
  }
  requestAnimationFrame(tick);
});

// Finder
$(".finder")?.addEventListener("submit", e => {
  e.preventDefault();
  const need = $("#need"), title = need.selectedOptions[0].text;
  $("#answer").innerHTML = `<p>Start with our article on ${title}, then tell us about your ${$("#sector").value}.</p><p class="actions"><a class="btn accent" href="insight-${need.value}.html">Read the article</a><a class="btn ghost" href="contact.html">Contact us</a></p>`;
});

// Insights search and filters
const q = $("#q");
if (q) {
  let topic = "All";
  const chips = [...document.querySelectorAll(".chips button")], cards = [...document.querySelectorAll(".story")];
  const apply = () => {
    let found = 0;
    cards.forEach(c => { const ok = (topic === "All" || c.dataset.topic === topic) && c.textContent.toLowerCase().includes(q.value.trim().toLowerCase()); c.hidden = !ok; if (ok) { found++; c.classList.add("in"); } });
    $("#none").hidden = found > 0;
    chips.forEach(b => b.setAttribute("aria-pressed", b.textContent === topic));
  };
  q.addEventListener("input", apply);
  chips.forEach(b => b.addEventListener("click", () => { topic = b.textContent; apply(); }));
  $("#clear").addEventListener("click", () => { q.value = ""; topic = "All"; apply(); });
}

// Article: reading progress and link copy
const bar = $("#read");
if (bar) addEventListener("scroll", () => bar.style.transform = `scaleX(${Math.min(1, scrollY / (document.documentElement.scrollHeight - innerHeight))})`, { passive: true });
$("#share")?.addEventListener("click", async e => {
  try { await navigator.clipboard.writeText(location.href); e.target.textContent = "Link copied"; }
  catch { e.target.textContent = "Copy it from the address bar"; }
});
