# Which yeast activity cleaved the cystinyl reporter?

- Review: 20261226T114659Z-yeast-cystinyl-reporter
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T11:40:38Z
- Finished UTC: 2026-12-26T11:46:59Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The purified yeast preparation supports a species example. The authors exclude yscII without assigning yscXVI to a gene. The diagnostic reagent name leaves the number of naphthylamide groups unresolved. The molecular graph remains open.

## Scope And Provenance

Check the yeast substrate observation, the protein names, the two canonical examples and the diagnostic reporter boundary.

Selection: The earlier review considered the abstract. The locally archived full article supplies the substrate table and a specific exclusion of yscII.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a5314b1f9553d50e0425205a254845e6b04d1b7b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000147 | data/traits/physiology/cystine_arylamidase_activity.yaml | maintained | cystine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000147 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000147 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000147 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000147 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000147 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000147 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000147 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000147 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000147 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000147 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000147 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000147 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000147 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000147 | The structural canonical example audit passed with live resolution disabled. Both example labels and identifiers were separately verified against the archived species entries. |
| candidate | passed | True | traitmech:000147 | Eight excerpts matched their sources, including both new abstract excerpts. The record passed strict round-trip, graph, predicate, snippet and discussion checks. Both examples resolved against the archived species labels. |
| source check | passed | True | traitmech:000147 | Verified all input hashes and the earlier evidence, the two accession candidates, and the identities and formulas of the naphthylamides in the ChEBI snapshot. |
| product comparison | passed | True | traitmech:000147 | Checked the example and source wording in the rendered page, the unchanged graph coverage, and the retained priority to build the missing graph. |
| qc | passed | True | traitmech:000147 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000147 | The 98 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Does the yeast observation meet the definition?

identity: supported. Targets: traitmech:000147.

The purified preparation hydrolyzed a cystine arylamide. The paper names the species and distinguishes this activity from other aminopeptidases. The example concerns the measured synthetic reporter. The authors leave the physiological function open.

### Which substrate did the yeast study measure?

evidence: supported. Targets: traitmech:000147.

The abbreviation key and Table IV identify cystinyl-4-nitroanilide as the reference substrate for comparing relative hydrolysis. The table shows higher activity on several other substrates. It does not establish how many groups were cleaved per molecule. The PDF and the abstract are representations of one paper.

### Does the comparison identify an accession for yscXVI?

grounding: supported. Targets: traitmech:000147.

The paper explicitly excludes yscII after reporting activity in a strain deficient in that enzyme. The earlier yeast database search found P14904, which cites a structural gene paper on yscI. These Roman numerals refer to different designations. The comparison with yscII does not settle yscI. The saved search for the paper or yscXVI returned no protein entry.

### Can the assay label ground a unique chemical?

grounding: supported. Targets: traitmech:000147.

The diagnostic reagent label lacks an explicit count of naphthylamide groups. CHEBI:90427 names the monoamide and CHEBI:90428 names the diamide. Neither can be selected from this wording. The nitroanilide in the yeast study is chemically distinct from both.

### What does a positive diagnostic result establish?

scope: supported. Targets: traitmech:000147.

The original description and correction support Geminicoccus harenae and the corrected KCTC 62854 alias. The other diagnostic study also reports activity. A positive signal cannot identify the yeast preparation or the Streptomyces enzyme in those isolates. Both canonical examples name species, with different evidence for their activities.

### Does either preparation support a molecular graph?

graph: supported. Targets: traitmech:000147.

The yeast measurements identify an activity without a traceable sequence assignment. Wild-type SSAP also hydrolyzed an oxidized reporter. Q75V72 is unreviewed and lacks a proteome or experimental PDB link in the saved entry. The observation concerns enzyme catalysis and cannot support a physical mechanism exception.

## Findings

### protein-gap: Reporter turnover lacks a verified protein example for a causal graph

major / open / confirmed; issue key: cystine-arylamidase-protein-and-reporter-gap.

The yeast enzyme has no established accession in the reviewed sources. The bacterial reference lacks the supporting links for an unreviewed protein. The diagnostic substrate remains ambiguous.

