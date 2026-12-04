import re
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

import content as C

# Clicking "Run" in VS Code runs `python app.py`, which can't show a Streamlit site.
# If that happens, relaunch this file the right way: `streamlit run app.py`.
if __name__ == "__main__":
    from streamlit import runtime
    if not runtime.exists():
        import sys
        from streamlit.web import cli as stcli
        sys.argv = ["streamlit", "run", __file__, "--server.port", "8600"]
        sys.exit(stcli.main())

ROOT = Path(__file__).parent

st.set_page_config(page_title=f"{C.NAME} · Portfolio", page_icon="⚾", layout="wide")


# ---------------------------------------------------------------- helpers
def asset(path: str):
    """Return the full path if the asset exists, else None."""
    if not path:
        return None
    p = ROOT / path
    return p if p.exists() else None


def md(text: str) -> str:
    """Tiny markdown → HTML for text placed inside custom HTML blocks."""
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"\*(.+?)\*", r"<i>\1</i>", text)


def caption(text):
    st.markdown(f'<p class="cap">{text}</p>', unsafe_allow_html=True)


def chips(items):
    return "".join(f'<span class="chip">{i}</span>' for i in items)


# Warm Studio palette. INK is reserved for text and outlines only.
GREEN, GOLD, CREAM, INK, WHITE = "#7A6255", "#C8B5A6", "#F4ECE3", "#2A211C", "#FFFFFF"  # taupe, beige, cream, ink, white

st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,800&family=Inter:wght@400;500;600&display=swap');
html, body, [class*="css"], .stMarkdown p, .stMarkdown li {{ font-family: 'Inter', sans-serif; }}
.stMarkdown p {{ font-size: 1.02rem; line-height: 1.7; }}
h1, h2, h3, .serif {{ font-family: 'Fraunces', serif !important; letter-spacing: -0.01em; }}
.block-container {{ padding-top: 2rem; max-width: 1150px; }}
#MainMenu, footer {{ visibility: hidden; }}
/* all text in Studio Ink */
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p,
.stTabs [data-baseweb="tab"], .stTabs [data-baseweb="tab"] p {{ color: {INK} !important; }}
.stTabs [data-baseweb="tab-highlight"] {{ background-color: {GREEN}; }}
.stButton button, .stLinkButton a, .stDownloadButton button {{ background: {GOLD} !important; color: {INK} !important;
        border: 1.5px solid {INK} !important; }}
.stButton button p, .stLinkButton a p, .stDownloadButton button p {{ color: {INK} !important; font-weight: 600; }}
.stButton button:hover, .stLinkButton a:hover, .stDownloadButton button:hover {{ background: {CREAM} !important; }}

[role="tablist"] {{ border-bottom: 1.5px solid {INK}; }}
.stTabs [data-baseweb="tab-list"] {{ gap: .25rem; border-bottom: 1.5px solid {INK}; }}
.stTabs [data-baseweb="tab"] {{ font-weight: 600; font-size: 1rem; padding: .6rem 1rem; }}

.hero {{ background: {WHITE}; color: {INK}; border: 1.5px solid {INK}; border-radius: 22px; padding: 2.6rem 2.6rem 2.2rem;
        position: relative; overflow: hidden; }}
.hero:after {{ content: ""; position: absolute; right: -60px; top: -60px; width: 260px; height: 260px;
        border-radius: 50%; border: 26px solid {GOLD}; }}
.hero .eyebrow {{ color: {INK}; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; font-size: .8rem; }}
.hero h1 {{ color: {INK}; font-size: 3.1rem; margin: .3rem 0 .4rem; line-height: 1.05; }}
.hero .title {{ font-size: 1.15rem; font-weight: 600; }}
.hero .tag {{ max-width: 640px; margin-top: .6rem; font-size: 1.05rem; }}
.hero > * {{ position: relative; z-index: 1; }}
.hero a {{ white-space: nowrap; display: inline-block; margin-bottom: .4rem;  color: {INK}; border-bottom: 1.5px solid {GREEN}; font-weight: 600; text-decoration: none; margin-right: 1.2rem; }}

.monogram {{ width: 170px; height: 170px; border-radius: 50%; background: {GOLD}; color: {INK}; border: 1.5px solid {INK};
        display: flex; align-items: center; justify-content: center; font-family: 'Fraunces', serif;
        font-size: 3.6rem; font-weight: 800; margin: 0 auto; }}

