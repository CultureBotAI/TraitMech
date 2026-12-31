# Autophagic glycogen degradation: stronger assay evidence and unresolved polymer hydrolysis

- Review: 20261214T021901Z-glycogen-delivery-storage-and-hydrolysis-gap
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T00:41:14Z
- Finished UTC: 2026-12-14T02:19:01Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Inspect complete main text and original figures for three yeast studies and native abstracts for two older studies. Separate cargo delivery, reporter cleavage, synthesis and storage from glycogen hydrolysis. Retain the unresolved endpoint bridge without adding a causal graph.

## Scope And Provenance

Complete maintained graphless record, its definition/evidence/discussions/history and rendered products. Detailed main-paper review of three yeast studies plus bounded native abstract evidence from two studies.

Selection: One microbial glycogen-degradation record; evidence-limited coverage is separate from completed causal graphs.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c5b5daf2f3b9b0644b9bc5b514f28b078f6787e4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000647 | data/traits/physiology/autophagic_glycogen_degradation.yaml | maintained | autophagic glycogen degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| report-exact-synonyms | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| check-pathway-links | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| apply-pathway-context-links | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-graphs | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-graph-protein-taxa | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-predicate-domains | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-snippets | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-uniprot | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| ground-nodes | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| ground-predicates | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-proposals | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| check-biolink-coverage | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| gen-pages | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| gen-priority-dashboard | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| gen-discussions-data | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| validate-history | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| validate-products | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-writers | passed | True | traitmech:000647 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| qc | passed | True | traitmech:000647 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000647 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000647 | Corrected evidence and gaps render accurately; unchanged definitions, protein uses, mappings and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000647 | Seven original objects from five studies and five short evidence excerpts verify locally; actual publication receipts distinguish shared from pending. |
| candidate-science | passed | True | traitmech:000647 | Focused maintained schema, graph, grounding, snippet and discussion checks passed for the graphless correction. |

## Scientific And Domain Assessments

### Explicit degradation endpoint

identity: supported. Targets: traitmech:000647.

The existing definition narrows the broad autophagy phenotype to intracellular glycogen degradation. Delivery/storage usage of glycophagy is not silently normalized to that endpoint. Existing GO scope discussion is preserved rather than represented as a fresh ontology lookup.

### Delivery and reporter-protein processing

evidence: supported. Targets: traitmech:000647.

Complete native main text and original Figures 1-6 distinguish Atg1-dependent delivery from Pep4/Prb1-dependent reporter cleavage. Glg1 extraction, same-promoter reporter comparisons, independent-versus-technical replicates and PPY12h versus GS115-derived stocks bound the inference. Iodine synthesis controls and GFP processing do not directly establish glycogen hydrolysis.

### Conditional neutral cargo and engineered reporters

evidence: supported. Targets: traitmech:000647.

The original PDF main text, Methods/Table 1 and Figures 1-7 support the stated reporter behavior under nitrogen starvation. Early puncta loss, non-autophagic mCherry products, expression differences and distinct genetic backgrounds are retained. The human CBM20 domain is an engineered reporter, and WT/glg1 comparisons are not equivalence tests. Same-group studies do not supply independent-laboratory replication.

### A storage-preservation result is not a positive hydrolysis edge

graph: supported. Targets: traitmech:000647.

Isoda main text and original Figures 1-7 establish conditional sequestration and reporter outcomes. Figure 7E shows faster whole-cell glycogen loss after ATG45 deletion during sporulation, with OD600 normalization and n=2. That supports a storage boundary. Lysate co-sedimentation/co-IP are not purified direct binding; native-promoter plasmid expression differs from chromosomal expression.

### Sga1 and glycogen-pool leads remain bounded

evidence: supported. Targets: traitmech:000647.

Fresh native PubMed Deng metadata contains the scientific abstract, while Wang NCBI XML explicitly omits the article body. Sga1/autophagy and engineered rescue are retained as source-attributed leads; stock/construct details, primary Methods and figures remain uninspected. Distinct glycogen pools are proposed rather than proven from these abstract representations.

### Delivery-to-polymer-hydrolysis bridge remains unresolved

completeness: concern. Targets: traitmech:000647.

