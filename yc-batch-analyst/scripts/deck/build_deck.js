// Builds 06-patterns-deck.pptx from <results-dir>/patterns.json.
// Usage: node build_deck.js results/<batch-slug>
// Each pattern = 2 slides: (A) the pattern, (B) a company example.
const pptxgen = require("pptxgenjs");

const C = {
  ink: "16192E",      // dark navy - dominant on dark slides
  inkSoft: "2A2F55",
  orange: "F26522",   // YC orange - accent
  paper: "FFFFFF",
  mist: "F1F2F7",     // card tint on light slides
  text: "1E2233",
  muted: "5B6178",
  light: "C9CCE0",
};
const HEAD = "Cambria", BODY = "Calibri";

const path = require("path");
const dir = process.argv[2];
if (!dir) { console.error("Usage: node build_deck.js results/<batch-slug>"); process.exit(1); }
const data = JSON.parse(require("fs").readFileSync(path.join(dir, "patterns.json"), "utf8"));
const patterns = data.patterns;
const BATCH = data.batch, N = patterns.length;

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625 in
pres.title = `YC ${BATCH}: ${N} Startup Patterns`;

function numberCircle(slide, n, x, y, d, fill, color) {
  slide.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { color: fill } });
  slide.addText(String(n), { x, y, w: d, h: d, align: "center", valign: "middle", fontFace: HEAD, bold: true, fontSize: d * 26, color, margin: 0 });
}

function footer(slide, label, dark) {
  slide.addText(label, { x: 0.5, y: 5.2, w: 9, h: 0.25, fontFace: BODY, fontSize: 9, color: dark ? "8E92B0" : C.muted, margin: 0 });
}

function bullets(items, size, color) {
  return items.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < items.length - 1, paraSpaceAfter: 4, fontSize: size, color } }));
}

// ---------- Title ----------
{
  const s = pres.addSlide();
  s.background = { color: C.ink };
  numberCircle(s, N, 0.6, 0.7, 1.0, C.orange, C.paper);
  s.addText(`Startup Patterns from YC ${BATCH}`, { x: 0.6, y: 1.95, w: 8.8, h: 1.0, fontFace: HEAD, bold: true, fontSize: 38, color: C.paper, margin: 0 });
  s.addText("How to read a YC batch, find your own idea, and build it in the right direction", { x: 0.6, y: 2.95, w: 8.2, h: 0.7, fontFace: BODY, fontSize: 18, color: C.light, margin: 0 });
  s.addText([
    { text: `${data.stats.companies} companies`, options: { bold: true, color: C.orange } }, { text: "   ·   ", options: { color: C.light } },
    { text: `${data.stats.agentic} agentic AI`, options: { bold: true, color: C.orange } }, { text: "   ·   ", options: { color: C.light } },
    { text: `${N} patterns × 2 slides`, options: { bold: true, color: C.orange } },
  ], { x: 0.6, y: 4.1, w: 8.8, h: 0.4, fontFace: BODY, fontSize: 16, margin: 0 });
  footer(s, "Source: yc-oss API (YC public directory). \"Why YC funds it\" is inferred from public descriptions.", true);
  s.addNotes("Title slide. Each pattern has two slides: the pattern itself, then one company example.");
}

// ---------- How to use ----------
{
  const s = pres.addSlide();
  s.background = { color: C.paper };
  s.addText("How to use this deck", { x: 0.5, y: 0.35, w: 9, h: 0.7, fontFace: HEAD, bold: true, fontSize: 36, color: C.text, margin: 0 });
  const steps = [
    ["Read one pattern at a time", "Each pattern has 2 slides: the idea, then a real company."],
    ["Open 2 company websites", "Ask: who pays, for what, and why now?"],
    ["Do the exercise", "Every company slide ends with a small task. Write the answer down."],
    ["Test your own idea", "Use the 8-question framework at the end of the deck."],
  ];
  steps.forEach(([h, b], i) => {
    const x = 0.5 + (i % 2) * 4.6, y = 1.35 + Math.floor(i / 2) * 1.75;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 4.3, h: 1.45, fill: { color: C.mist }, line: { color: C.mist }, rectRadius: 0.12 });
    numberCircle(s, i + 1, x + 0.25, y + 0.3, 0.55, C.orange, C.paper);
    s.addText(h, { x: x + 1.0, y: y + 0.22, w: 3.1, h: 0.45, fontFace: BODY, bold: true, fontSize: 16, color: C.text, margin: 0 });
    s.addText(b, { x: x + 1.0, y: y + 0.67, w: 3.1, h: 0.65, fontFace: BODY, fontSize: 13, color: C.muted, margin: 0, valign: "top" });
  });
  footer(s, `YC ${BATCH} · Pattern tutorial`, false);
}