.section-label {{ color: {INK}; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; font-size: .78rem; margin-top: 2.4rem; }}
.facts {{ background: {WHITE}; border: 1.5px solid {INK}; border-radius: 16px; padding: 1.2rem 1.3rem; }}
.facts div {{ padding: .45rem 0; border-bottom: 1px dashed {GOLD}; font-size: .93rem; }}
.facts div:last-child {{ border-bottom: none; }}
.facts b {{ display: block; color: {INK}; font-size: .72rem; letter-spacing: .1em; text-transform: uppercase; }}

.why {{ background: {WHITE}; color: {INK}; border: 1.5px solid {INK}; border-radius: 22px; padding: 2.4rem 2.6rem; margin-top: 1rem; }}
.why h2 {{ color: {INK}; font-size: 2.1rem; margin: 0 0 1rem; line-height: 1.15; }}
.why p {{ font-size: 1.07rem; line-height: 1.75; }}

.example {{ background: {CREAM}; border-left: 5px solid {GOLD}; border-radius: 12px;
        padding: 1rem 1.3rem; margin-top: 1.4rem; }}
.example .label, .story .label {{ color: {INK}; font-weight: 700; font-size: .78rem; letter-spacing: .1em; text-transform: uppercase; }}
.example p {{ margin: .3rem 0 .6rem; }}
.example a {{ color: {INK}; border-bottom: 1.5px solid {GREEN}; font-weight: 600; text-decoration: none; margin-right: 1rem; }}
.example .more {{ font-size: .9rem; }}
.story {{ margin-top: .8rem; }}
.story .label {{ color: {INK}; display: block; margin-top: .8rem; }}
.story p {{ margin: .2rem 0 0; font-size: .97rem; line-height: 1.65; }}
.case {{ border: 2px solid {GREEN}; border-radius: 22px; padding: 2rem 2.2rem; background: white; }}
.case .pill {{ display:inline-block; background:{GOLD}; color:{INK}; font-weight:700; font-size:.75rem;
        padding:.2rem .7rem; border-radius:999px; letter-spacing:.08em; text-transform:uppercase; }}
.case h3 {{ font-size: 1.8rem; margin: .5rem 0 1rem; }}
.case h4 {{ color: {INK}; font-size: .8rem; letter-spacing: .12em; text-transform: uppercase; margin: 1.1rem 0 .3rem; font-family: 'Inter', sans-serif !important; }}
.case p {{ line-height: 1.7; margin: 0; }}
.cost {{ margin-top: 1.2rem; font-family: 'Fraunces', serif; font-size: 1.35rem; color: {INK}; }}

.card {{ background: {WHITE}; border: 1.5px solid {INK}; border-radius: 16px; padding: 1.3rem 1.4rem; height: 100%; }}
.card h4 {{ margin: 0 0 .2rem; font-size: 1.15rem; }}
.card .sub {{ color: {INK}; font-size: .88rem; margin-bottom: .6rem; }}
.card p {{ font-size: .95rem; line-height: 1.6; margin: .3rem 0 .7rem; }}
.card a {{ color: {INK}; border-bottom: 1.5px solid {GREEN}; font-weight: 600; text-decoration: none; }}
.idea {{ border-left: 5px solid {GOLD}; }}
.idea .label {{ color: {INK}; font-weight: 700; font-size: .78rem; letter-spacing: .08em; text-transform: uppercase; }}
.chip {{ display: inline-block; background: {CREAM}; color: {INK}; border: 1px solid {GOLD}; border-radius: 999px; padding: .15rem .65rem;
        font-size: .78rem; font-weight: 600; margin: 0 .35rem .35rem 0; }}

.role {{ border-left: 3px solid {GREEN}; padding: .1rem 0 .2rem 1.1rem; margin-bottom: 1.4rem; }}
.role h4 {{ margin: 0; font-size: 1.15rem; }}
.role .meta {{ color: {INK}; font-size: .9rem; }}
.role .note {{ color: {INK}; font-size: .85rem; font-style: italic; }}
.role ul {{ margin: .5rem 0 0; }} .role li {{ font-size: .95rem; line-height: 1.55; margin-bottom: .25rem; }}

