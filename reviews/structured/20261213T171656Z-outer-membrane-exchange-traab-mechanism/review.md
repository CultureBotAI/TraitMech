# Contact-dependent outer membrane exchange: representative TraAB mechanism

- Review: 20261213T171656Z-outer-membrane-exchange-traab-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T15:53:09Z
- Finished UTC: 2026-12-13T17:16:56Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a representative TraAB pathway separating compatible recognition, contact-site clustering, conditional gliding and observed outer-membrane material transfer.

## Scope And Provenance

Whole record, all eight graph nodes and seven edges, two protein examples, one laboratory-strain canonical example, definition, evidence, discussions, history and affected products. Detailed prior Cossey Results/correction notes retain historical provenance; only current native identity and abstracts were reverified.

Selection: One whole microbial material-exchange record; no edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4f1bfe21b84030cbe701fa295f577f1d649131bd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000650 | data/traits/physiology/contact_dependent_outer_membrane_exchange.yaml | maintained | contact-dependent outer membrane exchange |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000650 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000650 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000650 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000650 | Graph and search entry agree; unrelated protein uses, mappings and ontology lock remain intact; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000650 | Fourteen native objects, library records and actual receipts, reading derivatives and fifteen short excerpts verified. Inline JATS tags are removed without adding spaces inside formatted words. |
| candidate-science | passed | True | traitmech:000650 | Closed schema, directed graph, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. The revised draft adds a primary-figure-supported canonical example without relabeling a laboratory strain as a new isolate. |
| focused-uniprot | passed | True | traitmech:000650 | Both exact native DK1622 references passed the live audit, preserving unreviewed status, proteome and versions. |

## Scientific And Domain Assessments

### Contact-qualified membrane-material exchange

identity: supported. Targets: traitmech:000650.

Definition, identifier, definition source, hierarchy and PROPOSED status remain unchanged. The trait concerns direct contact-dependent membrane-material transfer, not cytoplasmic fusion, DNA conjugation, vesicle production or every contact-dependent toxin effect. Native tube and ecological abstracts bound universal explanations; detailed historical Cossey correction notes are not presented as freshly verified.

### Exact reference proteins and semantic families

grounding: supported. Targets: traitmech:000650.

Q1CX64/MXAN_6895 and Q1CX61/MXAN_6898 are native unreviewed DK1622 references, entry 88/125 and sequence 1, in UP000002402. Primary locus mapping provides functional identity despite generic database labels. IPR061370 and IPR061386 identify full TraA/TraB families rather than generic PA14/OmpA domains. References are not mutant alleles, fusions, DZ2 or HW-1 proteins.

### Compatible receptor activity and clustering

graph: supported. Targets: traitmech:000650.

TraA supplies allele-specific recognition within the jointly functioning adhesin; TraB supports functional adhesion, with mutual clustering dependence. Allele replacement and compatible/incompatible imaging support the pathway. GO:0098632 identifies the activity. Figure 5 uses four non-DK1622 donor alleles and merodiploid recipients retaining DK1622 traA; its diagonal rescue pattern does not establish exclusive single-receptor expression in every recipient. No atomic contact, affinity or stoichiometry is inferred.

### Ordered transfer without an asserted purified fusogen

graph: supported. Targets: traitmech:000650.

Physical apposition permits compatible recognition, and receptor engagement organizes contact foci. Foci precede transfer in productive interactions. Separate DZ2 OM reporter and DiO observations support material transfer and a fusion interpretation, while inner-membrane and traA controls bound it. TraA itself was not transferred in receptor imaging. No every-cargo, physiological periplasmic, tube-protein or slime-trail uptake assertion follows.

### Conditional gliding requirement

graph: supported. Targets: traitmech:000650.

Nonmotile non-stimulatable pairs can form foci without productive transfer. GO:0071976 identifies surface gliding; positive causal-upstream edges preserve the separate requirements for receptor assembly and motility. The graph does not require every participant to glide, equate this control to motility-rescue pairs, or claim a tested membrane-stress fusion mechanism. Growth, reporter and calcium-containing stimulation assays remain distinct.

### A qualified wild-type laboratory example

evidence: supported. Targets: traitmech:000650.

Native Table S1 identifies DK1622 as a wild-type laboratory strain. The inspected Figure 1 matrix reports positive OM-marker transfer with itself and group-A partners, including reciprocal entries; incompatible groups differ. The matrix does not specify marker chemistry for every pairing. The example preserves compatible-partner, surface and incubation conditions and does not relabel DK1622 as a fresh environmental isolate. Native UniProt metadata independently resolves the exact taxon.

### Native evidence and exact validation

provenance: supported. Targets: traitmech:000650.