// ---------- Pattern pairs ----------
patterns.forEach((p, i) => {
  const n = i + 1;

  // Slide A: the pattern (dark header band of content, light body)
  const a = pres.addSlide();
  a.background = { color: C.paper };
  numberCircle(a, n, 0.5, 0.38, 0.7, C.orange, C.paper);
  a.addText(`PATTERN ${n} OF ${N}`, { x: 1.4, y: 0.36, w: 5, h: 0.3, fontFace: BODY, bold: true, fontSize: 11, color: C.orange, charSpacing: 2, margin: 0 });
  a.addText(p.title, { x: 1.4, y: 0.62, w: 8.1, h: 0.6, fontFace: HEAD, bold: true, fontSize: 28, color: C.text, margin: 0, fit: "shrink" });

  // Idea callout (dark card)
  a.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y: 1.42, w: 9, h: 0.85, fill: { color: C.ink }, line: { color: C.ink }, rectRadius: 0.1 });
  a.addText(p.idea, { x: 0.75, y: 1.42, w: 8.5, h: 0.85, fontFace: BODY, italic: true, fontSize: 15, color: C.paper, valign: "middle", margin: 0 });

  // Left column: why now + why YC
  a.addText("Why now", { x: 0.5, y: 2.48, w: 4.3, h: 0.3, fontFace: BODY, bold: true, fontSize: 14, color: C.orange, margin: 0 });
  a.addText(p.whyNow, { x: 0.5, y: 2.78, w: 4.3, h: 0.62, fontFace: BODY, fontSize: 12.5, color: C.text, margin: 0, valign: "top" });
  a.addText("Why YC funds it", { x: 0.5, y: 3.48, w: 4.3, h: 0.3, fontFace: BODY, bold: true, fontSize: 14, color: C.orange, margin: 0 });
  a.addText(bullets(p.whyYC, 12.5, C.text), { x: 0.5, y: 3.78, w: 4.3, h: 1.2, fontFace: BODY, margin: 0, valign: "top" });

  // Right column card: how to find + trap
  a.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 5.2, y: 2.48, w: 4.3, h: 2.55, fill: { color: C.mist }, line: { color: C.mist }, rectRadius: 0.1 });
  a.addText("How to find an idea like this", { x: 5.45, y: 2.6, w: 3.9, h: 0.3, fontFace: BODY, bold: true, fontSize: 14, color: C.text, margin: 0 });
  a.addText(bullets(p.find, 12.5, C.text), { x: 5.45, y: 2.95, w: 3.9, h: 1.35, fontFace: BODY, margin: 0, valign: "top" });
  a.addText([{ text: "Trap: ", options: { bold: true, color: C.orange } }, { text: p.trap, options: { color: C.text } }],
    { x: 5.45, y: 4.38, w: 3.9, h: 0.5, fontFace: BODY, fontSize: 12.5, margin: 0, valign: "top" });
  footer(a, "\"Why YC funds it\" is inferred from public company descriptions.", false);
  a.addNotes(`Pattern ${n}: ${p.title}. ${p.idea}`);

  // Slide B: company example (dark slide)
  const b = pres.addSlide();
  b.background = { color: C.ink };
  numberCircle(b, n, 0.5, 0.38, 0.7, C.orange, C.paper);
  b.addText(`PATTERN ${n} · COMPANY EXAMPLE`, { x: 1.4, y: 0.36, w: 6, h: 0.3, fontFace: BODY, bold: true, fontSize: 11, color: C.orange, charSpacing: 2, margin: 0 });
  b.addText(p.ex.name, { x: 1.4, y: 0.62, w: 5.0, h: 0.6, fontFace: HEAD, bold: true, fontSize: 30, color: C.paper, margin: 0, fit: "shrink" });
  b.addText(p.ex.url, { x: 1.4, y: 1.22, w: 5.0, h: 0.3, fontFace: BODY, fontSize: 13, color: C.orange, margin: 0,
    hyperlink: { url: "https://" + p.ex.url } });

  b.addText(p.ex.what, { x: 0.5, y: 1.75, w: 5.6, h: 0.75, fontFace: BODY, fontSize: 15, color: C.paper, margin: 0, valign: "top" });
  b.addText("Why it's a strong example", { x: 0.5, y: 2.6, w: 5.6, h: 0.3, fontFace: BODY, bold: true, fontSize: 14, color: C.orange, margin: 0 });
  b.addText(bullets(p.ex.fit, 13, C.paper), { x: 0.5, y: 2.92, w: 5.6, h: 1.2, fontFace: BODY, margin: 0, valign: "top" });

  // Exercise card
  b.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y: 4.2, w: 5.6, h: 0.82, fill: { color: C.inkSoft }, line: { color: C.inkSoft }, rectRadius: 0.1 });
  b.addText([{ text: "Exercise: ", options: { bold: true, color: C.orange } }, { text: p.exercise, options: { color: C.paper } }],
    { x: 0.7, y: 4.2, w: 5.2, h: 0.82, fontFace: BODY, fontSize: 12.5, margin: 0, valign: "middle" });

  // Others in pattern
  b.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 6.45, y: 0.45, w: 3.05, h: 4.57, fill: { color: C.inkSoft }, line: { color: C.inkSoft }, rectRadius: 0.1 });
  b.addText("Others in this pattern", { x: 6.65, y: 0.6, w: 2.7, h: 0.35, fontFace: BODY, bold: true, fontSize: 14, color: C.paper, margin: 0 });
  p.others.forEach(([name, url], k) => {
    const y = 1.1 + k * 0.92;
    b.addShape(pres.shapes.OVAL, { x: 6.65, y: y + 0.08, w: 0.16, h: 0.16, fill: { color: C.orange }, line: { color: C.orange } });
    b.addText(name, { x: 6.95, y, w: 2.45, h: 0.32, fontFace: BODY, bold: true, fontSize: 13, color: C.paper, margin: 0 });
    b.addText(url, { x: 6.95, y: y + 0.32, w: 2.45, h: 0.28, fontFace: BODY, fontSize: 11, color: C.light, margin: 0,
      hyperlink: { url: "https://" + url } });
  });
  footer(b, "Company facts from the YC directory and company websites.", true);
  b.addNotes(`${p.ex.name}: ${p.ex.what}`);
});