## Recommended Actions And Acceptance Checks

### verify-reporter-enzyme

Check for a direct sequence assignment to a microbial enzyme with demonstrated activity on a defined cystine arylamide.

- Verify the accession, species and eligibility against the enzyme study. A shared substrate or similar name alone cannot identify yscXVI.
- Match the reporter and products to the observed activity. Keep the diagnostic reagent unspecified unless its degree of amidation can be verified.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| pdf | doi:10.1016/0014-5793(93)81566-i; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1016%2F0014-5793%2893%2981566-I — Printed pages 191, 194 and 195, especially Table IV and the end of the left column on page 195. | supports | The purified preparation hydrolyzed the cystinyl reporter. The authors exclude identity with yscII and leave the molecular assignment unresolved. |
| yeastnative | doi:10.1016/0014-5793(93)81566-i; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=8482390&amp;retmode=xml — PMID 8482390, abstract. | supports | The abstract identifies the yeast species, aminopeptidase yscXVI and cystinyl-4-nitroanilide. The PDF and abstract describe one experiment. |
| taxonomy4932 | source:uniprot:taxonomy-4932-json; https://rest.uniprot.org/taxonomy/4932.json — UniProt taxonomy 4932, name, rank and active flag. | supports | The taxon identifies Saccharomyces cerevisiae at species rank. |
| yscname | source:uniprotkb:pubmed-8482390-or-yscxvi; https://rest.uniprot.org/uniprotkb/search?query=%28lit_pubmed%3A8482390%29%20OR%20%28protein_name%3A%22yscXVI%22%29&amp;format=json&amp;size=500 — Saved UniProtKB query for PMID 8482390 or yscXVI, results array. | supports | The archived query returned no entries. Suggested alternate names cannot establish identity. |
| yscec | source:uniprotkb:saccharomyces-cerevisiae-cystinyl-aminopeptidase-or-ape1; https://rest.uniprot.org/uniprotkb/search?query=%28taxonomy_id%3A4932%29%20AND%20%28ec%3A3.4.11.3%20OR%20ec%3A3.4.11.22%20OR%20protein_name%3A%22cystinyl%20aminopeptidase%22%29&amp;format=json&amp;size=500 — Saved yeast aminopeptidase query, P14904 and its citation of PMID 2689224. | supports | The entry connects APE1 with a paper on yscI. The enzyme under review is yscXVI. |
| ssapsearch | source:uniprot:streptomyces-septatus-aminopeptidase-query-20261213-json; https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3A%22Streptomyces%20septatus%22%29%20AND%20%28protein_name%3Aaminopeptidase%29&amp;format=json&amp;size=25 — UniProtKB Q75V72, entry 46, sequence 1. | supports | The Streptomyces entry is unreviewed and lacks the proteome or experimental structure link required for a protein example. |
| arima2006web | source:asm:arima2006-cystinyl-derived-text; https://journals.asm.org/doi/10.1128/AEM.01460-06 — Publisher-derived text, wild-type SSAP substrate comparison. | supports | The oxidized reporter is called cystinyl-pNA. The reported activity does not identify an enzyme in the diagnostic isolates. |
| ludfiani2024web | source:vetworld:ludfiani2024-api-zym-derived-text; https://www.veterinaryworld.org/Vol.17/January-2024/16.pdf — Publisher-derived text, Table 1, cystine arylamidase row. | supports | The assay list gives L-cystyl-2-naphthylamide without a registry number or explicit degree of amidation. |
| jiang2022xml | doi:10.3389/fmicb.2022.1034816; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9659566/fullTextXML — Species description, CPCC 101083. | supports | The description reports a positive diagnostic result. |
| jiang2023xml | doi:10.3389/fmicb.2023.1285950; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10565564/fullTextXML — Corrigendum, corrected species description. | supports | The correction gives KCTC 62854 and retains the positive activity. |
| taxonomy2498453 | source:uniprot-taxonomy:2498453-json; https://rest.uniprot.org/taxonomy/2498453.json — UniProt taxonomy 2498453, name, rank and active flag. | supports | The original example names Geminicoccus harenae at species rank. |
| jin2014pdf | doi:10.2323/jgam.60.59; https://www.jstage.jst.go.jp/article/jgam/60/2/60_59/_pdf — Table 1 and species description. | supports | The text confirms diagnostic arylamidase activity without identifying the protein. |
| chebi | ChEBI 254; CHEBI:90427 and CHEBI:90428, names, formulas and functional parent | supports | Two distinct entries share L-cystine as functional parent. The monoamide and diamide differ in formula and number of naphthylamide groups. |

