import json
from html import escape
from pathlib import Path
from urllib.parse import quote, urlencode

from content import COMPANY, DOMAIN, EMAIL, FAQ, LOCATION, PHONE, PHONE_LINK, PRIORITY_SERVICES, REDIRECTS, REGIONS, SERVICE_GROUPS

ROOT = Path(__file__).resolve().parent.parent
ICONS = Path(__file__).with_name("icons.svg").read_text(encoding="utf-8")
NAV = (
    ("services/", "Services"), ("service-areas/", "Service areas"),
    ("about/", "About"), ("contact/", "Contact"),
)
BUSINESS = {
    "@type": "Electrician", "@id": DOMAIN + "#business", "name": COMPANY, "url": DOMAIN,
    "telephone": "+1-603-851-1880", "email": EMAIL, "logo": DOMAIN + "assets/es-santos-logo.webp",
    "areaServed": [{"@type": "AdministrativeArea", "name": name} for name in REGIONS],
}


def icon(name):
    return f'<svg class="icon" aria-hidden="true"><use href="#icon-{name}"/></svg>'


def link(prefix, path, label, attrs=""):
    return f'<a href="{prefix}{path}"{attrs}>{escape(label)}</a>'


def call(label, classes=""):
    return f'<a class="{classes}" href="{PHONE_LINK}">{escape(label)}</a>'


def button_row(prefix):
    callback = link(prefix, "contact/#callback", "Request a callback", ' class="button button-secondary"')
    return f'<div class="hero-actions">{call("Call " + PHONE, "button button-primary")}{callback}</div>'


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


def section(title, content, css_class="", section_id=""):
    identifier = f' id="{section_id}"' if section_id else ""
    return f"""
    <section class="section {css_class}"{identifier}>
      <div class="wrap">
        <h2>{escape(title)}</h2>
        {content}
      </div>
    </section>"""


def disclosure_list(entries):
    return '<div class="faq-list">' + "".join(
        f'<details><summary>{escape(label)}</summary><p>{escape(description)}</p></details>'
        for label, description in entries
    ) + '</div>'


def contact_band(prefix):
    return f"""
    <section id="contact" class="contact section" aria-labelledby="contact-band-title">
      <div class="wrap contact-layout">
        <div>
          <h2 id="contact-band-title">Tell us about your project</h2>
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
    footer_services = "".join(
        link(prefix, f"services/#{key}", value[0]) for key, value in SERVICE_GROUPS.items()
    )
    callback_script = f'<script defer src="{prefix}assets/callback.js"></script>' if route == "contact/" else ""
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
  {callback_script}
</head>
<body id="top">
{ICONS}
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{prefix}">
        <img src="{prefix}assets/es-santos-logo.webp" alt="{COMPANY} home" width="512" height="220">
      </a>
      <nav class="site-nav" aria-label="Main navigation">{nav_items}</nav>
      {call("Call " + PHONE, "header-phone button button-primary")}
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
        {link(prefix, "service-areas/", "Service areas")}
        {link(prefix, "faq/", "Booking questions")}
        {link(prefix, "contact/#callback", "Request a callback")}
      </div>
      <div class="footer-links">
        {link(prefix, "resources/", "Resources")}
        {link(prefix, "privacy/", "Privacy")}
        {link(prefix, "accessibility/", "Accessibility")}
      </div>
    </div>
  </footer>
  <div class="mobile-contact">
    {call("Call " + PHONE, "button button-primary")}
  </div>
</body>
</html>
"""


def home():
    prefix = "./"
    service_descriptions = (
        (item["name"], f'{item["summary"]} {item["scope"]}') for item in PRIORITY_SERVICES
    )
    return f"""
    <section class="hero" aria-labelledby="hero-title">
      <div class="wrap home-hero-layout">
        <div class="hero-copy">
          <p class="hero-location">Serving New Hampshire and Massachusetts</p>
          <h1 id="hero-title">Electrician <span>in Manchester, NH</span></h1>
          <p class="hero-description">E. Santos Electric Services handles electrical repairs, panel upgrades, and installations for homes and businesses.</p>
          {button_row(prefix)}
        </div>
        <img class="hero-photo" src="{prefix}assets/electrical-testing.webp"
             alt="Gloved hands using a clamp meter on electrical equipment"
             width="488" height="422" fetchpriority="high">
      </div>
    </section>
    <aside id="about" class="credentials-band" aria-labelledby="hero-credentials-title">
      <div class="wrap hero-credentials">
        <div class="credentials-owner">
          {icon("shield")}
          <div>
            <h2 id="hero-credentials-title">Edgar Santos</h2>
            <p>Master electrician licensed in NH and MA</p>
          </div>
        </div>
        <p>Family-owned since 2020</p>
        {link(prefix, "about/", "About Edgar Santos", ' class="text-link"')}
      </div>
    </aside>
    <section class="section" id="services" aria-labelledby="home-services-title">
      <div class="wrap photo-split">
        <div>
          <h2 id="home-services-title">Electrical services</h2>
          {disclosure_list(service_descriptions)}
          {link(prefix, "services/", "See the full service list", ' class="text-link"')}
        </div>
        <img class="service-feature-photo" src="{prefix}assets/pendant-light.webp"
             alt="An illuminated bulb hanging above an open hand"
             width="634" height="507" loading="lazy" decoding="async">
      </div>
    </section>
    {section("What happens when you call", '<p class="section-summary">Tell Edgar your town or ZIP code and what you need done. He can discuss the scope and availability, and explain what he needs to prepare a free estimate. If you’re calling about a fault, describe when it started and what’s affected.</p>', "tinted", "approach")}
    {section("Service area", '<p class="section-summary">Based in Manchester, NH. Serving homes and businesses in New Hampshire and Massachusetts. Call with your town or ZIP code to check availability.</p>' + link(prefix, "service-areas/", "Check your service area", ' class="text-link"'))}
    {section("Booking questions", disclosure_list(FAQ[:3]) + link(prefix, "faq/", "View all booking questions", ' class="text-link"'), "tinted")}
    {contact_band(prefix)}"""


