# Mitophagy: conditional Atg43 adaptor mechanism in fission yeast

- Review: 20261214T042233Z-mitophagy-atg43-adaptor
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T03:06:32Z
- Finished UTC: 2026-12-14T04:22:33Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a representative Atg43 adaptor branch while distinguishing protein association, engineered tethering, selective reporter degradation and long-term regrowth.

## Scope And Provenance

Whole record and every four-node/three-edge graph element assessed, with one reviewed protein reference, one laboratory example, all six fresh excerpt occurrences, discussions, history and generated products. Three other legacy citations retain historical abstract-only scope.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9efb51b5bf09ca2e130386db6b0ef97d9d7fb25b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000639 | data/traits/physiology/mitophagy.yaml | maintained | mitophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000639 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000639 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000639 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000639 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000639 | Nine native objects, actual publication receipts and six bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000639 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000639 | One reviewed strain 972 Atg43 reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### A macro route within a route-inclusive phenotype

identity: supported. Targets: traitmech:000639.

The freshly inspected definition source supports selective mitochondrial degradation in fission yeast. The unchanged phenotype does not impose a membrane route, universal receptor or damaged-only substrate. GO:0000423 specifies the represented macro process and is not an exact phenotype synonym. Three other historical citations retain their original source scope.

### Atg43 enables adaptor activity; edge 0

graph: supported. Targets: traitmech:000639.

Mitochondrial topology/localization, Y28/I31 AIM perturbations, two-hybrid, crude-lysate coimmunoprecipitation and engineered retargeting support an adaptor function. The two-hybrid host is budding yeast, and coimmunoprecipitation is not purified affinity measurement. The native tethering interpretation does not imply whole-membrane reconstitution, exact stoichiometry or a directly observed phagophore force. Registry direct-interaction wording derives from the same study and supplies no independent assay.

### Adaptor activity contributes within turnover; edge 1

graph: supported. Targets: traitmech:000639.

AIM loss impairs processing despite detectable protein. GFP/GBP-Fis1 recruitment of truncated Atg43, an AIM-containing segment or Atg8 restores detectable processing during starvation. Unequal bands and construct expression preclude equal-flux or full-rescue claims. Several C-terminal tests coexpress C80 for growth, and Atg43 expression alone is insufficient. The original Figure 4F caption Atg40 wording differs from Atg43 panel labels. RO:0002418 captures contribution within an operating pathway.

### Degradative reporter controls support the phenotype bridge; edge 2

graph: supported. Targets: traitmech:000639.

Atg1 and Isp6 controls, matrix/inner/outer mitochondrial reporters, partial-allele complementation and separate cytoplasmic/ER controls support selective autophagic degradation. The original supplemental image A-I was inspected. Different reporter time courses are not matched numerical flux, and Tom70 loss retains weak processing. Localization, fragmentation and growth alone are insufficient, while complete organelle mass balance remains unmeasured.

### A qualified TFSP407 example

evidence: supported. Targets: traitmech:000639.

The full resource table identifies TFSP407 as h- ura4-D18 tuf1-mRFP::ura4. Figure 1A shows 12/24 h processing after EMM-to-EMM-N transfer, with routine culture at 30 C and Atg1/Isp6 controls in the supplement. Reported biological replication differs from microscopy cell counts. The species taxonomy establishes naming only; it does not authenticate the reporter stock or equate it to the strain 972 protein reference.

### Protein identity is separate from function and process

grounding: supported. Targets: traitmech:000639.

Reviewed O13709 entry 103/sequence 2 is a 244-residue strain 972 reference, taxon 284812 and proteome UP000002485; the live focused audit passes. IPR013898 supplies whole-family identity, without asserting universal AIM function from broad C-terminal conservation. GO:0140580 identifies the adaptor molecular function and GO:0000423 the macro process. Predicted transmembrane coordinates are not an atomically resolved boundary or exact historical stock sequence.

### Recent regulation remains qualified context

evidence: supported. Targets: traitmech:000639.

The complete 2026 main text and Methods describe Yta4/Ppa2 regulation with residual activity, partial rescue and tag-sensitive kinetics. Phosphorylation-to-Atg8 binding is proposed, the kinase is unresolved and the phosphatase assay uses lambda phosphatase rather than purified Ppa2 catalysis. Soluble truncation binding and competition do not establish native membrane stoichiometry or ATPase dependence. Original figure pixels and supplemental strain tables were not read. Wording and locator discrepancies remain explicit; no new regulatory edge depends on those uninspected panels.