The inspected direct measurements do not yet supply a complete source-specific mechanism for the defined degradative endpoint. No natural or engineered canonical example or native protein reference is invented. This is a curation gap, not a finding that microbial autophagic glycogen degradation does not occur.

### Original representations and unresolved source discrepancies

evidence: supported. Targets: traitmech:000647.

Seven originals represent five studies. All main figures of three 2024 papers were inspected; uninspected supplements/raw data remain explicit. Isoda plot/caption n=55/n=52 and 1-122/1-123 construct labels are retained without repair. Missing-font diagnostics are recorded and readable PDF panels cross-checked with JATS.

### Validated mutation with honest incomplete coverage

provenance: supported. Targets: traitmech:000647.

The guarded writer and both histories, maintained regeneration and exact-source full QC passed. Five excerpts verify against selected originals. Library receipts retain actual shared versus pending publication; failed retrieval is not remote absence. CBORG budget exhaustion and exact configured Zotero-path absence are bounded access findings, not comprehensive source-absence claims.

## Findings

### glycogen-hydrolysis-bridge: Source-specific endogenous glycogen-hydrolysis mechanism remains unresolved

major / open / confirmed; issue key: autophagic-glycogen-degradation-endogenous-polymer-hydrolysis-gap.

Delivery, reporter cleavage and conditional glycogen preservation are supported, but the inspected sources do not yet establish the complete causal bridge to endogenous polymer degradation under a defined microbial condition. Abstract-level Sga1 leads require primary Methods/construct inspection and qualified protein references. No graph is added and this review is not complete graph coverage.

## Recommended Actions And Acceptance Checks

### resolve-polymer-degradation

Resolve a source-specific microbial autophagy-to-glycogen-hydrolysis mechanism and direct phenotype exemplar before constructing causal edges.

- Inspect primary Methods, original figures and construct/stock provenance for the Sga1 leads or another direct microbial degradation study.
- Keep endogenous polymer loss and hydrolysis distinct from reporter cleavage, glycogen synthesis, vacuolar delivery and storage preservation.
- Verify each native taxon-paired protein reference and retain species, genotype, compartment, nutrient state and engineered-versus-natural scope.
- Use guarded writing, both histories, maintained product regeneration, full QC and a new scientific review; retain the evidence-limited disposition until the endpoint bridge is supported.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:glycoph-deng2010:pubmed-metadata; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=20383057&amp;retmode=xml | supports | DOI/PMID-matched native PubMed XML scientific abstract, title, article dates, author metadata and identifiers inspected. No full article, original figure, supplement or exact assay-stock/construct authentication. |
| source-2 | doi:10.3390/cells13060467; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10969688/fullTextXML | supports | Native metadata and license, scientific abstract, complete Introduction, Methods including Table1, all four Results subsections and embedded Figure1-6 captions, complete Discussion/Conclusions, supplement description, data-availability and conflicts statements were read. References were checked only for selected leads. Original figure pixels, FigureS1 supplement, raw data and cited prior protocols remain uninspected. |
| source-3 | doi:10.3390/cells13060467; https://pmc-oa-opendata.s3.amazonaws.com/PMC10969688.1/PMC10969688.1.pdf?md5=4df99a3e73125988639fdd4a1b63ff06 | supports | Original publisher PDF cover/DOI and six main figures on PDF pages5,6,8,9,10,11 visually inspected, with all associated captions and adjacent interpretation checked against the already read complete native JATS. Native cloudMD5 and localSHA256 verify. FigureS1 supplement and raw data remain uninspected. |
| source-4 | doi:10.3390/ijms252111772; https://pdfs.semanticscholar.org/0b5d/5ad637ea4c044e974f0a204712c6357d4bbc.pdf | supports | Original eighteen-page publisher PDF identity and license; scientific abstract, complete Introduction, Results2.1-2.6, Discussion, Methods4.1-4.6 including all Table1 rows, Conclusions, data availability and conflict statements read. Original main Figures1-7 were visually inspected on PDF pages3,4,6,8,9,11,12. Supplement FigureS1, all cited protocols, raw data and remaining bibliography are uninspected. |
| source-5 | doi:10.1016/j.isci.2024.109810; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11145338/fullTextXML | supports | Native article identity/license, complete Summary/Introduction, Results2.1-2.7 and embedded Figure1-7 captions, Discussion/Limitations, all STARMethods4.1-4.5 including key-resource and model/plasmid/assay/statistics sections, data availability/conflicts and supplement descriptions read. Selected references21,22,24,63 checked as leads. Original figure pixels, FiguresS1-S7 and TablesS1-S3, other cited sources and raw data remain uninspected. |
| source-6 | doi:10.1016/j.isci.2024.109810; https://pmc-oa-opendata.s3.amazonaws.com/PMC11145338.1/PMC11145338.1.pdf?md5=d5286b18ebdc8ff46971663496c7c74d | supports | Original publisher PDF cover/DOI and main Figures1-7 on PDF pages3,5,7,8,9,10,12 visually inspected, including panel labels/controls and captions cross-checked with complete native JATS. Renderer font diagnostics are retained; readable panels support the listed qualitative observations, not a claim of flawless glyph extraction. Original supplements/stock tables and raw data remain uninspected. |
| source-7 | source:glycoph-wang2001:pmc-metadata; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=87294 | supports | Native NCBI PMC XML metadata and scientific abstract inspected. The response explicitly omits full text under publisher restrictions and contains no body. Reuse the exact previously acquired object as an artifact; do not relabel it full text. No original figures or Methods inspected. |

