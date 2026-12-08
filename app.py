"""
Portfolio website generator  -  Shubham Rao
Run:  python app.py      then open  http://localhost:8000
Python holds all the data + the button logic, and writes a static index.html.
"""
import http.server, socketserver, webbrowser

# ---------- 1. DATA (edit text here, nothing else) ----------
NAME = "Shubham Rao"
ROLE = "IT Support & Cloud Computing"          # typed on the hero
ABOUT = ("BCA graduate (2025) with customer-facing experience in query resolution, "
         "issue escalation and lead management. I have working knowledge of Linux, "
         "networking fundamentals, AWS and Python scripting, and I am looking for an "
         "entry-level technical support, desktop support or cloud support role.")
STRENGTHS = ["Fast learner", "Analytical problem solver",
             "Comfortable with terminal environments", "Adaptable to startups"]
LINKS = {"GitHub": "https://github.com/subhamrao2003",
         "LinkedIn": "https://www.linkedin.com/in/shubham-rao-251793210"}
EMAIL, PHONE, PLACE = "subhamsam801@gmail.com", "+91 9574735765", "Sodala, Jaipur, Rajasthan"

SKILLS = {   # button label -> list of skills
    "Support":   ["Customer query resolution", "Issue escalation", "Issue tracking & reporting", "MS Office"],
    "Linux & Network": ["Linux (Ubuntu)", "Linux administration basics", "IP addressing", "HTTP / HTTPS", "Ports"],
    "Cloud & Code": ["AWS core services", "Python (automation scripting)", "C / C++", "Front-end development", "Git & GitHub"],
    "Marketing": ["Social media marketing", "Google Ads", "Meta Ads management"],
}

JOBS = {     # button label -> (title, dates, bullet points)
    "Shyamashish": ("Digital Marketing and Sales · Shyamashish Colonizers & Developers", "Jun 2026 – Oct 2026",
        ["Managed social media campaigns to generate targeted real estate leads.",
         "Qualified prospective leads through outbound follow-up calls.",
         "Guided qualified prospects through the sales pipeline to drive plot bookings."]),
    "Teleperformance": ("Telecalling Associate · Teleperformance", "Jul 2025 – Oct 2025",
        ["Handled high-volume inbound and outbound customer interactions with accurate call records.",
         "Identified customer needs, resolved queries and escalated technical or service issues.",
         "Kept structured reports of leads and issues to improve workflow efficiency."]),
    "K4 Media": ("Data Entry (Content Management) Intern · K4 Media & Technologies", "Jul 2023 – Nov 2023",
        ["Managed digital platforms and improved engagement visibility across content channels.",
         "Coordinated online campaigns and kept a structured content schedule.",
         "Managed and updated website content using WordPress."]),
    "Sangesthan": ("Social Media Marketing & Brand Awareness · Sangesthan Production (project)", "Jan 2025 – Mar 2025",
        ["Managed digital platforms to strengthen brand presence and engagement.",
         "Coordinated promotional campaigns across social media channels.",
         "Kept consistent, timely content scheduling."]),
}

CERTS = [    # (title, issuer, image file)
    ("Gemini for Google Workspace", "Simplilearn, powered by Google Cloud · Oct 2025", "gemini-certificate.jpeg"),
    ("Data Entry (Content Management) Internship", "K4 Media & Technologies LLP · Nov 2023", "k4-internship-letter.jpeg"),
]
OTHER_CERT = "Generative AI Mastermind · Outskill (2025)"

# ---------- 2. BUTTON LOGIC (radio buttons + CSS decide what is shown) ----------
def tabs(group, items):
    """items = [(button_label, panel_html), ...]  ->  a row of buttons + one visible panel"""
    inputs, labels, panels = "", "", ""
    for i, (label, body) in enumerate(items):
        checked = "checked" if i == 0 else ""          # first button is active at start
        inputs += f'<input type="radio" name="{group}" id="{group}{i}" {checked}>'
        labels += f'<label for="{group}{i}">{label}</label>'
        panels += f'<div class="panel">{body}</div>'
    return f'<div class="tabs">{inputs}<div class="buttons">{labels}</div><div class="panels">{panels}</div></div>'