// ---------- Idea framework ----------
{
  const s = pres.addSlide();
  s.background = { color: C.paper };
  s.addText("Test any idea: 8 questions", { x: 0.5, y: 0.35, w: 9, h: 0.7, fontFace: HEAD, bold: true, fontSize: 34, color: C.text, margin: 0 });
  const q = [
    ["Who exactly is the customer?", "A job title in an industry"],
    ["What painful task do you replace?", "Done daily or weekly, by hand"],
    ["What do they pay for it today?", "A salary, agency fee, or hated tool"],
    ["Why now?", "New model ability, law, or cost drop"],
    ["Why you?", "You did the job or know the industry"],
    ["Smallest version in 2 weeks?", "One step, one customer, even by hand"],
    ["First 10 customers?", "Network, forums, cold outreach"],
    ["How does it grow?", "Next workflow step or next industry"],
  ];
  q.forEach(([h, b], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.5 + col * 4.6, y = 1.25 + row * 0.98;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 4.3, h: 0.82, fill: { color: C.mist }, line: { color: C.mist }, rectRadius: 0.1 });
    numberCircle(s, i + 1, x + 0.18, y + 0.16, 0.5, C.orange, C.paper);
    s.addText(h, { x: x + 0.85, y: y + 0.1, w: 3.3, h: 0.32, fontFace: BODY, bold: true, fontSize: 13.5, color: C.text, margin: 0 });
    s.addText(b, { x: x + 0.85, y: y + 0.43, w: 3.3, h: 0.3, fontFace: BODY, fontSize: 12, color: C.muted, margin: 0 });
  });
  footer(s, "Can't answer one? That's your next thing to research.", false);
}