## Limits And Additional Notes

- The record remains evidence-limited with no causal graph or canonical example. Definition, definition source, parent, identifier and PROPOSED disposition are retained. Author self-review is not independent scientific sign-off.
- Seven selected original objects represent five studies: native XML and original PDF for Cells 2024 and Isoda 2024, original PDF for IJMS 2024, and native scientific abstracts/metadata for Deng 2010 and Wang 2001. Duplicate representations are not independent experiments. Five short literal excerpts verify against the retained originals.
- Complete main text and Methods were read for the three 2024 studies, and all their main figures were visually inspected. Cells and IJMS Figure S1 and raw data were not inspected. Isoda Figures S1-S7, supplemental strain/primer/plasmid tables and raw data were not inspected. Main-text stock descriptions are distinguished from authenticated physical stocks or complete constructs.
- The Cells study separates Atg1-dependent reporter delivery from Pep4/Prb1-dependent reporter proteolysis. Same-promoter Glg1/Y212F/Pgk1 comparisons support the stated conditional nonselectivity more directly than Atg11 independence alone. TCA under-recovers glycogen-bound Glg1. Figure 6b omits bound Glg1 from its cleavage ratio and Figure 6c compares normalized free GFP from Glg1/Y212F, excluding more abundant Pgk1. Equal culture volumes are not biomass normalization.
- IJMS Gsy1 and human STBD1-CBM20 reporters support conditional reporter behavior in K. phaffii; they do not establish a native human receptor mechanism in yeast. Early puncta disappearance is autophagy-independent, marked non-autophagic mCherry products are excluded from flux interpretation, and WT/glg1 comparisons are not formal equivalence tests. Promoter-dependent expression differs at baseline. The Cells and IJMS studies share a research group and do not constitute independent-laboratory replication.
- K. phaffii PPY12h and GS115-derived mutant stocks have distinct backgrounds. Two-day YPD iodine assays establish synthesis-related phenotypes, not glycogen hydrolysis during SD-N starvation. Replicate counts retain independent-experiment versus technical-duplicate distinctions. Vacuolar reporter proteolysis is not itself evidence of glycogen glycosidase activity or vacuolar glucose release.
- Isoda Atg45-dependent sequestration and GFP processing during prolonged starvation are distinct from polymer hydrolysis. In sporulating cells, Figure 7E shows faster whole-cell glycogen loss after ATG45 deletion, with OD600 normalization and n=2; this is a storage-preservation boundary. Figure 7D does not demonstrate significant mating-type-dependent transcript induction. Protein abundance, starvation and sporulation are separate comparisons.
- Isoda lysate co-sedimentation and co-immunoprecipitation are not purified direct-binding assays. The C-terminal helix is predicted and its mutational/localization tests are not liposome reconstitution. Figure 2C has a 48-hour sample-size discrepancy between plot n=55 and caption n=52. Figure 6A mixes 1-122 and 1-123 labels. These discrepancies are retained without inventing a corrected construct or sample size. Aspergillus amyloglucosidase is an ex-vivo measurement reagent, not an identified native actor.
- Poppler reported missing Adobe-Japan1/G1 font resources for the Isoda PDF. Readable original panels were cross-checked against native JATS. No flawless extraction, missing-glyph interpretation, quantitative image digitization or raw-data reanalysis is claimed.
- Deng 2010 was inspected through its DOI-matched native PubMed scientific abstract. Its Sga1/autophagy result and engineered cytoplasmic rescue remain abstract-level leads. Selected legal publisher/repository PDF requests failed. Wang 2001 native NCBI XML explicitly withholds the body under publisher restrictions; only its scientific abstract and metadata were read. Proposed distinct glycogen pools are not promoted to proven pathways. Complete Methods, original figures and exact constructs from these two papers remain unresolved.
- Current PMC cloud metadata and exact object checksums supplied the licensed 2024 PDFs after older access routes failed. This is anonymous public access, not a paid cloud request. A metadata retracted=false flag is not exhaustive correction or retraction clearance. Failed catalog retrieval does not establish remote absence, and pending library publication is not labeled shared.
- The configured Zotero root was absent at its exact configured path; no all-machine library absence is claimed. Previously exhausted CBORG Tavily, Valency and Context7 budgets are documented by retained failure receipts; this record does not claim new successful calls. Web discovery, native public sources, LBNL access diagnostics and the configured literature CLI supplied the reviewed evidence. No paid research, outbound message, PR or merge was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T021901Z-glycogen-delivery-storage-and-hydrolysis-gap
kind: record
repository: culturebotai/TraitMech
title: 'Autophagic glycogen degradation: stronger assay evidence and unresolved polymer
  hydrolysis'