Fourteen selected sources are native XML, JSON, DOCX or publisher PNG; supplement renders are local reading derivatives. Fifteen excerpts match native text. Corrected source assessment wording and DOI normalization preserve prior canaries. Actual shared/pending receipts, web failures, failed sandbox rendering and earlier same-session CBORG budget probes remain explicit. Guarded writer, both history layers, maintained regeneration, live protein audit and exact-source QC passed. This is a self-review of a representative mechanism.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pgen.1002626; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3325183/fullTextXML | supports | Native JATS identity, abstract, complete Introduction, all five Results sections including embedded figure legends, Discussion, Methods and supplementary-file descriptions were read. Original figure pixels, source PDF, supplementary files and movies have not yet been inspected. |
| source-2 | source:plos:pgen1002626-table-s2-docx; https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1002626.s011&amp;type=supplementary | supports | Complete native one-page Table S2 read as text and visually rendered with native LibreOffice and Poppler. The supplement lists plasmid and strain genotypes; it does not provide a complete ancestry chain for every derivative. Parent JATS is CC BY 4.0; no independent supplement license statement appears in the DOCX. |
| source-3 | doi:10.1371/journal.pgen.1003891; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3820747/fullTextXML | supports | Complete native abstract, Introduction, eight Results subsections, Discussion, Methods and supplement descriptions read. Native Table S1 and publisher Figure 5 PNG were separately read and visually inspected; other original figures and supplements were not inspected. |
| source-4 | source:plos:pgen1003891-table-s1-docx; https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1003891.s004&amp;type=supplementary | supports | Complete two-page native strain/plasmid supplement inspected as text and rendered page images. The original DOCX is preserved; generated PDF/PNGs are local reading derivatives. |
| source-5 | source:plos:pgen1003891-figure5-png; https://journals.plos.org/plosgenetics/article/figure/image?download=&amp;id=10.1371%2Fjournal.pgen.1003891.g005&amp;size=large | supports | Publisher-supplied Figure 5 PNG visually inspected with its separately acquired native JATS legend and Table S1. Full source URL, including download and size selectors, is retained in original acquisition provenance. |
| source-6 | source:plos:pgen1003891-figure1-png; https://journals.plos.org/plosgenetics/article/figure/image?download=&amp;id=10.1371%2Fjournal.pgen.1003891.g001&amp;size=large | supports | Entire publisher PNG inspected, including the marker-transfer schematic and donor-recipient recognition matrix. Native JATS Figure 1 legend and transfer Methods, plus previously inspected Table S1, resolve the strain and assay context. This is a published summary matrix, not raw microscopy or a new quantitative reanalysis. |
| source-7 | doi:10.1038/s41467-019-11108-w; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6626042/fullTextXML | supports | Native identity, abstract, complete Introduction, all four Results subsections with figure legends, Discussion and all Methods subsections read. Native supplementary filenames inspected, but files, main-figure pixels, source data and movies not yet inspected. |
| source-8 | doi:10.7554/elife.00868; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3721248/fullTextXML | supports | Complete native abstract, Introduction, all five Results subsections, Discussion, Methods and embedded main/supplementary legends read. No new main-figure pixel, movie, raw-image or Supplementary file 1 inspection was performed. |
| source-9 | source:uniprot:mxan-traab-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28gene%3AMXAN_6895+OR+gene%3AMXAN_6898%29&amp;format=json | context_only | Both complete native search entries inspected for accession, ordered locus, taxon, entry status, versions, sequence length, reference proteome, family cross-references and cited genome source. Used for sequence identity; functional evidence remains in the experimental primary literature. |
| source-10 | source:interpro:IPR061370-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR061370/ | context_only | Complete native entry, family identity, member signature, hierarchy, description and cited primary source inspected. Used for exact taxon-agnostic protein-family grounding, not as an independent experiment. |
| source-11 | source:interpro:IPR061386-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR061386/ | context_only | Complete native entry, family identity, member signature, hierarchy, description and cited primary source inspected. Used for exact taxon-agnostic protein-family grounding, not as an independent experiment. |
| source-12 | pmid:24391054; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:24391054%20AND%20SRC:MED&amp;format=xml&amp;resultType=core | supports | Native identity, abstract, rights flags and correction links inspected. No fresh full-text, figure, supplementary-data or raw-data review is claimed. |
| source-13 | pmid:31774841; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31774841%20AND%20SRC:MED&amp;format=xml&amp;resultType=core | supports | Native identity, abstract, rights flags and correction links inspected. No fresh full-text, figure, supplementary-data or raw-data review is claimed. |
| source-14 | pmid:31999808; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31999808%20AND%20SRC:MED&amp;format=xml&amp;resultType=core | supports | Native identity, abstract, rights flags and correction links inspected. No fresh full-text, figure, supplementary-data or raw-data review is claimed. |

