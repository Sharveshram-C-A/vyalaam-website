# Vyalaam Website

Official multi-page static website for **Vyalaam**, built purely with **HTML**, **CSS**, **vanilla JavaScript**, and **Supabase** for customer inquiry persistence.

## Project Structure

```text
vyalaam-website/
├── index.html             # Homepage overview
├── about.html             # Company mandate, Vision & Mission, operating model
├── services.html          # Filterable catalog of all six capabilities
├── service.html           # Dynamic service detail view (?slug=...)
├── solutions.html         # Portfolio of platforms built by Vyalaam
├── research.html          # Quantum Technology & Advanced R&D roadmap
├── leadership.html        # Founding leadership team cards
├── contact.html           # Inquiry form backed by Supabase
├── 404.html               # Not-found page for static hosting
├── css/
│   └── styles.css
├── js/
│   ├── config.js          # Supabase URL & anon key configuration
│   ├── services-data.js   # Service detail catalog data
│   └── main.js            # Navigation, filtering, service hydration, Supabase form submit
└── images/                # Optimized Vyalaam emblem, favicon, and leader portraits
```

## Supabase Setup

1. Create an `inquiries` table in your Supabase project with columns: `reference_id`, `full_name`, `email`, `organization`, `service`, `message`, and `submitted_at`, with Row Level Security (`INSERT`-only policy and `GRANT INSERT` for `anon`).
2. Open `js/config.js` and fill in your **Project URL** and **Publishable / anon key**:

```js
window.VYALAAM_CONFIG = {
  supabaseUrl: "https://your-project-ref.supabase.co",
  supabaseAnonKey: "your-public-anon-key",
  inquiriesTable: "inquiries",
};
```

## Preview Locally

Serve the folder with any static HTTP server (e.g., VS Code Live Server, `npx serve`, or Python's built-in static server):

```powershell
py -m http.server 8000
```

Then open `http://127.0.0.1:8000`.

## Deployment

Deploy directly to any static host—**GitHub Pages**, **Vercel**, **Netlify**, or **Cloudflare Pages**—with zero build step required.
