"""Starting configuration taken from README.md. No members, points or statistics are ever seeded."""
from .db import now, scalar

INVITE = "https://builder.aws.com?inviteId=ea5a136f-1d37-4ed6-bb52-fd5e02a9604a"
SETTINGS = {
    "club_name": "AWS Student Builder Club at SGBIT",
    "institution": "S.G. Balekundri Institute of Technology (SGBIT)",
    "established": "1 January 2027",
    "tagline": "Learn. Build. Grow. Connect.",
    "hero_headline": "BUILD. INNOVATE. CONNECT.",
    "hero_copy": "Be part of a student-led technology community where ideas turn into projects, collaboration creates opportunities and students grow together.",
    "about_intro": "AWS Student Builder Club at SGBIT is a student-led technology community at S.G. Balekundri Institute of Technology, Belagavi. We help students turn ideas into working cloud projects together.",
    "mission": "Empower SGBIT students with hands-on cloud skills and real projects.",
    "vision": "Build a thriving student-led technology community at SGBIT.",
    "objectives": "Bring students onto AWS Builder Center\nRun hands-on workshops and build challenges\nRecognise members who grow and support the club\nCreate volunteering opportunities, including AWS SGAT",
    "aws_invite_url": INVITE,
    "contact_email": "awsclub@sgbit.edu.in",
    "address": "S.G. Balekundri Institute of Technology, Shivabasava Nagar, Belagavi, Karnataka 590010, India",
    "hashtags": "#AWSStudentBuilderClub #SGBIT #AWSBuilder #CloudComputing #LearnBuildGrowConnect",
    "captions": "Proud to be part of the AWS Student Builder Club at SGBIT! Excited to learn, build, collaborate and grow with an amazing community.\nIdeas turn into projects when you have the right community. Glad to be building with the AWS Student Builder Club at SGBIT.\nLearn. Build. Grow. Connect. That is what we do at the AWS Student Builder Club at SGBIT, and I am part of it!\nNew community, new projects, new friends. Officially a member of the AWS Student Builder Club at SGBIT.\nBuilding in the cloud is better together. Come and join us at the AWS Student Builder Club at SGBIT!",
}
SOCIAL = [("instagram", "@sgbit.aws", "https://www.instagram.com/sgbit.aws/"),
          ("linkedin", "aws-sgbit", "https://www.linkedin.com/company/aws-sgbit/")]
P = "/s3-assets/images/members/profiles/"
TEAM = [
    ("Zaveriya Mulla", "Global Leader / Super Admin", "Global Leader", "Leading AWS Student Builder Club at SGBIT.",
     "Overall club leadership, AWS community liaison, platform governance, strategic partnerships, and team mentorship.",
     P + "zaveriya-mulla.svg", "https://www.linkedin.com/in/zaveriya/", "https://github.com/zvi-py"),
    ("Ayman Dehalvi", "Core Team Member / Operations Admin", "Core Team", "Core Team Member at AWS Student Builder Club at SGBIT.",
     "Membership application reviews, social media & Share & Earn verification, referral monitoring, and community operations.",
     P + "ayman-dehalvi.jpg", "https://www.linkedin.com/in/ayman-dehalvi-a76698326/", "https://github.com/ayman-43"),
    ("Amol Kumbhar", "Core Team Member / Technical Admin", "Core Team", "Core Team Member at AWS Student Builder Club at SGBIT.",
     "Technical workshops, points & submission verification, AWS SGAT volunteering reviews, and builder mentorship.",
     P + "amol.svg", "https://www.linkedin.com/in/amol-kumbhar-826372325/", ""),
]

SUPER_ONLY = ["cards.manage", "members.manage", "activities.manage", "rewards.manage", "campaigns.manage", "templates.manage",
              "team.manage", "settings.manage", "calendar.manage", "audit.view"]
OPERATIONAL = ["applications.review", "submissions.review", "referrals.view", "events.manage", "announcements.publish",
               "claims.assist", "analytics.view", "messages.view"]

IG, LI, RF, VO, EV, CC, CE = CATEGORIES = [
    "Instagram", "LinkedIn", "Referrals", "Volunteering", "Events & Workshops", "Content Creation", "Community Engagement"]