## Limits And Additional Notes

- The yeast paper describes activity on a synthetic nitroanilide. It does not identify a gene, specify how many bonds were cleaved per molecule or compare the diagnostic naphthylamide.
- The diagnostic reagent name does not establish an exact structure. The two ChEBI entries are alternatives for comparison only. The evidence does not assign an enzyme to the diagnostic isolates.
- The older diagnostic table and SSAP article were available as derived text. The yeast comparison used the original printed pages. The prior query result is bounded to its archived scope.
- The local catalog returned zero matches. Earlier receipts for the yeast PDF and species entry indicate pending publication. No remote recheck was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T114659Z-yeast-cystinyl-reporter
kind: record
repository: CultureBotAI/TraitMech
title: Which yeast activity cleaved the cystinyl reporter?
started_at: '2026-12-26T11:40:38Z'
finished_at: '2026-12-26T11:46:59Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the printed article pages with the abstract
    and two archived yeast searches. The substrate names were checked against the
    diagnostic table and the ChEBI snapshot.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The purified yeast preparation supports a species example. The authors exclude
  yscII without assigning yscXVI to a gene. The diagnostic reagent name leaves the
  number of naphthylamide groups unresolved. The molecular graph remains open.
scope:
  description: Check the yeast substrate observation, the protein names, the two canonical
    examples and the diagnostic reporter boundary.
  selection: The earlier review considered the abstract. The locally archived full
    article supplies the substrate table and a specific exclusion of yscII.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000147
  exclusions:
  - target: Accession assignment for yscXVI
    reason: The printed comparison excludes one earlier activity but does not connect
      the preparation to a sequence.
  - target: Exact product count and diagnostic reagent identity
    reason: The measured reporter response and diagnostic assay name cannot establish
      these details.