def services_hub(prefix):
    groups = []
    photos = {
        "repairs": f'<img class="service-group-photo" src="{prefix}assets/outlet-repair.webp" '
                   'alt="A technician working on a wall outlet" width="485" height="419" loading="lazy" decoding="async">',
        "commercial": f'<img class="service-group-photo retail-photo" src="{prefix}assets/retail-track-lighting.webp" '
                      'alt="Ceiling track lights in a retail space" width="1024" height="1024" loading="lazy" decoding="async">',
    }
    for key, (title, items) in SERVICE_GROUPS.items():
        entries = "".join(f"<li>{escape(item)}</li>" for item in items)
        groups.append(f"""
        <section class="service-group" id="{key}" aria-labelledby="{key}-title">
          <h2 id="{key}-title">{escape(title)}</h2>
          <ul role="list">{entries}</ul>
          {photos.get(key, "")}
        </section>""")
    return (
        inner_hero(prefix, "Electrical services", "Residential and commercial electrical work in New Hampshire and Massachusetts.", actions=False)
        + f'<div class="wrap section service-overview">{"".join(groups)}</div>'
        + contact_band(prefix)
    )


def service_detail(prefix, item, parents):
    title = item["name"]
    facts = f"""<div class="detail-columns">
      <div><h3>What to share</h3><p>{escape(item["scope"])}</p></div>
      <div><h3>What affects the quote</h3><p>{escape(item["cost"])}</p></div>
    </div>"""
    return (
        inner_hero(prefix, f"{title} in Manchester, NH", item["intro"], parents)
        + section("Discuss your project", facts)
        + section("Common question", disclosure_list([(item["question"], item["answer"])]), "tinted")
        + section("Other electrical services", '<p class="section-summary">See the full list of residential and commercial work.</p>' + link(prefix, "services/", "View all electrical services", ' class="text-link"'))
        + contact_band(prefix)
    )


def area_overview(prefix):
    return (
        inner_hero(prefix, "Service areas", "Based in Manchester, New Hampshire. Serving homes and businesses in New Hampshire and Massachusetts.")
        + section("Check availability at your location", '<p class="section-summary">Tell Edgar your town or ZIP code and the work you need. He can confirm availability at your address before you book.</p>' + link(prefix, "services/", "See the services we offer", ' class="text-link"'))
        + contact_band(prefix)
    )


