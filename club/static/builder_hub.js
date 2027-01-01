// Self-contained AWS Builder Center quick-launch directory matching builder.aws.com navigation.
import { html } from "./app.js";
const Raw = html`` .constructor;

const ICON = {
  learn: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>',
  students: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>',
  topics: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9h16M4 15h16M10 3 8 21M16 3l-2 18"/></svg>',
  cap: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3 8 4.5v9L12 21l-8-4.5v-9L12 3z"/><path d="M12 12l8-4.5M12 12v9M12 12 4 7.5"/></svg>',
  hack: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>',
  tool: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg>',
  work: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2"/><path d="m8 21 4-4 4 4"/><path d="m9 10 2 2 4-4"/></svg>',
  event: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
  space: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
  hero: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>',
  users: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
  wish: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6"/><path d="M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7c.7.5 1 1.2 1 2v.3h6v-.3c0-.8.3-1.5 1-2A7 7 0 0 0 12 2z"/></svg>',
};

export const BUILDER_GROUPS = [
  {
    name: "Learn",
    color: "#0080fc",
    items: [
      { label: "Students", desc: "Free cloud & AI paths for students", url: "https://builder.aws.com/learn/students", icon: "students" },
      { label: "Topics", desc: "Technical guides & cloud deep-dives", url: "https://builder.aws.com/learn/topics", icon: "topics" },
      { label: "AWS Skill Builder", desc: "Official courses & cloud labs", url: "https://skillbuilder.aws/", icon: "learn" },
    ],
  },
  {
    name: "Build",
    color: "#ff9900",
    items: [
      { label: "Capabilities", desc: "Explore AWS service capabilities", url: "https://builder.aws.com/build/capabilities", icon: "cap", badge: "New" },
      { label: "Hackathons", desc: "Global AWS build challenges", url: "https://builder.aws.com/build/hackathons", icon: "hack" },
      { label: "Toolbox", desc: "Builder tools & SDK resources", url: "https://builder.aws.com/build/toolbox", icon: "tool" },
      { label: "Workshops", desc: "Step-by-step hands-on labs", url: "https://builder.aws.com/build/workshops", icon: "work" },
    ],
  },
  {
    name: "Connect",
    color: "#00e676",
    items: [
      { label: "Events", desc: "Live AWS meetups & summits", url: "https://builder.aws.com/connect/events", icon: "event", badge: "New" },
      { label: "Spaces", desc: "Topic discussions with builders", url: "https://builder.aws.com/connect/spaces", icon: "space" },
      { label: "Wishlist", desc: "Share & vote on AWS ideas", url: "https://builder.aws.com/wishlist", icon: "wish" },
    ],
  },
  {
    name: "Community",
    color: "#b050fc",
    items: [
      { label: "Heroes", desc: "AWS Heroes directory", url: "https://builder.aws.com/community/heroes", icon: "hero" },
      { label: "Community Builders", desc: "Global builder network", url: "https://builder.aws.com/community/community-builders", icon: "users" },
      { label: "User Groups", desc: "Local developer groups", url: "https://builder.aws.com/community/user-groups", icon: "users" },
      { label: "Student Builder Groups", desc: "Campus chapters worldwide", url: "https://builder.aws.com/community/student-builder-groups", icon: "students" },
    ],
  },
];

export function builderHubHtml(compact = false) {
  return html`
    <section class="bh-hub" aria-label="AWS Builder Center Hub">
      <div class="bh-head">
        <div class="bh-title">
          <img src="/sbg-logo.svg" alt="" width="28" height="28">
          <div>
            <h2>AWS Builder Center — Direct Access</h2>
            <p class="muted small">${compact ? "Jump straight into official AWS workshops, hackathons, courses, spaces, and student groups." : "Every section from the official AWS Builder Center portal — click any card to open directly on builder.aws.com."}</p>
          </div>
        </div>
        <a class="btn small primary" href="https://builder.aws.com/" target="_blank" rel="noopener">Open Builder Center ↗</a>
      </div>
      <div class="bh-groups">
        ${BUILDER_GROUPS.map(g => html`
          <div class="bh-group">
            <div class="bh-glabel"><i style="background:${g.color}"></i>${g.name}</div>
            <div class="bh-list">
              ${g.items.map(it => html`
                <a class="bh-item" href="${it.url}" target="_blank" rel="noopener noreferrer">
                  <span class="bh-left">
                    <span class="bh-ico" style="color:${g.color}" aria-hidden="true">${new Raw(ICON[it.icon])}</span>
                    <span class="bh-meta">
                      <b>${it.label}</b>
                      <small>${it.desc}</small>
                    </span>
                  </span>
                  <span class="row" style="gap:6px">
                    ${it.badge ? html`<span class="bh-new">${it.badge}</span>` : ""}
                    <span class="bh-ext" aria-hidden="true">↗</span>
                  </span>
                </a>
              `)}
            </div>
          </div>
        `)}
      </div>
    </section>
  `;
}