source:
  git_revision: a5314b1f9553d50e0425205a254845e6b04d1b7b
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: da8896328a0fd6cc92f1adf0d8be8980d0ddd41f3172c7936f2c7f119b293ac1
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: README.md
    sha256: 79dafd0107651898e038b7438bdf7c440935bb150ee56e9293a0074182f44575
    role: context
  - path: app/dashboard/priority.json
    sha256: 33a3b2ac5ce8576f8b1c86fa81763ebeecec4e71821be2bfccb2cfc233100339
    role: context
  - path: app/discussions/data.js
    sha256: 660c3ff849dee3e0445d73c98c75940ef536d06c8f907e9cb3527716a6520cd6
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/id_label_targets.yaml
    sha256: 57cef8b4d2d56d13abe6d3328d7e45096ab699c53662f48280f297f335f5dd79
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: a2e6c31765f8fffb5a0992d5878de99b4550e76046e01d8e1011f46762145393
    role: context
  - path: conf/pathwaymech_index.json
    sha256: 83e698f179caa0ca058989326d58eda780ea70269990ae5fc91fd2c285cef5b6
    role: context
  - path: conf/pathwaymech_pin.yaml
    sha256: 5a8f6487d9b8e23d881d112cbe58b3c548133f9ca7c9fc80761793860204eb9c
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: conf/record_review.yaml
    sha256: 5adc6244761fb2baf8a059d81f23b0c9b32a33f9426ab84094234c3ec417269d
    role: context
  - path: dashboard/index.html
    sha256: adfd571e1ffaac074e9183e56752a17b7d0bf0a469f6193e5e4eb49f53ef4a46
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 60a77b76fde14d227537016e2b6f2cbcec0ab8a26d52dd133593d711887f6513
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: d9c04a9a7b0de990d6cc71fae65206a19758968082201246bcd5dbf6c388383e
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-09-11T192027Z-codex-d3c55e.yaml
    sha256: 01001bd758dbef51c6afb1c6bfe81c3ca239a1e60c5018251b285c591daa6aba
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-13T095452Z-codex-08e924.yaml
    sha256: dd64b864f85bc94ba76df1415be1c758a28f5748ba1b5c2b029ff09a804f342d
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-26T114146Z-codex-f0c68d.yaml
    sha256: bc26aee15bcdcba8330b76f5b91b2c9d621582c4dcc1f0a936d9b7046b185438
    role: context
  - path: justfile
    sha256: 99a10e70a4bba1df23f82ac691d91db69cb5ff6d72c256d777745a14952fa4b2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 286ef7f29cc6b1e05345c84960a92cdabca77b16b877a1607f4c597efbe0dfd0
    role: context
  - path: pages/category/ecology.html
    sha256: e1c8de26b42934ddb51128dc25f5b95522aca7b241cc7cc0149e8445e7c04c25
    role: context
  - path: pages/category/environment.html
    sha256: 62357f51b377a88845f4a1780cea4a035b0c71ef5f76730654e4113f55f6737b
    role: context
  - path: pages/category/genomics.html
    sha256: 4af0d2cf6057580af2fba62711218111b42d2a7b3c5f1d586bd841a0d108cf99
    role: context
  - path: pages/category/metabolism.html
    sha256: 67c5be533af7c7ca0ffa87323c53780fbb79be2fffec6942ca2822fb8257c3f2
    role: context
  - path: pages/category/morphology.html
    sha256: 83b8e3bf2167525b1e44fa3d4229bbc0e3842ee96c40fd329f4e83d5e970e40b
    role: context
  - path: pages/category/observation.html
    sha256: 005e048125dd204483fe8ddc1479779d926c944251a4b40f57e3a87b7e4d0496
    role: context
  - path: pages/category/other.html
    sha256: 9d349eea9a0b191553267a864d966997e0aa9adbf0a60c2066c0975897d8816a
    role: context
  - path: pages/category/physiology.html
    sha256: 35b85d341525d9b8feb608fb3764cc7c22123a9798b55f3113e5b92a3811ccf7
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 352fe23136687129baf42f5ed4005afc98c7a98eefed5b826829a056df74d13f
    role: context
  - path: pages/category/upper.html
    sha256: f3f89742cfbcebd7a334bd25655f9b076852c5a024ba3655b0e77147e1022f92
    role: context
  - path: pages/data/traits.json
    sha256: 3721cb751071ad3b5f7db7ba7a59fdff94ccce2e7dff94e1c3d992b931f21cad
    role: context
  - path: pages/graph.html
    sha256: d0f141ce11a9f69348e77c759e9eeef22f082e3f7acfd90687ffdfbfbb08249f
    role: context
  - path: pages/index.html
    sha256: 65250ac5eb7c33cb507a326a1de325c339fda89162fa94ac94aa8c60afd66fb7
    role: context
  - path: pages/map.html
    sha256: 935625ab7d3dc1aa63e6ea7bde0c37a17fd3e5b225c851e08a28fa4820bbc73f
    role: context
  - path: pages/sequence-map.html
    sha256: e7d5663baf8c617f403610e42d47a7ff3a20b8a13c6380825d165c793f7364c9
    role: context
  - path: pages/traits/physiology/cystine_arylamidase_activity.html
    sha256: 596df3d6ad1c1f1294ed96a145abdd51bdf94f82b6d4a1e164b13a1a912c5fee
    role: context
  - path: pages/umap.html
    sha256: 2f32672ab090f3ecce846852e634e074596e4146c42c79a05cfeea52b28f46ce
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: e6aa04ba17eb40e029b71942ac77ab5949a86b5d8c350454cb38d3aecebe99bc
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: cb3192aa17a012d37b94fa1bc6afc8ef21b011bfcaac56785f657921a975d249
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e827959b57901229e1ecc4da0b25f25fb9daa109074b22d5d044214c821668a5
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ae6419962e2d9fc0f7ee51ac66496c161ef7b6a49f4ac63d30a5b84646882433
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f4f83bf94c2e309417f50a6d34d5ca6fbd53dc3088ca416b6f2996fd6537b2d
    role: context
  - path: research/cystine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 23dab9efe1824181db129651b2d8b39f931326a0eda71e29d78e3120da0909b8
    role: context
  - path: research/cystine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 6773df48b394b28245f93721674ac12f854353ce2d54485aea33b1b3116f707f
    role: context
  - path: research/cystine_arylamidase_activity-mechanism-followup-2026-12-19.json
    sha256: 157dc3b1464d16acde478ef211cc8fd4e4dd88e18232106e0433d9e150a7cfee
    role: context
  - path: research/cystine_arylamidase_activity-mechanism-followup-2026-12-19.md
    sha256: c6ed05527c0ee355fbcfd6bcd0cc5d575c8c934f55a7806a093c494db735685f
    role: context
  - path: research/cystine_arylamidase_activity-reporter-research-2026-12-26.md
    sha256: 3741845c6cbc8157662c08908eee487edfc88970435e29e5ff6760155ea6f111
    role: context
  - path: research/cystine_arylamidase_activity-reporter-sources-2026-12-26.json
    sha256: 3e2d3c65cfae3f9464de13e07dd037fee1d716cc928d39021cee795f2418fce6
    role: context
  - path: reviews/structured/20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap/review.md
    sha256: 1caae1426243d708e90e68b03faca05e2e58b89587d37ca3ac09e38d19ba88be
    role: context
  - path: reviews/structured/20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap/review.yaml
    sha256: e93f41f6bbdc7e0effabded259804dd01ed350f10432c63bd8bc0aa681c3d4fb
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_cystine_arylamidase_activity_trait.py
    sha256: e14b298a0e556211b04811b1e3b5483c91f10b69ea87e72edbf8882ae9795a39
    role: context
  - path: scripts/audit_canonical_examples.py
    sha256: 3b334e4ec3a5ee2b1c8af589354d400a8ae7c3fbc0d66f574b74345546147701
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
    role: context
  - path: src/traitmech/templates/trait.html
    sha256: 49e519b93780a671f24d1bbe8b0bb5074bbb1a584fd832717d2e703ea0f927d1
    role: context
  - path: src/traitmech/validation/pathway_links.py
    sha256: 0e0c97a353437fa9214347a75dc8596d0f56c4e984c6d208a326d8f3246bd470
    role: context
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_audit_predicate_domains.py
    sha256: b0caff744a3f15038264a208dc795c2f91696ccd53dc83c80b2ad54dbfcc4ab2
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_ground_causal_nodes.py
    sha256: ffabd715356cac3873189ab2382678404bcbcb44152b63ad61117c27c4c5d1fd
    role: context
  - path: tests/test_ground_causal_predicates.py
    sha256: 2263b2ac30e309f775341ec0e7c527a4fb61dede0bdf96592aaafdc07f40bb16
    role: context
  - path: tests/test_pathway_context_links.py
    sha256: 31b54cd0dd1b484229938b8c6e96639850765c9cdadb4ac1b0dfc6ea1a7fbc4d
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_qc_dashboard_artifacts.py
    sha256: 7fab998c66a53bf22f7ca5c1f8aef76cbc17be6a203f6d9ec7f26f06c842bf3d
    role: context
  - path: tests/test_readme_artifacts.py
    sha256: b9596dafa9cd2734e4c7436751f82817e5ec05ef93070f781b19995c33ee5b52
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/cystine_arylamidase_activity.yaml
  target_id: traitmech:000147
  label: cystine arylamidase activity
  ownership_note: Check whether the 1993 report identifies the purified yeast enzyme
    by a traceable accession or gene. Distinguish biochemical naming from protein
    identity.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the verified inventory. Protein use did not
    change.
  target_ids:
  - traitmech:000147
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000147
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    .temp/causal-20261210/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 947 records with
    graphs.
  target_ids:
  - traitmech:000147
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 321 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation and guarded writes.
  target_ids:
  - traitmech:000147
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000147
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000147
  command: just validate-strict data/traits/physiology/cystine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    Both example labels and identifiers were separately verified against the archived
    species entries.
  target_ids:
  - traitmech:000147
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: Eight excerpts matched their sources, including both new abstract excerpts.
    The record passed strict round-trip, graph, predicate, snippet and discussion
    checks. Both examples resolved against the archived species labels.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-yeast-m5-v1663/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified all input hashes and the earlier evidence, the two accession candidates,
    and the identities and formulas of the naphthylamides in the ChEBI snapshot.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-yeast-m5-v1663/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the example and source wording in the rendered page, the unchanged
    graph coverage, and the retained priority to build the missing graph.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-yeast-m5-v1663/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed on the source commit. Two existing warnings concern upstream
    catalog licensing.
  target_ids:
  - traitmech:000147
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 98 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-yeast-m5-v1663/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: pdf
  kind: primary_source
  reference: doi:10.1016/0014-5793(93)81566-i
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1016%2F0014-5793%2893%2981566-I
    — Printed pages 191, 194 and 195, especially Table IV and the end of the left
    column on page 195.
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: The purified preparation hydrolyzed the cystinyl reporter. The authors
    exclude identity with yscII and leave the molecular assignment unresolved.
  snapshot_sha256: 630339306fd7c88f5871cd6f3fc45f85e06c62e78200ae9e49227999e4f19b6a
