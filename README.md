# Structured Probabilistic Inference and Generative Modeling: Belief and Change @ ICLR 2027

The public workshop is at [spigmworkshop2027.github.io](https://spigmworkshop2027.github.io/).

## Updating the site

- Edit the workshop date, location, submission timeline and Slack invitation in `_data/workshop.yml`. Set `openreview` to the submission venue URL when it opens. The homepage and all three calls use this value.
- Update speakers, panelists, affiliations and profile links in `_data/people.yml`. The panel list also appears in the schedule.
- Edit the calls in `_pages/call.md`, `_pages/call_tiny.md` and `_pages/call_ai.md`. Their front matter supplies the homepage summaries, page counts, navigation order and template links.

The main call and Tiny Paper call both include the ICLR financial assistance statement from `_includes/tiny-paper-notice.html`. Keep the wording in sync with the workshop chairs’ instructions.

## Submission templates

The three projects use the [ICLR 2027 LaTeX files](https://github.com/ICLR/Master-Template/tree/46ed6f4c6cef5b175dde23639e77d44c3463b230/iclr2027) with a separate workshop package. Keep the original ICLR style, BibTeX style and math commands unchanged. Edit the track-specific source in `_templates/{main,tiny,ai}.tex` or the shared formatting in `_templates/common/spigm2027.sty`.

Run `python3 _templates/build.py` from the repository root with pdfLaTeX and BibTeX installed. Commit the six updated files in `assets/templates/` with any source changes. Each ZIP is an independent project with `main.tex` at its root. GitHub Pages serves the ZIPs and PDF previews directly.
