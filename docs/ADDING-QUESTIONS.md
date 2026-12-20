# Adding an economic question

GitHub Pages publishes this directory from the main branch. No build step, framework, database, or paid service is needed.

## Publish another investigation

1. Choose a unique lowercase slug (for example, `demand-and-price`).
2. Create `docs/questions/<slug>/index.html`. Use the existing sovereign-payment-capacity article as a layout reference. Include the question, a direct answer, the formal argument/evidence, assumptions, limitations, and links to the source files. Link the article's main brand/home button to `../../` so it returns to the catalog.
3. Add an object to the array in `docs/questions.js`. The homepage creates the card, topic filter, search index, and latest-first ordering automatically.

Example entry (illustrative; do not publish a placeholder):

```js
{
  slug: "demand-and-price",
  question: "Does increased demand necessarily increase prices?",
  answer: "Write the actual result and its qualifications here.",
  verdict: "Write the actual classification here",
  topic: "Prices & markets",
  tags: ["Demand", "Supply", "Price formation"],
  methods: ["Lean 4", "Counterexamples"],
  caseStudy: "",
  published: "YYYY-MM-DD"
}
```

The `slug` must match the article folder exactly. Keep `question`, `answer`, and `topic` as plain text. Every other field is optional, but a publication date in ISO format enables latest-first ordering. Reuse topic names to keep filtering consistent. Include only completed, public-facing investigations in the catalog.

## Preview locally

From the repository root:

```sh
python3 -m http.server 8000 --directory docs
```

Open http://localhost:8000/ and confirm the new entry appears, can be searched, is listed under its topic, and opens the correct article. Check links and test any interactive controls. The HTML and catalog can also be opened directly from disk.

## Research sources

Keep manuscripts, formal proofs, and replication data in their existing research directories. The website is an educational presentation layer; it can link to the GitHub source files without copying or changing them.

## Publish

Commit the new article and the catalog change together, and merge into `main`. Existing Pages settings deploy `main:/docs`. GitHub Pages will build and publish the updated site automatically, usually within a few minutes. Check the Pages deployment in the Actions tab if the new entry does not appear.
