# portofolio

Personal portfolio website for **Ahmed Farag** — plain HTML, CSS, and
JavaScript with no build step. (Repository name kept as-is.)

Live portfolio: https://bashmohandes-ahmedgithubio.vercel.app

## What's inside

| File | Purpose |
| --- | --- |
| `index.html` | Page content: hero, about/education, experience, projects, skills, achievements, contact/languages |
| `style.css` | Layout, responsive navigation, cards/timeline, focus and reduced-motion styles |
| `app.js` | Mobile menu, smooth scrolling, scroll animations, active-nav highlighting, typing/counter effects (all disabled or reduced under `prefers-reduced-motion`) |

Fully standalone: no CDN assets — system font stack and inline symbol icons,
dark warm palette (deep brown + amber/terracotta, no blue/white backgrounds).
Works offline by opening `index.html` directly.

## Run

Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000
# then visit http://localhost:8000
```

Example: the hero shows "Hello, I'm Ahmed Farag" with links to the contact
and projects sections, LinkedIn, and GitHub.

## Validate

```bash
python3 scripts/validate_html.py index.html
node --check app.js   # if Node.js is available
```

## Author

Ahmed Farag — portfolio: https://bashmohandes-ahmedgithubio.vercel.app ·
GitHub: https://github.com/bashmohandes-ahmed

## Licence

MIT — see [LICENSE](LICENSE).
