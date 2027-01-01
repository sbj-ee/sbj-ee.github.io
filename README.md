# Stephen Johnson, Engineer

Source for the engineering blog at [https://sbj-ee.github.io](https://sbj-ee.github.io). It is a static site built with Hugo extended 0.174.0 and a small custom layout. It uses no client-side JavaScript, analytics, trackers, comments, or third-party embeds.

## Write a post

Create a Markdown file in `content/posts/`. Either of these works:

- `content/posts/my-post.md` for a single file.
- `content/posts/my-post/index.md` for a post with images stored in the same folder.

Both produce the URL `/posts/my-post/`. You can also create a draft with Hugo:

```bash
hugo new content posts/my-post.md
```

Start the file with front matter:

```markdown
---
title: "My post"
date: 2027-01-02
draft: true
description: "A short summary shown in the post list."
tags: ["Electronics", "Circuits"]
---
```

| Field | Meaning |
| --- | --- |
| `title` | The post title. |
| `date` | The publication date. Posts dated in the future are not published until a build occurs after that date. |
| `draft` | Keep `true` while writing. Set it to `false` to publish. Drafts are excluded from the deployed site, feeds, tags, and sitemap. |
| `description` | Optional summary shown below the title in post lists. |
| `tags` | A list of topics. Each tag gets a page, and all tags are listed at `/tags/`. |
| `lastmod` | Optional date of a later revision. |

The repository is public, so the Markdown source of a draft can still be read on GitHub even though the draft is not part of the website. Delete `content/posts/sample-draft/` when you no longer need the example.

Write your biography in `content/about.md`, replacing the placeholder text.

### Code

Use backticks for inline code. For a block, put a language name after the opening fence:

````markdown
```python
print("Hello, world")
```
````

Hugo highlights the code during the build and provides light and dark styles that follow the reader's color preference.

### Math

Hugo renders LaTeX math to HTML during the build using KaTeX. The site serves the KaTeX stylesheet and fonts itself.

- Inline: `$V = IR$` or `\(V = IR\)`.
- Display: surround the equation with `$$` on its own lines, or with `\[` and `\]`.

```text
$$
A_v = 1 + \frac{R_f}{R_g}
$$
```

For a literal dollar amount, you can write "USD 5". If you often write dollar signs, use the backslash delimiters for math and remove the single-dollar pair from `hugo.toml`. Invalid math fails the build and reports the location.

### Images and links

Store images locally. In a folder bundle, add `diagram.png` beside `index.md` and write `![Circuit diagram](diagram.png)`. Other static files can go in `static/` and are served from the site root.

Normal links to other websites are fine: `[KiCad](https://www.kicad.org/)`. For a link to another page on this site, start with a slash: `[About](/about/)`. Raw HTML in Markdown is disabled.

## Preview locally

Install Hugo extended 0.174.0 from the [Hugo releases](https://github.com/gohugoio/hugo/releases/tag/v0.174.0), then run this from the repository root:

```bash
hugo server -D
```

Open the address Hugo prints, usually http://localhost:1313. The `-D` option includes drafts in the local preview.

To create the same build that gets published:

```bash
hugo --gc --minify --cleanDestinationDir --panicOnWarning
python3 scripts/check-site.py public
```

The generated files go into `public/`.

## Publishing

Merge changes into `main` to publish them. The workflow in `.github/workflows/deploy.yml` builds the site and deploys `public/` to GitHub Pages, which must be configured with GitHub Actions as its source. You can also start the workflow manually from the Actions tab on the `main` branch. Pull requests build and check the site without deploying it and without including drafts.

Both the Atom feed (`/atom.xml`) and the RSS feed (`/index.xml`) contain the full content of the 20 most recent posts. The sitemap is at `/sitemap.xml`.

## Customizing

The layout is in `layouts/` and the main stylesheet is `static/css/style.css`. To regenerate the syntax highlighting stylesheet:

```bash
python3 scripts/update-syntax.py
```

KaTeX 0.18.4 CSS and WOFF2 fonts in `static/katex/` match the version embedded in Hugo 0.174.0. When upgrading Hugo, check which KaTeX version it embeds and update these files if needed.

## License

The site's code is available under the [MIT License](LICENSE). Post content is © Stephen B. Johnson unless he chooses otherwise. The bundled KaTeX files are covered by their own [MIT License](static/katex/LICENSE).
