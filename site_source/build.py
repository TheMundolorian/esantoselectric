import json
from html import escape
from pathlib import Path

from content import AREAS, CATEGORIES, COMPANY, DOMAIN, EMAIL, FAQ, LOCATION, PHONE, PHONE_LINK, SERVICES, STEPS

ROOT = Path(__file__).resolve().parent.parent
ICONS = Path(__file__).with_name("icons.svg").read_text(encoding="utf-8")
NAV = (
    ("services/", "Services"), ("service-areas/", "Service areas"),
    ("about/", "About"), ("faq/", "FAQ"), ("contact/", "Contact"),
)
BUSINESS = {
    "@type": "Electrician", "@id": DOMAIN + "#business", "name": COMPANY, "url": DOMAIN,
    "telephone": "+1-603-851-1880", "email": EMAIL, "logo": DOMAIN + "assets/es-santos-logo.webp",
    "address": {"@type": "PostalAddress", "addressLocality": "Manchester", "addressRegion": "NH", "addressCountry": "US"},
    "areaServed": [{"@type": "AdministrativeArea", "name": name} for name in ("New Hampshire", "Massachusetts")],
}


def icon(name):
    return f'<svg class="icon" aria-hidden="true"><use href="#icon-{name}"/></svg>'


def link(prefix, path, label, attrs=""):
    return f'<a href="{prefix}{path}"{attrs}>{escape(label)}</a>'


def call(label, classes=""):
    return f'<a class="{classes}" href="{PHONE_LINK}">{escape(label)}</a>'


def contact_button(prefix, classes="button button-primary"):
    return link(prefix, "contact/", "Request a quote", f' class="{classes}"')


def button_row(prefix):
    return f'<div class="hero-actions">{call("Call " + PHONE, "button button-primary")}{contact_button(prefix, "button button-secondary")}</div>'


def breadcrumbs(prefix, parents, title):
    entries = [f'<li>{link(prefix, path, label)}</li>' for path, label in [("", "Home"), *parents]]
    entries.append(f'<li aria-current="page">{escape(title)}</li>')
    return '<nav class="breadcrumbs" aria-label="Breadcrumb"><ol role="list">' + "".join(entries) + '</ol></nav>'


def inner_hero(prefix, title, intro, parents=(), actions=True):
    return f"""
    <section class="inner-hero" aria-labelledby="page-title">
      <div class="wrap">
        {breadcrumbs(prefix, parents, title)}
        <h1 id="page-title">{escape(title)}</h1>
        <p>{escape(intro)}</p>
        {button_row(prefix) if actions else ""}
      </div>
    </section>"""


def card(prefix, path, name, summary, symbol):
    return f"""
        <article class="directory-card">
          {icon(symbol)}
          <h3>{link(prefix, path, name)}</h3>
          <p>{escape(summary)}</p>
        </article>"""


def service_cards(prefix, services):
    return "".join(card(prefix, f"services/{item['slug']}/", item["name"], item["summary"], item["icon"]) for item in services)


def area_cards(prefix):
    return "".join(card(prefix, f"service-areas/{item['slug']}/", item["name"], item["summary"], "building") for item in AREAS)


def section(title, content, css_class="", section_id=""):
    identifier = f' id="{section_id}"' if section_id else ""
    return f"""
    <section class="section {css_class}"{identifier}>
      <div class="wrap">
        <h2>{escape(title)}</h2>
        {content}
      </div>
    </section>"""


def grid(items):
    return f'<div class="directory-grid">{items}</div>'


def faq_list(questions):
    return '<div class="faq-list">' + "".join(
        f'<details><summary>{escape(question)}</summary><p>{escape(answer)}</p></details>'
        for question, answer in questions
    ) + '</div>'


def quote_band(prefix):
    return f"""
    <section id="contact" class="contact section" aria-labelledby="quote-title">
      <div class="wrap contact-layout">
        <div>
          <h2 id="quote-title">Tell us about your project</h2>
          <p>Share the property location and the work you need with Edgar Santos.</p>
        </div>
        {button_row(prefix)}
      </div>
    </section>"""


def company_bio():
    return f"""<div class="about-copy">
      <p>Master electrician Edgar Santos founded {COMPANY} in 2020 and runs the family-owned business from Manchester, New Hampshire.</p>
      <p>He works with homeowners, business owners, and contractors in New Hampshire and Massachusetts. His work includes wiring for new buildings, remodels, and interior lighting maintenance for New Hampshire homes and retail stores.</p>
    </div>"""