### Verified native sources and exact-source validation

provenance: supported. Targets: traitmech:000639.

Nine native objects represent two primary studies and five database identities. Six fresh excerpts verify, including the shortened definition-source excerpt; three other legacy citations remain historical. Actual publication counts are {'pending': 8, 'shared': 1}; pending is not shared. Original bytes survive DOI normalization and the allowed taxonomy provenance-key correction. Guarded writing, both histories, maintained regeneration, target-scoped products and full exact-source QC pass. This is author self-review with PROPOSED status retained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.7554/elife.61245; https://pmc-oa-opendata.s3.amazonaws.com/PMC7609059.1/PMC7609059.1.xml?md5=eec167bd6ec0116cdcd7406de01e2d3f | supports | Native article identity, CC BY 4.0 license and scientific abstract, complete Introduction, all eight Results subsections and embedded main/supplement captions, Discussion, all nine Methods subsections, every Key Resources Table row, availability and competing-interest text were read. Reference-list sources were not independently retrieved. Original PDF or figure pixels, transparent reporting form, peer-review subarticles, raw blots, exact construct sequences and external linked protocols remain uninspected. The native XML includes more than the scientific main article; this is not a claim to have read every peer-review element. |
| source-2 | doi:10.7554/elife.61245; https://pmc-oa-opendata.s3.amazonaws.com/PMC7609059.1/PMC7609059.1.pdf?md5=96292aa8d38d7e2cd7fc0e109ed968d0 | supports | Original publisher PDF pages 1,3,5,7,9,11,13,14 visually inspected, covering identity and all main Figures 1-7. Complete scientific main text, Methods, captions and resource table were separately read in native JATS. The other 21 PDF pages were not visually inspected. |
| source-3 | source:mitoph-fukuda2020fig1supp1:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC7609059.1/elife-61245-fig1-figsupp1.jpg?md5=21b5d07b6e28a60ddbf98b18700458b2 | supports | The complete original JPEG of Figure 1 supplement 1 was visually inspected, including every labeled panel A-I and displayed time point; its caption was read in the native main JATS. No image editing, densitometry or reconstruction was performed. |
| source-4 | doi:10.1016/j.jbc.2026.111326; https://pmc-oa-opendata.s3.amazonaws.com/PMC13018932.1/PMC13018932.1.xml?md5=a93dd4fa9f0fe967117ca8ca8bfadba1 | supports | Native identity, CC BY-NC-ND 4.0 license, scientific abstract, complete introductory paragraphs, all ten Results subsections, all embedded main figure captions, Discussion, all ten Experimental Procedures subsections, availability and conflict statement read. Cited references and supplemental files were not independently inspected. |
| source-5 | source:uniprot:O13709-json; https://rest.uniprot.org/uniprotkb/O13709.json | context_only | Native identity, gene/ORF aliases, entry and sequence versions, complete sequence/checksum, comments, features, citation identifiers/titles and GO/InterPro/Pfam/proteome cross-references read. Referenced sources are not independently verified solely by this entry. |
| source-6 | source:interpro:IPR013898-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013898/ | context_only | Complete native metadata read, including identity, family type, members, hierarchy, GO annotations, description/check flags, literature and counters. Alignments, structural models and individual member functions were not inspected. |
| source-7 | source:ols:GO0140580-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0140580 | context_only | Complete native OLS term response read, including active identifier, label, descriptions, namespace, synonyms, definition citations and links. Hierarchy endpoints and cited sources were not independently inspected through this response. |
| source-8 | source:ols:GO0000423-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0000423 | context_only | Complete native OLS term response read, including active identifier, label, descriptions, namespace, synonyms, definition citations and links. Hierarchy endpoints and cited sources were not independently inspected through this response. |
| source-9 | source:uniprot-taxonomy:4896-json; https://rest.uniprot.org/taxonomy/4896.json | context_only | Complete native species response read: active status, rank, scientific/common names, parent, lineage, listed strains, links and counters. Linked collection pages and exact engineered stocks were not independently authenticated. |

## Limits And Additional Notes