- evidence_id: yeastnative
  kind: primary_source
  reference: doi:10.1016/0014-5793(93)81566-i
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8482390&retmode=xml
    — PMID 8482390, abstract.
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: The abstract identifies the yeast species, aminopeptidase yscXVI and cystinyl-4-nitroanilide.
    The PDF and abstract describe one experiment.
  snapshot_sha256: 3398c50a3a4d8ba573a0516d1380044f0ec9cafcf77d19916b27e95c4a0a0214
- evidence_id: taxonomy4932
  kind: database
  reference: source:uniprot:taxonomy-4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json — UniProt taxonomy 4932, name,
    rank and active flag.
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: The taxon identifies Saccharomyces cerevisiae at species rank.
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
- evidence_id: yscname
  kind: database
  reference: source:uniprotkb:pubmed-8482390-or-yscxvi
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28lit_pubmed%3A8482390%29%20OR%20%28protein_name%3A%22yscXVI%22%29&format=json&size=500
    — Saved UniProtKB query for PMID 8482390 or yscXVI, results array.
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: The archived query returned no entries. Suggested alternate names cannot
    establish identity.
  snapshot_sha256: c06b4f58409ec1ba5a9872b6fea6ff4dca176d5ccdba992d433e6075123d8999
- evidence_id: yscec
  kind: database
  reference: source:uniprotkb:saccharomyces-cerevisiae-cystinyl-aminopeptidase-or-ape1
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28taxonomy_id%3A4932%29%20AND%20%28ec%3A3.4.11.3%20OR%20ec%3A3.4.11.22%20OR%20protein_name%3A%22cystinyl%20aminopeptidase%22%29&format=json&size=500
    — Saved yeast aminopeptidase query, P14904 and its citation of PMID 2689224.
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: The entry connects APE1 with a paper on yscI. The enzyme under review is
    yscXVI.
  snapshot_sha256: 0e77b8b47e9089614096bba4e959c57828aed6ab7fca3c0821d8679aa67efe90
