# Lipase: extracellular LipA triglyceride hydrolysis

- Review: 20261213T074327Z-lipase-triglyceride-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T06:54:53Z
- Finished UTC: 2026-12-13T07:43:27Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess representative microbial LipA triglyceride hydrolysis, partial-glyceride products and native secretion. Separate substrate-interface activity from interfacial activation, observed structure from substrate modeling, and current sequence metadata from historical preparations.

## Scope And Provenance

Complete record, all seven nodes and six edges, definition, sources, current protein example, canonical examples, discussions, history and affected products.

Selection: One microbial enzyme-activity record; no whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5fc76e9c68e8f3fae51245849528306d27a974ae.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000139 | data/traits/physiology/lipase_activity.yaml | maintained | lipase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000139 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000139 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000139 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000139 | Rendered scientific fields agree; unchanged definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000139 | Thirteen native original objects and eleven exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000139 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000139 | Current P37957 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular production phenotype and molecular function

identity: supported. Targets: traitmech:000139.

The cellular lipase-production definition is retained with primary microbial enzyme and secretion evidence. GO:0004806 supplies the molecular-function node, not an equivalent organism-level xref. The existing ontology gap and PROPOSED disposition remain unchanged. Tributyrin screening alone does not distinguish lipase from esterase.

### Representative LipA within the broad EstA/EstB family

graph: supported. Targets: traitmech:000139.

Edge 0 links the representative LipA family member to triacylglycerol-lipase activity using the purified bacterial enzyme. InterPro supplies broad family identity without importing its unchecked organism/enzyme narrative or its PhaZ7 representative structure. Family membership does not imply identical long-chain specificity for every member.

### Versioned strain-168 reference and historical numbering

evidence: supported. Targets: traitmech:000139.

Reviewed P37957 entry 161/sequence 2 is a 212-residue strain-168 reference, taxon 224308, proteome UP000001570. Signal 1–31 and chain 32–212 map mature Ser77/Asp133/His156 to precursor Ser108/Asp164/His187. The current precursor-133 L/V conflict and other historical sequence annotations prevent exact full-construct equivalence with every BCL1051 preparation. LipB and its A76G variant remain separate. The focused live accession audit passed.

### Single ester cleavage and measured product classes

graph: supported. Targets: traitmech:000139.

Edges 1–4 represent triglyceride plus inferred net water yielding diacylglycerol and fatty acid. Purified-enzyme triolein TLC includes standards and a no-enzyme control. Subsequent monoacylglycerol accumulation is documented outside the single-cleavage graph; complete free-glycerol formation is not asserted. Negligible isomerization was assumed by the authors. Neutral fatty-acid class notation is not a charge-balanced Rhea equation, and generic glyceride classes do not fix acyl composition, enantiomeric distribution or a mixed-product ratio.

### Observed catalytic geometry and absence of a required activation switch

graph: supported. Targets: traitmech:000139.

The primary LipA crystal structure directly supports catalytic-triad geometry and absence of a lid. Detailed substrate contacts are modeled from comparison with inhibited other lipases. The reported triacetin experiment shows no interfacial-activation jump; activity on an emulsified substrate does not establish such a switch. Crystal cadmium, uncertain terminal density and two asymmetric-unit molecules do not establish a physiological cofactor or dimer. Earlier mutant findings are cited background.

### Native secretion and the cellular production phenotype

graph: supported. Targets: traitmech:000139.

Edge 5 and the strain-168 example use wild-type culture-supernatant immunoblots under the tested rich and minimal conditions. The accompanying activity assay uses p-nitrophenyl palmitate. Triglyceride products were measured separately with purified BCL1051 overproducer enzyme. LipB induction, A76G stability and its homology model are not LipA results. No native growth on triolein or universal expression rule is inferred.

### Isolate naming and assay boundaries

evidence: supported. Targets: traitmech:000139.

The Savalia paper selects HAL-2 from seven isolates and calls it S113 in the Conclusion; exact stock equivalence is unverified. Partial 16S assignment and crude-supernatant activity do not identify a specific protein. The Carrazco-Palafox paper explicitly permits lipase or esterase clearing, and its strain-6633 control is not strain 168. Source temperature/activity and mm/cm inconsistencies are not exported as exact rates or optima. Medium effects do not establish gene regulation or direct enzyme metal binding.

