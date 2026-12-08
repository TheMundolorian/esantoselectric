COMPANY = "E. Santos Electric Services"
DOMAIN = "https://esantoselectric.net/"
PHONE = "603-851-1880"
PHONE_LINK = "tel:+16038511880"
EMAIL = "esantoselectric@gmail.com"
LOCATION = "Manchester, NH"

# A path, description, and specific context for each confirmed service.
SERVICES = [
    {
        "slug": "new-home-wiring",
        "name": "New home wiring",
        "icon": "home",
        "groups": ("residential",),
        "summary": "Electrical wiring for new homes, planned around how you’ll use each room.",
        "intro": "Building a home near Manchester? Edgar Santos can discuss the electrical wiring your plans call for, including where you need power and lighting.",
        "scope": "Share your floor plan and the rooms or equipment you want to discuss. If you’re working with a general contractor, include their timeline so the electrical scope can be discussed before the work begins.",
        "cost": "The floor plan, equipment needs, and construction stage help define the scope.",
        "question": "When should I get in touch about new home wiring?",
        "answer": "Get in touch once you have a floor plan or a rough construction schedule. You can share preliminary plans when you first call or email.",
    },
    {
        "slug": "commercial-construction-wiring",
        "name": "Commercial construction wiring",
        "icon": "building",
        "groups": ("commercial",),
        "summary": "Electrical wiring for new commercial buildings and the equipment they need to support.",
        "intro": "E. Santos Electric Services provides wiring for new commercial buildings. Tell Edgar how the space will be used and which lighting, equipment, and electrical needs are already in the plans.",
        "scope": "Start with the building plans, tenant use, and target construction dates. Share any equipment specifications you already have so Edgar can discuss which parts of the project need electrical work.",
        "cost": "Building size, intended use, equipment requirements, and job-site access are useful details when discussing a quote.",
        "question": "What should I have ready for a commercial wiring quote?",
        "answer": "Send the address, floor plans if you have them, what the building will be used for, and the construction schedule.",
    },
    {
        "slug": "remodel-wiring",
        "name": "Electrical work for remodels",
        "icon": "renovate",
        "groups": ("residential", "commercial"),
        "summary": "Electrical work for finished basements and office remodels.",
        "intro": "Remodeling a basement or office changes where you need power and lighting. Edgar Santos can discuss the electrical work that fits the new layout.",
        "scope": "Share which areas are changing and what you plan to use them for. A before-and-after floor plan or a description of where walls, workstations, and lights will move helps define what needs to be wired.",
        "cost": "The existing wiring, access to walls and ceilings, and the changes planned for the space can all affect scope.",
        "question": "Can I ask about wiring before the remodel starts?",
        "answer": "Yes. Share the proposed layout and when your contractor plans to start so there’s time to discuss the electrical work.",
    },
    {
        "slug": "electrical-service-upgrades",
        "name": "Panel upgrades and replacement",
        "icon": "panel",
        "groups": ("residential", "commercial"),
        "summary": "Panel replacements and electrical service upgrades for homes and commercial properties.",
        "intro": "If you’re planning a renovation or adding equipment, let Edgar know what’s changing. He can discuss your current electrical service and whether an upgrade belongs in the project scope.",
        "scope": "Describe the property, what’s prompting the upgrade, and the equipment you plan to add. If you already know your current service rating, include it with your request.",
        "cost": "The existing service, equipment, access, and the needs of the property can affect what an upgrade involves.",
        "question": "Do I need to know what size service I want?",
        "answer": "No. Start by explaining what you’re adding or changing, and share any equipment specifications available to you.",
    },
    {
        "slug": "electrical-troubleshooting",
        "name": "Home electrical troubleshooting",
        "icon": "precision",
        "groups": ("residential",),
        "summary": "Help finding the cause of electrical problems in your home.",
        "intro": "If lights or outlets aren’t working as expected, describe the problem to Edgar Santos. He provides residential electrical troubleshooting from Manchester, New Hampshire.",
        "scope": "Tell Edgar which rooms or devices are affected, when the problem started, and whether it happens consistently. Mention any recent changes to the space or equipment.",
        "cost": "The symptoms, affected areas, and access to the equipment help determine the time and scope of troubleshooting.",
        "question": "What details help when I call about an electrical problem?",
        "answer": "Describe what you’ve noticed, when it happens, and where in the home it occurs. You can share those observations without opening electrical equipment.",
    },
    {
        "slug": "interior-lighting-maintenance",
        "name": "Interior lighting maintenance",
        "icon": "light",
        "groups": ("residential", "commercial"),
        "summary": "Indoor lighting maintenance for New Hampshire homes and retail stores.",
        "area": "New Hampshire",
        "intro": "Edgar Santos maintains interior lighting for New Hampshire homes and retail stores. Tell him whether a single fixture, a room, or a larger part of the property needs attention.",
        "scope": "Share the type and location of the lights, the symptoms you’re seeing, and whether a ladder or lift is normally needed to reach them. For a store, include any access restrictions or scheduling needs.",
        "cost": "Fixture type, number of affected lights, and access all help define the maintenance work.",
        "question": "Can I inquire about lighting maintenance for a retail store?",
        "answer": "Yes. Include your store location, the areas affected, and any times when the work needs to take place.",
    },
]