- evidence_id: ssapsearch
  kind: database
  reference: source:uniprot:streptomyces-septatus-aminopeptidase-query-20261213-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3A%22Streptomyces%20septatus%22%29%20AND%20%28protein_name%3Aaminopeptidase%29&format=json&size=25
    — UniProtKB Q75V72, entry 46, sequence 1.
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: The Streptomyces entry is unreviewed and lacks the proteome or experimental
    structure link required for a protein example.
  snapshot_sha256: d10182920200ab09800f7ccc80f7dff6056e8eef198ff508d5e729d7fa46bc6b
- evidence_id: arima2006web
  kind: primary_source
  reference: source:asm:arima2006-cystinyl-derived-text
  locator: https://journals.asm.org/doi/10.1128/AEM.01460-06 — Publisher-derived text,
    wild-type SSAP substrate comparison.
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: The oxidized reporter is called cystinyl-pNA. The reported activity does
    not identify an enzyme in the diagnostic isolates.
  snapshot_sha256: a606e3282d359e34f30745c00c9a92e62f8f581b30536250a1fff88109de6921
- evidence_id: ludfiani2024web
  kind: primary_source
  reference: source:vetworld:ludfiani2024-api-zym-derived-text
  locator: https://www.veterinaryworld.org/Vol.17/January-2024/16.pdf — Publisher-derived
    text, Table 1, cystine arylamidase row.
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: The assay list gives L-cystyl-2-naphthylamide without a registry number
    or explicit degree of amidation.
  snapshot_sha256: 8688a6239fa800e78afc7783bd06e7ce57280220a5a11f4cbc4ad7425aa9a506