### Original evidence, guarded curation and exact-commit validation

provenance: supported. Targets: traitmech:000139.

Thirteen native original objects and eleven exact evidence occurrences verify locally. All pages of the three mechanistic PDFs were read and rendered; screening HTML/XML was read without independently inspecting figure pixels. Reused originals were not reimported, and unknown original retrieval times remain unknown. Two newly registered sources retain final lookup outcomes and pending Drive publication. Guarded writer/history, maintained products and exact-source-commit QC passed. This target did not repeat CBORG probes after the preceding budget failures; Context7 availability evidence is historical. No paid call or independent sign-off is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1111/j.1432-1033.1993.tb18127.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1993.tb18127.x | supports | Complete six-page original PDF and text, Tables1–2 and Figures1–7 read and rendered; raw data and cited unpublished experiments not independently inspected. |
| source-2 | doi:10.1016/S0014-5793(01)02665-5; https://pure.rug.nl/ws/files/3075282/2001FEBSLettEggert.pdf | supports | All five rendered pages: repository cover and complete FEBS Letters 502:89–92 paper, Figures 1–4, Methods, Discussion and references. Raw measurements and earlier cited experiments were not separately inspected. |
| source-3 | doi:10.1006/jmbi.2001.4659; https://pure.rug.nl/ws/portalfiles/portal/3086276/2001JMolBiolvPouderoyen.pdf | supports | All thirteen rendered pages: repository cover and complete Journal of Molecular Biology 309:215–226 paper, Figures 1–8, Tables 1–2, Methods and references. Complete text was inspected with page images resolving column-order extraction and symbols. Raw diffraction data and cited mutagenesis experiments were not independently inspected. |
| source-4 | source:uniprot:P37957-json; https://rest.uniprot.org/uniprotkb/P37957.json | context_only | Native reviewed identity, versions, organism, names and locus, all comments and features, complete sequence, all nine citation records and selected InterPro/Pfam/PDB/Proteomes links inspected. Linked structures other than the selected 2001 paper were not independently assessed. |
| source-5 | source:quickgo:lipolysis-terms-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0004806,GO%3A0019433 | context_only | Both complete native QuickGO term records inspected, including identities, active status, definitions, aspects, synonym scopes and child relations. Linked ontology descendants and Rhea source record were not separately fetched. |
| source-6 | source:ols4:CHEBI-17855-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Complete native OLS term identity, active status, description, generic formula/charge/structure annotations, synonyms, cross-references and ontology links inspected. Linked molecules and publications were not independently assessed. |
| source-7 | source:ols4:CHEBI-18035-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Complete native OLS term identity, active status, description, generic formula/charge/structure annotations, synonyms, cross-references and ontology links inspected. Linked molecules and publications were not independently assessed. |
| source-8 | source:ols4:CHEBI-17408-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Complete native OLS term identity, active status, description, generic formula/charge/structure annotations, synonyms, cross-references and ontology links inspected. Linked molecules and publications were not independently assessed. |
| source-9 | source:ols4:CHEBI-35366-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Complete native OLS term identity, active status, description, generic formula/charge/structure annotations, synonyms, cross-references and ontology links inspected. Linked molecules and publications were not independently assessed. |
| source-10 | doi:10.1016/j.mex.2018.01.004; https://pmc.ncbi.nlm.nih.gov/articles/PMC6318097/ | supports | Native full-text XML identity, abstract, complete Methods/Validation/Discussion/Conclusion, both tables, Figure 1 caption and references inspected. Embedded figure pixels and raw assay measurements were not inspected. |
| source-11 | doi:10.22207/jpam.16.4.27; https://microbiologyjournal.org/identification-and-optimization-study-of-lipase-producing-bacteria-isolated-from-municipal-waste-and-bio-deteriorated-waste/ | supports | Native publisher HTML title, authors, DOI, dates, license, abstract, Introduction, full Methods, Results/Discussion, table, all eight figure captions and Conclusion inspected. Figure pixels, sequence accession contents, raw data and cited references were not independently inspected. |
| source-12 | source:interpro:IPR002918-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002918/ | context_only | Complete native family JSON inspected: identity/type/name, membership signatures, GO links, hierarchy/overlap, description flags and cited literature, counters and representative structure metadata. Linked signatures, structures and publications not selected separately are not independently assessed. |
| source-13 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water identity, label, definition, formula, charge and standard InChI read. Original acquisition timestamp and catalog provenance retained. |