ADDITIONAL_SERVICES = [
    ("outlet-switch-wiring-repair", "Outlet, switch, and wiring repair", "wiring", "residential",
     "Repair work for outlets, switches, and wiring in your home.",
     "Describe which outlets or switches are affected and what you’ve noticed. If a problem started after work in the area, mention that when you call.",
     "The cause of the problem, how many locations are affected, and access to the wiring.",
     "Should I know which part needs replacing?",
     "No. Describe the symptoms and affected locations so Edgar can discuss the repair."),
    ("lighting-installation", "Lighting installation", "light", "both",
     "New lighting for homes and commercial spaces.",
     "Tell Edgar which rooms or work areas need lighting, what you want to illuminate, and whether you already have fixtures in mind.",
     "The fixture count, ceiling access, controls, and available wiring.",
     "Can I ask about lighting before choosing fixtures?",
     "Yes. Share the layout and how you plan to use the area even if you haven’t picked the fixtures."),
    ("ev-charger-installation", "EV charger installation", "plug", "residential",
     "Electrical installation for home EV charging.",
     "Share where you park, the charger you’re considering, and where the electrical panel is located. A product specification is useful if you’ve chosen a charger.",
     "The charger requirements, the distance from the panel, and the existing electrical service.",
     "What should I send if I already bought a charger?",
     "Include its model or installation specifications and a description of where it will be used."),
    ("whole-home-generators", "Whole-home generators", "plug", "residential",
     "Electrical work for whole-home standby generator installations.",
     "Tell Edgar what you want to keep running during an outage and whether a generator has already been selected. Share any site or equipment plans you have.",
     "The property layout, equipment, existing service, and the loads the generator is intended to support.",
     "Can we discuss a generator before I buy one?",
     "Yes. Explain what you need to power during an outage so the intended scope is clear before you choose equipment."),
    ("ceiling-fan-installation", "Ceiling fan installation", "home", "residential",
     "Electrical installation for new and replacement ceiling fans.",
     "Share the room, ceiling height, and whether you’re replacing a fixture or adding a fan in a new location.",
     "The mounting location, access, existing wiring, and the fan and control specifications.",
     "What if there’s already a light where the fan will go?",
     "Mention the existing light and the new fan model. Edgar can discuss what the location will need."),
    ("smoke-co-detectors", "Smoke and carbon monoxide detectors", "shield", "residential",
     "Electrical work for hardwired smoke and carbon monoxide detectors.",
     "Tell Edgar about the property, the existing alarms, and whether the work is part of a renovation or an alarm replacement.",
     "The number and location of devices, the existing setup, and access to the wiring.",
     "Can I ask about replacing existing hardwired alarms?",
     "Yes. Share the number of alarms and any model information you already have."),
    ("surge-protection", "Electrical surge protection", "shield", "residential",
     "Electrical surge protection for your home.",
     "Tell Edgar about your electrical service and any equipment you’re particularly concerned about. He can discuss surge protection as a standalone project or alongside other electrical work.",
     "The electrical panel, the equipment selected, and the scope of the installation.",
     "Can I ask about surge protection during a panel upgrade?",
     "Yes. Include surge protection when describing the rest of your project so it can be discussed together."),
    ("inspections-code-compliance", "Electrical inspections and code compliance", "checklist", "both",
     "Electrical inspections and help addressing documented code concerns.",
     "Explain what prompted the request, such as a renovation or findings someone has already shared. Include any written report and deadlines you’ve been given.",
     "The property, the reason for the inspection, and the extent of any work identified.",
     "Should I share an existing inspection report?",
     "Yes. Send the items you want to discuss and any deadlines attached to the report."),
]

