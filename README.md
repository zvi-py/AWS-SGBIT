<div align="center">
  <img src="./assets/logo.png" alt="AWS Student Builder Club at SGBIT Logo" width="180" />

  <h1>AWS Student Builder Club at SGBIT</h1>
  <p><strong>Learn. Build. Grow. Connect.</strong></p>
  <p><em>BUILD. INNOVATE. CONNECT.</em></p>

  <p>
    <img src="https://img.shields.io/badge/Institution-SGBIT-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white" alt="Institution: SGBIT" />
    <img src="https://img.shields.io/badge/Established-1%20January%202027-0F172A?style=for-the-badge" alt="Established: 1 January 2027" />
    <img src="https://img.shields.io/badge/Target%20Completion-30%20December%202026-FF9900?style=for-the-badge" alt="Target Completion: 30 December 2026" />
    <img src="https://img.shields.io/badge/Initial%20Scale-500%2B%20Members-1E293B?style=for-the-badge" alt="Scale: 500+ Members" />
  </p>

  <p>
    <a href="https://builder.aws.com?inviteId=ea5a136f-1d37-4ed6-bb52-fd5e02a9604a">Official AWS Builder Invite</a> •
    <a href="https://www.instagram.com/sgbit.aws/">Instagram (@sgbit.aws)</a> •
    <a href="https://www.linkedin.com/company/aws-sgbit/">LinkedIn (aws-sgbit)</a>
  </p>
</div>

---

> **Project Mandate:** *"Be part of a student-led technology community where ideas turn into projects, collaboration creates opportunities and students grow together."*
>
> This repository serves as the central digital platform for the **AWS Student Builder Club at SGBIT**—a full-stack, production-grade web application connecting public club information, student membership, digital ID cards, social media engagement, an interactive Share & Earn content creation studio, referrals, volunteering, events, rewards, analytics, and multi-tier administration into one unified system.

---

## Table of Contents