## Limits And Additional Notes

- One representative eight-node/seven-edge TraAB route is added. Both partner cells require functional TraAB in the tested system; compatibility, physical contact and receptor clustering do not alone guarantee transfer.
- The graph separates molecular adhesion activity, contact-site clustering, conditional gliding support and observed outer-membrane material transfer. Nonmotile non-stimulatable pairs can form foci without productive transfer. Their control condition is distinct from motility-rescue assays with stimulatable recipients; not every participating cell must itself glide.
- TraA and TraB contribute to the jointly functioning adhesin. Colocalization and mutual dependence support this assignment, but no fixed stoichiometry, atomic binding interface, purified affinity or independently catalytic fusogen is asserted. GO:0098632 identifies adhesion mediator activity; GO:0071976 identifies cell gliding.
- Q1CX64 and Q1CX61 are native unreviewed DK1622 reference proteins in UP000002402, respectively entry 88/sequence 1 and entry 125/sequence 1. Primary MXAN_6895/TraA and MXAN_6898/TraB mappings bridge generic native database labels to function. Reference sequences are not mutant alleles or fluorescent fusions, and are not assigned to DZ2 or HW-1.
- Pathak 2012 reporter genotypes and immediate parents were inspected in the complete native Table S2 and its rendered page. Whole ancestry is not inferred. A four-base ORF overlap is not by itself proof of regulated co-transcription; PA14-like, MYXO-CTERM and OmpA domains alone do not establish the phenotype.
- Pathak 2013 native Table S1 was read and both rendered pages inspected. Figure 5 was inspected in the publisher PNG rendition: four non-DK1622 donor alleles and four merodiploid recipients retaining original DK1622 traA. Four diagonal rescue panels do not contradict those recipients because no DK1622 donor row is present. Raw microscopy and other original figures or alignments were not inspected.
- The 2013 recognition survey includes 17 isolates, 213 directional combinations and 94 reciprocal distinct-strain pairs; these are not biological-replicate counts or all possible pairings. Five major recognition groups include heterogeneous subgroups. Allele compatibility is not whole-genome kinship, universal cooperation or a guarantee of identical affinity.
- DK1622 is explicitly a wild-type laboratory strain in the native supplement. The inspected native Figure 1 matrix provides positive OM-marker transfer for a condition-qualified DK1622 canonical example, without relabeling this laboratory strain as a new environmental isolate. The marker chemistry is not separately assigned to every matrix cell. Additional natural-isolate examples require resolved taxa and direct-positive endpoints.
- Cao 2019 constructs use DK1622 gene templates and separate HW-1 TraA. Fluorescent insertion lies between C2/C3. The prose and Figure 3e legend differ on fluorophore assignment for a merodiploid; this inconsistency is not used to assign alleles. Original pixels, movies, source data and supplemental tables were not inspected.
- Cao 2019 experiments were repeated at least three times; individual cells/pairs and FRAP trajectory counts are not independent cultures. Unwashed mid-log reporter imaging and washed calcium-containing stimulation assays are distinct conditions. TraA itself was not exchanged; no claim that every OM protein transfers is made.
- Ducret 2013 uses engineered DZ2 reporters, not DK1622. Native main text, Methods and embedded legends were re-inspected; prior original Figure 2/4 reading notes remain historical. A representative roughly one-third transfer after twelve minutes is not a universal rate, and continued reporter expression prevents simple closed-mass-balance inference.
- Ducret OM reporter and dye controls support material transfer and a fusion interpretation, but no purified TraAB fusion assay or leaflet-resolved fusion structure is supplied. Narrow tubes did not show significant OM-protein transfer. Slime-trail uptake and physiological periplasmic transfer were not demonstrated; cytoplasmic or DNA transfer is not inferred.
- Native Ducret Methods show antibiotic concentrations with questionable mg/ml units. These were not silently corrected or propagated as validated requirements. Growth temperatures, bulk high-density mixtures and single-cell imaging conditions remain separate.
- Fresh native Wei 2014 and Cossey 2019 abstracts support tube and ecological boundaries. The 2020 correction abstract identifies its target article but does not describe Table 3 typesetting; retained detailed Results and correction notes are expressly historical. Neither negative competition results nor tube abundance is a substitute for a positive exchange assay.
- Fourteen selected objects are native XML, JSON, DOCX or publisher PNG. PDF/PNG renders of the two DOCX supplements are local reading derivatives, not additional primary source objects. Fifteen short evidence occurrences match native text, preserving inline XML words such as OMsfGFP.
- Native Pathak 2012 metadata specifies CC-BY-4.0, Ducret CC-BY-3.0 and Cao CC-BY-4.0. Pathak 2013 and the Cossey abstract records do not specify a license version, and none is guessed. Separate supplement/figure rights remain unknown when no independent license statement is present.
- Actual library receipt statuses are reported per source; pending does not mean shared. Catalog get failure is not evidence of remote absence. Web errors and challenge pages, failed sandbox document rendering, corrected source assessments and prior same-session CBORG budget probes are retained. No paid call, independent sign-off, external message, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T171656Z-outer-membrane-exchange-traab-mechanism
kind: record
repository: culturebotai/TraitMech
title: 'Contact-dependent outer membrane exchange: representative TraAB mechanism'
started_at: '2026-12-13T15:53:09Z'
finished_at: '2026-12-13T17:16:56Z'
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
summary: Assess a representative TraAB pathway separating compatible recognition,
  contact-site clustering, conditional gliding and observed outer-membrane material
  transfer.