## Limits And Additional Notes

- Author self-review only; no independent or human scientific sign-off, paid research, mapping-status promotion, PR or merge.
- All pages of the 1993 biochemical paper, 2001 secretion/comparison paper and 2001 structure paper were read and rendered. Native HTML/XML supplied the screening papers; their figure pixels and raw measurements were not independently inspected. Repository cover download dates and local file mtime are not provider retrieval timestamps or copyright permissions.
- Wild-type strain-168 secretion and BCL1051 purified-enzyme preparations are separate experiments. The native-supernatant activity assay used p-nitrophenyl palmitate, while the purified enzyme was assayed with triglycerides and product TLC. No native growth on triolein or uptake pathway is established.
- The graph represents the first triglyceride ester cleavage, producing diacylglycerol and fatty acid. The source also reports subsequent monoacylglycerol accumulation, without complete free-glycerol production. Positional preference is conditional; the authors assumed negligible isomerization rather than measuring its absence. Generic chemical classes do not encode exact chain composition or a fixed mixed-product ratio.
- Water is inferred net chemistry, not measured water consumption. The neutral fatty-acid class differs from the charge-explicit Rhea representation linked by GO/UniProt; no balanced charged equation or physiological protonation fraction is asserted.
- LipA lacks a lid and shows no interfacial activation jump in the reported triacetin experiment. Activity at a lipid–water interface is not equivalent to a required activation switch. Calcium effects on reaction rate do not establish universal metal dependence or direct atomic binding.
- The LipA crystal structure directly supports catalytic-site geometry. Bound-substrate contacts in that paper are modeled by comparison with inhibited other lipases, not a measured LipA substrate complex. Earlier mutant results are cited background. Crystal cadmium, uncertain N-terminal density and two molecules in the asymmetric unit are not evidence for a physiological metal cofactor or dimer.
- Current reviewed P37957 entry 161/sequence 2 is a 212-residue strain-168 reference, taxon 224308, proteome UP000001570. Mature Ser77/Asp133/His156 map to precursor Ser108/Asp164/His187. Sequence-conflict annotations, including precursor 133 L/V versus the early sequence, prevent an exact full-historical-construct claim. LipB induction, LipB A76G stability and a LipB homology model are not LipA experimental results.
- IPR002918 supplies a broad EstA/EstB family identity. Its unchecked organism/enzyme narrative and representative PhaZ7 structure are not used as LipA mechanism evidence. GO:0004806 is a molecular function and not an equivalent organism-level phenotype xref. The existing xref discussion and PROPOSED disposition remain unchanged.
- Tributyrin clearing can reflect lipases or esterases. Savalia et al. select HAL-2 from seven isolates and call it S113 in the Conclusion; exact stock equivalence is unverified. The screening papers contain activity/temperature and mm/cm inconsistencies, respectively. Those numbers are not exported as exact catalytic optima or rates, and medium effects are not gene-regulatory or purified-enzyme binding experiments.
- Thirteen native source objects and eleven exact evidence occurrences verify locally. Reused objects were not reimported and their original provider retrieval timestamps remain unknown. Two new objects were registered after final lookup review; list-zero/get-one outcomes do not establish remote absence. Drive publication remains pending, not shared. No configured library pins, limits or allowlists were changed.
- The shared catalog, reused Wiley TDM and institutional repository originals, native registry endpoints and web discovery supplied the selected evidence. This target did not repeat CBORG Tavily/Valency probes after their gelatinase budget errors; the retained Context7 failure is historical and not a fresh availability claim.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T074327Z-lipase-triglyceride-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Lipase: extracellular LipA triglyceride hydrolysis'
started_at: '2026-12-13T06:54:53Z'
finished_at: '2026-12-13T07:43:27Z'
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
summary: Assess representative microbial LipA triglyceride hydrolysis, partial-glyceride
  products and native secretion. Separate substrate-interface activity from interfacial
  activation, observed structure from substrate modeling, and current sequence metadata
  from historical preparations.