1. [Project Overview & Core Mandate](#1-project-overview--core-mandate)
2. [Club Information & Leadership](#2-club-information--leadership)
3. [Design System & User Experience](#3-design-system--user-experience)
4. [System Architecture Overview](#4-system-architecture-overview)
5. [Public Website Architecture](#5-public-website-architecture)
6. [About Us & Team Management](#6-about-us--team-management)
7. [Membership Registration System](#7-membership-registration-system)
8. [Digital Membership Card & QR Verification](#8-digital-membership-card--qr-verification)
9. [Member Authentication & Personalised Dashboard](#9-member-authentication--personalised-dashboard)
10. [Social Media Integration & Follow-to-Earn](#10-social-media-integration--follow-to-earn)
11. [Gamification & Points Management](#11-gamification--points-management)
12. [Earn Points Page](#12-earn-points-page)
13. [Share & Earn Studio](#13-share--earn-studio)
14. [Referral Management System](#14-referral-management-system)
15. [Dynamic Leaderboard](#15-dynamic-leaderboard)
16. [Rewards & Recognition System](#16-rewards--recognition-system)
17. [Events, Workshops & AWS Resources](#17-events-workshops--aws-resources)
18. [Administrator Dashboard & RBAC](#18-administrator-dashboard--rbac)
19. [Analytics Dashboard](#19-analytics-dashboard)
20. [Notifications & Announcements](#20-notifications--announcements)
21. [Instagram Launch & January 2027 Content Calendar](#21-instagram-launch--january-2027-content-calendar)
22. [Database & Backend Requirements](#22-database--backend-requirements)
23. [Security Requirements](#23-security-requirements)
24. [Performance & Scalability](#24-performance--scalability)
25. [Execution Roadmap (Phases 1–6)](#25-execution-roadmap-phases-16)
26. [Testing & Quality Assurance Matrix](#26-testing--quality-assurance-matrix)
27. [Final Project Deliverables](#27-final-project-deliverables)

---

## 1. Project Overview & Core Mandate

The objective of this project is to design, build, test, and deploy a complete, functional, and scalable digital platform for the **AWS Student Builder Club at SGBIT**.

### Key Requirements
- **Full-Stack Production System:** Working frontend, backend, persistent database, authentication, media generation, and administrative integrations.
- **Zero Mockups or Hardcoded Data:** Must **not** be limited to static pages, visual mockups, fake submissions, hardcoded statistics, or simulated production data. Every button, form, dashboard, calculation, submission, approval, and management control must work end-to-end.
- **Initial Capacity:** Must comfortably support **500+ registered members** with high performance, security, and usability.
- **Key Milestones:**
  - **Target Website Completion:** `30 December 2026`
  - **Official Club Establishment Date:** `1 January 2027`

---

## 2. Club Information & Leadership

All club metadata below must be consistently reflected across the website and remain editable through the Super Admin dashboard where applicable:

| Attribute | Value |
|---|---|
| **Club Name** | AWS Student Builder Club at SGBIT |
| **Institution** | SGBIT |
| **Official Establishment Date** | 1 January 2027 |
| **Target Launch Readiness** | 30 December 2026 |
| **Global Leader / Super Admin** | **Zaveriya Mulla** |
| **Core Team Members / Operational Admins** | **Ayman Dehalvi**, **Amol Kumbhar** |
| **Tagline** | `Learn. Build. Grow. Connect.` |
| **Suggested Hero Headline** | `BUILD. INNOVATE. CONNECT.` |
| **Official AWS Builder Invite** | https://builder.aws.com?inviteId=ea5a136f-1d37-4ed6-bb52-fd5e02a9604a |
| **Official Instagram** | https://www.instagram.com/sgbit.aws/ |
| **Official LinkedIn** | https://www.linkedin.com/company/aws-sgbit/ |

---

## 3. Design System & User Experience

The platform must deliver a **futuristic, premium, technology-focused** digital experience—explicitly avoiding generic college website templates.

### Visual & UX Principles
- **Colour Palette:** AWS-inspired orange (`#FF9900`) and deep black (`#000000`), paired with dark charcoal surfaces (`#0D0F14` / `#141820`), modern gradients, and neon accents with subtle glowing effects.
- **Typography & Surfaces:** Premium modern typography paired with refined **glassmorphism** for interactive cards, overlays, and dashboard widgets.
- **Visual Assets & Motion:** Futuristic digital and abstract 3D graphics, smooth page transitions, subtle micro-animations, and responsive hover effects.
- **Consistency & Accessibility:** Unified visual identity across public pages, member portal, Share & Earn Studio, and admin dashboards.
- **Responsiveness:** Fully adaptive layouts across **desktop, tablet, and mobile** viewports without sacrificing speed or navigation clarity.

---

## 4. System Architecture Overview

```mermaid
flowchart TB
    Public["Public Website<br/>(10 Pages + Live DB Stats + QR Verify)"]
    Reg["Dual-Flow Membership Registration<br/>(New AWS Builder / Existing Builder)"]
    Auth["Secure Auth & RBAC Layer<br/>(Members | Admin 2 & 3 | Super Admin)"]

    subgraph MemberPortal["Member Portal"]
        Dash["Personalised Dashboard & Analytics"]
        Card["Digital Membership Card + QR"]
        Earn["Earn Points & Proof Submission"]
        Studio["Share & Earn Studio<br/>(14 Templates | IG Story | LinkedIn | PNG/MP4)"]
        Ref["Referral Engine & Milestones"]
        LB["Dynamic Leaderboards & Rewards"]
        Events["Events, Workshops & QR Check-In"]
    end

    subgraph AdminPortal["Administrator Control Plane"]
        Super["Super Admin (Zaveriya Mulla)<br/>Full System, RBAC, Config, Templates, Audit"]
        Ops["Operational Admins (Ayman Dehalvi & Amol Kumbhar)<br/>Reviews, Approvals, Campaigns, Events"]
        Analytics["Real-Time Analytics & Audit Logs"]
    end

    DB[("Persistent Database<br/>(Transactional Points, Cards, Submissions, Logs)")]
    Storage["Secure Media & Evidence Storage"]

    Public --> Reg --> Auth
    Auth --> MemberPortal
    Auth --> AdminPortal
    MemberPortal <--> DB
    AdminPortal <--> DB
    Studio --> Storage
    Earn --> Storage
    Card --> Storage
```

---

## 5. Public Website Architecture

### Required Public Pages (10)
1. **Home**
2. **About Us**
3. **Our Team**
4. **Join the Community**
5. **Member Login**
6. **Events & Workshops**
7. **AWS Resources**
8. **Leaderboard Preview**
9. **Social Media**
10. **Contact and Announcements**

### Homepage Requirements
- **Hero Section:**
  - Headline: **`BUILD. INNOVATE. CONNECT.`**
  - Supporting copy: *"Be part of a student-led technology community where ideas turn into projects, collaboration creates opportunities and students grow together."*
  - Club name (`AWS Student Builder Club at SGBIT`) and tagline (`Learn. Build. Grow. Connect.`).
  - Primary CTAs: **Join the Community**, **Explore the Club**, **Member Login**.
- **Preview & Discovery Sections:**
  - About Us preview
  - Core Team preview
  - Upcoming Events
  - Community Highlights
  - Leaderboard Preview
  - Official Social Media links (Instagram & LinkedIn)
- **Live Community Statistics:**
  - Dynamically queried from the database in real time (never hardcoded).

---

## 6. About Us & Team Management

### About Us Content
- Club introduction, mission, vision, and objectives.
- Overview of community activities.
- Club establishment details (`1 January 2027` at SGBIT).
- Core team profiles.

### Core Team Roster
- **Global Leader:** Zaveriya Mulla
- **Core Team Member:** Ayman Dehalvi
- **Core Team Member:** Amol Kumbhar

### Editable Team Management
All team profiles must be editable directly from the **Super Admin Dashboard** without requiring code changes, supporting:
- Profile photographs
- Full names
- Designations
- Introductions / bios
- Responsibilities
- Social media links

---

## 7. Membership Registration System

The platform implements **two distinct onboarding flows** depending on whether the student already has an AWS Builder account.

### Flow A — Students Without an AWS Builder Account
1. Display the official AWS Builder invitation link:
   `https://builder.aws.com?inviteId=ea5a136f-1d37-4ed6-bb52-fd5e02a9604a`
2. Display the supplied **AWS Builder Center QR code** for quick mobile onboarding.
3. Student opens the invitation link or scans the QR code and creates an AWS Builder account.
4. Student returns to the club website and completes the membership registration form.
5. Application enters the admin review queue.
6. Upon administrator approval, the student receives full member portal access and an auto-generated digital membership card.

### Flow B — Students With an Existing AWS Builder Account
Students register directly on the website by providing:
- Full name
- AWS Builder username or alias
- AWS-registered email address
- Profile photograph
- Department
- Academic year
- Other required membership fields

> **Security Rule:** **Never** collect AWS passwords (or Instagram/LinkedIn passwords) anywhere in the registration or portal flows.

### Application Lifecycle & Admin Controls
- **Application Statuses:**
  - `Pending`
  - `Approved`
  - `Rejected`
  - `More Information Required`
- **Administrator Actions:** View applications, inspect submitted data, approve, reject, request additional information, attach internal review notes, and inspect full application history.
- **Applicant Experience:** Dedicated application status lookup for students.
- **Integrity Controls:** Duplicate registration prevention (by email, AWS Builder alias, etc.) and an appropriate AWS Builder identity verification workflow.

---

## 8. Digital Membership Card & QR Verification

Whenever an application is approved, the backend automatically generates a **personalised digital membership card**.

### Required Card Fields
- SGBIT branding
- AWS Student Builder Club branding
- Member profile photograph
- Full name
- AWS Builder username or alias
- Unique Membership ID
- Department
- Academic year
- Membership status (e.g., Active)
- QR verification code
- **Mandatory Disclaimer:** Clearly marked as a **club membership card**, *not* an official AWS certification or credential.

### Member & Verification Capabilities
- **Member Actions:** View card on dashboard, download high-resolution card, share card, and use inside the Share & Earn Studio.
- **Public QR Verification Page:** Scanning the card's QR code opens a public verification endpoint confirming membership validity and status **without exposing private member information** (such as email, phone, or internal notes).

---

## 9. Member Authentication & Personalised Dashboard

Approved members authenticate via secure login to access their personalised portal.

### Dashboard Overview
- Personalised welcome banner
- Profile photograph, full name, Membership ID, and AWS Builder alias
- Embedded Digital Membership Card widget
- Total points & monthly points
- Overall rank & leaderboard position
- Unlocked achievement badges

### Points Breakdown (7 Categories)
1. Instagram activities
2. LinkedIn activities
3. Referrals
4. Volunteering
5. Events and workshops
6. Content creation
7. Community engagement

### Activity History
- Submitted, pending, approved, and rejected submissions
- Points credited per activity
- Submission timestamps
- Administrator feedback / rejection reasons

### Quick Navigation
Direct links to: **Share & Earn Studio**, **Earn Points**, **Leaderboard**, **Membership Card**, **Refer a Friend**, **Events**, **Rewards**, and **Announcements**.

---

## 10. Social Media Integration & Follow-to-Earn

### Official Club Channels
- **Instagram:** https://www.instagram.com/sgbit.aws/
- **LinkedIn:** https://www.linkedin.com/company/aws-sgbit/

*(Account details must be verified prior to launch; prominent buttons across the site open the official profiles.)*

### Follow-to-Earn Rules
| Activity | Default Points |
|---|---:|
| Follow official Instagram account | 50 |
| Follow official LinkedIn page | 50 |

- Members mark the activity complete and upload required evidence.
- Administrators review and verify the evidence before awarding points.
- Each follow activity is awarded **only once per member**.
- **Transparency Rule:** Do **not** represent a button click or uploaded screenshot as automated API verification of a social media follow.

---

## 11. Gamification & Points Management

The gamification engine rewards activities that **grow, promote, and support the club**.

> **Scope Boundary:** Do **not** award club points simply for completing AWS courses or learning activities on external AWS platforms. All point values below must be configurable by the **Super Admin**.

### 11.1 Instagram Activities

| Activity | Default Points |
|---|---:|
| Follow official Instagram account | 50 |
| Share an official club announcement as a member of the AWS Student Builder Community at SGBIT, along with the digital club membership ID card | 100 |
| Tag official club account in Instagram Story | 50 |
| Comment on five official club posts | 50 |
| Repost an official club post | 30 |
| Like an official campaign post | 20 |
| Participate in an official Instagram campaign | 50 |
| Create an approved promotional Instagram Story | 75 |
| Create an approved promotional post | 100 |

#### Mandatory Membership Announcement Activity (100 Points)
- Dedicated activity where members publish an official announcement showcasing their membership in the **AWS Student Builder Community at SGBIT** along with their **personalised digital club membership ID card**.
- Generated through the **Share & Earn Studio**.
- Members download/share the generated design and submit proof for admin approval (awarding **100 points**).
- Must remain **separate** from the general Instagram Story promotion activity.

### 11.2 LinkedIn Activities

| Activity | Default Points |
|---|---:|
| Follow official LinkedIn page | 50 |
| Share an official club announcement | 75 |
| Repost an official LinkedIn post | 50 |
| Comment meaningfully on an official club post | 30 |
| Publish an approved membership announcement | 100 |
| Participate in a LinkedIn campaign | 50 |
| Create an approved promotional post | 100 |

### 11.3 Referrals & Community Growth

| Activity | Default Points |
|---|---:|
| Invite one friend who successfully registers | 50 |
| Bring five successfully registered members | 150 additional milestone points |
| Share official registration link | 30 |
| Help promote a membership drive | 50 |
| Help onboard new members | 50 |

- Every approved member receives a unique referral link and code.
- Points credit **only after** the referred student's membership application is **approved**.
- Includes self-referral prevention, duplicate detection, and milestone reward controls.

### 11.4 Volunteering Activities

| Activity | Points |
|---|---|
| Volunteer for AWS SGAT | Admin-configurable |
| Participate in approved club volunteering | Admin-configurable |
| Help organise an official club event | Admin-configurable |
| Assist with event registration | Admin-configurable |
| Coordinate an approved club activity | Admin-configurable |
| Support an official campaign | Admin-configurable |
| Help with club publicity | Admin-configurable |

- **AWS SGAT volunteering** must be explicitly included.
- Administrators assign custom point values based on role, contribution, or duration after verification.

### 11.5 Events & Workshops

| Activity | Default Points |
|---|---|
| Attend an official club event | 50 |
| Attend an official workshop | 50 |
| Participate in a club challenge | 50 |
| Help coordinate a workshop | 100 |
| Participate in a community session | 30 |
| Volunteer during an event | Admin-configurable |

- Attendance is verified via **event QR code check-in** or **administrator confirmation** before points are credited.

### 11.6 Content Creation & Promotion

| Activity | Default Points |
|---|---|
| Create approved promotional content | 100 |
| Design an approved club poster | 100 |
| Create an approved event recap | 75 |
| Create an approved promotional video | 150 |
| Write an approved club announcement | 100 |
| Help manage a campaign | 100 |

### 11.7 Custom Activity Management (Super Admin)
The Super Admin can dynamically create, edit, deactivate, or delete custom activities with:
- Configurable point values & categories
- Detailed descriptions and step-by-step instructions
- Start and end dates / deadlines
- Submission limits & eligibility rules
- Proof requirements & approval rules
- **Immediate propagation** to the member-facing **Earn Points** page.

---

## 12. Earn Points Page

A dedicated activity marketplace displaying all active opportunities as interactive cards.

### Activity Card Metadata
- Activity name & category
- Description & step-by-step instructions
- Points available
- Submission deadline
- Proof requirements
- Member's current submission status
- **Submit Proof** button

### Submission Workflow & Statuses
```
Select Activity -> Complete Action -> Upload Proof -> Submit -> Admin Review -> Auto-Credit Points on Approval
```
- **Statuses:** `Pending Review`, `Approved`, `Rejected`, `Resubmission Required`
- Supports administrator feedback and enforces **duplicate submission prevention**.

---

## 13. Share & Earn Studio

> **Flagship Feature:** An interactive, real-time social media content creation studio embedded inside the member portal—**not** a basic image upload form. Member name, profile photo, Membership ID, and club branding populate automatically from the authenticated account.

### 13.1 Studio Interface Capabilities
- Template library browser
- Real-time interactive live preview
- Automated personalisation from member profile
- Background & visual effect selector
- Animation preview & export engine
- Dedicated **Instagram Story Creator** and **LinkedIn Post Creator**
- High-resolution download & direct sharing options
- Dynamic caption & hashtag generator

### 13.2 Required Templates (14 Distinct Designs)
1. **Proud Member Announcement**
2. **Official Club Member**
3. **Welcome to the Community**
4. **New Member Spotlight**
5. **Join Our Community**
6. **Club Event Promotion**
7. **AWS SGAT Volunteer**
8. **Community Achievement**
9. **Top Contributor**
10. **Leaderboard Recognition**
11. **Official Campaign Announcement**
12. **Membership Milestone**
13. **Workshop Participation**
14. **Community Celebration**

### 13.3 Membership Announcement Generator Copy
```text
PROUD MEMBER OF

AWS STUDENT BUILDER CLUB
AT SGBIT

Member: [Student Name]
Membership ID: [Unique ID]

Learn. Build. Grow. Connect.
```
Includes member photograph, club branding, SGBIT branding, digital membership ID, futuristic background, and premium typography.

### 13.4 Instagram Story Creator (`1080 × 1920`)
- **Visual Effects:** Animated backgrounds, futuristic gradients, floating digital particles, glowing borders, smooth entrance animations, animated profile reveal, animated membership ID, club branding.
- **Actions:** `Share to Instagram Story`, `Download Story`, `Copy Caption`, `Generate Another Design`, `Full-Screen Preview`.
- Uses native sharing where supported; otherwise exports high-quality **PNG** or **MP4** files for manual upload.

### 13.5 LinkedIn Post Creator
- **Supported Aspect Ratios:** `1080 × 1080` (Square), `1200 × 627` (Landscape), `1080 × 1350` (Portrait).
- Includes member photo, name, Membership ID, club branding, announcements, custom backgrounds, and hashtags.
- **Actions:** `Share on LinkedIn`, `Download Image`, `Copy Caption`, `Preview Post`.

### 13.6 Background Options (8)
1. AWS-inspired orange and black
2. Futuristic dark digital
3. Neon technology
4. Premium gradient
5. Abstract 3D technology
6. Minimal professional
7. Animated particle background
8. Modern geometric design

### 13.7 Customisation & Brand Protection
- **Customisable:** Template, background, caption, aspect format, profile photo placement, approved text fields, and visual effects.
- **Protected:** Official club/SGBIT branding and verified membership details (name, Membership ID) are locked against unauthorised alteration.

### 13.8 Animated Content Export
Supports animated membership card reveals, moving digital backgrounds, glowing membership IDs, animated club logos, floating particles, smooth transitions, and animated announcement text:
- **Static Export:** `PNG`
- **Animated Export:** `MP4`

### 13.9 Caption Generator
- Example default: *"Proud to be part of the AWS Student Builder Club at SGBIT! Excited to learn, build, collaborate and grow with an amazing community."*
- Actions: `Copy Caption`, `Copy Hashtags`, `Generate Another Caption`.
- Hashtags are centrally configurable by the **Super Admin**.

### 13.10 Share-to-Earn End-to-End Workflow
1. Member selects a template and generates personalised content.
2. Member downloads or shares the design and publishes it on Instagram or LinkedIn.
3. Member returns to the portal and submits proof.
4. Administrator reviews and approves; points are credited atomically.
5. **Persisted Record:** `Member ID`, `Platform`, `Campaign`, `Template`, `Submission Date`, `Evidence`, `Approval Status`, `Points Credited`.
6. Enforces duplicate reward prevention per campaign.

---

## 14. Referral Management System

Every approved member gets a dedicated referral dashboard displaying:
- Unique referral link & referral code
- Total referrals, successful registrations, and pending referrals
- Total referral & milestone points earned
- Detailed referral history

### Fraud & Integrity Controls
- Points credit **only after** the referred applicant is **approved** by an administrator.
- Strict self-referral prevention, duplicate account detection, and milestone reward verification.

---

## 15. Dynamic Leaderboard

Calculated directly from **approved point transactions** with automatic ranking updates and clear tie-breaking rules.

### Leaderboard Views (7)
1. Overall Leaderboard
2. Monthly Leaderboard
3. Instagram Leaderboard
4. LinkedIn Leaderboard
5. Referral Leaderboard
6. Volunteering Leaderboard
7. Event Participation Leaderboard

### Display & UX
- Each row displays: **Rank**, **Profile Photograph**, **Name**, **Department**, **Points**, and **Achievement Badges**.
- Highlights the **Top 10** members prominently.
- Shows the logged-in member's **exact personal rank** even when outside the Top 10.

---

## 16. Rewards & Recognition System

### Supported Reward Categories
- AWS merchandise and swag
- Club appreciation
- Digital certificates
- Recognition posts
- Volunteering recognition
- Leadership opportunities
- Achievement badges
- Top contributor awards
- Special campaign awards

### Capabilities & Rules
- **Super Admin:** Create/edit rewards, set point thresholds, define eligibility, manage availability/inventory, approve claims, and track distribution.
- **Members:** Browse available rewards, view unlocked rewards, submit claims, and track claim status.
- **Policy:** Never display unapproved or pending rewards as guaranteed benefits.

---

## 17. Events, Workshops & AWS Resources

### Events & Workshops Portal
Administrators can create and manage:
- Upcoming events & past events
- Technical workshops & community sessions
- **AWS SGAT volunteering opportunities**
- Club campaigns

Each event supports: title, description, date & time, venue or meeting link, registration details, optional capacity limits, cover image, member registration status, and attendance status.

- **Attendance Verification:** QR check-in or administrator confirmation; **event points are awarded only after attendance is verified**.

### AWS Resources Page
Dedicated public/member resource hub linking to official **AWS Builder Center** resources, events, and workshops.

---

## 18. Administrator Dashboard & RBAC

All permissions **must be enforced on the backend** (API/database middleware), never solely by hiding frontend UI elements.

| Capability | Admin 1 — Super Admin<br/>(**Zaveriya Mulla**) | Admin 2<br/>(**Ayman Dehalvi**) | Admin 3<br/>(**Amol Kumbhar**) |
|---|:---:|:---:|:---:|
| View & review membership applications | Full | Operational | Operational |
| Approve / reject / request info on applications | Full | Operational | Operational |
| Membership card management | Full | — | — |
| Review IG, LinkedIn & Share & Earn submissions | Full | Operational | Operational |
| Approve / reject points & volunteering submissions | Full | Operational | Operational |
| Configure points values & custom activities | Full | — | — |
| Monitor referrals & leaderboard | Full | Operational | Operational |
| Manage permitted community activities & events | Full | Permitted | Permitted |
| Publish announcements | Full | Permitted | Permitted |
| Manage rewards & assist with claims | Full | Assist | Assist |
| Campaign & Share & Earn template management | Full | — | — |
| Team profile & website configuration | Full | — | — |
| Create admins & modify Ayman Dehalvi/Amol Kumbhar permissions | Full | **Blocked** | **Blocked** |
| Remove Super Admin / transfer ownership | — (Owner) | **Strictly Blocked** | **Strictly Blocked** |
| Restricted security settings & system audit logs | Full | **Blocked** (unless explicitly authorised) | **Blocked** (unless explicitly authorised) |

---

## 19. Analytics Dashboard

Real-time visual charts and summaries backed strictly by live database records:

- **Membership Analytics:** Total registrations, approved members, pending applications, breakdown by department, breakdown by academic year.
- **Social Media Analytics:** Instagram submissions, LinkedIn submissions, follow submissions, approved activities, campaign participation.
- **Points Analytics:** Total points distributed, points by category, top contributors, monthly points trend, pending submissions queue.
- **Referral Analytics:** Total referrals, successful referrals, monthly referral registrations.
- **Events & Volunteering Analytics:** AWS SGAT volunteering, club volunteering, event attendance, workshop participation, event registrations.

---

## 20. Notifications & Announcements

### Automated In-Dashboard Notification Triggers
- Registration approved / rejected / additional info requested
- Activity submission approved / rejected
- Points credited
- Successful referral milestone / conversion
- New events, campaigns, and rewards published
- Leaderboard rank updates

### Features
- Read and unread notification states.
- Administrator announcement publishing system.
- Optional **email notifications** when an email provider is configured and member consent is recorded.

---

## 21. Instagram Launch & January 2027 Content Calendar

### Launch Grid Banner
The initial Instagram launch features **3 square posts** forming one continuous visual panorama across the profile grid displaying:

> **`AWS BUILDER CLUB AT SGBIT`**

Designed with a unified futuristic AWS-inspired orange and dark charcoal visual identity.

### Initial Publishing Sequence (10 Stages)
1. Three-part club introduction (continuous grid banner)
2. New Year greeting (`1 January 2027`)
3. About the club
4. Membership registration announcement
5. Instagram and LinkedIn follow campaign
6. Proud Member announcement campaign
7. Share & Earn Studio introduction
8. Referral campaign
9. Community engagement campaign
10. Volunteering and AWS SGAT promotion

### Editable January 2027 Content Calendar
Editable directly by the **Super Admin**, storing:
`Date` • `Topic` • `Platform` • `Post Format` • `Caption` • `Hashtags` • `Creative Requirements` • `Call to Action`

---

## 22. Database & Backend Requirements

### Core Data Models (27 Entities)
| Domain | Required Entities |
|---|---|
| **Identity & Membership** | `Members`, `AWS Builder Identities`, `Membership Applications`, `Membership Cards` |
| **Access Control** | `Administrators`, `Roles`, `Permissions`, `Audit Logs` |
| **Social & Campaigns** | `Social Media Accounts`, `Campaigns`, `Content Calendar` |
| **Gamification** | `Points Activities`, `Activity Submissions`, `Points Transactions`, `Leaderboard Data` |
| **Growth & Recognition** | `Referrals`, `Rewards`, `Reward Claims`, `Achievements` |
| **Events & Comms** | `Events`, `Event Registrations`, `Attendance`, `Announcements`, `Notifications` |
| **Studio & Media** | `Uploaded Evidence`, `Share & Earn Templates`, `Generated Content` |

### Transactional & Data Integrity Rules
- Wrap critical operations (points crediting, referral approvals, reward claims, application approvals) in **atomic database transactions** to prevent race conditions, duplicate credits, or partial state.
- Store all secrets and API credentials strictly in **environment variables**.
- Zero hardcoded stats, zero fake submissions, zero simulated production data.

---

## 23. Security Requirements

- Secure authentication with strong **password hashing** (e.g., Argon2id / bcrypt).
- Backend-enforced **Role-Based Access Control (RBAC)** and **MFA for administrators** where supported.
- **Secure sessions** (HTTP-only, Secure, SameSite cookies / short-lived signed tokens).
- **HTTPS** everywhere in production.
- **Rate limiting** on auth, registration, upload, and public verification endpoints.
- Strict server-side **input validation** and **parameterised queries** (SQL injection protection).
- **XSS** and **CSRF** protections.
- **Secure file uploads** (MIME/magic-byte validation, size limits, sanitised filenames, isolated object storage).
- **Privacy protection:** Private student data must never be publicly exposed (including via QR card verification).
- **Never collect** AWS, Instagram, or LinkedIn passwords.
- Full **administrator audit logs**, automated **database backups**, and documented **recovery procedures**.

---

## 24. Performance & Scalability

Designed for **500+ initial members** and future growth:
- Indexed database columns for leaderboards, activity lookups, referrals, and admin queues.
- Server-side **pagination** and filtering across tables and feeds.
- Optimised images, lazy loading, and smart caching for leaderboards and public statistics.
- Efficient API payloads with proper loading states and graceful error handling.
- **Studio Isolation:** Heavy canvas/video rendering in the **Share & Earn Studio** must not degrade navigation or API responsiveness on the rest of the site.
- Concurrent load testing prior to launch.

---

## 25. Execution Roadmap (Phases 1–6)

Each phase must be tested and verified before advancing to the next:

- **Phase 1 — Foundation:** Project structure, database schema & migrations, authentication, public website (10 pages), and dual-flow registration system.
- **Phase 2 — Membership:** Application review queue, admin approval workflow, auto-generated digital membership cards with QR verification, and member dashboard.
- **Phase 3 — Gamification:** Configurable points engine, Earn Points page, submission/approval workflow, referral tracking with milestones, and dynamic leaderboards.
- **Phase 4 — Share & Earn Studio:** 14-template library, auto-personalisation, Instagram Story (`1080 × 1920`) & LinkedIn creators, 8 backgrounds, caption generator, PNG/MP4 exports, and proof submission.
- **Phase 5 — Administration:** Super Admin (`Zaveriya Mulla`), `Ayman Dehalvi`, and `Amol Kumbhar` RBAC dashboards, campaign & January 2027 calendar management, events/workshops with QR attendance, rewards, real-time analytics, and notifications.
- **Phase 6 — Testing & Deployment:** Functional, security, performance, and mobile responsiveness testing, bug fixes, backup verification, and production deployment by **30 December 2026** ahead of the **1 January 2027** launch.

---

## 26. Testing & Quality Assurance Matrix

- **Registration:** New AWS Builder onboarding, existing builder registration, application submission, approval/rejection/more-info flows, duplicate prevention.
- **Membership Cards:** Auto-generation, unique ID uniqueness, public QR verification privacy, download, and sharing.
- **Social Media:** Official links, follow submissions, evidence review, mandatory membership announcement generation, Instagram Story & LinkedIn exports, caption generation.
- **Share & Earn Studio:** All 14 templates, live personalisation, 8 backgrounds, static PNG & animated MP4 export, sharing options, campaign duplicate-reward prevention.
- **Gamification:** Instagram, LinkedIn, referral & 5-referral milestone points, AWS SGAT volunteering, event QR attendance points, content creation points, approval workflow, leaderboard rankings & tie-breakers, rewards claims.
- **Admin Dashboard:** Super Admin vs Ayman Dehalvi vs Amol Kumbhar permission enforcement (backend + frontend), registration/points/campaign/referral/events/rewards/analytics/audit log verification.
- **Non-Functional:** Mobile responsiveness, security penetration checks (auth/RBAC/XSS/SQLi/CSRF/uploads), 500+ member load testing, database transaction consistency, and backup/restore drills.

---

## 27. Final Project Deliverables

1. Fully functional public website (10 pages)
2. About Us and dynamic Team section
3. Dual-flow Membership Registration System
4. Secure authentication & session management
5. Personalised Member Dashboard
6. Digital Membership Card Generator
7. Public QR Verification System
8. Instagram & LinkedIn integration + Follow-to-Earn
9. Configurable Gamification & Points System
10. Earn Points activity marketplace
11. Share & Earn Studio
12. Instagram Story Creator (`1080 × 1920`, PNG/MP4)
13. LinkedIn Post Creator (`1080 × 1080`, `1200 × 627`, `1080 × 1350`)
14. Configurable Caption & Hashtag Generator
15. Referral Management & Milestone System
16. Multi-category Dynamic Leaderboards
17. Rewards & Recognition System
18. Events, Workshops & AWS Resources Portal
19. Super Admin Dashboard (Zaveriya Mulla)
20. Operational Admin Dashboard (Ayman Dehalvi)
21. Operational Admin Dashboard (Amol Kumbhar)
22. Real-Time Analytics Dashboard
23. In-Dashboard Notifications & Announcements
24. Persistent Transactional Database & Backend API
25. Security, Performance & Backup Implementation
26. Complete Testing & Deployment Documentation

---

<div align="center">
  <p><strong>AWS Student Builder Club at SGBIT</strong> — <em>Learn. Build. Grow. Connect.</em></p>
  <p>Official Launch: <strong>1 January 2027</strong></p>
</div>
