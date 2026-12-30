# Engineering Mysteries with Camber (`@EngWithCamber`)

Official source-backed engineering case studies, interactive demonstrations, and learning resources hosted by Camber & Datum (deployed at `https://engmysterylab.github.io/`).

## Automatic Deployment

Deploys directly from `main` root (`/`) via GitHub Pages (`.nojekyll` enabled):
1. Run `.\deploy.ps1` (rebuilds `cases/*.html` + `sitemap.xml`, pushes `main`, and verifies `pages/builds/latest`).
