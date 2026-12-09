COMPANY = "E. Santos Electric Services"
DOMAIN = "https://esantoselectric.net/"
PHONE = "603-851-1880"
PHONE_LINK = "tel:+16038511880"
EMAIL = "esantoselectric@gmail.com"
LOCATION = "Manchester, NH"
REGIONS = ("New Hampshire", "Massachusetts")
SERVICE_AREA_DESCRIPTION = "We’re based in Manchester, NH, and serve homes and businesses throughout New Hampshire and Massachusetts."

SERVICE_GROUPS = {
    "repairs": (
        "Repairs and troubleshooting",
        (
            "Home electrical troubleshooting",
            "Outlet, switch, and wiring repair",
            "Indoor lighting maintenance for homes",
            "Electrical inspections and code compliance",
        ),
    ),
    "upgrades": (
        "Upgrades and installations",
        (
            "Electrical service upgrades and panel replacements",
            "Wiring for new homes and basement remodels",
            "Lighting and ceiling fan installation",
            "Home EV charger installation",
            "Whole-home generators",
            "Hardwired smoke and carbon monoxide detectors",
            "Electrical surge protection",
        ),
    ),
    "commercial": (
        "Commercial electrical",
        (
            "Wiring for new commercial buildings",
            "Electrical work for office remodels",
            "Electrical service upgrades",
            "Interior lighting maintenance for New Hampshire retail stores",
        ),
    ),
}

PRIORITY_SERVICES = [
    {
        "slug": "electrical-troubleshooting",
        "name": "Home electrical troubleshooting",
        "summary": "Help finding the cause of electrical problems in your home.",
        "intro": "If lights or outlets aren’t working as expected, tell Edgar Santos what you’ve noticed. He provides residential electrical troubleshooting from Manchester, New Hampshire.",
        "scope": "Describe which rooms or devices are affected, when the problem started, and whether it happens consistently. Mention any recent changes to the space or equipment.",
        "cost": "The symptoms, affected areas, and access to equipment help determine the scope. Ask Edgar whether a diagnostic visit is needed and what it would cost.",
        "question": "What details help when I call about an electrical problem?",
        "answer": "Describe what you’ve noticed, when it happens, and where in the home it occurs. You can share those observations without opening electrical equipment.",
    },
    {
        "slug": "electrical-service-upgrades",
        "name": "Panel upgrades and replacement",
        "summary": "Panel replacements and electrical service upgrades for homes and commercial properties.",
        "intro": "If you’re planning a renovation or adding equipment, tell Edgar what’s changing. He can discuss your existing panel and whether an electrical service upgrade belongs in the project.",
        "scope": "Share the address, where your panel is located, and what you’re adding or changing. If you know your current service rating, include it.",
        "cost": "Ask how panel location, utility coordination, and permits apply to your project. Discuss any planned power interruption and who will coordinate the work before scheduling.",
        "question": "Do I need to know what size service I want?",
        "answer": "No. Explain what you’re adding or changing and share any equipment specifications available to you.",
    },
    {
        "slug": "ev-charger-installation",
        "name": "EV charger installation",
        "summary": "Electrical installation for home EV charging.",
        "intro": "Planning to charge an EV at home? Edgar Santos can discuss the charger, parking location, and electrical work needed for your setup.",
        "scope": "Share where you park, where the electrical panel is located, and which charger you’re considering. Include the manufacturer’s specifications if you’ve chosen one.",
        "cost": "The charger requirements, the distance from the panel, and the existing electrical service affect the installation. Ask Edgar what he needs to prepare your estimate.",
        "question": "What should I send if I already bought a charger?",
        "answer": "Include its model or installation specifications and a description of where it will be used.",
    },
    {
        "slug": "whole-home-generators",
        "name": "Whole-home generators",
        "summary": "Electrical work for whole-home standby generator installations.",
        "intro": "Contact Edgar Santos to discuss the electrical work for a standby generator at your home.",
        "scope": "Tell Edgar what you want to keep running during an outage and whether you’ve selected a generator. Share any equipment or site plans you already have.",
        "cost": "The property layout, equipment, existing service, and loads you want to support affect what the work involves. Ask what parts of the project an estimate would cover.",
        "question": "Can we discuss a generator before I buy one?",
        "answer": "Yes. Explain what you need to power during an outage so you can discuss the electrical work before selecting equipment.",
    },
]

# Preserve the older public URLs with a link to the relevant section.
REDIRECTS = {
    "services/residential/": "services/#upgrades",
    "services/commercial/": "services/#commercial",
    "services/new-home-wiring/": "services/#upgrades",
    "services/commercial-construction-wiring/": "services/#commercial",
    "services/remodel-wiring/": "services/#upgrades",
    "services/interior-lighting-maintenance/": "services/#repairs",
    "services/outlet-switch-wiring-repair/": "services/#repairs",
    "services/lighting-installation/": "services/#upgrades",
    "services/ceiling-fan-installation/": "services/#upgrades",
    "services/smoke-co-detectors/": "services/#upgrades",
    "services/surge-protection/": "services/#upgrades",
    "services/inspections-code-compliance/": "services/#repairs",
    "service-areas/manchester-nh/": "service-areas/",
    "service-areas/new-hampshire/": "service-areas/",
    "service-areas/massachusetts/": "service-areas/",
}

FAQ = [
    ("Are estimates free?", "Yes. Call or email Edgar with a description of the work to request a free estimate."),
    ("What should I share when I call?", "Have your town or ZIP code, the type of property, and a short description of the job ready. If you’re reporting a problem, say when it started and what’s affected."),
    ("What should I confirm before booking?", "Ask Edgar about availability, whether a diagnostic visit has a fee, and who will handle permits if the job needs them."),
    ("Where do you work?", SERVICE_AREA_DESCRIPTION),
    ("Do you work on homes and commercial buildings?", "Yes. Edgar handles residential and commercial work, including new construction wiring, remodels, and service upgrades."),
]