def contact_page(prefix):
    phone = call(PHONE, "text-link")
    query = urlencode({
        "subject": "Electrical callback request",
        "body": "Name:\r\nCallback number:\r\nTown or ZIP code:\r\nJob description:",
    }, quote_via=quote)
    draft = escape(f"mailto:{EMAIL}?{query}")
    return inner_hero(prefix, "Contact Edgar Santos", "Call about electrical work in New Hampshire or Massachusetts, or email a request for a callback.", actions=False) + f"""
    <section class="section" aria-labelledby="contact-title">
      <div class="wrap detail-columns">
        <div>
          <h2 id="contact-title">Call Edgar</h2>
          <address class="quote-details">
            <p>{icon("phone")}{phone}</p>
            <p>{icon("mail")}<a class="text-link" href="mailto:{EMAIL}">{EMAIL}</a></p>
            <p>Based in {LOCATION}</p>
          </address>
          <p>Share your town or ZIP code and what you need done. Edgar can discuss availability and what he needs to prepare a free estimate.</p>
        </div>
        <div id="callback">
          <h2>Request a callback</h2>
          <p id="callback-instructions">Open a draft in your email app, then review and send it to request a callback.</p>
          <form class="callback-form" aria-describedby="callback-instructions" hidden>
            <div class="callback-fields">
              <label>Name <input name="name" autocomplete="name" maxlength="100" required></label>
              <label>Callback number <input type="tel" name="phone" autocomplete="tel" maxlength="40" required></label>
              <label>Town or ZIP code <input name="location" maxlength="100" required></label>
              <label>Job description <textarea name="job" rows="4" maxlength="800" required></textarea></label>
            </div>
            <button type="submit" class="button button-secondary">Open email draft</button>
            <p class="callback-status" role="status"></p>
          </form>
          <a class="text-link callback-email" href="{draft}">Open a blank callback email</a>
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
        + f"""
        <section class="section tinted" aria-labelledby="utility-title">
          <div class="wrap photo-split utility-section">
            <div>
              <h2 id="utility-title">Utility coordination</h2>
              <p class="section-summary">If your project changes the building’s electrical service, ask Edgar whether the utility needs to be involved and who will coordinate with them before you schedule the work.</p>
            </div>
            <img class="utility-photo" src="{prefix}assets/overhead-utility-lines.webp"
                 alt="A utility worker in a bucket lift among overhead lines"
                 width="490" height="738" loading="lazy" decoding="async">
          </div>
        </section>"""
        + section("Common questions", disclosure_list(FAQ))
        + contact_band(prefix)
    )


def write_page(route, title, description, body, parents=(), entity=None):
    target = ROOT / route / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    html = layout(route, title, description, body, parents, entity)
    cleaned = "\n".join(line.rstrip() for line in html.splitlines()) + "\n"
    target.write_text(cleaned, encoding="utf-8", newline="\n")
    return route


def write_redirect(route, destination):
    relative = "../" * route.count("/") + destination
    canonical = DOMAIN + destination.split("#", 1)[0]
    target = ROOT / route / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="refresh" content="0; url={relative}">
  <link rel="canonical" href="{canonical}">
  <title>Page moved | {COMPANY}</title>
</head>
<body>
  <main><p>This page has moved. <a href="{relative}">Open the updated page</a>.</p></main>
</body>
</html>
""", encoding="utf-8", newline="\n")


def build():
    routes = [
        write_page("", "Licensed electrician in Manchester, NH", "Residential and commercial electrical work from a Manchester master electrician serving New Hampshire and Massachusetts. Call 603-851-1880 to discuss your project.", home()),
        write_page("services/", "Electrical services", "Browse residential and commercial electrical services in New Hampshire and Massachusetts.", services_hub("../")),
        write_page("service-areas/", "Electrical service areas", "E. Santos Electric Services is based in Manchester, NH and serves New Hampshire and Massachusetts.", area_overview("../")),
        write_page("about/", "About Edgar Santos", "Meet Edgar Santos, founder of E. Santos Electric Services and a master electrician licensed in New Hampshire and Massachusetts.", inner_hero("../", "Meet Edgar Santos", "Master electrician and founder of E. Santos Electric Services.") + section("A family-owned electrical business", company_bio()) + contact_band("../")),
        write_page("faq/", "Booking questions", "Answers to common questions about estimates, scheduling, service areas, and electrical work.", inner_hero("../", "Booking questions", "Find answers about estimates, availability, and what to share before you book.", actions=False) + section("Before you book", disclosure_list(FAQ)) + contact_band("../")),
        write_page("contact/", "Contact and request a callback", "Call Edgar Santos or email a callback request for electrical work in New Hampshire or Massachusetts.", contact_page("../")),
        write_page("resources/", "Electrical project resources", "What to share when requesting an electrical quote and how to prepare for a remodel.", resources("../")),
        write_page("privacy/", "Privacy", "How to contact E. Santos Electric Services about privacy and project inquiries.", inner_hero("../", "Privacy", "Contact the business with any questions about information you share about your project.", actions=False) + section("Project inquiries", f'<p>The callback form prepares a draft in your email app. If you email or call us, we use the information you share to respond and discuss your request. For privacy questions, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>')),
        write_page("accessibility/", "Accessibility", "Contact E. Santos Electric Services for assistance using this website.", inner_hero("../", "Accessibility", "If you have trouble reading a page or using a link, contact us so we can help.", actions=False) + section("Get help with the site", f'<p>Call <a href="{PHONE_LINK}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>. Tell us which page you were using and what would make it easier to access.</p>')),
    ]
    service_parents = (("services/", "Electrical services"),)
    for item in PRIORITY_SERVICES:
        route = f"services/{item['slug']}/"
        entity = {
            "@type": "Service", "name": item["name"], "description": item["summary"], "url": DOMAIN + route,
            "provider": {"@id": DOMAIN + "#business"}, "areaServed": BUSINESS["areaServed"],
        }
        title = f"{item['name']} in {LOCATION}"
        routes.append(write_page(route, title, item["summary"], service_detail("../../", item, service_parents), service_parents, entity))
    for old, destination in REDIRECTS.items():
        write_redirect(old, destination)
    entries = "\n".join(f"  <url><loc>{DOMAIN}{route}</loc></url>" for route in routes)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}\n</urlset>\n', encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}sitemap.xml\n", encoding="utf-8")
    print(f"Built {len(routes)} pages and {len(REDIRECTS)} redirects.")


if __name__ == "__main__":
    build()