started_at: '2026-12-14T00:41:14Z'
finished_at: '2026-12-14T02:19:01Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Inspect complete main text and original figures for three yeast studies and
  native abstracts for two older studies. Separate cargo delivery, reporter cleavage,
  synthesis and storage from glycogen hydrolysis. Retain the unresolved endpoint bridge
  without adding a causal graph.
source:
  git_revision: c5b5daf2f3b9b0644b9bc5b514f28b078f6787e4
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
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
  - path: app/dashboard/priority.html
    sha256: 9631d6d490b87f11c7724e07c18331f80a9172b40c90e4ac64c5725c6ee650e6
    role: context
  - path: app/dashboard/priority.json
    sha256: f4c172bb11170f6d9cacc5309ff30e566b1b016a438920f392c224142386f22d
    role: context
  - path: app/discussions/data.js
    sha256: d7ec4f4b003f4d96550019cd343c06052ea8b40bff343f0e8301f8de400689db
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    sha256: 1372dcccfa0cd8f615d910e1d9e6eb713dc660b718d5ef4fa19dd47ab7475b22
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-14T015358Z-codex-e7af2b.yaml
    sha256: c5e887ac63aeb59fb02c60f12ae5237e67ef170d1fb29c1785181258488ab9d3
    role: context
  - path: pages/browse.html
    sha256: dc24328221e0ac0770d336731c5fad9774823e0f4b0f607181bd207f59e84f04
    role: context
  - path: pages/category/physiology.html
    sha256: 89dc4b71b1711218486da8eef3df1d83f168ba6521f8a6f8b59b77f0f646d86d
    role: context
  - path: pages/data/traits.json
    sha256: 0ffee2db831fa05b9601ea66bb2888635885611e36967906c14bb6c349219394
    role: context
  - path: pages/traits/physiology/autophagic_glycogen_degradation.html
    sha256: f84940fa43e01e99f6108371e0431a4dfa1d5051aa2084a9ec9f6f0f7b156082
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 549ca66a9f0f36884989240e3e43b4a9f57d3ac7040812a597ef0f6dda495a9e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: ac0c5775fe3d7e087f75e0bf59811d20d3c244ed9ce6588e1a9c7292d1f3812c
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 837c2d850f1ea5586ea1bb6923437e0771a1a4a1651d806d8f372e9f708f2fde
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1643869f53f9aca00c4d15911cb82949fccc80ee431cb58e815ba1747efcaef1
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 780f6a4720bef80164bbe59fc0f6e0847ddb2f2432aa36f8daaa7d9d7c84c3f8
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 21a1e3dd082019401a3bf882bac4f7bc83b512230477c85a8cd56cda56e7674c
    role: context
  - path: research/autophagic_glycogen_degradation-causal-research-2026-12-13.md
    sha256: cab5bb39d58cd1ba9f1fa15fe7e80b2772ed0106b1be73451d6b8a73331d4ddd
    role: context
  - path: research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
    sha256: 781f9570105a035a3a118a35b2f61ca5186bade8ed1ad42d061eecbba6f2b853
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000647
  path: data/traits/physiology/autophagic_glycogen_degradation.yaml
  label: autophagic glycogen degradation
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    role: authoritative trait record
  ownership_note: Guarded evidence and discussion update, with append-only history
    and regenerated products. Definition, parent, identifier and PROPOSED disposition
    are retained.
