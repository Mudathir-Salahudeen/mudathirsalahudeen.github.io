# Mudathir Salahudeen — Portfolio

Personal site of Mudathir Salahudeen, data engineer.
Live at https://mudathir-salahudeen.github.io/mudathirsalahudeen.github.io/

A single static page (HTML, CSS and a small amount of vanilla JavaScript), hosted on GitHub Pages:

- an animated pipeline diagram built in SVG, with data packets moving from sources through ingestion, the warehouse and dbt to dashboards
- a moving mini pipeline on each project card, generated from a `data-steps` attribute
- self-hosted fonts, no frameworks or build step
- respects `prefers-reduced-motion` and works on mobile
- a case study page per flagship project in `projects/`
- social preview card, structured data (schema.org Person), sitemap and a custom 404 page

To edit: change `index.html`; styles are in `assets/css/styles.css` and the animations in `assets/js/main.js`.
