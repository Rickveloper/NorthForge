def build_mock_blueprint(inputs):
    idea = inputs.get("idea") or "I want to start a pressure washing business."
    location = inputs.get("location") or "Columbus, Ohio"
    budget = inputs.get("budget") or "$750"
    equipment = inputs.get("equipment") or "Basic pressure washer, truck"
    commitment = inputs.get("commitment") or "Part-time"
    experience_level = inputs.get("experienceLevel") or "Beginner"

    return {
        "businessTitle": "Pressure Washing Launch Blueprint",
        "idea": idea,
        "summary": (
            f"Start as a weekend residential concrete-cleaning service in {location}. "
            "Use your current equipment to sell driveway, walkway, porch, and patio "
            "refreshes before expanding into siding, roofs, or commercial work."
        ),
        "context": [
            {"label": "Location", "value": location},
            {"label": "Budget", "value": budget},
            {"label": "Equipment", "value": equipment},
            {"label": "Commitment", "value": commitment},
            {"label": "Experience", "value": experience_level},
        ],
        "metrics": [
            {"label": "Opportunity score", "value": "82", "detail": "Strong MVP fit"},
            {"label": "Launch budget", "value": budget, "detail": "$125 reserve kept"},
            {
                "label": "First 30 days",
                "value": "$1.8k-$2.6k",
                "detail": "10-job revenue target",
            },
            {"label": "First package", "value": "$125+", "detail": "2-car driveway starter"},
        ],
        "opportunityScore": {
            "score": 82,
            "label": "Launchable",
            "verdict": (
                "Good first-dollar opportunity if you stay focused on residential "
                "concrete jobs and avoid advanced surfaces until you have proof, "
                "reviews, and better equipment."
            ),
            "breakdown": [
                {
                    "label": "Market demand",
                    "score": 18,
                    "max": 20,
                    "reason": (
                        "Large residential market with visible seasonal grime on "
                        "driveways, sidewalks, patios, and porch areas."
                    ),
                },
                {
                    "label": "Startup fit",
                    "score": 17,
                    "max": 20,
                    "reason": (
                        "Truck plus basic washer lets you launch under budget if "
                        "you buy only speed and safety essentials."
                    ),
                },
                {
                    "label": "Speed to revenue",
                    "score": 18,
                    "max": 20,
                    "reason": (
                        "Simple before-and-after proof works well through neighbors, "
                        "Facebook groups, referrals, and weekend routes."
                    ),
                },
                {
                    "label": "Pricing power",
                    "score": 14,
                    "max": 20,
                    "reason": (
                        "Columbus driveway jobs can support $125+ starts, but "
                        "beginner gear limits premium work at first."
                    ),
                },
                {
                    "label": "Operational risk",
                    "score": 15,
                    "max": 20,
                    "reason": (
                        "Concrete-only jobs are manageable, but runoff, surface "
                        "damage, and quoting mistakes need discipline."
                    ),
                },
            ],
        },
        "recommendation": {
            "title": "Best first niche",
            "text": (
                "Residential driveway and walkway refreshes within a 10-mile radius. "
                "Avoid roofs, siding soft washing, commercial lots, heavy oil stains, "
                "and restaurant work until you have chemical training, better equipment, "
                "and wastewater handling."
            ),
        },
        "budgetPlan": {
            "total": 750,
            "reserve": 125,
            "items": [
                {
                    "item": "Surface cleaner attachment",
                    "cost": "$90-$140",
                    "priority": "Must buy",
                    "reason": "Faster, more even driveway results than wand-only work.",
                },
                {
                    "item": "Extra hose + quick connects",
                    "cost": "$60-$90",
                    "priority": "Must buy",
                    "reason": "Cuts setup time and prevents awkward customer water access.",
                },
                {
                    "item": "Safety gear",
                    "cost": "$50-$80",
                    "priority": "Must buy",
                    "reason": "Eye protection, gloves, and boots reduce beginner mistakes.",
                },
                {
                    "item": "Pump sprayer + concrete cleaner",
                    "cost": "$55-$95",
                    "priority": "Use carefully",
                    "reason": "Helpful for light pretreating where runoff can be controlled.",
                },
                {
                    "item": "Door hangers or yard signs",
                    "cost": "$75-$125",
                    "priority": "Must buy",
                    "reason": "Turns each job into neighborhood visibility.",
                },
                {
                    "item": "General liability quote/deposit",
                    "cost": "$150-$250",
                    "priority": "Recommended",
                    "reason": "Protects you before working on customer property.",
                },
            ],
            "dontBuyYet": [
                "Commercial pressure washer",
                "Trailer",
                "Roof-washing setup",
                "Logo package",
                "Paid ads",
            ],
        },
        "pricingPackages": [
            {
                "name": "Driveway Starter",
                "price": "$125-$175",
                "bestFor": "First proof jobs",
                "includes": ["2-car driveway up to 600 sq ft", "Edge rinse", "Final photo"],
                "rule": "Add $25-$50 for heavy staining, steep slope, or oversized concrete.",
            },
            {
                "name": "Curb Appeal Refresh",
                "price": "$225-$295",
                "bestFor": "Most weekend bookings",
                "includes": ["Driveway", "Front walkway", "Front steps or small porch"],
                "rule": "Lead with this package once you have 3 before-and-after examples.",
            },
            {
                "name": "Weekend Property Refresh",
                "price": "$350-$475",
                "bestFor": "Higher-value jobs",
                "includes": ["Driveway", "Walkway", "Porch", "Small patio", "Trash bin rinse"],
                "rule": "Do not include siding, roofs, painted surfaces, or delicate stone.",
            },
        ],
        "customerPlan": {
            "target": "Book 10 jobs in 30 days",
            "expectedRevenue": "$1,750-$2,600",
            "steps": [
                {
                    "range": "1-2",
                    "title": "Paid proof jobs",
                    "action": (
                        "Sell to friends, family, neighbors, or coworkers at "
                        "$99-$125 launch pricing."
                    ),
                    "outcome": "Before/after photos, short testimonial, and 3 referral asks.",
                },
                {
                    "range": "3-5",
                    "title": "Neighborhood referrals",
                    "action": (
                        "Ask each proof customer for nearby introductions and leave "
                        "10 door hangers after each job."
                    ),
                    "outcome": "First repeatable street-level sales motion.",
                },
                {
                    "range": "6-8",
                    "title": "Local group posts",
                    "action": (
                        f"Post before/after photos in allowed {location} neighborhood "
                        "groups with clear package pricing."
                    ),
                    "outcome": "Inbound estimates from homeowners who already saw proof.",
                },
                {
                    "range": "9-10",
                    "title": "Weekend route cluster",
                    "action": (
                        "Choose one neighborhood, complete one job, and contact 20 "
                        "nearby homes with visible staining."
                    ),
                    "outcome": "Two-job weekend routes and lower drive time.",
                },
            ],
            "script": (
                f"Hey, I’m launching a weekend pressure washing service in {location}. "
                "I’m starting with driveways, walkways, and front steps. I have a few "
                "launch spots this month from $125. If your driveway or walkway could "
                "use a refresh, I can send a quick estimate from photos."
            ),
        },
        "launchPlan": [
            {
                "day": "Day 1",
                "title": "Lock the offer",
                "actions": [
                    "Choose the three packages",
                    "Pick a 10-mile service radius",
                    "Set two weekend booking windows",
                ],
            },
            {
                "day": "Day 2",
                "title": "Test your setup",
                "actions": [
                    "Wash your own concrete",
                    "Time setup and cleanup",
                    "Take before/after photos",
                ],
            },
            {
                "day": "Day 3",
                "title": "Buy essentials",
                "actions": [
                    "Buy surface cleaner and hose gear",
                    "Buy safety gear",
                    "Get an insurance quote",
                ],
            },
            {
                "day": "Day 4",
                "title": "Create sales assets",
                "actions": [
                    "Prepare 3 photos",
                    "Write launch post",
                    "Print simple leave-behind cards",
                ],
            },
            {
                "day": "Day 5",
                "title": "Contact warm leads",
                "actions": [
                    "Text 25 people",
                    "Ask for 2 paid launch jobs",
                    "Request referrals directly",
                ],
            },
            {
                "day": "Day 6",
                "title": "Post locally",
                "actions": [
                    "Post in allowed groups",
                    "Share package prices",
                    "Ask for driveway photos",
                ],
            },
            {
                "day": "Day 7",
                "title": "Run first jobs",
                "actions": [
                    "Complete 1-2 jobs",
                    "Collect reviews",
                    "Ask every customer for one neighbor intro",
                ],
            },
        ],
        "risks": [
            {
                "title": "Taking advanced jobs too early",
                "impact": "High",
                "guidance": (
                    "Avoid roofs, siding, painted concrete, old brick, wood decks, "
                    "and delicate stone until trained."
                ),
            },
            {
                "title": "Letting wastewater run uncontrolled",
                "impact": "High",
                "guidance": (
                    "Avoid soap/degreaser jobs where runoff cannot be collected or "
                    "directed safely."
                ),
            },
            {
                "title": "Underpricing setup time",
                "impact": "Medium",
                "guidance": "Keep a $125 minimum except for deliberate proof jobs.",
            },
            {
                "title": "Guaranteeing stain removal",
                "impact": "Medium",
                "guidance": (
                    "Promise visible improvement, not full removal, for oil, rust, "
                    "paint, and deep organic stains."
                ),
            },
        ],
        "personalizedRecommendations": [
            f"Because your budget is {budget}, spend on job speed and safety before branding.",
            (
                "Because you already have a truck, cluster jobs by neighborhood to "
                "make part-time weekends efficient."
            ),
            (
                "Because you are a beginner, use fixed packages instead of custom "
                "quoting for your first month."
            ),
            f"Because you are in {location}, lead with spring cleanup and curb appeal messaging.",
            (
                "Because your equipment is basic, focus on concrete-only results "
                "before expanding into siding or commercial work."
            ),
        ],
        "actionItems": [
            {"label": "Buy surface cleaner attachment", "status": "Next"},
            {"label": "Text 25 warm contacts", "status": "Next"},
            {"label": "Book 2 paid proof jobs", "status": "This week"},
            {"label": "Collect 3 before/after photo sets", "status": "This week"},
            {"label": "Upgrade equipment only after 10 paid jobs", "status": "Later"},
        ],
    }
