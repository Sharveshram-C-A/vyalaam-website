"""Structured domain content for Vyalaam derived from company and leadership briefs."""

from __future__ import annotations

from typing import Any

COMPANY: dict[str, Any] = {
    "name": "Vyalaam",
    "legal_label": "Software Engineering, Digital Transformation & Technology Innovation",
    "tagline": "Building technology. Simplifying life. Empowering businesses.",
    "pillars": ["Innovate", "Develop", "Automate", "Evolve"],
    "positioning_line": "From everyday business solutions to tomorrow's advanced technologies.",
    "location": "Chennai, Tamil Nadu, India",
    "about": [
        (
            "Vyalaam is a technology-driven software development startup focused on designing, "
            "developing, and delivering practical digital solutions that help businesses, "
            "educational institutions, and individuals operate more efficiently. Our work spans "
            "website development, application development, business automation, software "
            "enhancement, and ongoing technical maintenance."
        ),
        (
            "Alongside delivering dependable software today, we are steadily building capabilities "
            "in emerging and advanced technologies. Our long-term ambition is to explore, research, "
            "develop, and eventually contribute to quantum technologies and the hardware ecosystem "
            "surrounding them."
        ),
    ],
    "positioning": (
        "We position ourselves as a Software Engineering, Digital Transformation & Technology "
        "Innovation Company—not simply a website development agency. We focus on understanding "
        "real-world needs and delivering dependable digital products and services that improve "
        "how people and organizations work."
    ),
    "positioning_future": (
        "As our capabilities grow, we intend to expand from software services into advanced "
        "technology research, quantum computing development, and—over the long term—quantum "
        "hardware and future quantum computing devices."
    ),
    "vision": (
        "To become an innovative technology company that develops impactful software, advances "
        "emerging technologies, and contributes to the future of computing—including the "
        "development of quantum technologies and hardware."
    ),
    "mission": (
        "To make technology accessible, practical, and valuable by building reliable software, "
        "improving existing systems, and automating complex processes, while steadily developing "
        "the knowledge and capabilities needed to explore next-generation technologies."
    ),
}

SERVICE_CATEGORIES: list[dict[str, str]] = [
    {"id": "all", "label": "All capabilities"},
    {"id": "engineering", "label": "Software & Web"},
    {"id": "digital-ai", "label": "Digital & AI"},
    {"id": "rnd", "label": "Maintenance & R&D"},
]

SERVICES: list[dict[str, Any]] = [
    {
        "number": "01",
        "slug": "website-development",
        "title": "Website Development",
        "category": "engineering",
        "category_label": "Software & Web",
        "summary": (
            "Structured, responsive web platforms engineered for clarity, maintainability, "
            "and institutional credibility."
        ),
        "deliverables": [
            "Business and corporate websites",
            "College and educational institution websites",
            "Portfolio and personal websites",
            "E-commerce websites",
            "Custom website solutions",
        ],
    },
    {
        "number": "02",
        "slug": "business-digital-solutions",
        "title": "Business Digital Solutions",
        "category": "digital-ai",
        "category_label": "Digital & AI",
        "summary": (
            "Operational platforms that connect transactions, customers, and internal workflows "
            "into one reliable system."
        ),
        "deliverables": [
            "Payment gateway integration",
            "Online booking and ordering systems",
            "Business management platforms",
            "Customer management systems",
            "Digital transformation solutions",
        ],
    },
    {
        "number": "03",
        "slug": "application-development",
        "title": "Application Development",
        "category": "engineering",
        "category_label": "Software & Web",
        "summary": (
            "Custom web, mobile, and database-driven applications built around real operational "
            "requirements and long-term scalability."
        ),
        "deliverables": [
            "Web and mobile application development",
            "Custom software development",
            "Database-driven applications",
            "Scalable business applications",
        ],
    },
    {
        "number": "04",
        "slug": "automation-ai-solutions",
        "title": "Automation & AI Solutions",
        "category": "digital-ai",
        "category_label": "Digital & AI",
        "summary": (
            "Applied workflow automation and AI integration focused on eliminating repetitive "
            "manual work and accelerating decisions."
        ),
        "deliverables": [
            "Repetitive task and workflow automation",
            "AI-powered software integration",
            "Intelligent business solutions",
            "Process optimization",
        ],
    },
    {
        "number": "05",
        "slug": "software-maintenance",
        "title": "Software Maintenance & Enhancement",
        "category": "rnd",
        "category_label": "Maintenance & R&D",
        "summary": (
            "Sustained technical care for existing systems—stabilizing defects, tightening "
            "security, and modernizing legacy features."
        ),
        "deliverables": [
            "Website and application maintenance",
            "Bug fixing and debugging",
            "Existing application enhancement",
            "Performance and security improvements",
            "Feature upgrades and modernization",
        ],
    },
    {
        "number": "06",
        "slug": "quantum-rd",
        "title": "Quantum Technology & Advanced R&D",
        "category": "rnd",
        "category_label": "Maintenance & R&D",
        "summary": (
            "Our long-term research mandate exploring quantum computing systems, supporting "
            "hardware ecosystems, and next-generation device concepts."
        ),
        "deliverables": [
            "Research and development in quantum technologies",
            "Exploration and development of quantum computing systems",
            "Research into quantum hardware, components, and supporting technologies",
            "Long-term ambition to design and manufacture quantum hardware",
            "Exploration of future quantum computing devices and quantum laptop concepts",
            "Research partnerships, prototyping, and advanced technology experimentation",
        ],
    },
]

