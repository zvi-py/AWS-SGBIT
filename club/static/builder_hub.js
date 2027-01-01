// Independent AWS Builder Center Console Hub matching the homepage's 5-color Console Home tile format.
import { $$, html } from "./app.js";
const Raw = html``.constructor;

// Bold black geometric glyphs inspired by the site's Console Home tiles
const GLYPH = {
  workshops: '<svg viewBox="0 0 100 100" fill="none"><rect x="16" y="22" width="68" height="44" rx="6" stroke="#000" stroke-width="11"/><path d="M36 44l10 10 20-20" stroke="#000" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/><path d="M28 78h44" stroke="#000" stroke-width="11" stroke-linecap="round"/></svg>',
  articles: '<svg viewBox="0 0 100 100" fill="none"><path d="M24 18h36l16 16v48H24z" stroke="#000" stroke-width="10" stroke-linejoin="round"/><path d="M36 48h28M36 64h20" stroke="#000" stroke-width="10" stroke-linecap="round"/></svg>',
  hackathons: '<svg viewBox="0 0 100 100" fill="none"><path d="M27 35A15 15 0 1 0 27 65C39 65 41 59 50 59C59 59 61 65 73 65A15 15 0 1 0 73 35C61 35 59 41 50 41C41 41 39 35 27 35Z" fill="#000" transform="rotate(45 50 50)"/></svg>',
  events: '<svg viewBox="0 0 100 100" fill="none"><g fill="#000"><circle cx="50" cy="50" r="13"/><circle cx="27" cy="27" r="11"/><circle cx="73" cy="27" r="11"/><circle cx="27" cy="73" r="11"/><circle cx="73" cy="73" r="11"/></g></svg>',
  groups: '<svg viewBox="0 0 100 100" fill="none"><path fill="#000" fill-rule="evenodd" d="M32 19C24 19 19 24 19 32C19 39 24 43 24 50C24 57 19 61 19 68C19 76 24 81 32 81C39 81 43 76 50 76C57 76 61 81 68 81C76 81 81 76 81 68C81 61 76 57 76 50C76 43 81 39 81 32C81 24 76 19 68 19C61 19 57 24 50 24C43 24 39 19 32 19ZM50 36A14 14 0 1 0 50 64A14 14 0 1 0 50 36Z"/></svg>',
  students: '<svg viewBox="0 0 100 100" fill="none"><path d="M50 20 14 38l36 18 36-18-36-18Z" fill="#000"/><path d="M26 48v18c0 9 11 16 24 16s24-7 24-16V48" stroke="#000" stroke-width="10" stroke-linecap="round"/></svg>',
  toolbox: '<svg viewBox="0 0 100 100" fill="none"><g fill="#000"><path d="M45 20 20 45A17.7 17.7 0 0 1 45 20Z"/><path d="M80 45 55 20A17.7 17.7 0 0 1 80 45Z"/><path d="M55 80 80 55A17.7 17.7 0 0 1 55 80Z"/><path d="M20 55 45 80A17.7 17.7 0 0 1 20 55Z"/></g></svg>',
  capabilities: '<svg viewBox="0 0 100 100" fill="none"><polygon points="50,16 82,34 82,66 50,84 18,66 18,34" stroke="#000" stroke-width="10" stroke-linejoin="round"/><circle cx="50" cy="50" r="12" fill="#000"/></svg>',
  spaces: '<svg viewBox="0 0 100 100" fill="none"><g stroke="#000" stroke-width="15" stroke-linecap="butt"><path d="M48 21A27 27 0 0 1 21 48"/><path d="M52 79A27 27 0 0 1 79 52"/></g></svg>',
  courses: '<svg viewBox="0 0 100 100" fill="none"><path d="M20 24h26c6 0 10 4 10 10v44c-4-4-9-6-15-6H20V24Z" fill="#000"/><path d="M80 24H54c-6 0-10 4-10 10v44c4-4 9-6 15-6h21V24Z" fill="#000" opacity=".75"/></svg>',
};

