# Trait catalogue content

The signed strip beneath each trait name shows which sections readers can find on its detail page. The main catalogue and the ten category tables provide a Record content menu to filter those same sections. Both reset controls clear the selections. The current query, sort and filter settings can be bookmarked.

| Detail section | Recorded | Not recorded |
|---|---:|---:|
| Synonyms | 820 | 342 |
| Cross-references | 44 | 1,118 |
| Trait evidence | 1,112 | 50 |

All 1,162 complete native records at `d9852151b0` were checked. Trait evidence is the trait-level evidence section. Citations in other detail sections are outside this field. The browser preserves a bookmarked unassessed cohort even when its count is zero. The record links and labelled strips are included in the initial HTML.

`scripts/adhoc/check_trait_record_content.py` compares each source YAML, card and detail page. Its `--url` option exercises the published browsing paths in Chrome. The site generator verifies the shared component in `src/traitmech/claw_facets` before copying its assets.