APPROACH_STEPS: list[dict[str, str]] = [
    {
        "step": "01",
        "pillar": "Innovate",
        "title": "Understand the real problem",
        "description": (
            "We map operational bottlenecks, institutional requirements, and user needs before "
            "selecting technologies or proposing architectures."
        ),
    },
    {
        "step": "02",
        "pillar": "Develop",
        "title": "Engineer dependable systems",
        "description": (
            "Clean, database-backed web applications, APIs, and business tools built for "
            "security, readability, and predictable performance."
        ),
    },
    {
        "step": "03",
        "pillar": "Automate",
        "title": "Remove repetitive friction",
        "description": (
            "Workflow automation and practical AI integrations that fit directly into existing "
            "processes rather than forcing unnecessary complexity."
        ),
    },
    {
        "step": "04",
        "pillar": "Evolve",
        "title": "Maintain and look ahead",
        "description": (
            "Ongoing feature upgrades, debugging, and security care today—while investing "
            "methodically in next-generation computing capabilities."
        ),
    },
]

RND_HORIZONS: list[dict[str, Any]] = [
    {
        "phase": "Horizon 01",
        "status": "Active today",
        "title": "Applied Software, Automation & AI",
        "description": (
            "Delivering production web platforms, ERP workflows, custom applications, and "
            "AI-assisted business tools for organizations and institutions."
        ),
        "focus": [
            "Web & application engineering",
            "Workflow automation & LLM integration",
            "Security, debugging & system modernization",
        ],
    },
    {
        "phase": "Horizon 02",
        "status": "Exploration",
        "title": "Quantum Computing & Research Partnerships",
        "description": (
            "Building foundational expertise in quantum computing systems through structured "
            "experimentation, prototyping, and collaborative research."
        ),
        "focus": [
            "Quantum computing system exploration",
            "Academic & research partnerships",
            "Prototyping & advanced experimentation",
        ],
    },
    {
        "phase": "Horizon 03",
        "status": "Long-term ambition",
        "title": "Quantum Hardware & Device Concepts",
        "description": (
            "Investigating components, supporting infrastructure, and future hardware design—up "
            "to quantum computing devices and portable quantum laptop concepts."
        ),
        "focus": [
            "Quantum hardware & component research",
            "Hardware design & manufacturing roadmap",
            "Future quantum computing device concepts",
        ],
    },
]