SHOT = "Screenshot showing the completed action"
LINK = "Public post link, plus a screenshot"
# title, category, points, max submissions, instructions, proof, extras
ACTIVITIES = [
    ("Follow official Instagram account", IG, 50, 1, "Open the official club Instagram, follow it, then upload a screenshot. An administrator checks it.", SHOT, {}),
    ("Share your membership announcement with your digital ID card", IG, 100, 1, "Create the Proud Member Announcement in Share & Earn Studio, publish it, then submit your proof.", LINK, {"needs_studio": 1, "key": "ig_membership"}),
    ("Tag official club account in Instagram Story", IG, 50, 5, "Post a Story that tags the club account and upload a screenshot.", SHOT, {}),
    ("Comment on five official club posts", IG, 50, 3, "Leave a thoughtful comment on five official posts, then upload one image showing them.", SHOT, {}),
    ("Repost an official club post", IG, 30, 5, "Repost an official post to your Story or feed.", SHOT, {}),
    ("Like an official campaign post", IG, 20, 5, "Like the current campaign post.", SHOT, {}),
    ("Participate in an official Instagram campaign", IG, 50, 5, "Follow the campaign brief and choose the campaign when you submit.", LINK, {}),
    ("Create an approved promotional Instagram Story", IG, 75, 5, "Design a Story that promotes the club and publish it.", SHOT, {}),
    ("Create an approved promotional Instagram post", IG, 100, 5, "Design and publish a post that promotes the club.", LINK, {}),
    ("Follow official LinkedIn page", LI, 50, 1, "Open the official club LinkedIn page, follow it, then upload a screenshot. An administrator checks it.", SHOT, {}),
    ("Share an official club announcement on LinkedIn", LI, 75, 5, "Share an official announcement with your own introduction.", LINK, {}),
    ("Repost an official LinkedIn post", LI, 50, 5, "Repost an official club post.", LINK, {}),
    ("Comment meaningfully on an official LinkedIn post", LI, 30, 5, "Write a comment that adds to the discussion.", SHOT, {}),
    ("Publish an approved membership announcement on LinkedIn", LI, 100, 1, "Create your announcement in Share & Earn Studio and publish it on LinkedIn.", LINK, {"needs_studio": 1, "key": "li_membership"}),
    ("Participate in a LinkedIn campaign", LI, 50, 5, "Follow the campaign brief and choose the campaign when you submit.", LINK, {}),
    ("Create an approved promotional LinkedIn post", LI, 100, 5, "Write and publish a post that promotes the club.", LINK, {}),
    ("Invite a friend who successfully registers", RF, 50, 999, "Share your referral link. Points arrive when your friend's application is approved.", "None. Tracked automatically", {"verification": "referral", "key": "referral"}),
    ("Bring five successfully registered members", RF, 150, 1, "A one-time bonus when your fifth referral is approved.", "None. Tracked automatically", {"verification": "referral", "key": "referral_milestone"}),
    ("Share official registration link", RF, 30, 3, "Share your referral link with classmates and upload a screenshot.", SHOT, {}),
    ("Help promote a membership drive", RF, 50, 3, "Help with a membership drive in your class or department.", "Photo or screenshot of your contribution", {}),
    ("Help onboard new members", RF, 50, 5, "Help new students register, and describe what you did in the notes.", "Photo or screenshot of your contribution", {}),
    ("Volunteer for AWS SGAT", VO, 100, 10, "Describe your role and hours in the notes.", "Photo or confirmation of your volunteering", {"variable_points": 1, "key": "sgat"}),
    ("Participate in approved club volunteering", VO, 50, 10, "Describe your role and hours in the notes.", "Photo or confirmation", {"variable_points": 1}),
    ("Help organise an official club event", VO, 100, 10, "Describe what you organised.", "Photo or confirmation", {"variable_points": 1}),
    ("Assist with event registration", VO, 50, 10, "Tell us which event you helped at.", "Photo or confirmation", {"variable_points": 1}),
    ("Coordinate an approved club activity", VO, 75, 10, "Describe the activity you coordinated.", "Photo or confirmation", {"variable_points": 1}),
    ("Support an official campaign", VO, 50, 10, "Describe how you supported the campaign.", "Photo or confirmation", {"variable_points": 1}),
    ("Help with club publicity", VO, 50, 10, "Describe the publicity you helped with.", "Photo or confirmation", {"variable_points": 1}),
    ("Attend an official club event", EV, 50, 999, "Register for the event, then scan the check-in QR code at the venue.", "None. Verified at check-in", {"verification": "event", "key": "event"}),
    ("Attend an official workshop", EV, 50, 999, "Register for the workshop, then scan the check-in QR code at the venue.", "None. Verified at check-in", {"verification": "event", "key": "workshop"}),
    ("Participate in a community session", EV, 30, 999, "Register for the session, then scan the check-in QR code.", "None. Verified at check-in", {"verification": "event", "key": "session"}),
    ("Participate in a club challenge", EV, 50, 10, "Take part in a club challenge and submit your entry.", "Link or screenshot of your entry", {}),
    ("Help coordinate a workshop", EV, 100, 5, "Describe your part in running the workshop.", "Photo or confirmation", {}),
    ("Volunteer during an event", EV, 50, 10, "Tell us the event and your role.", "Photo or confirmation", {"variable_points": 1}),
    ("Create approved promotional content", CC, 100, 5, "Create content that promotes the club.", "Link or image of the content", {}),
    ("Design an approved club poster", CC, 100, 5, "Design a poster for a club initiative.", "Image of the poster", {}),
    ("Create an approved event recap", CC, 75, 5, "Write or design a recap of a club event.", "Link or image of the recap", {}),
    ("Create an approved promotional video", CC, 150, 5, "Create a video or reel for the club.", "Public link to the video", {}),
    ("Write an approved club announcement", CC, 100, 5, "Write an announcement for the club.", "Link or image of the text", {}),
    ("Help manage a campaign", CC, 100, 5, "Help run a club campaign and describe your part.", "Photo or screenshot of your contribution", {}),
]
ACHIEVEMENTS = [
    ("starter", "Cloud Starter", "Earn 100 points", "points", 100), ("catalyst", "Community Catalyst", "Earn 300 points", "points", 300),
    ("trailblazer", "Trailblazer", "Earn 1,000 points", "points", 1000), ("connector", "Community Connector", "Bring in your first member", "referrals", 1),
    ("five", "High Five", "Bring in five members", "referrals", 5), ("volunteer", "Club Volunteer", "Complete a volunteering activity", "volunteering", 1),
    ("regular", "Event Regular", "Attend three events", "events", 3), ("creator", "Creator", "Get a content activity approved", "content", 1),
]
# key, name, kicker, headline, subline, background, accent, requirement
TEMPLATES = [
    ("proud", "Proud Member Announcement", "PROUD MEMBER OF", "AWS STUDENT BUILDER CLUB AT SGBIT", "Learn. Build. Grow. Connect.", "aws", "#FF9900", ""),
    ("official", "Official Club Member", "OFFICIAL", "CLUB MEMBER", "AWS Student Builder Club at SGBIT", "minimal", "#00E676", ""),
    ("welcome", "Welcome to the Community", "HELLO, BUILDERS", "WELCOME TO THE COMMUNITY", "Great to have you with us", "gradient", "#FF9900", ""),
    ("spotlight", "New Member Spotlight", "NEW MEMBER", "SPOTLIGHT", "Meet the newest builder at SGBIT", "dark", "#B050FC", ""),
    ("join", "Join Our Community", "YOUR TURN", "COME BUILD WITH US", "Join the AWS Student Builder Club at SGBIT", "neon", "#00E676", ""),
    ("event", "Club Event Promotion", "SAVE THE DATE", "SEE YOU AT OUR NEXT EVENT", "AWS Student Builder Club at SGBIT", "geometric", "#FF9900", ""),
    ("sgat", "AWS SGAT Volunteer", "AWS SGAT", "PROUD VOLUNTEER", "Giving time back to the community", "abstract", "#FF9900", "volunteering"),
    ("achievement", "Community Achievement", "COMMUNITY", "ACHIEVEMENT UNLOCKED", "Small steps, built together", "particles", "#F4C800", ""),
    ("top", "Top Contributor", "TOP 10", "TOP CONTRIBUTOR", "Thank you for lifting the community", "aws", "#F4C800", "top10"),
    ("rank", "Leaderboard Recognition", "ON THE", "LEADERBOARD", "Earned through approved club activities", "neon", "#00E676", "ranked"),
    ("campaign", "Official Campaign Announcement", "OFFICIAL CAMPAIGN", "BE PART OF IT", "AWS Student Builder Club at SGBIT", "gradient", "#FC4C88", ""),
    ("milestone", "Membership Milestone", "MILESTONE", "BUILDING SINCE DAY ONE", "Growing with the club", "geometric", "#B050FC", ""),
    ("workshop", "Workshop Participation", "HANDS-ON", "WORKSHOP COMPLETE", "Learned it by building it", "abstract", "#00E676", "attended"),
    ("celebrate", "Community Celebration", "TOGETHER", "WE CELEBRATE", "Every builder counts", "particles", "#FC4C88", ""),
]
TAGS = "#AWSStudentBuilderClub #SGBIT #AWSBuilder"
CALENDAR = [
    ("2026-12-31", "Three-part club introduction", "Instagram", "3 square posts (continuous grid banner)", "AWS BUILDER CLUB AT SGBIT. Something new is coming to campus.", "Use the launch grid generator. Post the right tile first.", "Follow the club"),
    ("2027-01-01", "New Year greeting and club establishment", "Instagram and LinkedIn", "Square post", "Happy New Year from the AWS Student Builder Club at SGBIT! Today we officially begin.", "Orange and charcoal, 2027 headline", "Visit the website"),
    ("2027-01-03", "About the club", "Instagram and LinkedIn", "Carousel", "Who we are, what we build and who leads the club.", "Team photos, mission and vision", "Meet the team"),
    ("2027-01-05", "Membership registration announcement", "Instagram and LinkedIn", "Post and Story", "Registrations are open! Create your AWS Builder account and claim your digital membership card.", "Show the invite QR code", "Register on the website"),
    ("2027-01-08", "Instagram and LinkedIn follow campaign", "Instagram and LinkedIn", "Post and Story", "Follow both official pages and submit your proof to earn points once it is verified.", "Both handles clearly visible", "Follow and submit proof"),
    ("2027-01-11", "Proud Member announcement campaign", "Instagram and LinkedIn", "Story", "Show off your membership card! Create your Proud Member design in Share & Earn Studio.", "Example Proud Member design", "Create your announcement"),
    ("2027-01-14", "Share & Earn Studio introduction", "Instagram", "Reel", "14 templates, 8 backgrounds and your own name on every design.", "Screen recording of the studio", "Open the studio"),
    ("2027-01-18", "Referral campaign", "Instagram and LinkedIn", "Post", "Bring a friend. Earn points when they are approved, plus a bonus at five.", "Referral milestone graphic", "Copy your referral link"),
    ("2027-01-22", "Community engagement campaign", "Instagram", "Interactive Story", "Tell us what you want to build this semester.", "Question sticker", "Reply to the Story"),
    ("2027-01-26", "Volunteering and AWS SGAT promotion", "Instagram and LinkedIn", "Post", "Lead, help and learn. Volunteer with us, including for AWS SGAT.", "Volunteer template", "Volunteer"),
]


