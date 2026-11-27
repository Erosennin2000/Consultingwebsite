# Sennincorp website

Static site: HTML, CSS and a little JavaScript. No build step is needed to host it.

## Publish on GitHub Pages
1. Create a repository and upload **everything inside this folder** (so `index.html` sits at the top level).
2. In the repository: Settings, Pages, "Deploy from a branch", branch `main`, folder `/ (root)`.
3. Wait a few minutes for the address to appear on the same screen.

## Change things
- Text, services, biographies: edit `build.py`, then run `python3 build.py`.
- Contact inbox: set `CONTACT_EMAIL` at the top of `assets/main.js`. Until then the form tells visitors nothing was sent.
- Photos: replace the files in `assets/team/` (square, 600px or larger).
- Colours: the `:root` line in `assets/style.css`.

## Articles
Edit `articles.py`, then run `python3 build.py`. Each is marked as a draft in `build.py`; remove that line once a partner has approved the article.

## Before going live
- [ ] Each founder approves their name, title, photo and biography, and has checked their employer's rules.
- [ ] Confirm the company name, and that the services listed are ones you will deliver.
- [ ] Get legal advice on registration needs before offering investment or treasury services, and on the "General Partner" title.
- [ ] Add the contact email, plus a privacy notice and terms.