- evidence_id: jiang2022xml
  kind: primary_source
  reference: doi:10.3389/fmicb.2022.1034816
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9659566/fullTextXML
    — Species description, CPCC 101083.
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: The description reports a positive diagnostic result.
  snapshot_sha256: ac8c89d26aad4351a18632210a0bbe99ef62f1c448b9b7df4ff5827c35ec7290
- evidence_id: jiang2023xml
  kind: primary_source
  reference: doi:10.3389/fmicb.2023.1285950
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10565564/fullTextXML
    — Corrigendum, corrected species description.
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: The correction gives KCTC 62854 and retains the positive activity.
  snapshot_sha256: 5cf73933c9f4b368a4b926329c3c11a46a2c1a13e2b1a2fc210f704ab4fb07fa
- evidence_id: taxonomy2498453
  kind: database
  reference: source:uniprot-taxonomy:2498453-json
  locator: https://rest.uniprot.org/taxonomy/2498453.json — UniProt taxonomy 2498453,
    name, rank and active flag.
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: The original example names Geminicoccus harenae at species rank.
  snapshot_sha256: d352b98967999e82cce4548fcccc9a61fef61ec70ec9855baf62b8e64f84dc1d
- evidence_id: jin2014pdf
  kind: primary_source
  reference: doi:10.2323/jgam.60.59
  locator: https://www.jstage.jst.go.jp/article/jgam/60/2/60_59/_pdf — Table 1 and
    species description.
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: The text confirms diagnostic arylamidase activity without identifying the
    protein.
  snapshot_sha256: 8a5fbd2c3aa43807ed0b916d26072103eab7a409cdf4b07419c09b39fd8379c7
- evidence_id: chebi
  kind: authority
  reference: ChEBI 254
  locator: CHEBI:90427 and CHEBI:90428, names, formulas and functional parent
  accessed_at: '2026-12-26T11:40:39Z'
  support: supports
  summary: Two distinct entries share L-cystine as functional parent. The monoamide
    and diamide differ in formula and number of naphthylamide groups.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
assessments:
- assessment_id: phenotype
  area: identity
  topic: Does the yeast observation meet the definition?
  outcome: supported
  summary: The purified preparation hydrolyzed a cystine arylamide. The paper names
    the species and distinguishes this activity from other aminopeptidases. The example
    concerns the measured synthetic reporter. The authors leave the physiological
    function open.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - pdf
  - yeastnative
  - taxonomy4932
- assessment_id: reporter
  area: evidence
  topic: Which substrate did the yeast study measure?
  outcome: supported
  summary: The abbreviation key and Table IV identify cystinyl-4-nitroanilide as the
    reference substrate for comparing relative hydrolysis. The table shows higher
    activity on several other substrates. It does not establish how many groups were
    cleaved per molecule. The PDF and the abstract are representations of one paper.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - pdf
  - yeastnative
