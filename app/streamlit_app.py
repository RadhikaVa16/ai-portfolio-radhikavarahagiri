# app/streamlit_app.py
import streamlit as st
import requests
import json
import os

st.set_page_config(page_title="Radhika Varahagiri — AI Portfolio", layout="wide")

st.title("Radhika Varahagiri")
st.subheader("Product Owner / Business Analyst | FinTech | Driving Data & AI Solutions")

with st.sidebar:
    st.markdown("**7387930474**")
    st.markdown("Email: radhika.varahagiri@gmail.com")
    st.markdown("[LinkedIn](https://www.linkedin.com/in/RadhikaVarahagiri)")
    st.header("Quick actions")
    st.write("• • Explore my projects\n• View GitHub activity\n• Ask portfolio questions")

st.header("Selected projects")
projects_path = os.path.join("data", "projects.json")
if os.path.exists(projects_path):
    with open(projects_path, "r", encoding="utf-8") as f:
        projects = json.load(f)
    for p in projects:
        st.markdown(f"### {p.get('title')}")
        st.write(p.get("summary"))
        tech = ", ".join(p.get("tech_stack", []))
        st.caption(f"Tech: {tech} • Demo: {p.get('demo_link', '—')}")
else:
    st.info("No projects.json found. Add sample JSON to data/projects.json")

st.header("Latest GitHub activity (public)")
username = st.text_input("Enter your GitHub username", value="your-github-username")
if username:
    url = f"https://api.github.com/users/{username}/events/public"
    try:
        res = requests.get(url, timeout=8)
        if res.ok:
            events = res.json()[:6]
            for e in events:
                created = e.get("created_at", "").replace("T", " ").replace("Z", "")
                st.write(f"- **{e.get('type')}** on {e.get('repo',{}).get('name','-')} — {created}")
        else:
            st.warning("Could not fetch events (rate limit or invalid username).")
    except Exception as ex:
        st.error("Error fetching GitHub events: " + str(ex))

st.header("Ask the portfolio (simple helper)")
q = st.text_input("Try: 'Tell me about AI Career Copilot' or 'Write outreach email'")

def generate_outreach(name, company):
    return (f"Hi {name},\n\n"
            "I’m [Your Name] — I build data + AI products that solve real problems. "
            "I’d love 10 minutes to explain how my work can help {company}. "
            "Are you available for a short call next week?\n\nBest,\n[Your Name]")

if q:
    ql = q.lower()
    found = False
    if os.path.exists(projects_path):
        for p in projects:
            if p['title'].lower() in ql:
                st.markdown(f"**About {p['title']}:**")
                st.write(p['summary'])
                st.caption("Try: 'Write outreach email' to get a template.")
                found = True
                break
    if "outreach" in ql or "email" in ql:
        st.markdown("**Outreach email (template)**")
        st.code(generate_outreach("Hiring Manager", "Acme Corp"))
        found = True
    if not found:
        st.info("Try asking about one of the project titles above or ask for an outreach email.")