- One representative Atg43-associated fission-yeast branch is covered. The microbial phenotype remains selective mitochondrial degradation without imposing a universal membrane route. GO:0000423 is a macro-process node, not an exact trait synonym. Definition, definition source, parent, identifier and PROPOSED status are unchanged.
- The 2020 native scientific main JATS, complete Methods and all 160 resource rows, including 129 strain rows, were read. Original PDF pages 1,3,5,7,9,11,13,14 were visually inspected, covering identity and all main Figures 1-7. The complete original Figure 1 supplement 1 JPEG panels A-I was inspected separately. Other supplemental figure pixels, reporting form, peer-review subarticles, exact stock sequences and raw blots remain outside this assessment. Earlier canaries state their inspection scope at acquisition time; the later PDF and supplemental-image assessments extend that scope explicitly.
- The partial atg43-1 allele retains a C-terminal product, while complete deletion also impairs vegetative growth. Native AIM Y28A/I31A perturbations retain detectable protein but impair reporter processing. Mitochondrial reporters, GFP-Atg8, cytoplasmic reporters and Yop1 use different time courses; visible signals do not establish matched quantitative flux. Tom70 deletion retains weak processing on long exposure.
- Fractionation, alkali extraction and protease protection support mitochondrial membrane localization and N-terminal accessibility, not an atomic transmembrane boundary or pure organelle preparation. Two-hybrid uses a budding-yeast host and coimmunoprecipitation uses crude fission-yeast lysates. Native tethering is an integrated functional interpretation, not a purified two-partner affinity or whole-membrane reconstitution measurement.
- GFP/GBP-Fis1 targeting of truncated Atg43, its 21-40 AIM-containing segment or Atg8 restores detectable reporter processing in starved cells. Unequal protein levels and weak rescue bands do not establish equal flux or pathway sufficiency. Several C-terminal assays coexpress a C80 fragment to preserve growth. The original Figure 4F caption says Atg40 where panel labels say Atg43; the Figure 5 supplement G prose/caption discrepancy remains unresolved without original panel inspection.
- MIM association, mitochondrial import and the distinct 165-184 growth function are not interchangeable with adaptor activity. Tom70 loss preserves mitochondrial Atg43 and leaves alternative topology, activation, partner or parallel mechanisms unresolved. Main Figure 7 regrowth, MitoSOX/MitoTracker signals and glycerol growth do not directly measure oxygen consumption, complete genome integrity or damaged-only selection.
- The qualified TFSP407 example is h- ura4-D18 tuf1-mRFP::ura4, with visible 12/24 h reporter processing after EMM-to-EMM-N transfer under routine 30 C culture. Atg1/Isp6 control assays support autophagic vacuolar processing. At least two biological replicates per experiment are stated; microscopy cell counts are distinct. This is a marked laboratory phenotype, not a natural-isolate prevalence estimate or authentication against strain 972.
- O13709 is a reviewed 244-residue strain 972/ATCC24843 reference, taxon 284812, entry 103/sequence 2 and proteome UP000002485. IPR013898 supplies Atg43 family identity; broad C-terminal conservation does not establish an identical AIM-dependent function across all members. GO:0140580 identifies adaptor activity separately from the GO:0000423 process. Species taxonomy 4896 supplies identity only.
- The 2026 main scientific text, captions, Discussion and complete Experimental Procedures were read; original figure pixels, supplemental Figures S1-S4 and Tables S1/S2 were not inspected. Yta4 loss delays phosphorylation and reporter processing, while residual activity and partial genetic rescue leave other effects unresolved. GFP tags alter growth or phosphorylation kinetics. Mutational migration shifts are not direct site-resolved phosphoproteomics, and aspartate substitutions are not phosphoserines.
- The 2026 proposed phosphorylation effect on Atg8 binding is not directly measured. The described phosphatase test uses lambda phosphatase, not reconstituted purified Ppa2 catalysis. Soluble recombinant Atg43/Yta4 fragments and competition pull-downs do not establish native membrane stoichiometry, equilibrium affinity or ATPase catalytic dependence. The upstream kinase and binding interfaces remain unresolved. Preserve Yta4 transmembrane-end, supplemental-figure locator and lysate-versus-band-shift wording discrepancies. Ten-day starvation followed by rich-medium regrowth differs from continued-starvation survival.
- Nine native objects comprise four representations of two primary studies and five protein/family/ontology/taxonomy responses. Duplicate representations are not independent studies. Six excerpt occurrences are freshly verified: 18 words from the 2020 study and two from the 2026 study. The definition-source excerpt is shortened and reverified; three other legacy sources retain historical abstract-only scope and are not freshly reacquired.
- A failed private preflight expected 19 words for the selected 2020 excerpts; the corrected verification establishes 18 words with all six literal matches intact. Both snapshots and the correction helper are retained. The library DOI identifier is normalized to lowercase doi:10.7554/elife.61245 after an initial failed preflight; original article bytes and metadata remain intact. The taxonomy request path identifier uses the allowed public provenance key id after a separate failed preflight. Actual receipts distinguish shared from durable local imports with pending publication; failed get and empty list do not prove remote absence.
- Bounded web discovery and retained CBORG Tavily/Valency/Context7 budget failures do not establish exhaustive literature or notice clearance. No paid research, author contact, independent scientific sign-off, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T042233Z-mitophagy-atg43-adaptor
kind: record
repository: culturebotai/TraitMech
title: 'Mitophagy: conditional Atg43 adaptor mechanism in fission yeast'
started_at: '2026-12-14T03:06:32Z'
finished_at: '2026-12-14T04:22:33Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Assess a representative Atg43 adaptor branch while distinguishing protein
  association, engineered tethering, selective reporter degradation and long-term
  regrowth.