scope:
  description: Complete maintained graphless record, its definition/evidence/discussions/history
    and rendered products. Detailed main-paper review of three yeast studies plus
    bounded native abstract evidence from two studies.
  selection: One microbial glycogen-degradation record; evidence-limited coverage
    is separate from completed causal graphs.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000647
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Deng 2010 and Wang 2001 complete Methods, figures and constructs; 2024
      supplemental tables/figures and raw data beyond the explicitly inspected main-paper
      scope.
  - target: Unestablished endpoint
    reason: Complete source-specific causal chain from autophagic glycogen delivery
      to endogenous polymer hydrolysis, qualified protein references and a directly
      supported canonical phenotype exemplar.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000647
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000647
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000647
  command: uv run --offline python .temp/causal-20261210/inspect_glycoph_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Corrected evidence and gaps render accurately; unchanged definitions, protein
    uses, mappings and ontology lock are preserved.
  target_ids:
  - traitmech:000647
  command: uv run --offline python .temp/causal-20261210/verify_glycoph_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Seven original objects from five studies and five short evidence excerpts
    verify locally; actual publication receipts distinguish shared from pending.
  target_ids:
  - traitmech:000647
  command: uv run --offline python .temp/causal-20261210/verify_glycoph_sources.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed for the graphless correction.
  target_ids:
  - traitmech:000647
  command: uv run --offline python .temp/causal-20261210/check_glycoph_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:glycoph-deng2010:pubmed-metadata
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20383057&retmode=xml
  accessed_at: '2026-12-14T01:29:32.448557Z'
  support: supports
  summary: DOI/PMID-matched native PubMed XML scientific abstract, title, article
    dates, author metadata and identifiers inspected. No full article, original figure,
    supplement or exact assay-stock/construct authentication.
  snapshot_sha256: 5bc308276a691c52cfc87e80324c47ab169e669724cfc311602c2dc8cf97ce36
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.3390/cells13060467
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10969688/fullTextXML
  accessed_at: '2026-12-14T00:49:25.139786Z'
  support: supports
  summary: Native metadata and license, scientific abstract, complete Introduction,
    Methods including Table1, all four Results subsections and embedded Figure1-6
    captions, complete Discussion/Conclusions, supplement description, data-availability
    and conflicts statements were read. References were checked only for selected
    leads. Original figure pixels, FigureS1 supplement, raw data and cited prior protocols
    remain uninspected.
  snapshot_sha256: b0e0a600f2acd1820a617f5caf213a312950c3da53bffd1dc46fe9ef6a70b86d
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.3390/cells13060467
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10969688.1/PMC10969688.1.pdf?md5=4df99a3e73125988639fdd4a1b63ff06
  accessed_at: '2026-12-14T01:24:44.420870Z'
  support: supports
  summary: Original publisher PDF cover/DOI and six main figures on PDF pages5,6,8,9,10,11
    visually inspected, with all associated captions and adjacent interpretation checked
    against the already read complete native JATS. Native cloudMD5 and localSHA256
    verify. FigureS1 supplement and raw data remain uninspected.
  snapshot_sha256: b6347ba46f9a6723c39a11f223a464a82c4d088c43216a4c95384456dceecc81
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.3390/ijms252111772
  locator: https://pdfs.semanticscholar.org/0b5d/5ad637ea4c044e974f0a204712c6357d4bbc.pdf
  accessed_at: '2026-12-14T01:20:25.546809Z'
  support: supports
  summary: Original eighteen-page publisher PDF identity and license; scientific abstract,
    complete Introduction, Results2.1-2.6, Discussion, Methods4.1-4.6 including all
    Table1 rows, Conclusions, data availability and conflict statements read. Original
    main Figures1-7 were visually inspected on PDF pages3,4,6,8,9,11,12. Supplement
    FigureS1, all cited protocols, raw data and remaining bibliography are uninspected.
  snapshot_sha256: 2c5fc13743168b8e19854afc790d19723a185ea0f2c1f38f543818b631f03405
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1016/j.isci.2024.109810
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11145338/fullTextXML
  accessed_at: '2026-12-14T01:20:25.984776Z'
  support: supports
  summary: Native article identity/license, complete Summary/Introduction, Results2.1-2.7
    and embedded Figure1-7 captions, Discussion/Limitations, all STARMethods4.1-4.5
    including key-resource and model/plasmid/assay/statistics sections, data availability/conflicts
    and supplement descriptions read. Selected references21,22,24,63 checked as leads.
    Original figure pixels, FiguresS1-S7 and TablesS1-S3, other cited sources and
    raw data remain uninspected.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1016/j.isci.2024.109810
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11145338.1/PMC11145338.1.pdf?md5=d5286b18ebdc8ff46971663496c7c74d
  accessed_at: '2026-12-14T01:24:45.088835Z'
  support: supports
  summary: Original publisher PDF cover/DOI and main Figures1-7 on PDF pages3,5,7,8,9,10,12
    visually inspected, including panel labels/controls and captions cross-checked
    with complete native JATS. Renderer font diagnostics are retained; readable panels
    support the listed qualitative observations, not a claim of flawless glyph extraction.
    Original supplements/stock tables and raw data remain uninspected.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: source-7
  kind: primary_source
  reference: source:glycoph-wang2001:pmc-metadata
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=87294
  accessed_at: '2026-12-14T01:29:02.100533Z'
  support: supports
  summary: Native NCBI PMC XML metadata and scientific abstract inspected. The response
    explicitly omits full text under publisher restrictions and contains no body.
    Reuse the exact previously acquired object as an artifact; do not relabel it full
    text. No original figures or Methods inspected.
  snapshot_sha256: b6d6251f67a72d36aff90cb90b9df5689d8a6c413c8cc305b778074edcaa89b5