source:
  git_revision: 4f1bfe21b84030cbe701fa295f577f1d649131bd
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
    sha256: 2840493c3ed37608856cfa582f4d16d347ec43334c19ee9aeb0db44b94d038cf
    role: context
  - path: app/dashboard/priority.json
    sha256: 656415e88e087fbb390577d084e1056e3da588c98cdff2c6d308002d5a058c7c
    role: context
  - path: app/discussions/data.js
    sha256: 8f8b93540a02668baf6b09a9e23987a3cb928e3d28241c1867f01a178f17bde3
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/contact_dependent_outer_membrane_exchange.yaml
    sha256: e458116d9f55e56e845d08a4a2bed43a06195bf465307b4008ee376865219cdf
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
  - path: history/records/contact_dependent_outer_membrane_exchange/2026-12-13T165827Z-codex-5850ca.yaml
    sha256: 80875bc61c16df81d4476ce073eaaa333edd6bb6e1da651b86de720f87967894
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 05df004b5bfcc1221882c82456fb99739f4051392697d445ecec7c519cecd12d
    role: context
  - path: pages/category/physiology.html
    sha256: 4f4df0c7761892cd30392ceccb4d2762807d88c336706ff033ca6efcfb431bd5
    role: context
  - path: pages/data/traits.json
    sha256: feb9701d9acf042da68f41979b390f03164848c605991179e3b628761899a86b
    role: context
  - path: pages/traits/physiology/contact_dependent_outer_membrane_exchange.html
    sha256: cdba1bdd6ab6cfbba5266101e481225c0f37fab88f1fa8a0e50c3712969ae338
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: edacfda865b2db1b38a54f042dd2a699d14ead97645808e490a8a0a2c47ec5b7
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 9e15b950705112d1406de0c0a7d0940a0e040cdf835a09cbe651f106f3ba1cff
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 27fcd909fb227766db7069aade81ef0e658ebe7a58b75531fac398648c386842
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1cc143e53173aae3ee1e52fe33e9aeb869f0673eea760446221f84065d286b98
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: aa155d552dd32f4392f44359ad78b35790165708f23b74a53af13e81afee31ed
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 37b96fdb9de57b853ed591aa95ba23a9f5e60268b56b493a2a07fb4f3d238801
    role: context
  - path: research/contact_dependent_outer_membrane_exchange-causal-research-2026-12-13.md
    sha256: 75b676900a92c4a5f7948632576eeeddbcc3fd76102d43c3dbd3b5547a433a24
    role: context
  - path: research/contact_dependent_outer_membrane_exchange-causal-sources-2026-12-13.json
    sha256: a9190d949f770d295bde388696341c2593109beca9863be99f77d296e9a70b53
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
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000650
  path: data/traits/physiology/contact_dependent_outer_membrane_exchange.yaml
  label: contact-dependent outer membrane exchange
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, all eight graph nodes and seven edges, two protein examples,
    one laboratory-strain canonical example, definition, evidence, discussions, history
    and affected products. Detailed prior Cossey Results/correction notes retain historical
    provenance; only current native identity and abstracts were reverified.
  selection: One whole microbial material-exchange record; no edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000650
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original representations
    reason: Native main text was read, but only the two strain supplements and Pathak
      2013 Figures 1/5 received fresh visual inspection. Other figure pixels, supplemental
      movies, raw data and detailed boundary-paper full text were not re-inspected.
  - target: Unresolved molecular and ecological extensions
    reason: No purified fusogen, atomic binding/stoichiometry, universal cargo exchange,
      trail uptake or ecological-benefit mechanism is asserted.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000650
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000650
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000650
  command: uv run --offline python .temp/causal-20261210/inspect_ome_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Graph and search entry agree; unrelated protein uses, mappings and ontology
    lock remain intact; exactness changes are target-only.
  target_ids:
  - traitmech:000650
  command: uv run --offline python .temp/causal-20261210/verify_ome_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fourteen native objects, library records and actual receipts, reading derivatives
    and fifteen short excerpts verified. Inline JATS tags are removed without adding
    spaces inside formatted words.
  target_ids:
  - traitmech:000650
  command: uv run --offline python .temp/causal-20261210/verify_ome_sources.py verify
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, directed graph, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed. The revised draft adds a primary-figure-supported
    canonical example without relabeling a laboratory strain as a new isolate.
  target_ids:
  - traitmech:000650
  command: uv run --offline python .temp/causal-20261210/check_ome_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Both exact native DK1622 references passed the live audit, preserving unreviewed
    status, proteome and versions.
  target_ids:
  - traitmech:000650
  command: uv run --offline python .temp/causal-20261210/run_ome_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1002626
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3325183/fullTextXML
  accessed_at: '2026-12-13T16:37:27.281281Z'
  support: supports
  summary: Native JATS identity, abstract, complete Introduction, all five Results
    sections including embedded figure legends, Discussion, Methods and supplementary-file
    descriptions were read. Original figure pixels, source PDF, supplementary files
    and movies have not yet been inspected.
  snapshot_sha256: 13d065d019d5eaeb9871ecde7b4df8b0c7d22dacaaf615d7a68b05b555ae329e