source:
  git_revision: 9efb51b5bf09ca2e130386db6b0ef97d9d7fb25b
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
    sha256: 883efca88313beb5f3cf57bf0b24e9d4959e010d39b4688db44199d7250d5339
    role: context
  - path: app/dashboard/priority.json
    sha256: ec6efc8f5dc6ba97edf373f00f9fbbbc8ea63a934a3202ee6e7d63112fede257
    role: context
  - path: app/discussions/data.js
    sha256: f848681001b82a504c7715c51ee8c9f186fc50a7a5f0bddbac2773e7dfa724a9
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/mitophagy.yaml
    sha256: f398c2b9c8e3cba1d8f632452b43a0410eda0372d8eb8765128c5629d916df95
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
  - path: history/records/mitophagy/2026-12-14T035630Z-codex-3615d7.yaml
    sha256: 0d9ddd9c0fcaf335ed17649ad6007a580a642add25af7ad41efd2950a7ead978
    role: context
  - path: pages/browse.html
    sha256: 0c2d792d5fb8905044d7f4b2832d4f600414ab6c3a65b4715e43c2eb89a94080
    role: context
  - path: pages/category/physiology.html
    sha256: 6558452e4257f0004d379a9b62ed08adfa6968b63d8ac774102b7e17ed10c96a
    role: context
  - path: pages/data/traits.json
    sha256: 014fdc8df2ec8dad89334a345fb491b74311013e1cf3cc35e9c115105b2c1fe1
    role: context
  - path: pages/traits/physiology/mitophagy.html
    sha256: a1073a0bfd148f0d637ba03c6dabf21f7d735d54d2a31c5e45533636298183eb
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1e178d5bace8911214f77b5c3ac8454f38db0dc2f830f5239095ebc086c13cb4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d6d2c293bbf6227545f58c505f9bc53ad4a33fec5db3a280aab1a619f5119b61
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 599dcdd6a3b5ef25b7319567f70a934dac03d0c763e7a0bdaa75493926523986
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
    sha256: 0cee73429118ce64a26cf47f9e027fae9743620caa3e46382fa806a2517b8a18
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: b8f3578c53b96a511d6523115e30474d2b287bce850508cdec9d71f5c51855c3
    role: context
  - path: research/mitophagy-causal-research-2026-12-14.md
    sha256: d5bfc2ca5388c843c4e2c0224bf844230ddc6cd5a8e2647cc2ddb42539b43d9b
    role: context
  - path: research/mitophagy-causal-sources-2026-12-14.json
    sha256: 78dc3162124bd2dc35e2f25157beabc00f28a56c561754bbc7009f70a87444a9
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
- target_id: traitmech:000639
  path: data/traits/physiology/mitophagy.yaml
  label: mitophagy
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record and every four-node/three-edge graph element assessed,
    with one reviewed protein reference, one laboratory example, all six fresh excerpt
    occurrences, discussions, history and generated products. Three other legacy citations
    retain historical abstract-only scope.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000639
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Legacy source reacquisition
    reason: Three citations other than the refreshed definition source remain unchanged
      without fresh acquisition.
  - target: Uninspected primary material
    reason: Other 2020 supplemental figure pixels, transparent reporting form, peer-review
      subarticles and exact stock sequences; 2026 original figure pixels and supplemental
      strain/plasmid tables; raw measurements.
  - target: Unrepresented mechanisms
    reason: Micromitophagy, budding-yeast Atg32 and mammalian pathways; a universal
      receptor inventory, damaged-only selection, complete cargo mass balance and
      unresolved phosphoregulation edges.
  - target: Comprehensive surveillance
    reason: Bounded discovery and retained CBORG budget failures do not establish
      exhaustive literature or notice clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000639
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000639
  command: uv run --offline python .temp/causal-20261210/inspect_mitoph_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000639
  command: uv run --offline python .temp/causal-20261210/verify_mitoph_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Nine native objects, actual publication receipts and six bounded excerpts
    verified with representation limits.
  target_ids:
  - traitmech:000639
  command: uv run --offline python .temp/causal-20261210/verify_mitoph_sources_v2.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000639
  command: uv run --offline python .temp/causal-20261210/check_mitoph_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed strain 972 Atg43 reference passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000639
  command: uv run --offline python .temp/causal-20261210/run_mitoph_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.7554/elife.61245
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7609059.1/PMC7609059.1.xml?md5=eec167bd6ec0116cdcd7406de01e2d3f
  accessed_at: '2026-12-14T03:51:30.139539Z'
  support: supports
  summary: Native article identity, CC BY 4.0 license and scientific abstract, complete
    Introduction, all eight Results subsections and embedded main/supplement captions,
    Discussion, all nine Methods subsections, every Key Resources Table row, availability
    and competing-interest text were read. Reference-list sources were not independently
    retrieved. Original PDF or figure pixels, transparent reporting form, peer-review
    subarticles, raw blots, exact construct sequences and external linked protocols
    remain uninspected. The native XML includes more than the scientific main article;
    this is not a claim to have read every peer-review element.
  snapshot_sha256: 1d991668b1606ce406a6f1d75c71d0c2b6de058ca69327418cfa3dbfdcec4e36
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.7554/elife.61245
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7609059.1/PMC7609059.1.pdf?md5=96292aa8d38d7e2cd7fc0e109ed968d0
  accessed_at: '2026-12-14T03:51:30.199823Z'
  support: supports
  summary: Original publisher PDF pages 1,3,5,7,9,11,13,14 visually inspected, covering
    identity and all main Figures 1-7. Complete scientific main text, Methods, captions
    and resource table were separately read in native JATS. The other 21 PDF pages
    were not visually inspected.
  snapshot_sha256: 1e12662242c05a529ff54e86b49ffda9d77c3523f06f26fe41dd7dfa5d415e8c
