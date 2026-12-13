from flask import Flask, render_template_string

app = Flask(__name__)

# ---------------------------------------------------------
# Gokul Rathod | Personal AWS & DevOps Portfolio
# Run: python app.py
# Open: http://127.0.0.1:5000
# ---------------------------------------------------------

PROFILE = {
    "name": "Gokul Rathod",
    "role": "AWS & DevOps Engineer | MCA Student | Online Mentor",
    "location": "India",
    "education": "Master of Computer Applications (MCA)",
    "about": (
        "I am an MCA student focused on AWS, DevOps, cloud infrastructure, "
        "automation, and deployment. I enjoy building hands-on projects, "
        "troubleshooting infrastructure issues, and helping learners understand "
        "technical concepts."
    ),
    "github": "https://github.com/g2rindian2005-cyber",
    "linkedin": "https://www.linkedin.com/in/gokul-rathod-3325072b9/",
}

SKILLS = [
    ("Cloud", ["AWS", "EC2", "S3", "VPC", "IAM", "ALB", "Auto Scaling", "RDS", "Lambda", "CloudWatch"]),
    ("DevOps & CI/CD", ["Git", "GitHub", "GitHub Actions", "Jenkins", "Argo CD"]),
    ("Containers & Orchestration", ["Docker", "Kubernetes", "Helm"]),
    ("Infrastructure as Code", ["Terraform", "Ansible"]),
    ("Monitoring", ["Prometheus", "Grafana", "CloudWatch"]),
    ("Systems & Scripting", ["Linux", "Shell Scripting", "Python basics"]),
]

PROJECTS = [
    {
        "name": "AWS 3-Tier Web Application",
        "description": "Designed a cloud architecture using VPC, public and private subnets, EC2, Application Load Balancer, Auto Scaling, security groups, and Amazon RDS.",
        "tags": ["AWS", "VPC", "EC2", "ALB", "RDS", "Terraform"],
    },
    {
        "name": "E-Commerce Microservices Application",
        "description": "Worked on a microservices deployment workflow using GitHub Actions, Amazon ECR, Kubernetes, Argo CD, and Helm.",
        "tags": ["Microservices", "GitHub Actions", "ECR", "Kubernetes", "Argo CD"],
    },
    {
        "name": "AWS Hospital Management System",
        "description": "A healthcare application project exploring AWS services, frontend hosting, API-based backend services, authentication, and database integration.",
        "tags": ["AWS", "S3", "Lambda", "API Gateway", "DynamoDB"],
    },
    {
        "name": "Monitoring & Centralized Logging",
        "description": "Built a monitoring learning environment with Prometheus, Grafana, Node Exporter, and centralized application-log concepts.",
        "tags": ["Prometheus", "Grafana", "Linux", "Monitoring"],
    },
]

SYLLABUS = [
    ("01", "Linux & Shell Scripting", "Linux commands, filesystem, permissions, processes, users, networking, Bash variables, loops, and scripts."),
    ("02", "Cloud Fundamentals", "Cloud computing concepts, service models, regions, availability zones, scalability, and shared responsibility."),
    ("03", "AWS Compute", "EC2 instances, AMIs, key pairs, user data, EBS volumes, snapshots, and Auto Scaling."),
    ("04", "AWS Networking", "VPC, CIDR, public and private subnets, route tables, Internet Gateway, NAT, security groups, and NACLs."),
    ("05", "AWS Storage & Databases", "S3, versioning, lifecycle policies, RDS, backups, DynamoDB, and database fundamentals."),
    ("06", "AWS Identity & Security", "IAM users, groups, roles, policies, MFA, Secrets Manager, KMS, and least-privilege access."),
    ("07", "Git & GitHub", "Repositories, commits, branches, merge, rebase, pull requests, conflict resolution, and collaboration."),
    ("08", "CI/CD", "Build and deployment concepts, GitHub Actions, Jenkins pipelines, artifacts, and deployment strategies."),
    ("09", "Docker", "Images, containers, Dockerfiles, volumes, networks, registries, and Docker Compose."),
    ("10", "Kubernetes", "Pods, Deployments, Services, ConfigMaps, Secrets, namespaces, Ingress, Helm, and troubleshooting."),
    ("11", "Infrastructure as Code", "Terraform providers, resources, variables, outputs, state, modules, and reusable infrastructure."),
    ("12", "Configuration Management", "Ansible inventory, ad-hoc commands, playbooks, variables, handlers, and roles."),
    ("13", "Monitoring & Logging", "CloudWatch, Prometheus, Grafana, metrics, dashboards, alerts, and log management."),
    ("14", "GitOps & Projects", "Argo CD, GitOps workflow, end-to-end deployment projects, documentation, and interview preparation."),
]

