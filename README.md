# Engineering Mystery Lab (`@engmysterylab`)

Official source-backed engineering case studies, interactive demonstrations, and learning resources behind `@engmysterylab`.

## Automatic Deployment

Any push to `main` triggers `.github/workflows/deploy-pages.yml`:
1. Runs `python build_cases.py` to regenerate `cases/*.html`.
2. Packages `index.html`, `styles.css`, `links.js`, `.nojekyll`, and `cases/` into `_site/`.
3. Deploys the bundle to GitHub Pages via `actions/deploy-pages`.