assessments:
- assessment_id: identity
  area: identity
  topic: Explicit degradation endpoint
  outcome: supported
  summary: The existing definition narrows the broad autophagy phenotype to intracellular
    glycogen degradation. Delivery/storage usage of glycophagy is not silently normalized
    to that endpoint. Existing GO scope discussion is preserved rather than represented
    as a fresh ontology lookup.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - source-1
  - source-5
- assessment_id: cells-reporters
  area: evidence
  topic: Delivery and reporter-protein processing
  outcome: supported
  summary: Complete native main text and original Figures 1-6 distinguish Atg1-dependent
    delivery from Pep4/Prb1-dependent reporter cleavage. Glg1 extraction, same-promoter
    reporter comparisons, independent-versus-technical replicates and PPY12h versus
    GS115-derived stocks bound the inference. Iodine synthesis controls and GFP processing
    do not directly establish glycogen hydrolysis.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - source-2
  - source-3
- assessment_id: ijms-reporters
  area: evidence
  topic: Conditional neutral cargo and engineered reporters
  outcome: supported
  summary: The original PDF main text, Methods/Table 1 and Figures 1-7 support the
    stated reporter behavior under nitrogen starvation. Early puncta loss, non-autophagic
    mCherry products, expression differences and distinct genetic backgrounds are
    retained. The human CBM20 domain is an engineered reporter, and WT/glg1 comparisons
    are not equivalence tests. Same-group studies do not supply independent-laboratory
    replication.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - source-4
- assessment_id: atg45-storage
  area: graph
  topic: A storage-preservation result is not a positive hydrolysis edge
  outcome: supported
  summary: Isoda main text and original Figures 1-7 establish conditional sequestration
    and reporter outcomes. Figure 7E shows faster whole-cell glycogen loss after ATG45
    deletion during sporulation, with OD600 normalization and n=2. That supports a
    storage boundary. Lysate co-sedimentation/co-IP are not purified direct binding;
    native-promoter plasmid expression differs from chromosomal expression.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - source-5
  - source-6