// ---------- Three habits ----------
{
  const s = pres.addSlide();
  s.background = { color: C.paper };
  s.addText("Three thinking habits from this batch", { x: 0.5, y: 0.35, w: 9, h: 0.7, fontFace: HEAD, bold: true, fontSize: 32, color: C.text, margin: 0 });
  const h = [
    ["Follow the bottleneck", "When one step gets faster, the next step jams.", "Patterns 3, 5, 8"],
    ["Sell the outcome", "Customers pay for \"done\", not for software.", "Patterns 1, 2"],
    ["Build for the new worker", "Agents need computers, tools, trust and data.", "Patterns 3, 4, 6"],
  ];
  h.forEach(([t, d, ref], i) => {
    const x = 0.5 + i * 3.07;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.35, w: 2.86, h: 3.5, fill: { color: i === 1 ? C.ink : C.mist }, line: { color: i === 1 ? C.ink : C.mist }, rectRadius: 0.12 });
    numberCircle(s, i + 1, x + 0.3, 1.65, 0.75, C.orange, C.paper);
    const fg = i === 1 ? C.paper : C.text;
    s.addText(t, { x: x + 0.3, y: 2.6, w: 2.3, h: 0.75, fontFace: HEAD, bold: true, fontSize: 19, color: fg, margin: 0, valign: "top" });
    s.addText(d, { x: x + 0.3, y: 3.35, w: 2.3, h: 0.9, fontFace: BODY, fontSize: 13.5, color: i === 1 ? C.light : C.muted, margin: 0, valign: "top" });
    s.addText(ref, { x: x + 0.3, y: 4.3, w: 2.3, h: 0.3, fontFace: BODY, bold: true, fontSize: 12, color: C.orange, margin: 0 });
  });
}

// ---------- Learning path + close ----------
{
  const s = pres.addSlide();
  s.background = { color: C.ink };
  s.addText("Your 4-week learning path", { x: 0.5, y: 0.35, w: 9, h: 0.7, fontFace: HEAD, bold: true, fontSize: 34, color: C.paper, margin: 0 });
  const w = [
    ["Week 1", "Read The Mom Test. Watch YC's \"How to Get Startup Ideas\"."],
    ["Week 2", "Build one small agent with tool use."],
    ["Week 3", "Pick one pattern. Interview 5 people in that industry."],
    ["Week 4", "Build the smallest version. Charge one person something."],
  ];
  w.forEach(([wk, t], i) => {
    const x = 0.5 + i * 2.3;
    numberCircle(s, i + 1, x, 1.45, 0.75, C.orange, C.paper);
    if (i < 3) s.addShape(pres.shapes.LINE, { x: x + 0.85, y: 1.825, w: 1.35, h: 0, line: { color: "4A5080", width: 1.5 } });
    s.addText(wk, { x, y: 2.4, w: 2.05, h: 0.35, fontFace: BODY, bold: true, fontSize: 15, color: C.orange, margin: 0 });
    s.addText(t, { x, y: 2.78, w: 2.05, h: 1.1, fontFace: BODY, fontSize: 13, color: C.paper, margin: 0, valign: "top" });
  });
  s.addText("Then: read the next YC batch with this skill and compare which patterns grew.", { x: 0.5, y: 4.3, w: 9, h: 0.45, fontFace: BODY, italic: true, fontSize: 15, color: C.light, margin: 0 });
  footer(s, "Full tutorial: 05-patterns.md in this results folder", true);
}

pres.writeFile({ fileName: path.join(dir, "06-patterns-deck.pptx") }).then(f => console.log("Wrote " + f));
