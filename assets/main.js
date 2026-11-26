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

// Hero: five strands (one per founder) converge into one line
const cv = $("#strands");
if (cv) {
  const g = cv.getContext("2d");
  let w, h, frame, visible = true;
  const size = () => {
    const d = Math.min(devicePixelRatio || 1, 2);
    w = cv.clientWidth; h = cv.clientHeight;
    cv.width = w * d; cv.height = h * d; g.setTransform(d, 0, 0, d, 0, 0);
  };
  const draw = t => {
    g.clearRect(0, 0, w, h);
    const join = w * .78, mid = h * .5;
    for (let i = 0; i < 5; i++) {
      const start = h * (.14 + i * .18);
      const point = x => {
        const p = Math.min(x / join, 1), k = p * p * (3 - 2 * p);
        return start + (mid - start) * k + Math.sin(x * .011 + t * .0009 + i * 1.7) * 26 * (1 - k);
      };
      g.beginPath(); g.moveTo(0, point(0));
      for (let x = 6; x <= join; x += 6) g.lineTo(x, point(x));
      g.strokeStyle = "rgba(160,176,220,.6)"; g.lineWidth = 1.5; g.stroke();
      const dot = ((t * .07 + i * 230) % join);
      g.beginPath(); g.arc(dot, point(dot), 3.5, 0, 7); g.fillStyle = "#fff"; g.fill();
    }
    g.beginPath(); g.moveTo(join, mid); g.lineTo(w, mid); g.strokeStyle = "#ff6a3d"; g.lineWidth = 4; g.stroke();
    g.beginPath(); g.arc(join, mid, 7 + Math.sin(t * .003) * 2, 0, 7); g.fillStyle = "#ff6a3d"; g.fill();
  };
  const loop = t => { draw(t); frame = requestAnimationFrame(loop); };
  const run = () => { cancelAnimationFrame(frame); if (!still && visible && !document.hidden) frame = requestAnimationFrame(loop); else draw(4000); };
  size(); run();
  addEventListener("resize", () => { size(); run(); });
  document.addEventListener("visibilitychange", run);
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; run(); }).observe(cv);
}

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