- assessment_id: primary-abstracts
  area: evidence
  topic: Sga1 and glycogen-pool leads remain bounded
  outcome: supported
  summary: Fresh native PubMed Deng metadata contains the scientific abstract, while
    Wang NCBI XML explicitly omits the article body. Sga1/autophagy and engineered
    rescue are retained as source-attributed leads; stock/construct details, primary
    Methods and figures remain uninspected. Distinct glycogen pools are proposed rather
    than proven from these abstract representations.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - source-1
  - source-7
- assessment_id: endpoint-gap
  area: completeness
  topic: Delivery-to-polymer-hydrolysis bridge remains unresolved
  outcome: concern
  summary: The inspected direct measurements do not yet supply a complete source-specific
    mechanism for the defined degradative endpoint. No natural or engineered canonical
    example or native protein reference is invented. This is a curation gap, not a
    finding that microbial autophagic glycogen degradation does not occur.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-5
  - source-7
- assessment_id: source-fidelity
  area: evidence
  topic: Original representations and unresolved source discrepancies
  outcome: supported
  summary: Seven originals represent five studies. All main figures of three 2024
    papers were inspected; uninspected supplements/raw data remain explicit. Isoda
    plot/caption n=55/n=52 and 1-122/1-123 construct labels are retained without repair.
    Missing-font diagnostics are recorded and readable PDF panels cross-checked with
    JATS.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - source-3
  - source-4
  - source-6
- assessment_id: provenance
  area: provenance
  topic: Validated mutation with honest incomplete coverage
  outcome: supported
  summary: The guarded writer and both histories, maintained regeneration and exact-source
    full QC passed. Five excerpts verify against selected originals. Library receipts
    retain actual shared versus pending publication; failed retrieval is not remote
    absence. CBORG budget exhaustion and exact configured Zotero-path absence are
    bounded access findings, not comprehensive source-absence claims.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-5
  - source-7
findings:
- finding_id: glycogen-hydrolysis-bridge
  issue_key: autophagic-glycogen-degradation-endogenous-polymer-hydrolysis-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Source-specific endogenous glycogen-hydrolysis mechanism remains unresolved
  description: Delivery, reporter cleavage and conditional glycogen preservation are
    supported, but the inspected sources do not yet establish the complete causal
    bridge to endogenous polymer degradation under a defined microbial condition.
    Abstract-level Sga1 leads require primary Methods/construct inspection and qualified
    protein references. No graph is added and this review is not complete graph coverage.
  target_ids:
  - traitmech:000647
  field_paths:
  - causal_graphs
  - discussions#autophagic-glycogen-degradation-assays-and-exemplars
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-5
  - source-7
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    role: authoritative trait record
actions:
- action_id: resolve-polymer-degradation
  description: Resolve a source-specific microbial autophagy-to-glycogen-hydrolysis
    mechanism and direct phenotype exemplar before constructing causal edges.
  finding_ids:
  - glycogen-hydrolysis-bridge
  target_ids:
  - traitmech:000647
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Inspect primary Methods, original figures and construct/stock provenance for the
    Sga1 leads or another direct microbial degradation study.
  - Keep endogenous polymer loss and hydrolysis distinct from reporter cleavage, glycogen
    synthesis, vacuolar delivery and storage preservation.
  - Verify each native taxon-paired protein reference and retain species, genotype,
    compartment, nutrient state and engineered-versus-natural scope.
  - Use guarded writing, both histories, maintained product regeneration, full QC
    and a new scientific review; retain the evidence-limited disposition until the
    endpoint bridge is supported.
links:
- research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
- research/autophagic_glycogen_degradation-causal-research-2026-12-13.md
- history/records/autophagic_glycogen_degradation/2026-12-14T015358Z-codex-e7af2b.yaml
limitations:
- The record remains evidence-limited with no causal graph or canonical example. Definition,
  definition source, parent, identifier and PROPOSED disposition are retained. Author
  self-review is not independent scientific sign-off.
- 'Seven selected original objects represent five studies: native XML and original
  PDF for Cells 2024 and Isoda 2024, original PDF for IJMS 2024, and native scientific
  abstracts/metadata for Deng 2010 and Wang 2001. Duplicate representations are not
  independent experiments. Five short literal excerpts verify against the retained
  originals.'