source:
  git_revision: 5fc76e9c68e8f3fae51245849528306d27a974ae
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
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
  - path: app/dashboard/priority.html
    sha256: 7c8231d81922e18047b5d93b1415dc37f161349403a80d3c989f16653bf9c7eb
    role: context
  - path: app/dashboard/priority.json
    sha256: 5bf99349651dc71f494e27db25eec26351be25fa02e596dcd2d2dfe315a5cfaa
    role: context
  - path: app/discussions/data.js
    sha256: ee9d6d9c944111a622503e955bcdbfcd7a045d3f71f554a635c0807e1b684a11
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/lipolysis.yaml
    sha256: 95b29b906a7ead9828848488826b68379a35ddde5149bf5f16335a9547afad59
    role: context
  - path: data/traits/physiology/lipase_activity.yaml
    sha256: fbf5fa0fad649b47c1685cb884690353bcb78b17cf47fc727db5b98f291a48e7
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/lipase_activity/2026-12-13T072145Z-codex-315fac.yaml
    sha256: 2c88cef56d03626aaa5cfce9ab56086c6b114275ca87b6b8837795446a1aa7ac
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: f186a59e1c8ab189b5c5000767f225e8250bae9f5534076d14cae4204f50444d
    role: context
  - path: pages/category/physiology.html
    sha256: 62243613ecac96285c63ad0739de469cd8e089614d17b99c782229c47077fec8
    role: context
  - path: pages/data/traits.json
    sha256: 8abac6f9733c4566411c6ca1f1256fcafefd8b50a49ab017e9ce62f9acf4f409
    role: context
  - path: pages/traits/physiology/lipase_activity.html
    sha256: b36de24c0afbdeec06d9b336e62e47c7fdfce4629747357252c07603ee635202
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 5b0b922beb91573797203609725b6eb62a0cf03ae569aef348d3205bfc89ef7c
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: b954cd0582dfec9cb2361df4c344eee73e1b68b330f63ddf1f0919d77208731f
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 83506115fe5fd1779d41515b23cbe4cb4593ebfefc24d37de7558396cc8bc0b0
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a2bfe8f7235719c2d486988ecd8249cc358ebb4e399b5eca510b8a7958b1ba17
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 4d341b29af209e40765227e2706d8acc20f7119f82800fd469f84dab3b82717f
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 6a26992b81f2a168490bd1009d7fa613f303a637d38af93e4176da1ae2a300e0
    role: context
  - path: research/lipase_activity-causal-research-2026-12-13.md
    sha256: b723f4151f5d6eba58f976f4eaad5eda392d4428a3a6ecc004b1cb4f4b76f6f0
    role: context
  - path: research/lipase_activity-causal-sources-2026-12-13.json
    sha256: c4209c6f3cf1476c586c0c5c1d5ec0fc05577a3ca0579e823e97a2f79de40856
    role: context
  - path: research/lipolysis-causal-curation-2026-12-10.md
    sha256: 31968e070013a578493f7d48e2511edec9b997168301c088301060b191bc7d18
    role: context
  - path: research/lipolysis-causal-sources-2026-12-10.json
    sha256: 771540f245292c32767f61081e99be8c63dc8dc5aba80ad6cd0242cd7ad5ab61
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
- target_id: traitmech:000139
  path: data/traits/physiology/lipase_activity.yaml
  label: lipase activity
  kind: maintained
  ownership_note: Guarded physiology-record curation with append-only history and
    maintained products. Identifier, definition, parent, synonyms, external-xref gap
    and PROPOSED disposition retained.