.cta {{ background: {WHITE}; border: 1.5px solid {INK}; border-radius: 22px; padding: 2rem 2.4rem; color: {INK}; margin-top: 1rem; }}
.cta h2 {{ margin: 0 0 .4rem; }}
.cta a {{ color: {INK}; font-weight: 700; }}
.cap {{ color: {INK} !important; font-size: .92rem; margin: .2rem 0 .6rem; }}
[data-testid="stTab"], [data-testid="stTab"] * {{ color: {INK} !important; }}
/* Resume tab: whole page in Clean White */
.stApp:has([data-testid="stTab"][data-key="2"][aria-selected="true"]),
.stApp:has([data-testid="stTab"][data-key="2"][aria-selected="true"]) header[data-testid="stHeader"] {{ background: {WHITE}; }}
[data-testid="stImage"] img {{ border: 1.5px solid {INK}; border-radius: 12px; }}
.media-text {{ text-align: center; max-width: 760px; margin: 0 auto 1rem; }}
.media-text .sub, .media-side .sub {{ color: {INK}; font-size: .9rem; margin-bottom: .4rem; }}
.media-text p, .media-side p {{ font-size: 1rem; line-height: 1.65; }}
.text-link, .text-link:visited {{ color: {INK} !important; font-weight: 600; text-decoration: none; border-bottom: 1.5px solid {GREEN}; }}
.pair-label {{ font-family: 'Fraunces', serif; font-weight: 600; font-size: 1.2rem; text-align: center; margin: 1.4rem 0 .6rem; }}
.media-text.story .label {{ display: block; margin-top: .9rem; }}
@media (max-width: 640px) {{
  .hero {{ padding: 1.8rem 1.5rem 1.6rem; }}
  .hero:after {{ width: 120px; height: 120px; border-width: 16px; right: -55px; top: -55px; }}
  .hero h1 {{ font-size: 2.3rem; }}
  .why, .cta {{ padding: 1.6rem 1.4rem; }}
}}
.footer {{ text-align: center; color: {INK}; font-size: .85rem; margin: 3rem 0 1rem; }}
</style>
""",
    unsafe_allow_html=True,
)


def contact_links(sep=""):
    links = [f'<a href="mailto:{C.EMAIL}">{C.EMAIL}</a>']
    if C.LINKEDIN:
        links.append(f'<a href="{C.LINKEDIN}" target="_blank">LinkedIn</a>')
    if C.GITHUB:
        links.append(f'<a href="{C.GITHUB}" target="_blank">GitHub</a>')
    return sep.join(links)


def render_card(item, cls="card"):
    imgs = [asset(f"assets/portfolio/{item['_folder']}/{i}") for i in item.get("images", [])]
    imgs = [i for i in imgs if i]
    with st.container():
        if imgs:
            st.image(str(imgs[0]), width="stretch")
        link = f'<a href="{item["link"]}" target="_blank">View project →</a>' if item.get("link") else ""
        st.markdown(
            f"""<div class="{cls}"><h4 class="serif">{item['title']}</h4>
            <div class="sub">{item['subtitle']}</div><p>{md(item['description'])}</p>
            {chips(item.get('tags', []))}<div style="margin-top:.4rem">{link}</div></div>""",
            unsafe_allow_html=True,
        )
        if len(imgs) > 1:
            with st.expander(f"More images ({len(imgs) - 1})"):
                for i in imgs[1:]:
                    st.image(str(i), width="stretch")


def render_site(site):
    st.markdown(f'<h3 class="serif" style="margin-top:0; text-align:center">{site["name"]}</h3>',
                unsafe_allow_html=True)
    info, preview = st.columns([1, 1.6], gap="large", vertical_alignment="center")
    with info:
        st.markdown(site["description"])
        if site.get("story"):
            story = "".join(f'<span class="label">{h}</span><p>{md(t)}</p>' for h, t in site["story"])
            st.markdown(f'<div class="story">{story}</div>', unsafe_allow_html=True)
        st.markdown(chips(site["stack"]), unsafe_allow_html=True)
        st.write("")
        st.link_button("Open site →", site["url"], type="primary")
    with preview:
        shot = asset(site.get("screenshot"))
        if shot:
            st.image(str(shot), width="stretch")
            for extra in site.get("screenshots", []):
                if asset(extra):
                    st.image(str(asset(extra)), width="stretch")
        else:
            url = site["url"] if "embed=true" in site["url"] else site["url"].rstrip("/") + "/?embed=true"
            components.iframe(url, height=560 if site.get("story") else 460, scrolling=True)
            caption("Live preview. If the app is asleep, open it to wake it up.")
    st.markdown("---")


@st.cache_data(show_spinner=False)
def matched_pair(path_a, path_b, top_share=0.6):
    """Crop the taller image of a pair so both share the same shape and display at the same size.
    Extra height is trimmed mostly from the top (sky) and a little from the bottom."""
    from PIL import Image
    a, b = Image.open(path_a).convert("RGB"), Image.open(path_b).convert("RGB")
    ratio = max(a.width / a.height, b.width / b.height)
    out = []
    for im in (a, b):
        new_h = round(im.width / ratio)
        extra = im.height - new_h
        top = round(extra * top_share)
        out.append(im.crop((0, top, im.width, top + new_h)) if extra > 0 else im)
    return out


def render_media(item):
    folder = item["folder"]
    imgs = [asset(f"assets/portfolio/{folder}/{i}") for i in item["images"]]
    imgs = [i for i in imgs if i]
    link = (f'<a class="text-link" href="{item["link"][1]}" target="_blank">{item["link"][0]} →</a>'
            if item.get("link") else "")
    text = (f'<div class="sub">{item["subtitle"]}</div><p>{md(item["description"])}</p>'
            f'{chips(item.get("tags", []))}<div style="margin-top:.6rem">{link}</div>')
    st.markdown(f'<h3 class="serif" style="margin-top:0; text-align:center">{item["title"]}</h3>',
                unsafe_allow_html=True)
    if item.get("layout") == "pairs":
        story = "".join(f'<span class="label">{h}</span><p>{md(t)}</p>' for h, t in item.get("story", []))
        st.markdown(f'<div class="media-text story"><div class="sub">{item["subtitle"]}</div>{story}'
                    f'<div style="margin-top:.8rem">{chips(item.get("tags", []))}</div></div>',
                    unsafe_allow_html=True)
        for label, before, after in item["pairs"]:
            st.markdown(f'<div class="pair-label">{label}</div>', unsafe_allow_html=True)
            paths = [asset(f"assets/portfolio/{folder}/{n}") for n in (before, after)]
            if not all(paths):
                continue
            imgs = matched_pair(str(paths[0]), str(paths[1]))
            left, right = st.columns(2, gap="medium")
            for col, img, tag in [(left, imgs[0], "Before"), (right, imgs[1], "Rendering")]:
                with col:
                    st.image(img, width="stretch")
                    caption(tag)
    elif item.get("layout") == "row":
        st.markdown(f'<div class="media-text">{text}</div>', unsafe_allow_html=True)
        slots = max(6, len(imgs))                  # same size for every story frame
        pad = (slots - len(imgs)) / 2
        widths = ([pad] if pad else []) + [1] * len(imgs) + ([pad] if pad else [])
        cols = st.columns(widths, gap="small")
        for col, img in zip(cols[1:] if pad else cols, imgs):
            with col:
                st.image(str(img), width="stretch")
    else:
        info, pic = st.columns([1.6, 1], gap="large", vertical_alignment="center")
        with info:
            st.markdown(f'<div class="media-side">{text}</div>', unsafe_allow_html=True)
        with pic:
            for img in imgs:
                st.image(str(img), width="stretch")
    st.markdown("---")


def grid(items, folder, cols=2):
    for i in range(0, len(items), cols):
        row = st.columns(cols, gap="medium")
        for col, item in zip(row, items[i:i + cols]):
            with col:
                render_card({**item, "_folder": folder})
        st.write("")


# ---------------------------------------------------------------- tabs
home, portfolio, resume = st.tabs(["Home", "Portfolio", "Resume"])

# ===== HOME =====
with home:
    st.markdown(
        f"""<div class="hero"><div class="eyebrow">{C.LOCATION}</div>
        <h1>Hi, I'm {C.NAME.split()[0]}.</h1>
        <div class="title">{C.TITLE}</div><div class="tag">{C.TAGLINE}</div>
        <div style="margin-top:1.3rem">{contact_links()}</div></div>""",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-label">About me</div>', unsafe_allow_html=True)
    left, right = st.columns([2.1, 1], gap="large")
    with left:
        for para in C.ABOUT:
            st.markdown(para)
    with right:
        photo = asset(C.HEADSHOT)
        if photo:
            st.image(str(photo), width="stretch")
        else:
            initials = "".join(w[0] for w in C.NAME.split())
            st.markdown(f'<div class="monogram">{initials}</div>', unsafe_allow_html=True)
        st.write("")
        facts = "".join(f"<div><b>{k}</b>{v}</div>" for k, v in C.QUICK_FACTS)
        st.markdown(f'<div class="facts">{facts}</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label">My why</div>', unsafe_allow_html=True)
    why = "".join(f"<p>{md(p)}</p>" for p in C.WHY)
    ex = C.WHY_EXAMPLE
    example = (f'<div class="example"><div class="label">{ex["label"]}</div><p>{md(ex["text"])}</p>'
               f'<a href="{ex["url"]}" target="_blank">Try the Flavor Finder →</a>'
               f'<span class="more">{ex["more"]}</span></div>')
    st.markdown(f'<div class="why"><h2>{C.WHY_HEADLINE}</h2>{why}{example}</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label">What you\'ll find here</div>', unsafe_allow_html=True)
    cols = st.columns(len(C.SITE_OVERVIEW), gap="medium")
    for col, (tab, desc) in zip(cols, C.SITE_OVERVIEW):
        with col:
            st.markdown(f'<div class="card"><h4 class="serif">{tab}</h4><p>{desc}</p></div>',
                        unsafe_allow_html=True)
    caption("Use the tabs at the top of the page to explore.")

    st.markdown('<div class="section-label">Work with me</div>', unsafe_allow_html=True)
    services = "".join(f"<li><b>{t}.</b> {d}</li>" for t, d in C.SERVICES)
    st.markdown(
        f"""<div class="cta"><h2>{C.WORK_WITH_ME_HEADLINE}</h2>
        <p>{C.WORK_WITH_ME}</p><ul>{services}</ul>
        <p style="margin-top:1rem">{C.WORK_WITH_ME_CLOSE} <a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p></div>""",
        unsafe_allow_html=True,
    )

# ===== PORTFOLIO =====
with portfolio:
    st.markdown("## Portfolio")
    pro, personal = st.tabs(["Professional", "Personal"])
    for tab, folder, items in [(pro, "professional", C.PORTFOLIO_PROFESSIONAL),
                               (personal, "personal", C.PORTFOLIO_PERSONAL)]:
        with tab:
            st.write("")
            for site in C.WEBSITES:
                if site["folder"] == folder:
                    render_site(site)
            for item in C.PORTFOLIO_MEDIA:
                if item["folder"] == folder:
                    render_media(item)
            grid(items, folder)

# ===== RESUME =====
with resume:
    top_l, top_r = st.columns([3, 1])
    with top_l:
        st.markdown("## Resume")
        st.markdown(f"**{C.RESUME_HEADLINE}**")
        st.markdown(C.RESUME_SUMMARY)
    with top_r:
        st.write("")
        pdf = asset(C.RESUME_PDF)
        if pdf:
            st.download_button("⬇ Download PDF", pdf.read_bytes(), file_name=pdf.name,
                               mime="application/pdf", type="primary", width="stretch")

    exp_col, side_col = st.columns([2.2, 1], gap="large")
    with exp_col:
        st.markdown('<div class="section-label" style="margin-top:1rem">Experience</div>', unsafe_allow_html=True)
        for r in C.EXPERIENCE:
            note = f'<div class="note">{r["note"]}</div>' if r.get("note") else ""
            bullets = "".join(f"<li>{b}</li>" for b in r["bullets"])
            st.markdown(
                f"""<div class="role"><h4 class="serif">{r['role']}</h4>
                <div class="meta">{r['org']} · {r['dates']}</div>{note}<ul>{bullets}</ul></div>""",
                unsafe_allow_html=True,
            )
        if C.ADDITIONAL_EXPERIENCE:
            st.markdown('<div class="section-label">Additional experience</div>', unsafe_allow_html=True)
            for r in C.ADDITIONAL_EXPERIENCE:
                dates = f" · {r['dates']}" if r.get("dates") else ""
                st.markdown(
                    f"""<div class="role"><h4 class="serif">{r['role']}</h4>
                    <div class="meta">{r['org']}{dates}</div></div>""",
                    unsafe_allow_html=True,
                )
        if C.PROJECTS:
            st.markdown('<div class="section-label">Projects</div>', unsafe_allow_html=True)
            for name, stack in C.PROJECTS:
                st.markdown(f'<div class="role"><h4 class="serif">{name}</h4><div class="meta">{stack}</div></div>',
                            unsafe_allow_html=True)
            caption("See the full write-ups in my Portfolio.")
    with side_col:
        st.markdown('<div class="section-label" style="margin-top:1rem">Skills</div>', unsafe_allow_html=True)
        for group, items in C.SKILLS.items():
            st.markdown(f"**{group}**")
            st.markdown(chips(items), unsafe_allow_html=True)
        st.markdown('<div class="section-label">Education</div>', unsafe_allow_html=True)
        st.markdown("**B.S. Business Administration, Marketing**  \nUniversity of Nevada, Las Vegas")
        st.markdown('<div class="section-label">Certifications</div>', unsafe_allow_html=True)
        for c in C.CERTIFICATIONS:
            st.markdown(f"- {c}")

st.markdown(
    f'<div class="footer">© {C.NAME} · {C.LOCATION} · Built with Python & Streamlit</div>',
    unsafe_allow_html=True,
)