- evidence_id: source-3
  kind: primary_source
  reference: source:mitoph-fukuda2020fig1supp1:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7609059.1/elife-61245-fig1-figsupp1.jpg?md5=21b5d07b6e28a60ddbf98b18700458b2
  accessed_at: '2026-12-14T03:51:30.202039Z'
  support: supports
  summary: The complete original JPEG of Figure 1 supplement 1 was visually inspected,
    including every labeled panel A-I and displayed time point; its caption was read
    in the native main JATS. No image editing, densitometry or reconstruction was
    performed.
  snapshot_sha256: b473c0d25189b60c259ca8795e172ffeeed46555759945dec5114838efdd8ecb
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1016/j.jbc.2026.111326
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13018932.1/PMC13018932.1.xml?md5=a93dd4fa9f0fe967117ca8ca8bfadba1
  accessed_at: '2026-12-14T03:51:30.204301Z'
  support: supports
  summary: Native identity, CC BY-NC-ND 4.0 license, scientific abstract, complete
    introductory paragraphs, all ten Results subsections, all embedded main figure
    captions, Discussion, all ten Experimental Procedures subsections, availability
    and conflict statement read. Cited references and supplemental files were not
    independently inspected.
  snapshot_sha256: d05d5333b0b8c5bfeb89a98b94dec7f06543c938520ac51fba4ae26d031b4230