def layout(route, title, description, body, parents=(), entity=None):
    prefix = "../" * route.count("/") if route else "./"
    canonical = DOMAIN + route
    page_title = f"{title} | {COMPANY}"
    nav_items = "".join(
        link(prefix, path, label, ' aria-current="page"' if path == route else "")
        for path, label in NAV
    )
    footer_services = "".join(link(prefix, f"services/{key}/", value["name"]) for key, value in CATEGORIES.items())
    footer_areas = "".join(link(prefix, f"service-areas/{area['slug']}/", area["name"]) for area in AREAS)
    schema = [BUSINESS]
    if route:
        schema.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": index, "name": label, "item": DOMAIN + path}
                for index, (path, label) in enumerate([("", "Home"), *parents, (route, title)], 1)
            ],
        })
    if entity:
        schema.append(entity)
    json_ld = json.dumps({"@context": "https://schema.org", "@graph": schema}, ensure_ascii=False, indent=2).replace("<", "\\u003c")
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(page_title)}</title>
  <meta name="description" content="{escape(description)}">
  <meta name="theme-color" content="#101d2f">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" href="{prefix}assets/es-santos-icon.png" type="image/png" sizes="64x64">
  <link rel="stylesheet" href="{prefix}styles.css">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{COMPANY}">
  <meta property="og:title" content="{escape(page_title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{DOMAIN}assets/es-santos-logo.webp">
  <meta property="og:image:alt" content="{COMPANY} logo">
  <script type="application/ld+json">{json_ld}</script>
</head>
<body id="top">
{ICONS}
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{prefix}">
        <img src="{prefix}assets/es-santos-logo.webp" alt="" width="512" height="220">
        <span>{COMPANY}</span>
      </a>
      <nav class="site-nav" aria-label="Main navigation">{nav_items}</nav>
      <div class="header-actions">
        {call(PHONE, "header-phone")}
        {contact_button(prefix)}
      </div>
    </div>
  </header>
  <main id="main" tabindex="-1">
{body}
  </main>
  <footer class="site-footer">
    <div class="wrap footer-inner">
      <div>
        <p class="footer-name">{COMPANY}</p>
        <p>{LOCATION}</p>
        {call(PHONE, "text-link")}
      </div>
      <div class="footer-links">
        {link(prefix, "services/", "All services")}{footer_services}
      </div>
      <div class="footer-links">
        {link(prefix, "service-areas/", "All service areas")}{footer_areas}
      </div>
      <div class="footer-links">
        {link(prefix, "resources/", "Resources")}
        {link(prefix, "privacy/", "Privacy")}
        {link(prefix, "accessibility/", "Accessibility")}
      </div>
    </div>
  </footer>
  <div class="mobile-contact" aria-label="Contact options">
    {call("Call " + PHONE, "button button-secondary")}
    {contact_button(prefix)}
  </div>