def seed(c):
    t = now()
    for k, v in SETTINGS.items():
        c.execute("INSERT OR IGNORE INTO settings VALUES(?,?,?)", (k, v, t))
    for s in SOCIAL:
        c.execute("INSERT OR IGNORE INTO social_accounts VALUES(?,?,?,?)", (*s, t))
    for r, label in (("super_admin", "Super Admin"), ("operational_admin", "Operational Admin")):
        c.execute("INSERT OR IGNORE INTO roles VALUES(?,?)", (r, label))
    for p in SUPER_ONLY + OPERATIONAL:
        c.execute("INSERT OR IGNORE INTO role_permissions VALUES('super_admin',?)", (p,))
    for p in OPERATIONAL:
        c.execute("INSERT OR IGNORE INTO role_permissions VALUES('operational_admin',?)", (p,))
    for a in ACHIEVEMENTS:
        c.execute("INSERT OR IGNORE INTO achievements VALUES(?,?,?,?,?)", a)
    for i, x in enumerate(TEMPLATES):
        c.execute("INSERT OR IGNORE INTO studio_templates(key,name,kicker,headline,subline,background,accent,requires,sort) VALUES(?,?,?,?,?,?,?,?,?)", (*x, i))
    if scalar(c, "SELECT value FROM settings WHERE key='_seeded'"):
        return
    for i, m in enumerate(TEAM):
        c.execute("INSERT INTO team_members(name,designation,badge,intro,responsibilities,photo,linkedin,github,sort) VALUES(?,?,?,?,?,?,?,?,?)", (*m, i))
    for title, cat, pts, mx, how, proof, x in ACTIVITIES:
        c.execute("""INSERT INTO activities(key,title,category,description,instructions,points,variable_points,verification,proof_requirement,
                     max_submissions,needs_studio,created_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)""",
                  (x.get("key"), title, cat, "", how, pts, x.get("variable_points", 0), x.get("verification", "proof"), proof, mx, x.get("needs_studio", 0), t))
    for d, topic, plat, fmt, cap, creative, cta in CALENDAR:
        c.execute("INSERT INTO content_calendar(date,topic,platform,post_format,caption,hashtags,creative,cta) VALUES(?,?,?,?,?,?,?,?)",
                  (d, topic, plat, fmt, cap, TAGS, creative, cta))
    c.execute("INSERT INTO settings VALUES('_seeded','1',?)", (t,))