BASE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{{ title }} | Gokul Rathod</title>
  <meta name="description" content="Gokul Rathod - AWS, DevOps and Cloud Engineering portfolio">
  <style>
    :root {
      --bg: #080d18; --panel: #111a2b; --panel2: #151f33;
      --text: #edf3ff; --muted: #9eacc4; --line: #25334b;
      --cyan: #54d6ff; --purple: #a78bfa; --green: #63e6be;
    }
    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body {
      margin: 0; color: var(--text);
      background: radial-gradient(circle at 80% 0%, #14264a 0, transparent 34%), var(--bg);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif;
      line-height: 1.65;
    }
    a { color: inherit; text-decoration: none; }
    .nav {
      position: sticky; top: 0; z-index: 20; backdrop-filter: blur(16px);
      background: rgba(8,13,24,.88); border-bottom: 1px solid var(--line);
    }
    .nav-inner {
      max-width: 1120px; margin: auto; padding: 15px 24px;
      display: flex; justify-content: space-between; align-items: center; gap: 20px;
    }
    .brand { font-weight: 800; letter-spacing: .3px; }
    .brand span { color: var(--cyan); }
    .links { display: flex; flex-wrap: wrap; gap: 20px; color: var(--muted); font-size: 14px; }
    .links a:hover, .links a.active { color: var(--cyan); }
    .wrap { max-width: 1120px; margin: auto; padding: 54px 24px 70px; }
    .hero {
      min-height: 440px; display: grid; grid-template-columns: 1.5fr .8fr;
      gap: 32px; align-items: center;
    }
    .eyebrow { color: var(--cyan); text-transform: uppercase; letter-spacing: 2px; font-size: 12px; font-weight: 800; }
    h1 { font-size: clamp(38px, 6vw, 66px); line-height: 1.08; margin: 14px 0; letter-spacing: -2px; }
    h1 span { color: var(--cyan); }
    h2 { font-size: 27px; margin: 0 0 12px; }
    h3 { margin: 0 0 8px; }
    p { color: var(--muted); }
    .hero-copy { max-width: 680px; font-size: 17px; }
    .actions { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 25px; }
    .btn {
      display: inline-flex; padding: 11px 17px; border-radius: 10px;
      border: 1px solid var(--line); font-weight: 700; font-size: 14px;
      transition: .2s ease;
    }
    .btn.primary { color: #06121a; background: var(--cyan); border-color: var(--cyan); }
    .btn:hover { transform: translateY(-2px); }
    .profile-card, .card, .skill-card, .project, .module {
      background: linear-gradient(145deg, rgba(21,31,51,.96), rgba(13,21,36,.96));
      border: 1px solid var(--line); border-radius: 18px;
    }
    .profile-card { padding: 28px; box-shadow: 0 25px 80px rgba(0,0,0,.25); }
    .avatar {
      width: 76px; height: 76px; display: grid; place-items: center; border-radius: 22px;
      font-size: 27px; font-weight: 900; color: #07131d;
      background: linear-gradient(135deg, var(--cyan), var(--purple)); margin-bottom: 18px;
    }
    .profile-card .role { color: var(--cyan); font-size: 14px; font-weight: 700; }
    .meta { border-top: 1px solid var(--line); margin-top: 18px; padding-top: 15px; }
    .meta div { display: flex; justify-content: space-between; gap: 12px; padding: 5px 0; font-size: 13px; }
    .meta span:first-child { color: var(--muted); }
    .section { margin-top: 62px; }
    .section-head { display: flex; justify-content: space-between; align-items: end; gap: 20px; margin-bottom: 20px; }
    .section-head p { margin: 0; }
    .grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; }
    .card, .skill-card, .project, .module { padding: 22px; }
    .card p, .project p { margin-bottom: 0; }
    .skill-groups { display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; }
    .skill-card h3 { color: var(--cyan); font-size: 16px; }
    .tags { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 15px; }
    .tag {
      display: inline-block; padding: 5px 10px; border-radius: 999px;
      background: #1d2b43; border: 1px solid #2b3d5b; color: #cbd8ef; font-size: 12px;
    }
    .project { display: flex; flex-direction: column; min-height: 205px; }
    .project .tags { margin-top: auto; padding-top: 18px; }
    .module { display: grid; grid-template-columns: 54px 1fr; gap: 15px; margin-bottom: 12px; }
    .number { color: var(--cyan); font-weight: 900; font-size: 18px; }
    .module p { margin: 3px 0 0; }
    .callout { padding: 25px; border-radius: 16px; background: linear-gradient(110deg, #102b40, #211d45); border: 1px solid #29415e; }
    .footer { border-top: 1px solid var(--line); padding: 25px 20px; text-align: center; color: var(--muted); font-size: 13px; }
    .footer a { color: var(--cyan); }
    @media (max-width: 760px) {
      .hero { grid-template-columns: 1fr; min-height: auto; }
      .grid, .skill-groups { grid-template-columns: 1fr; }
      .nav-inner { align-items: flex-start; flex-direction: column; }
      .links { gap: 14px; }
      .wrap { padding-top: 38px; }
      .section-head { display: block; }
    }
  </style>
</head>
<body>
  <nav class="nav">
    <div class="nav-inner">
      <a class="brand" href="/">GOKUL<span>.</span></a>
      <div class="links">
        <a href="/" class="{{ 'active' if page == 'home' else '' }}">Home</a>
        <a href="/about" class="{{ 'active' if page == 'about' else '' }}">About</a>
        <a href="/skills" class="{{ 'active' if page == 'skills' else '' }}">Skills</a>
        <a href="/projects" class="{{ 'active' if page == 'projects' else '' }}">Projects</a>
        <a href="/learning" class="{{ 'active' if page == 'learning' else '' }}">Learning Roadmap</a>
      </div>
    </div>
  </nav>
  <main class="wrap">{{ content|safe }}</main>
  <footer class="footer">
    © 2026 Gokul Rathod · AWS & DevOps Portfolio ·
    <a href="{{ github }}" target="_blank" rel="noopener">GitHub</a> ·
    <a href="{{ linkedin }}" target="_blank" rel="noopener">LinkedIn</a>
  </footer>
</body>
</html>
"""

def page(title, page_name, content):
    return render_template_string(
        BASE, title=title, page=page_name, content=content,
        github=PROFILE["github"], linkedin=PROFILE["linkedin"]
    )

@app.route("/")
def home():
    content = f"""
    <section class="hero">
      <div>
        <div class="eyebrow">Welcome to my portfolio</div>
        <h1>Hi, I'm <span>{PROFILE['name']}</span></h1>
        <h2>{PROFILE['role']}</h2>
        <p class="hero-copy">{PROFILE['about']}</p>
        <div class="actions">
          <a class="btn primary" href="/projects">Explore my projects ↗</a>
          <a class="btn" href="{PROFILE['github']}" target="_blank" rel="noopener">GitHub profile</a>
          <a class="btn" href="{PROFILE['linkedin']}" target="_blank" rel="noopener">LinkedIn</a>
        </div>
      </div>
      <aside class="profile-card">
        <div class="avatar">GR</div>
        <h2>{PROFILE['name']}</h2>
        <div class="role">Cloud · DevOps · Automation</div>
        <div class="meta">
          <div><span>Education</span><strong>{PROFILE['education']}</strong></div>
          <div><span>Focus</span><strong>AWS & DevOps</strong></div>
          <div><span>Experience</span><strong>Online Mentor</strong></div>
          <div><span>Location</span><strong>{PROFILE['location']}</strong></div>
        </div>
      </aside>
    </section>

    <section class="section">
      <div class="section-head"><div><div class="eyebrow">What I do</div><h2>Building skills through hands-on practice</h2></div></div>
      <div class="grid">
        <article class="card"><h3>☁️ Cloud Infrastructure</h3><p>Learning and implementing AWS infrastructure, networking, compute, storage, identity, and managed services.</p></article>
        <article class="card"><h3>⚙️ DevOps & CI/CD</h3><p>Practicing automated build and deployment workflows with GitHub Actions, Jenkins, containers, and GitOps.</p></article>
        <article class="card"><h3>📈 Monitoring</h3><p>Exploring metrics, dashboards, alerts, and logs with Prometheus, Grafana, and CloudWatch.</p></article>
        <article class="card"><h3>🤝 Mentoring</h3><p>Supporting students with lab issues, pipeline errors, troubleshooting, and clear step-by-step explanations.</p></article>
      </div>
    </section>

    <section class="section">
      <div class="section-head"><div><div class="eyebrow">Featured work</div><h2>Selected projects</h2></div><a class="btn" href="/projects">View all projects →</a></div>
      <div class="grid">
        {''.join(f'<article class="project"><h3>{p["name"]}</h3><p>{p["description"]}</p><div class="tags">{"".join(f"<span class=\\"tag\\">{t}</span>" for t in p["tags"][:4])}</div></article>' for p in PROJECTS[:2])}
      </div>
    </section>
    <section class="section callout">
      <div class="eyebrow">My current direction</div><h2>Learn. Build. Automate. Improve.</h2>
      <p>I am continuously improving my Linux, scripting, AWS, and DevOps skills through practical labs and real-world project work.</p>
    </section>
    """
    return page("Home", "home", content)

@app.route("/about")
def about():
    content = f"""
    <div class="eyebrow">A little about me</div><h1>About <span>Me</span></h1>
    <div class="card"><h2>{PROFILE['name']}</h2><p>{PROFILE['about']}</p>
      <p><strong>Education:</strong> {PROFILE['education']}</p>
      <p><strong>Current role:</strong> Online Mentor at Naresh Technologies, supporting students with technical labs, pipeline errors, and troubleshooting.</p>
      <p><strong>Career focus:</strong> Entry-level AWS, Cloud, and DevOps engineering opportunities.</p>
    </div>
    <section class="section callout"><h2>My approach</h2><p>I believe in learning by doing: understand the concept, build it in a lab, troubleshoot failures, document the solution, and explain it clearly.</p></section>
    """
    return page("About", "about", content)

@app.route("/skills")
def skills():
    cards = "".join(
        f'<article class="skill-card"><h3>{group}</h3><div class="tags">{"".join(f"<span class=\\"tag\\">{skill}</span>" for skill in items)}</div></article>'
        for group, items in SKILLS
    )
    return page("Skills", "skills", f'<div class="eyebrow">Technical toolkit</div><h1>My <span>Skills</span></h1><p>Tools and technologies I have been learning and using in hands-on practice.</p><div class="skill-groups">{cards}</div>')

@app.route("/projects")
def projects():
    cards = "".join(
        f'<article class="project"><h3>{p["name"]}</h3><p>{p["description"]}</p><div class="tags">{"".join(f"<span class=\\"tag\\">{t}</span>" for t in p["tags"])}</div></article>'
        for p in PROJECTS
    )
    return page("Projects", "projects", f'<div class="eyebrow">Hands-on experience</div><h1>My <span>Projects</span></h1><p>Selected cloud and DevOps projects from my practical learning journey.</p><div class="grid">{cards}</div>')

@app.route("/learning")
def learning():
    modules = "".join(
        f'<article class="module"><div class="number">{num}</div><div><h3>{name}</h3><p>{description}</p></div></article>'
        for num, name, description in SYLLABUS
    )
    return page("Learning Roadmap", "learning", f'<div class="eyebrow">Study plan</div><h1>DevOps <span>Roadmap</span></h1><p>A structured learning path for cloud and DevOps foundations, tools, automation, and projects.</p>{modules}')

@app.errorhandler(404)
def not_found(_error):
    return page("Not Found", "", '<div class="card"><h1>Page not found</h1><p>The page you requested does not exist.</p><a class="btn primary" href="/">Back to Home</a></div>'), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