- evidence_id: source-2
  kind: primary_source
  reference: source:plos:pgen1002626-table-s2-docx
  locator: https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1002626.s011&type=supplementary
  accessed_at: '2026-12-13T16:37:27.286961Z'
  support: supports
  summary: Complete native one-page Table S2 read as text and visually rendered with
    native LibreOffice and Poppler. The supplement lists plasmid and strain genotypes;
    it does not provide a complete ancestry chain for every derivative. Parent JATS
    is CC BY 4.0; no independent supplement license statement appears in the DOCX.
  snapshot_sha256: 6e4cee17171669f5e88d310877d4885baeafcf2145810ef6a33fcdf0b87dd4a3
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1003891
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3820747/fullTextXML
  accessed_at: '2026-12-13T16:37:27.289926Z'
  support: supports
  summary: Complete native abstract, Introduction, eight Results subsections, Discussion,
    Methods and supplement descriptions read. Native Table S1 and publisher Figure
    5 PNG were separately read and visually inspected; other original figures and
    supplements were not inspected.
  snapshot_sha256: 71adb105b8ab8ab2c7e678b2ba359cb02d486a0c13b255a7970f6287e85edc0e
- evidence_id: source-4
  kind: primary_source
  reference: source:plos:pgen1003891-table-s1-docx
  locator: https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1003891.s004&type=supplementary
  accessed_at: '2026-12-13T16:37:27.293311Z'
  support: supports
  summary: Complete two-page native strain/plasmid supplement inspected as text and
    rendered page images. The original DOCX is preserved; generated PDF/PNGs are local
    reading derivatives.
  snapshot_sha256: 967f9cf4d6462647c023ff3f2dc67855cd188826e9864f3e29c071c0c84960ed
- evidence_id: source-5
  kind: primary_source
  reference: source:plos:pgen1003891-figure5-png
  locator: https://journals.plos.org/plosgenetics/article/figure/image?download=&id=10.1371%2Fjournal.pgen.1003891.g005&size=large
  accessed_at: '2026-12-13T16:37:27.308036Z'
  support: supports
  summary: Publisher-supplied Figure 5 PNG visually inspected with its separately
    acquired native JATS legend and Table S1. Full source URL, including download
    and size selectors, is retained in original acquisition provenance.
  snapshot_sha256: 7648338ef9b0833cbb1c906e9289b3d0258bf031d50161fe6cfeec056e69aeda
- evidence_id: source-6
  kind: primary_source
  reference: source:plos:pgen1003891-figure1-png
  locator: https://journals.plos.org/plosgenetics/article/figure/image?download=&id=10.1371%2Fjournal.pgen.1003891.g001&size=large
  accessed_at: '2026-12-13T16:37:27.311928Z'
  support: supports
  summary: Entire publisher PNG inspected, including the marker-transfer schematic
    and donor-recipient recognition matrix. Native JATS Figure 1 legend and transfer
    Methods, plus previously inspected Table S1, resolve the strain and assay context.
    This is a published summary matrix, not raw microscopy or a new quantitative reanalysis.
  snapshot_sha256: 118d597cbf48c900365bd375a245c0cfd06498f70ae2f82fa2931e61e055598c
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1038/s41467-019-11108-w
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6626042/fullTextXML
  accessed_at: '2026-12-13T16:37:27.314136Z'
  support: supports
  summary: Native identity, abstract, complete Introduction, all four Results subsections
    with figure legends, Discussion and all Methods subsections read. Native supplementary
    filenames inspected, but files, main-figure pixels, source data and movies not
    yet inspected.
  snapshot_sha256: f8e57cf85a5035949ce254380c1b936c23926f0e490fc6fb233bb4697c383910
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.7554/elife.00868
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3721248/fullTextXML
  accessed_at: '2026-12-13T16:37:27.319479Z'
  support: supports
  summary: Complete native abstract, Introduction, all five Results subsections, Discussion,
    Methods and embedded main/supplementary legends read. No new main-figure pixel,
    movie, raw-image or Supplementary file 1 inspection was performed.
  snapshot_sha256: 24b541f6c1085ae60433441df4e5fe3580fd0be4491157f2083f3dc26e64f4c8