LEADERS: list[dict[str, Any]] = [
    {
        "id": "ceo",
        "role_code": "CEO",
        "role_title": "Chief Executive Officer",
        "name": "Jai Bharath A",
        "focus": "Python, Generative AI & Software Development",
        "image": "images/leader-ceo.webp",
        "image_alt": "Jai Bharath A, Chief Executive Officer at Vyalaam",
        "summary": (
            "Final-year B.Sc. Computer Science with Data Science student and Python developer "
            "with hands-on experience building full-stack retail ERP systems, role-based REST "
            "APIs, and Gemini-powered business assistants. Combines engineering execution with "
            "leadership as Department Secretary and College Cricket Vice-Captain (2026–2027)."
        ),
        "education": "B.Sc. Computer Science with Data Science — Patrician College of Arts and Science",
        "skills": [
            "Python",
            "Flask",
            "MySQL",
            "REST APIs",
            "JWT Authentication",
            "Google Gemini API",
            "ReportLab",
            "pandas & NumPy",
            "RAG Concepts",
        ],
        "highlights": [
            {
                "title": "PC Kadai — Full-Stack POS & Inventory ERP",
                "detail": (
                    "Built from scratch using Flask and MySQL with role-based JWT auth, automated "
                    "stock sync, supplier A–F scorecards, ReportLab HSN/GST invoicing, and a "
                    "Gemini-powered assistant querying live sales and inventory data."
                ),
            },
            {
                "title": "Leadership & Athletics",
                "detail": (
                    "Department Secretary (2026–2027), College Cricket Vice-Captain (2026–2027), "
                    "and participant in A-Zone University, SSN, and CM Trophy tournaments."
                ),
            },
        ],
        "links": [
            {"label": "GitHub", "url": "https://github.com/jaibharath7"},
            {"label": "Email", "url": "mailto:jaib9943@gmail.com"},
        ],
    },
    {
        "id": "cto",
        "role_code": "CTO",
        "role_title": "Chief Technology Officer",
        "name": "Sharvesh Ram C A",
        "focus": "AI Agent Architecture, Backend & FastAPI",
        "image": "images/leader-cto.webp",
        "image_alt": "Sharvesh Ram C A, Chief Technology Officer at Vyalaam",
        "summary": (
            "Final-year B.Sc. Computer Science with Data Science student (CGPA 8.6/10) specializing "
            "in Python backend engineering and Agentic AI. Experienced in FastAPI, LangChain, "
            "LangGraph, REST API integrations, document extraction pipelines, and CRM workflow "
            "automation."
        ),
        "education": "B.Sc. Computer Science with Data Science — Patrician College of Arts and Science (CGPA 8.6/10)",
        "skills": [
            "Python",
            "FastAPI",
            "LangChain & LangGraph",
            "Agentic AI",
            "Django & Express",
            "MySQL & MongoDB",
            "Groq API",
            "REST APIs",
            "Zoho CRM & Deluge",
        ],
        "highlights": [
            {
                "title": "RepoRescue — GitHub Automation Agent",
                "detail": (
                    "Built an autonomous repository management agent with LangChain, LangGraph, "
                    "Django, and GitHub REST API featuring isolated branches, OAuth auth, and "
                    "human-in-the-loop merge approvals."
                ),
            },
            {
                "title": "Groq-Powered Purchase Order Assistant",
                "detail": (
                    "Developed during a Zoho CRM internship at Yaali Bizappln Solutions to extract "
                    "structured purchase order data from PDFs with editable review and automated "
                    "CRM record creation."
                ),
            },
        ],
        "links": [
            {"label": "LinkedIn", "url": "https://www.linkedin.com/in/sharveshram-c-a-239b6231a/"},
            {"label": "GitHub", "url": "https://github.com/Sharveshram-C-A"},
            {"label": "Email", "url": "mailto:sharveshram.ca@gmail.com"},
        ],
    },
    {
        "id": "coo",
        "role_code": "COO",
        "role_title": "Chief Operating Officer",
        "name": "Abishek Kumar K",
        "focus": "Backend Systems & Operational Execution",
        "image": "images/leader-coo.webp",
        "image_alt": "Abishek Kumar K, Chief Operating Officer at Vyalaam",
        "summary": (
            "Final-year B.Sc. Computer Science with Data Science student and Python developer "
            "experienced in full-stack ERP delivery, database design, RBAC security, and "
            "live-data LLM integrations. Brings event coordination and structured execution "
            "from leading departmental technical initiatives."
        ),
        "education": "B.Sc. Computer Science with Data Science — Patrician College of Arts and Science (2024–2027)",
        "skills": [
            "Python",
            "Java & SQL",
            "Flask",
            "MySQL & PostgreSQL",
            "REST APIs",
            "JWT & RBAC",
            "Gemini API",
            "ReportLab",
            "Tableau",
        ],
        "highlights": [
            {
                "title": "PC Kadai — Retail ERP & AI Assistant",
                "detail": (
                    "Engineered procurement workflows, smart reorder alerts, loyalty systems, "
                    "sales drill-down reporting, audit logs, and a Gemini-powered chatbot grounded "
                    "in live retail data."
                ),
            },
            {
                "title": "Coordination & Certifications",
                "detail": (
                    "Student Coordinator for QUANTARA '26 annual technical symposium, CM Trophy "
                    "college chess team, and certified in HP LIFE Data Science & IBM Python 101."
                ),
            },
        ],
        "links": [
            {"label": "LinkedIn", "url": "https://www.linkedin.com/in/abishek-kumar-471023316"},
            {"label": "GitHub", "url": "https://github.com/Abishek0867"},
            {"label": "Email", "url": "mailto:abishekkumar.abi.07@gmail.com"},
        ],
    },
    {
        "id": "cpo",
        "role_code": "CPO",
        "role_title": "Chief Product Officer",
        "name": "Vasikaran A",
        "focus": "AI/ML Product Development & Team Delivery",
        "image": "images/leader-cpo.webp",
        "image_alt": "Vasikaran A, Chief Product Officer at Vyalaam",
        "summary": (
            "Computer Science undergraduate specializing in Data Science with hands-on internship "
            "experience in AI/ML team leadership and software delivery. First-place hackathon "
            "winner at SIMATS-2026 focused on translating machine learning and web technologies "
            "into practical, user-facing products."
        ),
        "education": "B.Sc. Computer Science with Data Science — Patrician College of Arts and Science (2024–2027)",
        "skills": [
            "Python",
            "FastAPI",
            "OpenCV",
            "NumPy & Pandas",
            "Matplotlib",
            "Regex",
            "API Management",
            "HTML",
            "AI & ML Fundamentals",
        ],
        "highlights": [
            {
                "title": "Industry Internships",
                "detail": (
                    "AI & Machine Learning Intern (Team Lead on Vertex Docs) at JM Vertex "
                    "Technologies and Developer Intern at TIA Software Solutions."
                ),
            },
            {
                "title": "Products & Recognition",
                "detail": (
                    "1st place at SIMATS-2026 Hackathon; built projects including Quantara-26, "
                    "Veyra-AI, HackHub, College-Event-Manager, roadsense-fleet, and "
                    "Mental-Wellness-Companion."
                ),
            },
        ],
        "links": [
            {"label": "LinkedIn", "url": "https://www.linkedin.com/in/vasikaran-a-813b5531b"},
            {"label": "GitHub", "url": "https://github.com/vasikaran46"},
            {"label": "Portfolio", "url": "https://vasikaran.netlify.app"},
            {"label": "Email", "url": "mailto:karanvasi80@gmail.com"},
        ],
    },
]

INQUIRY_SERVICE_OPTIONS: list[dict[str, str]] = [
    {"value": service["slug"], "label": f"{service['number']} — {service['title']}"}
    for service in SERVICES
] + [{"value": "general-inquiry", "label": "General Inquiry / Partnership"}]

ALLOWED_SERVICE_SLUGS: set[str] = {opt["value"] for opt in INQUIRY_SERVICE_OPTIONS}
SERVICE_LABELS_BY_SLUG: dict[str, str] = {
    opt["value"]: opt["label"] for opt in INQUIRY_SERVICE_OPTIONS
}