scope:
  description: Complete record, all seven nodes and six edges, definition, sources,
    current protein example, canonical examples, discussions, history and affected
    products.
  selection: One microbial enzyme-activity record; no whole-family or corpus completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000139
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Screening-paper figure pixels, raw measurements, original isolate sequences,
      earlier cited mutagenesis experiments and every historical full protein construct.
  - target: Unestablished physiology
    reason: Native growth on triglycerides, uptake, complete glycerol liberation,
      universal positional specificity, direct metal-binding dependence and physiological
      substrate-complex contacts.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000139
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000139
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000139
  command: uv run --offline python .temp/causal-20261210/inspect_lipase_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; unchanged definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000139
  command: uv run --offline python .temp/causal-20261210/verify_lipase_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Thirteen native original objects and eleven exact evidence occurrences
    verify locally; publication remains pending.
  target_ids:
  - traitmech:000139
  command: uv run --offline python .temp/causal-20261210/verify_lipase_sources.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000139
  command: uv run --offline python .temp/causal-20261210/check_lipase_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current P37957 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000139
  command: uv run --offline python .temp/causal-20261210/run_lipase_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1993.tb18127.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1993.tb18127.x
  accessed_at: '2026-12-13T06:58:52.596049Z'
  support: supports
  summary: Complete six-page original PDF and text, Tables1–2 and Figures1–7 read
    and rendered; raw data and cited unpublished experiments not independently inspected.
  snapshot_sha256: 4b4787c25c6479d7b8eeae5ebe109b8f59baaba101017b69b27272a2150ce767
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1016/S0014-5793(01)02665-5
  locator: https://pure.rug.nl/ws/files/3075282/2001FEBSLettEggert.pdf
  accessed_at: '2026-12-13T07:11:05.308752Z'
  support: supports
  summary: 'All five rendered pages: repository cover and complete FEBS Letters 502:89–92
    paper, Figures 1–4, Methods, Discussion and references. Raw measurements and earlier
    cited experiments were not separately inspected.'
  snapshot_sha256: 48cb28770c8eb0510fb98e23ee19145a85b39307bd80717efe4ddc04535403a1
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1006/jmbi.2001.4659
  locator: https://pure.rug.nl/ws/portalfiles/portal/3086276/2001JMolBiolvPouderoyen.pdf
  accessed_at: '2026-12-13T07:11:05.657497Z'
  support: supports
  summary: 'All thirteen rendered pages: repository cover and complete Journal of
    Molecular Biology 309:215–226 paper, Figures 1–8, Tables 1–2, Methods and references.
    Complete text was inspected with page images resolving column-order extraction
    and symbols. Raw diffraction data and cited mutagenesis experiments were not independently
    inspected.'
  snapshot_sha256: 7fa3c49416d0a57aaad2b9cf07f2d8d8e8acde056be4701811def0af461a7b6a
- evidence_id: source-4
  kind: database
  reference: source:uniprot:P37957-json
  locator: https://rest.uniprot.org/uniprotkb/P37957.json
  accessed_at: '2026-12-13T07:12:33.466505Z'
  support: context_only
  summary: Native reviewed identity, versions, organism, names and locus, all comments
    and features, complete sequence, all nine citation records and selected InterPro/Pfam/PDB/Proteomes
    links inspected. Linked structures other than the selected 2001 paper were not
    independently assessed.
  snapshot_sha256: e437b0937f65f10f86e2a0d524d0d03788f953101c49667f41974bc430728101
- evidence_id: source-5
  kind: database
  reference: source:quickgo:lipolysis-terms-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0004806,GO%3A0019433
  accessed_at: '2026-12-13T07:12:33.467511Z'
  support: context_only
  summary: Both complete native QuickGO term records inspected, including identities,
    active status, definitions, aspects, synonym scopes and child relations. Linked
    ontology descendants and Rhea source record were not separately fetched.
  snapshot_sha256: a67acb58e5ff810f777f8f91c6e2ab20c86a0392f38c21a6c169c3763d1ff1ab
- evidence_id: source-6
  kind: database
  reference: source:ols4:CHEBI-17855-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-13T07:12:33.468175Z'
  support: context_only
  summary: Complete native OLS term identity, active status, description, generic
    formula/charge/structure annotations, synonyms, cross-references and ontology
    links inspected. Linked molecules and publications were not independently assessed.
  snapshot_sha256: c9f207dac60046617dbad6d5363806a1594ee998717cbc7a13df7f806f4fa1e6