for slug, name, icon, group, summary, scope, cost, question, answer in ADDITIONAL_SERVICES:
    SERVICES.append({
        "slug": slug, "name": name, "icon": icon,
        "groups": ("residential", "commercial") if group == "both" else (group,),
        "summary": summary, "intro": summary, "scope": scope,
        "cost": cost, "question": question, "answer": answer,
    })

CATEGORIES = {
    "residential": {
        "name": "Residential electrical",
        "icon": "home",
        "summary": "Wiring, remodels, service upgrades, and troubleshooting for homes.",
        "intro": "From wiring a new house to looking into an electrical problem in an existing home, Edgar Santos works with homeowners on the electrical needs of their property.",
    },
    "commercial": {
        "name": "Commercial electrical",
        "icon": "building",
        "summary": "Electrical work for commercial construction, office remodels, and retail lighting.",
        "intro": "E. Santos Electric Services wires new commercial buildings, handles electrical work for office remodels, and maintains interior lighting for New Hampshire retailers.",
    },
}

AREAS = [
    {
        "slug": "manchester-nh",
        "name": "Manchester, NH",
        "area": "Manchester",
        "region": "New Hampshire",
        "summary": "Residential and commercial electrical work in the city where E. Santos Electric Services is based.",
        "intro": "Edgar Santos runs E. Santos Electric Services from Manchester. He works with homeowners, business owners, and contractors on electrical projects, from wiring new buildings to maintaining lighting in existing spaces.",
    },
    {
        "slug": "new-hampshire",
        "name": "New Hampshire",
        "area": "New Hampshire",
        "region": "New Hampshire",
        "summary": "Residential and commercial electrical work from a Manchester-based master electrician.",
        "intro": "E. Santos Electric Services is based in Manchester and serves customers across New Hampshire. Work includes wiring for new buildings, remodels, electrical service upgrades, and indoor lighting maintenance for homes and retail stores.",
    },
    {
        "slug": "massachusetts",
        "name": "Massachusetts",
        "area": "Massachusetts",
        "region": "Massachusetts",
        "summary": "Residential and commercial projects with a master electrician licensed in Massachusetts.",
        "intro": "Edgar Santos is licensed in Massachusetts and serves residential and commercial customers in the state. Include your town, the type of property, and the work you need when getting in touch so Edgar can discuss availability at your location.",
    },
]

FAQ = [
    ("Do you work on homes and commercial buildings?", "Yes. Edgar handles residential and commercial electrical work, including wiring for new homes and commercial buildings, remodels, and service upgrades."),
    ("Where do you work?", "E. Santos Electric Services is based in Manchester and serves New Hampshire and Massachusetts. Share your town when you get in touch to confirm availability."),
    ("Do you maintain interior lighting in retail stores?", "Yes. Interior lighting maintenance is available for New Hampshire homes and retail stores."),
    ("Are estimates free?", "Yes. Call or email Edgar with a description of the work to request a free estimate."),
    ("What should I include when requesting a quote?", "Share your project town, the type of property, and a short description of the work. Include any plans or scheduling needs you already have."),
]

STEPS = [
    ("Describe the work", "Call or share the property location, the type of work you need, and any project plans you already have."),
    ("Discuss the scope", "Talk through the work with Edgar and ask what information he needs to prepare a quote."),
    ("Plan the work", "Once you’ve agreed on the scope, coordinate the timing and any access the job will require."),
]