def skills_html():
    items = [(name, "<ul class='chips'>" + "".join(f"<li>{s}</li>" for s in lst) + "</ul>")
             for name, lst in SKILLS.items()]
    return tabs("skill", items)

def jobs_html():
    items = []
    for name, (title, dates, points) in JOBS.items():
        body = f"<h3>{title}</h3><p class='dates'>{dates}</p><ul>" + "".join(f"<li>{p}</li>" for p in points) + "</ul>"
        items.append((name, body))
    return tabs("job", items)

def certs_html():
    cards, boxes = "", ""
    for i, (title, issuer, img) in enumerate(CERTS):
        cards += (f'<a class="card" href="#cert{i}"><img src="assets/{img}" alt="{title}">'
                  f'<h3>{title}</h3><p>{issuer}</p><span class="btn small">View certificate</span></a>')
        boxes += f'<div class="lightbox" id="cert{i}"><a class="close" href="#certificates">Close ✕</a><img src="assets/{img}" alt="{title}"></div>'
    return f'<div class="cards">{cards}</div><p class="note">Also completed: {OTHER_CERT}</p>{boxes}'

# ---------- 3. PAGE ----------
def build():
    links = "".join(f'<a class="btn ghost" href="{u}" target="_blank">{n}</a>' for n, u in LINKS.items())
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{NAME} | {ROLE}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css"></head>
<body>
<div class="bg"></div><div class="orb one"></div><div class="orb two"></div>

<nav><b>{NAME.split()[0]}.</b>
  <a href="#home">Home</a><a href="#about">About</a><a href="#skills">Skills</a>
  <a href="#experience">Experience</a><a href="#certificates">Certificates</a><a href="#contact">Contact</a></nav>

<header id="home">
  <div class="intro">
    <p class="hello">Hi, I'm</p>
    <h1>{NAME}</h1>
    <p class="typing" style="--n:{len(ROLE)}">{ROLE}</p>
    <p class="lead">BCA graduate based in Jaipur. I fix problems, learn fast and love the terminal.</p>
    <div class="row"><a class="btn" href="assets/resume.pdf" download>Download resume</a>
      <a class="btn ghost" href="#contact">Contact me</a>{links}</div>
  </div>
  <div class="photo"><img src="assets/photo.png" alt="{NAME}"></div>
</header>

<main>
<section id="about"><h2>About</h2>
  <div class="glass"><p>{ABOUT}</p>
  <ul class="chips">{"".join(f"<li>{s}</li>" for s in STRENGTHS)}</ul>
  <p class="dates">Education: Bachelor of Computer Applications · Rajasthan University · 2022 – 2025</p></div></section>

<section id="skills"><h2>Skills</h2><p class="hint">Click a button to see the skills.</p>
  <div class="glass">{skills_html()}</div></section>

<section id="experience"><h2>Experience</h2><p class="hint">Click a company to see what I did.</p>
  <div class="glass">{jobs_html()}</div></section>

<section id="certificates"><h2>Certificates</h2><p class="hint">Click a card to open it full size.</p>
  {certs_html()}</section>

<section id="contact"><h2>Contact</h2>
  <div class="glass contact"><p>Open to entry-level technical support, desktop support and cloud roles.</p>
  <div class="row"><a class="btn" href="mailto:{EMAIL}">{EMAIL}</a>
  <a class="btn ghost" href="tel:{PHONE.replace(' ', '')}">{PHONE}</a>{links}</div>
  <p class="dates">{PLACE}</p></div></section>
</main>
<footer>© {NAME} · Built with Python, HTML and CSS</footer>
</body></html>"""
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(page)
    print("index.html created")

# ---------- 4. RUN ----------
if __name__ == "__main__":
    build()
    PORT = 8000
    with socketserver.TCPServer(("", PORT), http.server.SimpleHTTPRequestHandler) as server:
        print(f"Open http://localhost:{PORT}   (Ctrl+C to stop)")
        webbrowser.open(f"http://localhost:{PORT}")
        server.serve_forever()