- evidence_id: source-7
  kind: database
  reference: source:ols4:CHEBI-18035-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-13T07:12:33.468790Z'
  support: context_only
  summary: Complete native OLS term identity, active status, description, generic
    formula/charge/structure annotations, synonyms, cross-references and ontology
    links inspected. Linked molecules and publications were not independently assessed.
  snapshot_sha256: ecbdafbd75ecad80f9b4deaf2f343c0f9603b81bce93178204726fc01ad6622c
- evidence_id: source-8
  kind: database
  reference: source:ols4:CHEBI-17408-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-13T07:12:33.469427Z'
  support: context_only
  summary: Complete native OLS term identity, active status, description, generic
    formula/charge/structure annotations, synonyms, cross-references and ontology
    links inspected. Linked molecules and publications were not independently assessed.
  snapshot_sha256: 23440f28304496581dc8cecccb0d8803dbc8e8126ba0118af891a9e23f1f5523
- evidence_id: source-9
  kind: database
  reference: source:ols4:CHEBI-35366-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-13T07:12:33.470190Z'
  support: context_only
  summary: Complete native OLS term identity, active status, description, generic
    formula/charge/structure annotations, synonyms, cross-references and ontology
    links inspected. Linked molecules and publications were not independently assessed.
  snapshot_sha256: 0b5a43e33b419a65be2fbcbcabeb7c362a798f04e68843481d5a9dac8aca11fd
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1016/j.mex.2018.01.004
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6318097/
  accessed_at: '2026-12-13T07:12:33.472900Z'
  support: supports
  summary: Native full-text XML identity, abstract, complete Methods/Validation/Discussion/Conclusion,
    both tables, Figure 1 caption and references inspected. Embedded figure pixels
    and raw assay measurements were not inspected.
  snapshot_sha256: 26d6b8fae15836577b8e8499d8f26a9e9bbcaea97f69c39275aea0572346ce1c
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.22207/jpam.16.4.27
  locator: https://microbiologyjournal.org/identification-and-optimization-study-of-lipase-producing-bacteria-isolated-from-municipal-waste-and-bio-deteriorated-waste/
  accessed_at: '2026-12-13T07:14:03.765747Z'
  support: supports
  summary: Native publisher HTML title, authors, DOI, dates, license, abstract, Introduction,
    full Methods, Results/Discussion, table, all eight figure captions and Conclusion
    inspected. Figure pixels, sequence accession contents, raw data and cited references
    were not independently inspected.
  snapshot_sha256: a96ddc85c6d1916dac1213eac4fda6cc903a870a8ee517c9c4c69dad2db4f82d
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR002918-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002918/
  accessed_at: '2026-12-13T07:14:04.084355Z'
  support: context_only
  summary: 'Complete native family JSON inspected: identity/type/name, membership
    signatures, GO links, hierarchy/overlap, description flags and cited literature,
    counters and representative structure metadata. Linked signatures, structures
    and publications not selected separately are not independently assessed.'
  snapshot_sha256: 1e8e87e8c22dda76be486ad8fd7ee29fc0648a0425ac8c3a500d309cf4d243d0
- evidence_id: source-13
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T07:12:33.798918Z'
  support: context_only
  summary: Native water identity, label, definition, formula, charge and standard
    InChI read. Original acquisition timestamp and catalog provenance retained.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular production phenotype and molecular function
  outcome: supported
  summary: The cellular lipase-production definition is retained with primary microbial
    enzyme and secretion evidence. GO:0004806 supplies the molecular-function node,
    not an equivalent organism-level xref. The existing ontology gap and PROPOSED
    disposition remain unchanged. Tributyrin screening alone does not distinguish
    lipase from esterase.
  target_ids:
  - traitmech:000139
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-10
- assessment_id: protein-function
  area: graph
  topic: Representative LipA within the broad EstA/EstB family
  outcome: supported
  summary: Edge 0 links the representative LipA family member to triacylglycerol-lipase
    activity using the purified bacterial enzyme. InterPro supplies broad family identity
    without importing its unchecked organism/enzyme narrative or its PhaZ7 representative
    structure. Family membership does not imply identical long-chain specificity for
    every member.
  target_ids:
  - traitmech:000139
  evidence_ids:
  - source-1
  - source-12