- Complete main text and Methods were read for the three 2024 studies, and all their
  main figures were visually inspected. Cells and IJMS Figure S1 and raw data were
  not inspected. Isoda Figures S1-S7, supplemental strain/primer/plasmid tables and
  raw data were not inspected. Main-text stock descriptions are distinguished from
  authenticated physical stocks or complete constructs.
- The Cells study separates Atg1-dependent reporter delivery from Pep4/Prb1-dependent
  reporter proteolysis. Same-promoter Glg1/Y212F/Pgk1 comparisons support the stated
  conditional nonselectivity more directly than Atg11 independence alone. TCA under-recovers
  glycogen-bound Glg1. Figure 6b omits bound Glg1 from its cleavage ratio and Figure
  6c compares normalized free GFP from Glg1/Y212F, excluding more abundant Pgk1. Equal
  culture volumes are not biomass normalization.
- IJMS Gsy1 and human STBD1-CBM20 reporters support conditional reporter behavior
  in K. phaffii; they do not establish a native human receptor mechanism in yeast.
  Early puncta disappearance is autophagy-independent, marked non-autophagic mCherry
  products are excluded from flux interpretation, and WT/glg1 comparisons are not
  formal equivalence tests. Promoter-dependent expression differs at baseline. The
  Cells and IJMS studies share a research group and do not constitute independent-laboratory
  replication.
- K. phaffii PPY12h and GS115-derived mutant stocks have distinct backgrounds. Two-day
  YPD iodine assays establish synthesis-related phenotypes, not glycogen hydrolysis
  during SD-N starvation. Replicate counts retain independent-experiment versus technical-duplicate
  distinctions. Vacuolar reporter proteolysis is not itself evidence of glycogen glycosidase
  activity or vacuolar glucose release.
- Isoda Atg45-dependent sequestration and GFP processing during prolonged starvation
  are distinct from polymer hydrolysis. In sporulating cells, Figure 7E shows faster
  whole-cell glycogen loss after ATG45 deletion, with OD600 normalization and n=2;
  this is a storage-preservation boundary. Figure 7D does not demonstrate significant
  mating-type-dependent transcript induction. Protein abundance, starvation and sporulation
  are separate comparisons.
- Isoda lysate co-sedimentation and co-immunoprecipitation are not purified direct-binding
  assays. The C-terminal helix is predicted and its mutational/localization tests
  are not liposome reconstitution. Figure 2C has a 48-hour sample-size discrepancy
  between plot n=55 and caption n=52. Figure 6A mixes 1-122 and 1-123 labels. These
  discrepancies are retained without inventing a corrected construct or sample size.
  Aspergillus amyloglucosidase is an ex-vivo measurement reagent, not an identified
  native actor.
- Poppler reported missing Adobe-Japan1/G1 font resources for the Isoda PDF. Readable
  original panels were cross-checked against native JATS. No flawless extraction,
  missing-glyph interpretation, quantitative image digitization or raw-data reanalysis
  is claimed.
- Deng 2010 was inspected through its DOI-matched native PubMed scientific abstract.
  Its Sga1/autophagy result and engineered cytoplasmic rescue remain abstract-level
  leads. Selected legal publisher/repository PDF requests failed. Wang 2001 native
  NCBI XML explicitly withholds the body under publisher restrictions; only its scientific
  abstract and metadata were read. Proposed distinct glycogen pools are not promoted
  to proven pathways. Complete Methods, original figures and exact constructs from
  these two papers remain unresolved.
- Current PMC cloud metadata and exact object checksums supplied the licensed 2024
  PDFs after older access routes failed. This is anonymous public access, not a paid
  cloud request. A metadata retracted=false flag is not exhaustive correction or retraction
  clearance. Failed catalog retrieval does not establish remote absence, and pending
  library publication is not labeled shared.
- The configured Zotero root was absent at its exact configured path; no all-machine
  library absence is claimed. Previously exhausted CBORG Tavily, Valency and Context7
  budgets are documented by retained failure receipts; this record does not claim
  new successful calls. Web discovery, native public sources, LBNL access diagnostics
  and the configured literature CLI supplied the reviewed evidence. No paid research,
  outbound message, PR or merge was made.
tags:
- microbiology
- glycogen
- autophagy
- evidence-gap
```