- assessment_id: identity
  area: grounding
  topic: Does the comparison identify an accession for yscXVI?
  outcome: supported
  summary: The paper explicitly excludes yscII after reporting activity in a strain
    deficient in that enzyme. The earlier yeast database search found P14904, which
    cites a structural gene paper on yscI. These Roman numerals refer to different
    designations. The comparison with yscII does not settle yscI. The saved search
    for the paper or yscXVI returned no protein entry.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - pdf
  - yscname
  - yscec
- assessment_id: chemistry
  area: grounding
  topic: Can the assay label ground a unique chemical?
  outcome: supported
  summary: The diagnostic reagent label lacks an explicit count of naphthylamide groups.
    CHEBI:90427 names the monoamide and CHEBI:90428 names the diamide. Neither can
    be selected from this wording. The nitroanilide in the yeast study is chemically
    distinct from both.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - ludfiani2024web
  - chebi
  - pdf
- assessment_id: examples
  area: scope
  topic: What does a positive diagnostic result establish?
  outcome: supported
  summary: The original description and correction support Geminicoccus harenae and
    the corrected KCTC 62854 alias. The other diagnostic study also reports activity.
    A positive signal cannot identify the yeast preparation or the Streptomyces enzyme
    in those isolates. Both canonical examples name species, with different evidence
    for their activities.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - jiang2022xml
  - jiang2023xml
  - taxonomy2498453
  - jin2014pdf
  - yeastnative
  - taxonomy4932
- assessment_id: graph
  area: graph
  topic: Does either preparation support a molecular graph?
  outcome: supported
  summary: The yeast measurements identify an activity without a traceable sequence
    assignment. Wild-type SSAP also hydrolyzed an oxidized reporter. Q75V72 is unreviewed
    and lacks a proteome or experimental PDB link in the saved entry. The observation
    concerns enzyme catalysis and cannot support a physical mechanism exception.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - pdf
  - arima2006web
  - ssapsearch
  - yscname
  - yscec
findings:
- finding_id: protein-gap
  issue_key: cystine-arylamidase-protein-and-reporter-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Reporter turnover lacks a verified protein example for a causal graph
  description: The yeast enzyme has no established accession in the reviewed sources.
    The bacterial reference lacks the supporting links for an unreviewed protein.
    The diagnostic substrate remains ambiguous.
  target_ids:
  - traitmech:000147
  field_paths:
  - causal_graphs
  - discussions#cystine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - pdf
  - yscname
  - yscec
  - ssapsearch
  - chebi
  - ludfiani2024web
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: verify-reporter-enzyme
  description: Check for a direct sequence assignment to a microbial enzyme with demonstrated
    activity on a defined cystine arylamide.
  finding_ids:
  - protein-gap
  target_ids:
  - traitmech:000147
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the accession, species and eligibility against the enzyme study. A shared
    substrate or similar name alone cannot identify yscXVI.
  - Match the reporter and products to the observed activity. Keep the diagnostic
    reagent unspecified unless its degree of amidation can be verified.
links:
- research/cystine_arylamidase_activity-reporter-sources-2026-12-26.json
- research/cystine_arylamidase_activity-reporter-research-2026-12-26.md
- history/records/cystine_arylamidase_activity/2026-12-26T114146Z-codex-f0c68d.yaml
- reviews/structured/20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap/review.yaml
- research/cystine_arylamidase_activity-causal-sources-2026-12-13.json
- research/cystine_arylamidase_activity-mechanism-followup-2026-12-19.json
limitations:
- The yeast paper describes activity on a synthetic nitroanilide. It does not identify
  a gene, specify how many bonds were cleaved per molecule or compare the diagnostic
  naphthylamide.
- The diagnostic reagent name does not establish an exact structure. The two ChEBI
  entries are alternatives for comparison only. The evidence does not assign an enzyme
  to the diagnostic isolates.
- The older diagnostic table and SSAP article were available as derived text. The
  yeast comparison used the original printed pages. The prior query result is bounded
  to its archived scope.
- The local catalog returned zero matches. Earlier receipts for the yeast PDF and
  species entry indicate pending publication. No remote recheck was made.
tags:
- microbiology
- physiology
- aminopeptidase
```
