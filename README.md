# A&S Health and Wellbeing

128 saved health and wellbeing posts in 16 topics, with an A to Z index. Address: https://wellbeing.warsaai.com

Plain HTML, served from the root of `main` by GitHub Pages. Same look and method as A&S Cookbook.

## Change something

1. Edit `data/posts.json`, or `assets/style.css` for the look.
2. Run `python tools/build.py`. It rewrites every page.
3. Commit and push.

Don't edit the HTML files directly, because the next build replaces them.

Post fields: `t` title, `c` topic, `by` creator, `q` short quote (under 15 words), `i` key points, `x` "Good to know" safety note, `u` links to the original, `photo` file name in `img/`. The build stops if a post has any other field, so private notes can't be published by mistake.

To preview: `python -m http.server 8000`, then open http://localhost:8000

## Social links and policies

Add the Instagram, TikTok and Facebook addresses in `tools/social.py`. Policy wording is in `tools/policies.py`: it says the site collects nothing, so update it before adding analytics, forms, embeds or adverts.

## Credits

Photos come from Wikimedia Commons. Photographers and licences are on each post and in `credits.html`: keep them. The typeface is Libre Caslon Text (SIL Open Font License).