- assessment_id: sequence
  area: evidence
  topic: Versioned strain-168 reference and historical numbering
  outcome: supported
  summary: Reviewed P37957 entry 161/sequence 2 is a 212-residue strain-168 reference,
    taxon 224308, proteome UP000001570. Signal 1–31 and chain 32–212 map mature Ser77/Asp133/His156
    to precursor Ser108/Asp164/His187. The current precursor-133 L/V conflict and
    other historical sequence annotations prevent exact full-construct equivalence
    with every BCL1051 preparation. LipB and its A76G variant remain separate. The
    focused live accession audit passed.
  target_ids:
  - traitmech:000139
  evidence_ids:
  - source-4
  - source-1
  - source-3
  - source-2
- assessment_id: chemistry
  area: graph
  topic: Single ester cleavage and measured product classes
  outcome: supported
  summary: Edges 1–4 represent triglyceride plus inferred net water yielding diacylglycerol
    and fatty acid. Purified-enzyme triolein TLC includes standards and a no-enzyme
    control. Subsequent monoacylglycerol accumulation is documented outside the single-cleavage
    graph; complete free-glycerol formation is not asserted. Negligible isomerization
    was assumed by the authors. Neutral fatty-acid class notation is not a charge-balanced
    Rhea equation, and generic glyceride classes do not fix acyl composition, enantiomeric
    distribution or a mixed-product ratio.
  target_ids:
  - traitmech:000139
  evidence_ids:
  - source-1
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-13
- assessment_id: structure
  area: graph
  topic: Observed catalytic geometry and absence of a required activation switch
  outcome: supported
  summary: The primary LipA crystal structure directly supports catalytic-triad geometry
    and absence of a lid. Detailed substrate contacts are modeled from comparison
    with inhibited other lipases. The reported triacetin experiment shows no interfacial-activation
    jump; activity on an emulsified substrate does not establish such a switch. Crystal
    cadmium, uncertain terminal density and two asymmetric-unit molecules do not establish
    a physiological cofactor or dimer. Earlier mutant findings are cited background.
  target_ids:
  - traitmech:000139
  evidence_ids:
  - source-3
  - source-1
- assessment_id: secretion
  area: graph
  topic: Native secretion and the cellular production phenotype
  outcome: supported
  summary: Edge 5 and the strain-168 example use wild-type culture-supernatant immunoblots
    under the tested rich and minimal conditions. The accompanying activity assay
    uses p-nitrophenyl palmitate. Triglyceride products were measured separately with
    purified BCL1051 overproducer enzyme. LipB induction, A76G stability and its homology
    model are not LipA results. No native growth on triolein or universal expression
    rule is inferred.
  target_ids:
  - traitmech:000139
  evidence_ids:
  - source-2
  - source-1
- assessment_id: screening
  area: evidence
  topic: Isolate naming and assay boundaries
  outcome: supported
  summary: The Savalia paper selects HAL-2 from seven isolates and calls it S113 in
    the Conclusion; exact stock equivalence is unverified. Partial 16S assignment
    and crude-supernatant activity do not identify a specific protein. The Carrazco-Palafox
    paper explicitly permits lipase or esterase clearing, and its strain-6633 control
    is not strain 168. Source temperature/activity and mm/cm inconsistencies are not
    exported as exact rates or optima. Medium effects do not establish gene regulation
    or direct enzyme metal binding.
  target_ids:
  - traitmech:000139
  evidence_ids:
  - source-11
  - source-10
- assessment_id: provenance
  area: provenance
  topic: Original evidence, guarded curation and exact-commit validation
  outcome: supported
  summary: Thirteen native original objects and eleven exact evidence occurrences
    verify locally. All pages of the three mechanistic PDFs were read and rendered;
    screening HTML/XML was read without independently inspecting figure pixels. Reused
    originals were not reimported, and unknown original retrieval times remain unknown.
    Two newly registered sources retain final lookup outcomes and pending Drive publication.
    Guarded writer/history, maintained products and exact-source-commit QC passed.
    This target did not repeat CBORG probes after the preceding budget failures; Context7
    availability evidence is historical. No paid call or independent sign-off is claimed.
  target_ids:
  - traitmech:000139
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-11
  - source-10
  - source-4
  - source-12