</body>
</html>
"""


def home():
    prefix = "./"
    featured = {"new-home-wiring", "commercial-construction-wiring", "remodel-wiring",
                "electrical-service-upgrades", "electrical-troubleshooting", "lighting-installation"}
    services = service_cards(prefix, [item for item in SERVICES if item["slug"] in featured])
    steps = "".join(f"<li><h3>{escape(label)}</h3><p>{escape(text)}</p></li>" for label, text in STEPS)
    return f"""
    <section class="hero" aria-labelledby="hero-title">
      <div class="wrap home-hero-layout">
        <div class="hero-copy">
          <p class="hero-location">Serving New Hampshire and Massachusetts</p>
          <h1 id="hero-title">Licensed electrician <span>in Manchester, NH</span></h1>
          <p class="hero-description">Electrical work for homes and businesses, from new wiring and remodels to service upgrades and troubleshooting.</p>
          {button_row(prefix)}
        </div>
        <aside class="hero-directory" aria-labelledby="hero-directory-title">
          <h2 id="hero-directory-title">What are you working on?</h2>
          <ul role="list">
            <li>{link(prefix, "services/residential/", "A home project")}</li>
            <li>{link(prefix, "services/commercial/", "A commercial project")}</li>
            <li>{link(prefix, "service-areas/", "Check your service area")}</li>
          </ul>
        </aside>
      </div>
    </section>
    <div class="credentials">
      <div class="wrap credentials-inner">
        <p class="credential"><strong>Edgar Santos</strong><span>Master electrician</span></p>
        <p class="credential">{icon("shield")} <span>Licensed in New Hampshire and Massachusetts</span></p>
        <p class="credential"><strong>Family-owned</strong><span>Established in 2020</span></p>
      </div>
    </div>
    {section("Electrical services", grid(services) + link(prefix, "services/", "View all electrical services", ' class="text-link"'), section_id="services")}
    {section("Care in the details", '<p class="section-summary">Edgar handles residential and commercial work as a master electrician licensed in both states. He can discuss the layout, equipment, and access your project will need before you schedule the work.</p>', "tinted", "approach")}
    {section("How to get started", f'<ol class="steps">{steps}</ol>')}
    {section("Service areas", grid(area_cards(prefix)) + link(prefix, "service-areas/", "View service areas", ' class="text-link"'), "tinted")}
    {section("Meet Edgar Santos", company_bio() + link(prefix, "about/", "About E. Santos Electric Services", ' class="text-link"'), section_id="about")}
    {section("Common questions", faq_list(FAQ[:3]) + link(prefix, "faq/", "View all frequently asked questions", ' class="text-link"'), "tinted")}
    {quote_band(prefix)}"""


def services_hub(prefix):
    categories = "".join(
        card(prefix, f"services/{slug}/", item["name"], item["summary"], item["icon"])
        for slug, item in CATEGORIES.items()
    )
    return (
        inner_hero(prefix, "Electrical services", "Residential and commercial electrical work in New Hampshire and Massachusetts.")
        + section("Explore by property type", grid(categories))
        + section("Find a service", grid(service_cards(prefix, SERVICES)), "tinted")
        + quote_band(prefix)
    )


def service_detail(prefix, item, parents):
    title = item["name"]
    related = [service for service in SERVICES if service != item and set(service["groups"]) & set(item["groups"])][:3]
    facts = f"""<div class="detail-columns">
      <div><h3>What to share</h3><p>{escape(item["scope"])}</p></div>
      <div><h3>What affects the quote</h3><p>{escape(item["cost"])}</p></div>
    </div>"""
    return (
        inner_hero(prefix, f"{title} in Manchester, NH", item["intro"], parents)
        + section("Discuss your project", facts)
        + section("Common question", faq_list([(item["question"], item["answer"])]), "tinted")
        + section("Related electrical services", grid(service_cards(prefix, related)))
        + quote_band(prefix)
    )


def area_detail(prefix, item, parents):
    featured = SERVICES[:3] if item["slug"] == "massachusetts" else (SERVICES[0], SERVICES[3], SERVICES[5])
    other_areas = "".join(
        card(prefix, f"service-areas/{area['slug']}/", area["name"], area["summary"], "building")
        for area in AREAS if area != item
    )
    return (
        inner_hero(prefix, f"Electrician in {item['name']}", item["intro"], parents)
        + section("Electrical services", grid(service_cards(prefix, featured)))
        + section("More service areas", grid(other_areas), "tinted")
        + quote_band(prefix)
    )


def contact_page(prefix):
    phone = call(PHONE, "text-link")
    return inner_hero(prefix, "Contact and request a quote", f"Contact Edgar Santos about electrical work in New Hampshire or Massachusetts.", actions=False) + f"""
    <section class="section" aria-labelledby="contact-title">
      <div class="wrap detail-columns">
        <div>
          <h2 id="contact-title">Talk to Edgar</h2>
          <address class="quote-details">
            <p>{icon("phone")}{phone}</p>
            <p>{icon("mail")}<a class="text-link" href="mailto:{EMAIL}">{EMAIL}</a></p>
            <p>Based in {LOCATION}</p>
          </address>
        </div>
        <div>
          <h2>Request a quote</h2>
          <p>To request a free estimate, share your town, the type of property, and a short description of the work. Include plans, equipment information, or timing if you have them.</p>
          <a class="button button-primary" href="mailto:{EMAIL}?subject=Electrical%20quote%20request">Email for a quote</a>
        </div>
      </div>
    </section>"""


def resources(prefix):
    return (
        inner_hero(prefix, "Electrical project resources", "Prepare for a conversation about electrical work at your home or business.", actions=False)
        + section("Planning your project", """
        <div class="detail-columns">
          <div>
            <h3>Requesting an electrical quote</h3>
            <p>Start with the project town, property type, and what needs to change. Include when you hope to start and whether another contractor is involved. For a repair, explain when you first noticed the problem and which parts of the property it affects.</p>
          </div>
          <div>
            <h3>Planning electrical work for a remodel</h3>
            <p>Share the existing and proposed layouts. Mark where you expect to use lighting, outlets, or equipment. Let Edgar know if walls or ceilings will be open and when other work is scheduled.</p>
          </div>
        </div>""")
        + section("Common questions", faq_list(FAQ), "tinted")
        + quote_band(prefix)
    )


def write_page(route, title, description, body, parents=(), entity=None):
    target = ROOT / route / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    html = layout(route, title, description, body, parents, entity)
    cleaned = "\n".join(line.rstrip() for line in html.splitlines()) + "\n"
    target.write_text(cleaned, encoding="utf-8", newline="\n")
    return route


def build():
    routes = [
        write_page("", "Licensed electrician in Manchester, NH", "Residential and commercial electrical work from a Manchester master electrician serving New Hampshire and Massachusetts. Call 603-851-1880 to discuss your project.", home()),
        write_page("services/", "Electrical services", "Browse residential and commercial electrical services in New Hampshire and Massachusetts.", services_hub("../")),
        write_page("service-areas/", "Electrical service areas", "E. Santos Electric Services is based in Manchester, NH and serves New Hampshire and Massachusetts.", inner_hero("../", "Service areas", "Based in Manchester, New Hampshire. Serving homes and businesses in New Hampshire and Massachusetts.") + section("Where we work", grid(area_cards("../"))) + quote_band("../")),
        write_page("about/", "About Edgar Santos", "Meet Edgar Santos, founder of E. Santos Electric Services and a master electrician licensed in New Hampshire and Massachusetts.", inner_hero("../", "Meet Edgar Santos", "Master electrician and founder of E. Santos Electric Services.") + section("A family-owned electrical business", company_bio()) + quote_band("../")),
        write_page("faq/", "Electrical services FAQ", "Answers to common questions about service areas, electrical work, lighting maintenance, and asking for a quote.", inner_hero("../", "Frequently asked questions", "Find answers about the work, service area, and how to discuss a quote.", actions=False) + section("Electrical services and quotes", faq_list(FAQ)) + quote_band("../")),
        write_page("contact/", "Contact and request a quote", "Call or email Edgar Santos to discuss an electrical project in New Hampshire or Massachusetts.", contact_page("../")),
        write_page("resources/", "Electrical project resources", "What to share when requesting an electrical quote and how to prepare for a remodel.", resources("../")),
        write_page("privacy/", "Privacy", "How to contact E. Santos Electric Services about privacy and project inquiries.", inner_hero("../", "Privacy", "Contact the business with any questions about information you share about your project.", actions=False) + section("Project inquiries", f'<p>If you call or email us, we use the information you share to respond and discuss your request. For privacy questions, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>')),
        write_page("accessibility/", "Accessibility", "Contact E. Santos Electric Services for assistance using this website.", inner_hero("../", "Accessibility", "If you have trouble reading a page or using a link, contact us so we can help.", actions=False) + section("Get help with the site", f'<p>Call <a href="{PHONE_LINK}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>. Tell us which page you were using and what would make it easier to access.</p>')),
    ]
    service_parents = (("services/", "Electrical services"),)
    area_parents = (("service-areas/", "Service areas"),)
    for category, item in CATEGORIES.items():
        matches = [service for service in SERVICES if category in service["groups"]]
        body = inner_hero("../../", item["name"], item["intro"], service_parents)
        body += section("Services for your property", grid(service_cards("../../", matches))) + quote_band("../../")
        routes.append(write_page(f"services/{category}/", item["name"], item["summary"], body, service_parents))
    for item in SERVICES:
        route = f"services/{item['slug']}/"
        coverage = ([{"@type": "AdministrativeArea", "name": item["area"]}]
                    if "area" in item else BUSINESS["areaServed"])
        entity = {
            "@type": "Service", "name": item["name"], "description": item["summary"], "url": DOMAIN + route,
            "provider": {"@id": DOMAIN + "#business"}, "areaServed": coverage,
        }
        routes.append(write_page(route, item["name"], item["summary"], service_detail("../../", item, service_parents), service_parents, entity))
    for item in AREAS:
        route = f"service-areas/{item['slug']}/"
        name = f"Electrician in {item['name']}"
        routes.append(write_page(route, name, item["summary"], area_detail("../../", item, area_parents), area_parents))
    entries = "\n".join(f"  <url><loc>{DOMAIN}{route}</loc></url>" for route in routes)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}\n</urlset>\n', encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}sitemap.xml\n", encoding="utf-8")
    print(f"Built {len(routes)} pages.")


if __name__ == "__main__":
    build()