- evidence_id: source-5
  kind: database
  reference: source:uniprot:O13709-json
  locator: https://rest.uniprot.org/uniprotkb/O13709.json
  accessed_at: '2026-12-14T03:51:30.205261Z'
  support: context_only
  summary: Native identity, gene/ORF aliases, entry and sequence versions, complete
    sequence/checksum, comments, features, citation identifiers/titles and GO/InterPro/Pfam/proteome
    cross-references read. Referenced sources are not independently verified solely
    by this entry.
  snapshot_sha256: 33cca51f62876bcde6d443a38ca0169c09cd3c600d24661cff21f99eca15f51a
- evidence_id: source-6
  kind: database
  reference: source:interpro:IPR013898-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013898/
  accessed_at: '2026-12-14T03:51:30.206241Z'
  support: context_only
  summary: Complete native metadata read, including identity, family type, members,
    hierarchy, GO annotations, description/check flags, literature and counters. Alignments,
    structural models and individual member functions were not inspected.
  snapshot_sha256: e20c4ef2520dd39d7a0a4de39b3d1cd56c45fe3d5ae39ad153814300e370a3ac
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0140580-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0140580
  accessed_at: '2026-12-14T03:51:30.207351Z'
  support: context_only
  summary: Complete native OLS term response read, including active identifier, label,
    descriptions, namespace, synonyms, definition citations and links. Hierarchy endpoints
    and cited sources were not independently inspected through this response.
  snapshot_sha256: 896496daf425e518fa3fa28468d71a3dcf5127b2a3d031e5e0ef0c29e5adcf5f
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0000423-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0000423
  accessed_at: '2026-12-14T03:51:30.208664Z'
  support: context_only
  summary: Complete native OLS term response read, including active identifier, label,
    descriptions, namespace, synonyms, definition citations and links. Hierarchy endpoints
    and cited sources were not independently inspected through this response.
  snapshot_sha256: 7cb7d3289a3ccf0f501430ee0f02dfdb585e0108b7f303f55d0451f5a7faf857
- evidence_id: source-9
  kind: database
  reference: source:uniprot-taxonomy:4896-json
  locator: https://rest.uniprot.org/taxonomy/4896.json
  accessed_at: '2026-12-14T03:51:30.209995Z'
  support: context_only
  summary: 'Complete native species response read: active status, rank, scientific/common
    names, parent, lineage, listed strains, links and counters. Linked collection
    pages and exact engineered stocks were not independently authenticated.'
  snapshot_sha256: 40efab4a26c4564d44f999cf690971857fa247eb31a12663ac2afe0886733438
assessments:
- assessment_id: identity
  area: identity
  topic: A macro route within a route-inclusive phenotype
  outcome: supported
  summary: The freshly inspected definition source supports selective mitochondrial
    degradation in fission yeast. The unchanged phenotype does not impose a membrane
    route, universal receptor or damaged-only substrate. GO:0000423 specifies the
    represented macro process and is not an exact phenotype synonym. Three other historical
    citations retain their original source scope.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - source-1
  - source-8
- assessment_id: adaptor
  area: graph
  topic: Atg43 enables adaptor activity; edge 0
  outcome: supported
  summary: Mitochondrial topology/localization, Y28/I31 AIM perturbations, two-hybrid,
    crude-lysate coimmunoprecipitation and engineered retargeting support an adaptor
    function. The two-hybrid host is budding yeast, and coimmunoprecipitation is not
    purified affinity measurement. The native tethering interpretation does not imply
    whole-membrane reconstitution, exact stoichiometry or a directly observed phagophore
    force. Registry direct-interaction wording derives from the same study and supplies
    no independent assay.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-7
- assessment_id: process-contribution
  area: graph
  topic: Adaptor activity contributes within turnover; edge 1
  outcome: supported
  summary: AIM loss impairs processing despite detectable protein. GFP/GBP-Fis1 recruitment
    of truncated Atg43, an AIM-containing segment or Atg8 restores detectable processing
    during starvation. Unequal bands and construct expression preclude equal-flux
    or full-rescue claims. Several C-terminal tests coexpress C80 for growth, and
    Atg43 expression alone is insufficient. The original Figure 4F caption Atg40 wording
    differs from Atg43 panel labels. RO:0002418 captures contribution within an operating
    pathway.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - source-1
  - source-2