findings: []
actions: []
links:
- research/lipase_activity-causal-sources-2026-12-13.json
- research/lipase_activity-causal-research-2026-12-13.md
- history/records/lipase_activity/2026-12-13T072145Z-codex-315fac.yaml
limitations:
- Author self-review only; no independent or human scientific sign-off, paid research,
  mapping-status promotion, PR or merge.
- All pages of the 1993 biochemical paper, 2001 secretion/comparison paper and 2001
  structure paper were read and rendered. Native HTML/XML supplied the screening papers;
  their figure pixels and raw measurements were not independently inspected. Repository
  cover download dates and local file mtime are not provider retrieval timestamps
  or copyright permissions.
- Wild-type strain-168 secretion and BCL1051 purified-enzyme preparations are separate
  experiments. The native-supernatant activity assay used p-nitrophenyl palmitate,
  while the purified enzyme was assayed with triglycerides and product TLC. No native
  growth on triolein or uptake pathway is established.
- The graph represents the first triglyceride ester cleavage, producing diacylglycerol
  and fatty acid. The source also reports subsequent monoacylglycerol accumulation,
  without complete free-glycerol production. Positional preference is conditional;
  the authors assumed negligible isomerization rather than measuring its absence.
  Generic chemical classes do not encode exact chain composition or a fixed mixed-product
  ratio.
- Water is inferred net chemistry, not measured water consumption. The neutral fatty-acid
  class differs from the charge-explicit Rhea representation linked by GO/UniProt;
  no balanced charged equation or physiological protonation fraction is asserted.
- LipA lacks a lid and shows no interfacial activation jump in the reported triacetin
  experiment. Activity at a lipid–water interface is not equivalent to a required
  activation switch. Calcium effects on reaction rate do not establish universal metal
  dependence or direct atomic binding.
- The LipA crystal structure directly supports catalytic-site geometry. Bound-substrate
  contacts in that paper are modeled by comparison with inhibited other lipases, not
  a measured LipA substrate complex. Earlier mutant results are cited background.
  Crystal cadmium, uncertain N-terminal density and two molecules in the asymmetric
  unit are not evidence for a physiological metal cofactor or dimer.
- Current reviewed P37957 entry 161/sequence 2 is a 212-residue strain-168 reference,
  taxon 224308, proteome UP000001570. Mature Ser77/Asp133/His156 map to precursor
  Ser108/Asp164/His187. Sequence-conflict annotations, including precursor 133 L/V
  versus the early sequence, prevent an exact full-historical-construct claim. LipB
  induction, LipB A76G stability and a LipB homology model are not LipA experimental
  results.
- IPR002918 supplies a broad EstA/EstB family identity. Its unchecked organism/enzyme
  narrative and representative PhaZ7 structure are not used as LipA mechanism evidence.
  GO:0004806 is a molecular function and not an equivalent organism-level phenotype
  xref. The existing xref discussion and PROPOSED disposition remain unchanged.
- Tributyrin clearing can reflect lipases or esterases. Savalia et al. select HAL-2
  from seven isolates and call it S113 in the Conclusion; exact stock equivalence
  is unverified. The screening papers contain activity/temperature and mm/cm inconsistencies,
  respectively. Those numbers are not exported as exact catalytic optima or rates,
  and medium effects are not gene-regulatory or purified-enzyme binding experiments.
- Thirteen native source objects and eleven exact evidence occurrences verify locally.
  Reused objects were not reimported and their original provider retrieval timestamps
  remain unknown. Two new objects were registered after final lookup review; list-zero/get-one
  outcomes do not establish remote absence. Drive publication remains pending, not
  shared. No configured library pins, limits or allowlists were changed.
- The shared catalog, reused Wiley TDM and institutional repository originals, native
  registry endpoints and web discovery supplied the selected evidence. This target
  did not repeat CBORG Tavily/Valency probes after their gelatinase budget errors;
  the retained Context7 failure is historical and not a fresh availability claim.
tags:
- microbiology
- lipase
- triglyceride
- hydrolysis
- secretion
```