- evidence_id: source-9
  kind: database
  reference: source:uniprot:mxan-traab-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28gene%3AMXAN_6895+OR+gene%3AMXAN_6898%29&format=json
  accessed_at: '2026-12-13T16:37:27.329906Z'
  support: context_only
  summary: Both complete native search entries inspected for accession, ordered locus,
    taxon, entry status, versions, sequence length, reference proteome, family cross-references
    and cited genome source. Used for sequence identity; functional evidence remains
    in the experimental primary literature.
  snapshot_sha256: 2e3bade0b6165db68c3f84a1a9ce2fa19e32fa0be4a1303f21a2cc930d3e51f9
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR061370-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR061370/
  accessed_at: '2026-12-13T16:37:27.330982Z'
  support: context_only
  summary: Complete native entry, family identity, member signature, hierarchy, description
    and cited primary source inspected. Used for exact taxon-agnostic protein-family
    grounding, not as an independent experiment.
  snapshot_sha256: 30d3a77172514cec6cc0ebe4334b9ece507f6a85dbda8f0825c8b983ead5e974
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR061386-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR061386/
  accessed_at: '2026-12-13T16:37:27.331891Z'
  support: context_only
  summary: Complete native entry, family identity, member signature, hierarchy, description
    and cited primary source inspected. Used for exact taxon-agnostic protein-family
    grounding, not as an independent experiment.
  snapshot_sha256: 9327ee61bd08f3178c325a161a156f80448527d36ab51a345335e4493a0fb557
- evidence_id: source-12
  kind: primary_source
  reference: pmid:24391054
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:24391054%20AND%20SRC:MED&format=xml&resultType=core
  accessed_at: '2026-12-13T16:37:27.332818Z'
  support: supports
  summary: Native identity, abstract, rights flags and correction links inspected.
    No fresh full-text, figure, supplementary-data or raw-data review is claimed.
  snapshot_sha256: e8cb8a0dccc46161a6b7c9a692689529e0c149f0382f0a779b269a25843bc316
- evidence_id: source-13
  kind: primary_source
  reference: pmid:31774841
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31774841%20AND%20SRC:MED&format=xml&resultType=core
  accessed_at: '2026-12-13T16:37:27.334254Z'
  support: supports
  summary: Native identity, abstract, rights flags and correction links inspected.
    No fresh full-text, figure, supplementary-data or raw-data review is claimed.
  snapshot_sha256: f01f7c43ce98cac936eb8efe10b7b114902bd9fdb9e55e20054949838b9b7769
- evidence_id: source-14
  kind: primary_source
  reference: pmid:31999808
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31999808%20AND%20SRC:MED&format=xml&resultType=core
  accessed_at: '2026-12-13T16:37:27.335441Z'
  support: supports
  summary: Native identity, abstract, rights flags and correction links inspected.
    No fresh full-text, figure, supplementary-data or raw-data review is claimed.
  snapshot_sha256: 5d929305c0a2c51e7b9a5681270265f9e751ca5d7b3bb8b30d650c880bf7f185
assessments:
- assessment_id: identity
  area: identity
  topic: Contact-qualified membrane-material exchange
  outcome: supported
  summary: Definition, identifier, definition source, hierarchy and PROPOSED status
    remain unchanged. The trait concerns direct contact-dependent membrane-material
    transfer, not cytoplasmic fusion, DNA conjugation, vesicle production or every
    contact-dependent toxin effect. Native tube and ecological abstracts bound universal
    explanations; detailed historical Cossey correction notes are not presented as
    freshly verified.
  target_ids:
  - traitmech:000650
  evidence_ids:
  - source-8
  - source-12
  - source-13
  - source-14
- assessment_id: sequence
  area: grounding
  topic: Exact reference proteins and semantic families
  outcome: supported
  summary: Q1CX64/MXAN_6895 and Q1CX61/MXAN_6898 are native unreviewed DK1622 references,
    entry 88/125 and sequence 1, in UP000002402. Primary locus mapping provides functional
    identity despite generic database labels. IPR061370 and IPR061386 identify full
    TraA/TraB families rather than generic PA14/OmpA domains. References are not mutant
    alleles, fusions, DZ2 or HW-1 proteins.
  target_ids:
  - traitmech:000650
  evidence_ids:
  - source-1
  - source-2
  - source-7
  - source-9
  - source-10
  - source-11