export const BUILDER_ITEMS = [
  { name: "Workshops", tag: "Build · Labs", group: "Build", color: "bc-orange", glyph: "workshops", url: "https://builder.aws.com/build/workshops" },
  { name: "Articles & Topics", tag: "Learn · Guides", group: "Learn", color: "bc-violet", glyph: "articles", url: "https://builder.aws.com/learn/topics" },
  { name: "AWS Skill Builder", tag: "Courses · Training", group: "Learn", color: "bc-lime", glyph: "courses", url: "https://skillbuilder.aws/" },
  { name: "Events", tag: "Connect · Live", group: "Connect", color: "bc-pink", glyph: "events", url: "https://builder.aws.com/connect/events" },
  { name: "Student Groups", tag: "Community · Campus", group: "Community", color: "bc-cobalt", glyph: "groups", url: "https://builder.aws.com/community/student-builder-groups" },
  { name: "Hackathons", tag: "Build · Challenges", group: "Build", color: "bc-orange", glyph: "hackathons", url: "https://builder.aws.com/build/hackathons" },
  { name: "Students", tag: "Learn · Free Path", group: "Learn", color: "bc-violet", glyph: "students", url: "https://builder.aws.com/learn/students" },
  { name: "Toolbox", tag: "Build · Dev Tools", group: "Build", color: "bc-lime", glyph: "toolbox", url: "https://builder.aws.com/build/toolbox" },
  { name: "Spaces", tag: "Connect · Discussions", group: "Connect", color: "bc-pink", glyph: "spaces", url: "https://builder.aws.com/connect/spaces" },
  { name: "Capabilities", tag: "Build · Services", group: "Build", color: "bc-cobalt", glyph: "capabilities", url: "https://builder.aws.com/build/capabilities" },
];

export function builderHubHtml(compact = false) {
  const list = compact ? BUILDER_ITEMS.slice(0, 5) : BUILDER_ITEMS;
  const groups = ["All", "Learn", "Build", "Connect", "Community"];
  const grid = items => items.map(it => html`
    <a class="bc-card" href="${it.url}" target="_blank" rel="noopener noreferrer">
      <div class="bc-glyph ${it.color}" aria-hidden="true">${new Raw(GLYPH[it.glyph])}</div>
      <div class="bc-meta">
        <span class="bc-name"><span>${it.name}</span><span class="bc-arr" aria-hidden="true">↗</span></span>
        <span class="bc-tag">${it.tag}</span>
      </div>
    </a>
  `);

  queueMicrotask(() => {
    $$(".bc-tabs").forEach(bar => {
      const box = bar.closest(".bc-console")?.querySelector(".bc-grid");
      if (!box || bar.dataset.wired) return;
      bar.dataset.wired = "1";
      $$("button", bar).forEach(b => b.onclick = () => {
        $$("button", bar).forEach(x => x.setAttribute("aria-pressed", x === b));
        const g = b.dataset.g;
        const filtered = g === "All" ? list : BUILDER_ITEMS.filter(it => it.group === g);
        box.innerHTML = "";
        const tmp = document.createElement("div");
        tmp.innerHTML = String(html`${grid(filtered)}`);
        box.append(...tmp.childNodes);
      });
    });
  });

  return html`
    <section class="bc-console" aria-label="AWS Builder Center Console">
      <div class="bc-nav">
        <div class="bc-nav-l">
          <span class="bc-aws"><img src="/aws-logo.svg" alt="AWS"></span>
          <span class="bc-svc">Builder Center</span>
        </div>
        <div class="bc-nav-r">
          <span class="bc-pill"><span class="bc-dot" aria-hidden="true"></span>builder.aws.com</span>
          <a class="bc-pill" href="https://builder.aws.com/" target="_blank" rel="noopener noreferrer">Open Portal ↗</a>
        </div>
      </div>
      <div class="bc-body">
        <div class="bc-sub">
          <div class="bc-title-g">
            <h2 class="bc-title">Builder Center</h2>
            <span class="bc-badge">Official AWS Links</span>
          </div>
          ${compact ? "" : html`
            <div class="bc-tabs" role="group" aria-label="Filter Builder Center">
              ${groups.map((g, i) => html`<button class="bc-tab" data-g="${g}" aria-pressed="${!i}">${g}</button>`)}
            </div>
          `}
        </div>
        <div class="bc-grid">${grid(list)}</div>
      </div>
    </section>
  `;
}