- assessment_id: phenotype
  area: graph
  topic: Degradative reporter controls support the phenotype bridge; edge 2
  outcome: supported
  summary: Atg1 and Isp6 controls, matrix/inner/outer mitochondrial reporters, partial-allele
    complementation and separate cytoplasmic/ER controls support selective autophagic
    degradation. The original supplemental image A-I was inspected. Different reporter
    time courses are not matched numerical flux, and Tom70 loss retains weak processing.
    Localization, fragmentation and growth alone are insufficient, while complete
    organelle mass balance remains unmeasured.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: laboratory-example
  area: evidence
  topic: A qualified TFSP407 example
  outcome: supported
  summary: The full resource table identifies TFSP407 as h- ura4-D18 tuf1-mRFP::ura4.
    Figure 1A shows 12/24 h processing after EMM-to-EMM-N transfer, with routine culture
    at 30 C and Atg1/Isp6 controls in the supplement. Reported biological replication
    differs from microscopy cell counts. The species taxonomy establishes naming only;
    it does not authenticate the reporter stock or equate it to the strain 972 protein
    reference.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-9
- assessment_id: grounding
  area: grounding
  topic: Protein identity is separate from function and process
  outcome: supported
  summary: Reviewed O13709 entry 103/sequence 2 is a 244-residue strain 972 reference,
    taxon 284812 and proteome UP000002485; the live focused audit passes. IPR013898
    supplies whole-family identity, without asserting universal AIM function from
    broad C-terminal conservation. GO:0140580 identifies the adaptor molecular function
    and GO:0000423 the macro process. Predicted transmembrane coordinates are not
    an atomically resolved boundary or exact historical stock sequence.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-8
- assessment_id: regulatory-boundaries
  area: evidence
  topic: Recent regulation remains qualified context
  outcome: supported
  summary: The complete 2026 main text and Methods describe Yta4/Ppa2 regulation with
    residual activity, partial rescue and tag-sensitive kinetics. Phosphorylation-to-Atg8
    binding is proposed, the kinase is unresolved and the phosphatase assay uses lambda
    phosphatase rather than purified Ppa2 catalysis. Soluble truncation binding and
    competition do not establish native membrane stoichiometry or ATPase dependence.
    Original figure pixels and supplemental strain tables were not read. Wording and
    locator discrepancies remain explicit; no new regulatory edge depends on those
    uninspected panels.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - source-4
- assessment_id: provenance
  area: provenance
  topic: Verified native sources and exact-source validation
  outcome: supported
  summary: 'Nine native objects represent two primary studies and five database identities.
    Six fresh excerpts verify, including the shortened definition-source excerpt;
    three other legacy citations remain historical. Actual publication counts are
    {''pending'': 8, ''shared'': 1}; pending is not shared. Original bytes survive
    DOI normalization and the allowed taxonomy provenance-key correction. Guarded
    writing, both histories, maintained regeneration, target-scoped products and full
    exact-source QC pass. This is author self-review with PROPOSED status retained.'
  target_ids:
  - traitmech:000639
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
findings: []
actions: []
links:
- research/mitophagy-causal-sources-2026-12-14.json
- research/mitophagy-causal-research-2026-12-14.md
- history/records/mitophagy/2026-12-14T035630Z-codex-3615d7.yaml
limitations:
- One representative Atg43-associated fission-yeast branch is covered. The microbial
  phenotype remains selective mitochondrial degradation without imposing a universal
  membrane route. GO:0000423 is a macro-process node, not an exact trait synonym.
  Definition, definition source, parent, identifier and PROPOSED status are unchanged.
- The 2020 native scientific main JATS, complete Methods and all 160 resource rows,
  including 129 strain rows, were read. Original PDF pages 1,3,5,7,9,11,13,14 were
  visually inspected, covering identity and all main Figures 1-7. The complete original
  Figure 1 supplement 1 JPEG panels A-I was inspected separately. Other supplemental
  figure pixels, reporting form, peer-review subarticles, exact stock sequences and
  raw blots remain outside this assessment. Earlier canaries state their inspection
  scope at acquisition time; the later PDF and supplemental-image assessments extend
  that scope explicitly.
- The partial atg43-1 allele retains a C-terminal product, while complete deletion
  also impairs vegetative growth. Native AIM Y28A/I31A perturbations retain detectable
  protein but impair reporter processing. Mitochondrial reporters, GFP-Atg8, cytoplasmic
  reporters and Yop1 use different time courses; visible signals do not establish
  matched quantitative flux. Tom70 deletion retains weak processing on long exposure.