- assessment_id: recognition
  area: graph
  topic: Compatible receptor activity and clustering
  outcome: supported
  summary: TraA supplies allele-specific recognition within the jointly functioning
    adhesin; TraB supports functional adhesion, with mutual clustering dependence.
    Allele replacement and compatible/incompatible imaging support the pathway. GO:0098632
    identifies the activity. Figure 5 uses four non-DK1622 donor alleles and merodiploid
    recipients retaining DK1622 traA; its diagonal rescue pattern does not establish
    exclusive single-receptor expression in every recipient. No atomic contact, affinity
    or stoichiometry is inferred.
  target_ids:
  - traitmech:000650
  evidence_ids:
  - source-3
  - source-4
  - source-5
  - source-7
- assessment_id: transfer
  area: graph
  topic: Ordered transfer without an asserted purified fusogen
  outcome: supported
  summary: Physical apposition permits compatible recognition, and receptor engagement
    organizes contact foci. Foci precede transfer in productive interactions. Separate
    DZ2 OM reporter and DiO observations support material transfer and a fusion interpretation,
    while inner-membrane and traA controls bound it. TraA itself was not transferred
    in receptor imaging. No every-cargo, physiological periplasmic, tube-protein or
    slime-trail uptake assertion follows.
  target_ids:
  - traitmech:000650
  evidence_ids:
  - source-7
  - source-8
  - source-1
- assessment_id: motility
  area: graph
  topic: Conditional gliding requirement
  outcome: supported
  summary: Nonmotile non-stimulatable pairs can form foci without productive transfer.
    GO:0071976 identifies surface gliding; positive causal-upstream edges preserve
    the separate requirements for receptor assembly and motility. The graph does not
    require every participant to glide, equate this control to motility-rescue pairs,
    or claim a tested membrane-stress fusion mechanism. Growth, reporter and calcium-containing
    stimulation assays remain distinct.
  target_ids:
  - traitmech:000650
  evidence_ids:
  - source-1
  - source-2
  - source-7
- assessment_id: canonical
  area: evidence
  topic: A qualified wild-type laboratory example
  outcome: supported
  summary: Native Table S1 identifies DK1622 as a wild-type laboratory strain. The
    inspected Figure 1 matrix reports positive OM-marker transfer with itself and
    group-A partners, including reciprocal entries; incompatible groups differ. The
    matrix does not specify marker chemistry for every pairing. The example preserves
    compatible-partner, surface and incubation conditions and does not relabel DK1622
    as a fresh environmental isolate. Native UniProt metadata independently resolves
    the exact taxon.
  target_ids:
  - traitmech:000650
  evidence_ids:
  - source-3
  - source-4
  - source-6
  - source-9
- assessment_id: provenance
  area: provenance
  topic: Native evidence and exact validation
  outcome: supported
  summary: Fourteen selected sources are native XML, JSON, DOCX or publisher PNG;
    supplement renders are local reading derivatives. Fifteen excerpts match native
    text. Corrected source assessment wording and DOI normalization preserve prior
    canaries. Actual shared/pending receipts, web failures, failed sandbox rendering
    and earlier same-session CBORG budget probes remain explicit. Guarded writer,
    both history layers, maintained regeneration, live protein audit and exact-source
    QC passed. This is a self-review of a representative mechanism.
  target_ids:
  - traitmech:000650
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
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
findings: []
actions: []
links:
- research/contact_dependent_outer_membrane_exchange-causal-sources-2026-12-13.json
- research/contact_dependent_outer_membrane_exchange-causal-research-2026-12-13.md
- history/records/contact_dependent_outer_membrane_exchange/2026-12-13T165827Z-codex-5850ca.yaml
limitations:
- One representative eight-node/seven-edge TraAB route is added. Both partner cells
  require functional TraAB in the tested system; compatibility, physical contact and
  receptor clustering do not alone guarantee transfer.
- The graph separates molecular adhesion activity, contact-site clustering, conditional
  gliding support and observed outer-membrane material transfer. Nonmotile non-stimulatable
  pairs can form foci without productive transfer. Their control condition is distinct
  from motility-rescue assays with stimulatable recipients; not every participating
  cell must itself glide.
- TraA and TraB contribute to the jointly functioning adhesin. Colocalization and
  mutual dependence support this assignment, but no fixed stoichiometry, atomic binding
  interface, purified affinity or independently catalytic fusogen is asserted. GO:0098632
  identifies adhesion mediator activity; GO:0071976 identifies cell gliding.
- Q1CX64 and Q1CX61 are native unreviewed DK1622 reference proteins in UP000002402,
  respectively entry 88/sequence 1 and entry 125/sequence 1. Primary MXAN_6895/TraA
  and MXAN_6898/TraB mappings bridge generic native database labels to function. Reference
  sequences are not mutant alleles or fluorescent fusions, and are not assigned to
  DZ2 or HW-1.
- Pathak 2012 reporter genotypes and immediate parents were inspected in the complete
  native Table S2 and its rendered page. Whole ancestry is not inferred. A four-base
  ORF overlap is not by itself proof of regulated co-transcription; PA14-like, MYXO-CTERM
  and OmpA domains alone do not establish the phenotype.
- 'Pathak 2013 native Table S1 was read and both rendered pages inspected. Figure
  5 was inspected in the publisher PNG rendition: four non-DK1622 donor alleles and
  four merodiploid recipients retaining original DK1622 traA. Four diagonal rescue
  panels do not contradict those recipients because no DK1622 donor row is present.
  Raw microscopy and other original figures or alignments were not inspected.'
- The 2013 recognition survey includes 17 isolates, 213 directional combinations and
  94 reciprocal distinct-strain pairs; these are not biological-replicate counts or
  all possible pairings. Five major recognition groups include heterogeneous subgroups.
  Allele compatibility is not whole-genome kinship, universal cooperation or a guarantee
  of identical affinity.
- DK1622 is explicitly a wild-type laboratory strain in the native supplement. The
  inspected native Figure 1 matrix provides positive OM-marker transfer for a condition-qualified
  DK1622 canonical example, without relabeling this laboratory strain as a new environmental
  isolate. The marker chemistry is not separately assigned to every matrix cell. Additional
  natural-isolate examples require resolved taxa and direct-positive endpoints.
- Cao 2019 constructs use DK1622 gene templates and separate HW-1 TraA. Fluorescent
  insertion lies between C2/C3. The prose and Figure 3e legend differ on fluorophore
  assignment for a merodiploid; this inconsistency is not used to assign alleles.
  Original pixels, movies, source data and supplemental tables were not inspected.
- Cao 2019 experiments were repeated at least three times; individual cells/pairs
  and FRAP trajectory counts are not independent cultures. Unwashed mid-log reporter
  imaging and washed calcium-containing stimulation assays are distinct conditions.
  TraA itself was not exchanged; no claim that every OM protein transfers is made.
- Ducret 2013 uses engineered DZ2 reporters, not DK1622. Native main text, Methods
  and embedded legends were re-inspected; prior original Figure 2/4 reading notes
  remain historical. A representative roughly one-third transfer after twelve minutes
  is not a universal rate, and continued reporter expression prevents simple closed-mass-balance
  inference.
- Ducret OM reporter and dye controls support material transfer and a fusion interpretation,
  but no purified TraAB fusion assay or leaflet-resolved fusion structure is supplied.
  Narrow tubes did not show significant OM-protein transfer. Slime-trail uptake and
  physiological periplasmic transfer were not demonstrated; cytoplasmic or DNA transfer
  is not inferred.
- Native Ducret Methods show antibiotic concentrations with questionable mg/ml units.
  These were not silently corrected or propagated as validated requirements. Growth
  temperatures, bulk high-density mixtures and single-cell imaging conditions remain
  separate.
- Fresh native Wei 2014 and Cossey 2019 abstracts support tube and ecological boundaries.
  The 2020 correction abstract identifies its target article but does not describe
  Table 3 typesetting; retained detailed Results and correction notes are expressly
  historical. Neither negative competition results nor tube abundance is a substitute
  for a positive exchange assay.
- Fourteen selected objects are native XML, JSON, DOCX or publisher PNG. PDF/PNG renders
  of the two DOCX supplements are local reading derivatives, not additional primary
  source objects. Fifteen short evidence occurrences match native text, preserving
  inline XML words such as OMsfGFP.
- Native Pathak 2012 metadata specifies CC-BY-4.0, Ducret CC-BY-3.0 and Cao CC-BY-4.0.
  Pathak 2013 and the Cossey abstract records do not specify a license version, and
  none is guessed. Separate supplement/figure rights remain unknown when no independent
  license statement is present.
- Actual library receipt statuses are reported per source; pending does not mean shared.
  Catalog get failure is not evidence of remote absence. Web errors and challenge
  pages, failed sandbox document rendering, corrected source assessments and prior
  same-session CBORG budget probes are retained. No paid call, independent sign-off,
  external message, PR or merge is claimed.
tags:
- microbiology
- outer-membrane-exchange
- traab
- primary-evidence
```