- Fractionation, alkali extraction and protease protection support mitochondrial membrane
  localization and N-terminal accessibility, not an atomic transmembrane boundary
  or pure organelle preparation. Two-hybrid uses a budding-yeast host and coimmunoprecipitation
  uses crude fission-yeast lysates. Native tethering is an integrated functional interpretation,
  not a purified two-partner affinity or whole-membrane reconstitution measurement.
- GFP/GBP-Fis1 targeting of truncated Atg43, its 21-40 AIM-containing segment or Atg8
  restores detectable reporter processing in starved cells. Unequal protein levels
  and weak rescue bands do not establish equal flux or pathway sufficiency. Several
  C-terminal assays coexpress a C80 fragment to preserve growth. The original Figure
  4F caption says Atg40 where panel labels say Atg43; the Figure 5 supplement G prose/caption
  discrepancy remains unresolved without original panel inspection.
- MIM association, mitochondrial import and the distinct 165-184 growth function are
  not interchangeable with adaptor activity. Tom70 loss preserves mitochondrial Atg43
  and leaves alternative topology, activation, partner or parallel mechanisms unresolved.
  Main Figure 7 regrowth, MitoSOX/MitoTracker signals and glycerol growth do not directly
  measure oxygen consumption, complete genome integrity or damaged-only selection.
- The qualified TFSP407 example is h- ura4-D18 tuf1-mRFP::ura4, with visible 12/24
  h reporter processing after EMM-to-EMM-N transfer under routine 30 C culture. Atg1/Isp6
  control assays support autophagic vacuolar processing. At least two biological replicates
  per experiment are stated; microscopy cell counts are distinct. This is a marked
  laboratory phenotype, not a natural-isolate prevalence estimate or authentication
  against strain 972.
- O13709 is a reviewed 244-residue strain 972/ATCC24843 reference, taxon 284812, entry
  103/sequence 2 and proteome UP000002485. IPR013898 supplies Atg43 family identity;
  broad C-terminal conservation does not establish an identical AIM-dependent function
  across all members. GO:0140580 identifies adaptor activity separately from the GO:0000423
  process. Species taxonomy 4896 supplies identity only.
- The 2026 main scientific text, captions, Discussion and complete Experimental Procedures
  were read; original figure pixels, supplemental Figures S1-S4 and Tables S1/S2 were
  not inspected. Yta4 loss delays phosphorylation and reporter processing, while residual
  activity and partial genetic rescue leave other effects unresolved. GFP tags alter
  growth or phosphorylation kinetics. Mutational migration shifts are not direct site-resolved
  phosphoproteomics, and aspartate substitutions are not phosphoserines.
- The 2026 proposed phosphorylation effect on Atg8 binding is not directly measured.
  The described phosphatase test uses lambda phosphatase, not reconstituted purified
  Ppa2 catalysis. Soluble recombinant Atg43/Yta4 fragments and competition pull-downs
  do not establish native membrane stoichiometry, equilibrium affinity or ATPase catalytic
  dependence. The upstream kinase and binding interfaces remain unresolved. Preserve
  Yta4 transmembrane-end, supplemental-figure locator and lysate-versus-band-shift
  wording discrepancies. Ten-day starvation followed by rich-medium regrowth differs
  from continued-starvation survival.
- 'Nine native objects comprise four representations of two primary studies and five
  protein/family/ontology/taxonomy responses. Duplicate representations are not independent
  studies. Six excerpt occurrences are freshly verified: 18 words from the 2020 study
  and two from the 2026 study. The definition-source excerpt is shortened and reverified;
  three other legacy sources retain historical abstract-only scope and are not freshly
  reacquired.'
- A failed private preflight expected 19 words for the selected 2020 excerpts; the
  corrected verification establishes 18 words with all six literal matches intact.
  Both snapshots and the correction helper are retained. The library DOI identifier
  is normalized to lowercase doi:10.7554/elife.61245 after an initial failed preflight;
  original article bytes and metadata remain intact. The taxonomy request path identifier
  uses the allowed public provenance key id after a separate failed preflight. Actual
  receipts distinguish shared from durable local imports with pending publication;
  failed get and empty list do not prove remote absence.
- Bounded web discovery and retained CBORG Tavily/Valency/Context7 budget failures
  do not establish exhaustive literature or notice clearance. No paid research, author
  contact, independent scientific sign-off, PR or merge is claimed.
tags:
- microbiology
- fission-yeast
- mitophagy
- Atg43
- primary-evidence
```
