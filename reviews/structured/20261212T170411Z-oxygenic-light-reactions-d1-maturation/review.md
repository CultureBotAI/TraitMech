# Oxygenic photosynthesis: canonical light reactions, D1 maturation and PSI-independent scope

- Review: 20261212T170411Z-oxygenic-light-reactions-d1-maturation
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T16:38:06Z
- Finished UTC: 2026-12-12T17:04:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the corrected oxygenic light-reaction graph and precursor-D1 processing dependency at the exact source commit. Distinguish canonical biochemical background, abstract-level perturbation evidence and the measured PSI-independent phenotype from its proposed alternative mechanism.

## Scope And Provenance

The complete 22-node, 22-edge graph, changed definition, canonical taxon example, D1 reference, graph evidence, discussions, curation history and affected products.

Selection: One complete oxygenic photosynthesis record with graph-focused curation and no record sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1730c158a014daea19ae6243d5044baaa2938b40.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000034 | data/traits/metabolism/oxygenic_photosynthesis.yaml | maintained | oxygenic photosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000034 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000034 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000034 | Public review inputs match exact committed blobs. |
| derived-products | passed | True | traitmech:000034 | The rendered graph, search record and definition indexes agree with the maintained record; unrelated protein uses are preserved. |
| source-integrity | passed | True | traitmech:000034 | Seventeen selected/reused originals, local library records and pending publication receipts verified. |
| candidate-science | passed | True | traitmech:000034 | Twenty-four exact excerpt occurrences, graph typing, anchors, snippet quality and corpus compatibility verified. The first private draft failed a machine-only predicate gate and a malformed definition anchor; v2 uses a process-appropriate enables edge and a valid graph anchor. No maintained validator was relaxed. |
| focused-uniprot | passed | True | traitmech:000034 | P16033 passed the maintained live accession audit with zero findings; exact historical experimental-stock identity remains unclaimed. |

## Scientific And Domain Assessments

### Oxygenic metabolism without an unconditional PSI requirement

identity: supported. Targets: traitmech:000034.

The definition preserves light-powered inorganic-carbon fixation, water donation and oxygen release. It removes the universal two-photosystem requirement in light of the engineered/evolved phenotype, without changing identifier, parent photosynthesis, synonym or REVIEWED status. The canonical taxon example remains Synechocystis PCC6803; the redundant strain-pairing assertion is removed because registry identity does not authenticate experimental stocks. No human status promotion is inferred.

### Carrier order and reaction semantics

graph: supported. Targets: traitmech:000034.

The water-oxidation process has water input and oxygen output. PSII reduces the quinone pool, whose reduced members supply cytochrome b6f; plastocyanin or cytochrome c6 explicitly mediates transfer to PSI and then ferredoxin. The FNR node is a molecular activity with oxidized NADP+ input and NADPH output, correcting the former claim that FNR reduces NADPH. Canonical chain statements are biochemical context in the inspected sources, not novel whole-cell flux measurements. The Utschig experiments instead use Ru-sensitized Fd/Fld biohybrids; their native-chain background is labeled accordingly.

### A process separates gradient and ATP product

graph: supported. Targets: traitmech:000034.

The light-reaction pathway generates proton motive force, which enables the ATP-synthesis process; the ATP synthase complex also enables that process, whose output is ATP. This corrects the chemical-as-process shortcut. GO complex identity and biochemical coupling context remain separate. No measured ATP/proton ratio, intracellular speciation, complete Calvin-cycle mechanism or whole-cell energy/carbon balance is claimed.

### Genetic and isolated-complex dependencies

graph: supported. Targets: traitmech:000034.

CtpA enables precursor-D1 processing, which contributes to PSII donor-side water oxidation and promotes stable manganese/extrinsic-protein association. Anbudurai reports targeted insertion, larger precursor D1 and loss of water-derived electron acceptance despite retained reaction-center readouts. Roose distinguishes isolated mutant PSII from membranes retaining manganese and PsbO/PsbV. Processing-before-assembly is an arrested-complex inference, not directly timed kinetics. Shestakov provides independent mutation/complementation context without a direct D1 cleavage assay. No exact bond, universal processing requirement or Psb27 causal reaction is asserted.

### Measured phenotype versus proposed molecular route

evidence: supported. Targets: traitmech:000034.

The full 2026 main paper supports PSI-less engineered/evolved photoautotrophy, bicarbonate incorporation and net oxygen release under stated conditions. FusA substitutions are background dependent; fresh Delta-psaAB plus I28T needs additional adaptation. The ndhB disruption was incompletely segregated. Reverse NDH-1 flux, oxidase allocation and FusA/LmbP molecular effects remain proposed, with modeled stoichiometries distinct from measurements. An anchored open discussion requests direction-specific flux and construct/segregation evidence before adding that alternative route. Moore abundance/activity relationships and growth thresholds remain study-specific.

### D1 component and strain context

grounding: supported. Targets: traitmech:000034.

Reviewed P16033 entry 188/sequence 1 identifies a 360-aa Kazusa D1 reference with chain 1-344, propeptide 345-360 and proteome UP000001425. Both psbA2/slr1311 and psbA3/sll1867 are native gene entries. The graph uses psbA2 as a representative label while explicitly excluding exact experimental locus/stock authentication. The accession is a component example on PSII, not a whole-complex identifier. The canonical organism example uses taxon 1148 while the registry reference uses 1111708; the audit passes without treating these as exact experimental matches.

### Native identity does not substitute for mechanism

grounding: supported. Targets: traitmech:000034.

GO photosystem and cytochrome-b6f identifiers denote complexes, GO:0004324 denotes activity, and the ATP synthase term denotes the F-type complex. Their general definitions do not imply that every type-I/type-II system is oxygenic or establish strain-specific subunit counts. ChEBI entries distinguish substrate/product identities without imposing intracellular charge states. Three protein nodes remain reviewed label-only for exact-scope reasons. The retained METPO proton-motive-force identifier is identified as a repository proposal placeholder.

### Guarded mutation and exact committed products

provenance: supported. Targets: traitmech:000034.

Seventeen selected/reused source objects and local library records, 24 exact snippet occurrences, guarded curation, per-record event, append-only history, 18 maintained preparation commands, focused accession audit and exact-source full QC are verified. The graph and definition/search indexes match maintained data. All snippet and predicate findings are clear for this candidate. Drive publication remains pending. CBORG budget failures were respected and no paid call, independent review or human status promotion occurred.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | DOI:10.1128/jb.00454-23; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A38695523+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native MED abstract and Importance section, DOI/PMID/PMCID, title, authors, publication date, journal and full-text metadata inspected. Full Methods, figure pixels, growth media/light regimes, exact promoter constructs, numerical tables, supplements and raw data were not inspected through this abstract. |
| source-2 | DOI:10.1038/s41467-026-74903-2; https://www.nature.com/articles/s41467-026-74903-2.pdf | supports | All 15 pages of the original publisher PDF were visually inspected, including title/date/abstract, complete Introduction/Results/Discussion/Methods, Figures 1-7, Tables 1-3, references and rights notice; layout text was cross-checked. Supplementary figures/tables, reporting summary, source-data spreadsheets, raw sequencing/proteomics repositories and individual construct sequences were not acquired or independently reanalysed. |
| source-3 | source:uniprot:P16033-json; https://rest.uniprot.org/uniprotkb/P16033.json | context_only | Inspected native accession/status, names, taxon/strain, both gene/locus entries, entry and sequence versions, complete 360-aa sequence, chain/propeptide features, protein-existence level, function/subunit/PTM summaries, Proteomes/InterPro/PDB cross-references, and all nine reference titles with selected DOI/PMID links. No original structures or causal experiments were inspected through this database entry. |
| source-4 | DOI:10.1016/S0021-9258(17)32175-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8034700+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native MED abstract, title, authors, DOI/PMID, journal/year and full-text link metadata inspected. No full Methods/results/figures, PSII assay conditions, complementation construct boundaries beyond the abstract, direct D1 cleavage assay, purified-protease activity, or original sequence data were inspected. |
| source-5 | DOI:10.1074/jbc.m408458200; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15308630+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native Europe PMC MED abstract and bibliographic/access metadata inspected. Original full Methods/results/figures, growth and assay conditions, construct sequences, detection limits and raw data were not inspected. Publisher/institutional PDF access failures are retained separately; no remote-library absence is inferred from the generic get failure. |
| source-6 | DOI:10.1073/pnas.91.17.8082; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8058761+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native Europe PMC MED abstract and bibliographic/access metadata inspected. Original full Methods/results/figures, growth and assay conditions, construct sequences, detection limits and raw data were not inspected. Publisher/institutional PDF access failures are retained separately; no remote-library absence is inferred from the generic get failure. |
| source-7 | DOI:10.1039/D2SC01546C; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A35756516+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native MED abstract and bibliographic/access metadata inspected. The original full Methods, figures, supplementary data, native-PSI controls, protein source strains and constructs were not inspected. Full-text API/publisher failures are retained; they do not establish that the paper is unavailable elsewhere. |
| source-8 | GO:0009523; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009523 | context_only | Complete returned GO term inspected: exact identifier/label, defining ontology, nonobsolete status, cellular-component namespace, definition, taxonomic exclusions, definition citations and links. No primary literature body or ontology ancestry expansion was inspected through this response. |
| source-9 | GO:0009522; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009522 | context_only | Inspected exact native identifier/label, nonobsolete status, ontology/namespace, complete definition, synonyms, annotations and definition citations. No primary experiment or native linked Rhea record was inspected through this registry response. |
| source-10 | GO:0009512; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009512 | context_only | Inspected exact native identifier/label, nonobsolete status, ontology/namespace, complete definition, synonyms, annotations and definition citations. No primary experiment or native linked Rhea record was inspected through this registry response. |
| source-11 | GO:0004324; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004324 | context_only | Inspected exact native identifier/label, nonobsolete status, ontology/namespace, complete definition, synonyms, annotations and definition citations. No primary experiment or native linked Rhea record was inspected through this registry response. |
| source-12 | CHEBI:18009; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18009 | context_only | Native identifier, active status, label, definition when present, formula, charge, stereochemical structure and cross-references inspected. The reference form does not establish measured assay speciation, concentration, flux or a balanced complete cellular reaction. |
| source-13 | CHEBI:15422; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422 | context_only | Native identifier, active status, label, definition when present, formula, charge, stereochemical structure and cross-references inspected. The reference form does not establish measured assay speciation, concentration, flux or a balanced complete cellular reaction. |
| source-14 | source:ols:GO0045259-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-15 | source:ols:CHEBI16474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16474 | context_only | Native term identity, active status, definition, namespace or formula/charge, stereochemical structure and cross-references read. Chemical reference form is not measured assay speciation. |
| source-16 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379 | context_only | Native OLS chemical identity, definition, formula and charge reread for respiratory chemistry. This reference form does not establish exact magnesium binding, protonation in the assay, turnover rate, chemical-product measurement or in vivo flux. |
| source-17 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Retained native ChEBI water entry read in full, with H2O, zero charge and matching InChI. Original provider retrieval time is unavailable in the selected registration; its library import time is kept separate. No current release upgrade, independently measured water product or exact assay speciation is inferred. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off and no mapping-status promotion.
- The canonical light-reaction chain is biochemical context in the inspected primary papers, not their novel experimental result. It does not alone establish carbon-assimilation sufficiency.
- All 15 main pages, seven figures and three tables of Ludwiczak 2026 were inspected. Supplements, raw datasets and individual construct sequences were not reviewed.
- PSI-independent photoautotrophy is demonstrated in engineered/evolved Synechocystis backgrounds. FusA effects depend on background, ndhB disruption was not fully segregated, and reverse NDH-1 transfer, oxidase allocation and whole-cell energy budgets remain proposed/model-based.
- Shestakov 1994, Anbudurai 1994, Roose 2004, Moore 2024 and Utschig 2022 were inspected as complete native abstracts. Full Methods and figure pixels were unavailable in the acquired evidence; failed lawful full-text routes are retained privately.
- CtpA processing support is genetic/immunoblot and isolated-complex evidence, not an inspected purified-enzyme cleavage assay, exact bond or directly timed assembly sequence. Manganese and extrinsic proteins in isolated PSII are distinct from their retention in mutant membranes. Psb27 association is not a demonstrated causal reaction.
- Utschig uses Ru-sensitized Fd/Fld biohybrids in its new experiments; the native PSI-to-FNR sequence in its abstract is biochemical background, not newly measured native whole-cell flux.
- D1 P16033 is a reviewed Kazusa component reference, entry 188/sequence 1, with both psbA2 and psbA3. It is neither the complete PSII complex nor authentication of a historical experimental stock or isoform.
- Native GO and ChEBI records establish semantic identities, not strain-specific experiments, dominant intracellular speciation or exact proton/ATP stoichiometry. GO:0004324 is an activity; GO photosystem terms are broader than the oxygenic context.
- The existing synonym and parent relationship are preserved; their legacy cited originals were not independently reauthenticated. The definition and canonical taxon evidence were revised using the inspected 2026 paper.
- Seventeen selected/reused source objects and local library records are durable and hash-verified. Drive publication remains pending, not shared. The reused water object has no original provider-retrieval timestamp; library import time is separate.
- Existing CBORG Tavily, Valency and Context7 budget failures were retained without retries or budget/configuration changes. No paid research or author contact occurred.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T170411Z-oxygenic-light-reactions-d1-maturation
kind: record
repository: culturebotai/TraitMech
title: 'Oxygenic photosynthesis: canonical light reactions, D1 maturation and PSI-independent
  scope'
started_at: '2026-12-12T16:38:06Z'
finished_at: '2026-12-12T17:04:11Z'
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
summary: Assess the corrected oxygenic light-reaction graph and precursor-D1 processing
  dependency at the exact source commit. Distinguish canonical biochemical background,
  abstract-level perturbation evidence and the measured PSI-independent phenotype
  from its proposed alternative mechanism.
source:
  git_revision: 1730c158a014daea19ae6243d5044baaa2938b40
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
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: d0104cd3f33c46b4c5c8906e42596ca4c3d1a4283645a020937c9fe8e5a0cd1f
    role: context
  - path: app/dashboard/priority.json
    sha256: b6a7b8a9bcc177e0944fa1077157f085a8ebb05b9b4fcbc83354adacaaf1ab31
    role: context
  - path: app/discussions/data.js
    sha256: 8711f0eb7116ebe3a0a598472ab144e58207770e63efe7b4b0a5744c62228cdc
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/oxygenic_photosynthesis.yaml
    sha256: 4ea59c7a2af2df539a95435bf533f42ee424715d8c5da6048cc9cd3de2d2f54a
    role: target
  - path: data/traits/metabolism/photosynthesis.yaml
    sha256: b8b1b54bf25a7832f21a9436c03bb101fae9f5ad1d9ffc9d97b65f73a5bab88a
    role: context
  - path: data/traits/metabolism/phototrophy.yaml
    sha256: 877c15bb8654ed7f20eb98dff83b4cda4e5842ca399dc6728e2ceb6ad79e6bf5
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
  - path: history/records/oxygenic_photosynthesis/2026-12-12T164532Z-codex-c0c6d0.yaml
    sha256: e3d2004f357cfed7b9eff5826b48ca9e3014f30d656a79f6615210317438dbd8
    role: context
  - path: pages/browse.html
    sha256: e79611caaf3884d770ce215e3806393f82042f664c3bd52f73c37fb5c154f0ee
    role: context
  - path: pages/category/metabolism.html
    sha256: e681e6029f0afef6475fb1bdfc217d3c368ba64a742144c9362e00df00d42177
    role: context
  - path: pages/data/traits.json
    sha256: 430c74d323f8c9e09a78475cc4eca4e5833f3161619741c34645c2cdf10d97ce
    role: context
  - path: pages/traits/metabolism/oxygenic_photosynthesis.html
    sha256: 4fef7dcc214f086c3add919ef7489a8a49903d72a01339e370cf22dd508cc057
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 4279a5ab4ae3b5284476d1f112bb0e53d53ee141a19d8c2fed0541fa0e87352e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8f97e10f5d895493e53b79f91db165ba245c7b83896d24201112c5bca3b970b2
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 2703398e3ce6b7493080ce6dbdef25a7978ab9602fb9c0fb7049d259023b8eba
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 37926945a701fff42eb6d530b21afc78436e957e55bb99bd530680d06b51ed83
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: a337012ab8e64f5a26e2a418e6bbea0036d042354acab4f7e1ec288a300c5021
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 454c3007869df993d36f42c0170faad352a383b8b731f1491df26471f89cc303
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 708fdee7658dd1cc20dd6c83d9b1d0d58bd36b77cb491f5615ce73624eb7da23
    role: context
  - path: research/oxygenic-photosynthesis-causal-research-2026-12-12.md
    sha256: 85680805805b759251efc37fd58cee4279d0a1bf65b8f39ab49baba51c2586d7
    role: context
  - path: research/oxygenic-photosynthesis-causal-sources-2026-12-12.json
    sha256: a8988fe8693a967eceb5769ecdbf9b8d779fa0f2a1226a8c6414264869af082f
    role: context
  - path: research/traits/metabolism/oxygenic_photosynthesis-deep-research-falcon.md
    sha256: 4de8bdf6a0e46c1d3e9bb7c244447fd9b91809963ce69756e3fd727e45324cd2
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
- target_id: traitmech:000034
  path: data/traits/metabolism/oxygenic_photosynthesis.yaml
  label: oxygenic photosynthesis
  kind: maintained
  ownership_note: Authorized microbiological causal-graph curation; target retained
    from frozen inspection.
scope:
  description: The complete 22-node, 22-edge graph, changed definition, canonical
    taxon example, D1 reference, graph evidence, discussions, curation history and
    affected products.
  selection: One complete oxygenic photosynthesis record with graph-focused curation
    and no record sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000034
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Retained synonym and hierarchy source authentication
    reason: Preserved identity relationships; their legacy cited originals were not
      fully reauthenticated.
  - target: Uninspected primary materials
    reason: Five selected papers were complete-native-abstract inspections. Their
      full Methods/figures, all supplementary materials and raw datasets were not
      inspected.
  - target: Universal pathway coverage and quantitative cellular budgets
    reason: The canonical route and bounded D1 dependency do not resolve all electron
      sinks, carbon-assimilation machinery, exact energy budgets or the proposed PSI-independent
      electron-transfer route.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000034
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000034
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match exact committed blobs.
  target_ids:
  - traitmech:000034
  command: uv run --offline python .temp/causal-20261210/inspect_oxygenic_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graph, search record and definition indexes agree with the
    maintained record; unrelated protein uses are preserved.
  target_ids:
  - traitmech:000034
  command: uv run --offline python .temp/causal-20261210/verify_oxygenic_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Seventeen selected/reused originals, local library records and pending
    publication receipts verified.
  target_ids:
  - traitmech:000034
  command: uv run --offline python .temp/causal-20261210/verify_oxygenic_sources.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Twenty-four exact excerpt occurrences, graph typing, anchors, snippet quality
    and corpus compatibility verified. The first private draft failed a machine-only
    predicate gate and a malformed definition anchor; v2 uses a process-appropriate
    enables edge and a valid graph anchor. No maintained validator was relaxed.
  target_ids:
  - traitmech:000034
  command: uv run --offline python .temp/causal-20261210/check_oxygenic_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: P16033 passed the maintained live accession audit with zero findings; exact
    historical experimental-stock identity remains unclaimed.
  target_ids:
  - traitmech:000034
  command: uv run --offline python .temp/causal-20261210/run_oxygenic_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: DOI:10.1128/jb.00454-23
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A38695523+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T16:40:34.766925Z'
  support: supports
  summary: Complete native MED abstract and Importance section, DOI/PMID/PMCID, title,
    authors, publication date, journal and full-text metadata inspected. Full Methods,
    figure pixels, growth media/light regimes, exact promoter constructs, numerical
    tables, supplements and raw data were not inspected through this abstract.
  snapshot_sha256: d30ea677c63422f53b0552f6432db52474be89be9765b0210f331ef2db871a54
- evidence_id: source-2
  kind: primary_source
  reference: DOI:10.1038/s41467-026-74903-2
  locator: https://www.nature.com/articles/s41467-026-74903-2.pdf
  accessed_at: '2026-12-12T16:40:34.780091Z'
  support: supports
  summary: All 15 pages of the original publisher PDF were visually inspected, including
    title/date/abstract, complete Introduction/Results/Discussion/Methods, Figures
    1-7, Tables 1-3, references and rights notice; layout text was cross-checked.
    Supplementary figures/tables, reporting summary, source-data spreadsheets, raw
    sequencing/proteomics repositories and individual construct sequences were not
    acquired or independently reanalysed.
  snapshot_sha256: c40e19e210c583d998a858caae208bf5a13781e56c6e6e4ae5bea7c0fc7625ba
- evidence_id: source-3
  kind: database
  reference: source:uniprot:P16033-json
  locator: https://rest.uniprot.org/uniprotkb/P16033.json
  accessed_at: '2026-12-12T16:40:34.781137Z'
  support: context_only
  summary: Inspected native accession/status, names, taxon/strain, both gene/locus
    entries, entry and sequence versions, complete 360-aa sequence, chain/propeptide
    features, protein-existence level, function/subunit/PTM summaries, Proteomes/InterPro/PDB
    cross-references, and all nine reference titles with selected DOI/PMID links.
    No original structures or causal experiments were inspected through this database
    entry.
  snapshot_sha256: 002d879f5e81a66b28618161fa80d4ce4c4e99e5e4cf256b47628aa6aeaf8a02
- evidence_id: source-4
  kind: primary_source
  reference: DOI:10.1016/S0021-9258(17)32175-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8034700+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T16:40:34.781883Z'
  support: supports
  summary: Complete native MED abstract, title, authors, DOI/PMID, journal/year and
    full-text link metadata inspected. No full Methods/results/figures, PSII assay
    conditions, complementation construct boundaries beyond the abstract, direct D1
    cleavage assay, purified-protease activity, or original sequence data were inspected.
  snapshot_sha256: 45eebb4cfadc5d363a09d6ce6bb9af64292468d1d19eb4d32c10596769c58f12
- evidence_id: source-5
  kind: primary_source
  reference: DOI:10.1074/jbc.m408458200
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A15308630+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T16:40:34.782552Z'
  support: supports
  summary: Complete native Europe PMC MED abstract and bibliographic/access metadata
    inspected. Original full Methods/results/figures, growth and assay conditions,
    construct sequences, detection limits and raw data were not inspected. Publisher/institutional
    PDF access failures are retained separately; no remote-library absence is inferred
    from the generic get failure.
  snapshot_sha256: 2e0b01d766606c4772433d47ba2769b1f37aae74afb4d2c8a79a638bbf13607d
- evidence_id: source-6
  kind: primary_source
  reference: DOI:10.1073/pnas.91.17.8082
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8058761+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T16:40:34.783373Z'
  support: supports
  summary: Complete native Europe PMC MED abstract and bibliographic/access metadata
    inspected. Original full Methods/results/figures, growth and assay conditions,
    construct sequences, detection limits and raw data were not inspected. Publisher/institutional
    PDF access failures are retained separately; no remote-library absence is inferred
    from the generic get failure.
  snapshot_sha256: 4ceeb4eca4039e499bac6ad78dbbc88a7c565ecac96767cae2b6b415d0c504f1
- evidence_id: source-7
  kind: primary_source
  reference: DOI:10.1039/D2SC01546C
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A35756516+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T16:40:34.784083Z'
  support: supports
  summary: Complete native MED abstract and bibliographic/access metadata inspected.
    The original full Methods, figures, supplementary data, native-PSI controls, protein
    source strains and constructs were not inspected. Full-text API/publisher failures
    are retained; they do not establish that the paper is unavailable elsewhere.
  snapshot_sha256: 283042c9c00d12f077e5ac0a4005fc626486f0a4997083121dc30e203c3462c0
- evidence_id: source-8
  kind: database
  reference: GO:0009523
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009523
  accessed_at: '2026-12-12T16:40:34.784761Z'
  support: context_only
  summary: 'Complete returned GO term inspected: exact identifier/label, defining
    ontology, nonobsolete status, cellular-component namespace, definition, taxonomic
    exclusions, definition citations and links. No primary literature body or ontology
    ancestry expansion was inspected through this response.'
  snapshot_sha256: c6ce4061cd8f07d54163d5e699ce3131524be2b6beceadae7ea902d7be730be8
- evidence_id: source-9
  kind: database
  reference: GO:0009522
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009522
  accessed_at: '2026-12-12T16:40:34.785454Z'
  support: context_only
  summary: Inspected exact native identifier/label, nonobsolete status, ontology/namespace,
    complete definition, synonyms, annotations and definition citations. No primary
    experiment or native linked Rhea record was inspected through this registry response.
  snapshot_sha256: e2624c6b2fec3dba31f33c8d713cae25a4b187dda87892f6725066c5d10354b5
- evidence_id: source-10
  kind: database
  reference: GO:0009512
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009512
  accessed_at: '2026-12-12T16:40:34.786266Z'
  support: context_only
  summary: Inspected exact native identifier/label, nonobsolete status, ontology/namespace,
    complete definition, synonyms, annotations and definition citations. No primary
    experiment or native linked Rhea record was inspected through this registry response.
  snapshot_sha256: 58f36f10a0bf60ac74e72daf4100f3d13f74d7c3d04aaa15e44ee8917da2d81d
- evidence_id: source-11
  kind: database
  reference: GO:0004324
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004324
  accessed_at: '2026-12-12T16:40:34.786968Z'
  support: context_only
  summary: Inspected exact native identifier/label, nonobsolete status, ontology/namespace,
    complete definition, synonyms, annotations and definition citations. No primary
    experiment or native linked Rhea record was inspected through this registry response.
  snapshot_sha256: af7b54f4cb4ae8098e3cd01229ae212e61f75bb3028497e98c03143d8c65d67c
- evidence_id: source-12
  kind: database
  reference: CHEBI:18009
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18009
  accessed_at: '2026-12-12T16:40:34.787774Z'
  support: context_only
  summary: Native identifier, active status, label, definition when present, formula,
    charge, stereochemical structure and cross-references inspected. The reference
    form does not establish measured assay speciation, concentration, flux or a balanced
    complete cellular reaction.
  snapshot_sha256: d179a83a27392f02baa1408f89d6823879060bcc09932d9f307136a43bec1922
- evidence_id: source-13
  kind: database
  reference: CHEBI:15422
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422
  accessed_at: '2026-12-12T16:40:34.788476Z'
  support: context_only
  summary: Native identifier, active status, label, definition when present, formula,
    charge, stereochemical structure and cross-references inspected. The reference
    form does not establish measured assay speciation, concentration, flux or a balanced
    complete cellular reaction.
  snapshot_sha256: 783618fc6890484fb381de57717b91035e1eed105e7f9f6598de0c3915cfa526
- evidence_id: source-14
  kind: database
  reference: source:ols:GO0045259-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259
  accessed_at: '2026-12-12T16:40:34.789215Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: e98a58c789be65326841bc6ab9e481f1167635e602a5446626326b2f4890db80
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI16474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16474
  accessed_at: '2026-12-12T16:40:34.789720Z'
  support: context_only
  summary: Native term identity, active status, definition, namespace or formula/charge,
    stereochemical structure and cross-references read. Chemical reference form is
    not measured assay speciation.
  snapshot_sha256: a1839034f4cd55fb350860ea336b97884d8b7f9cd7cce8f3630a6ce0425ee22c
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379
  accessed_at: '2026-12-12T16:40:34.790479Z'
  support: context_only
  summary: Native OLS chemical identity, definition, formula and charge reread for
    respiratory chemistry. This reference form does not establish exact magnesium
    binding, protonation in the assay, turnover rate, chemical-product measurement
    or in vivo flux.
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
- evidence_id: source-17
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-12T16:40:34.791100Z'
  support: context_only
  summary: Retained native ChEBI water entry read in full, with H2O, zero charge and
    matching InChI. Original provider retrieval time is unavailable in the selected
    registration; its library import time is kept separate. No current release upgrade,
    independently measured water product or exact assay speciation is inferred.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
assessments:
- assessment_id: identity-and-scope
  area: identity
  topic: Oxygenic metabolism without an unconditional PSI requirement
  outcome: supported
  summary: The definition preserves light-powered inorganic-carbon fixation, water
    donation and oxygen release. It removes the universal two-photosystem requirement
    in light of the engineered/evolved phenotype, without changing identifier, parent
    photosynthesis, synonym or REVIEWED status. The canonical taxon example remains
    Synechocystis PCC6803; the redundant strain-pairing assertion is removed because
    registry identity does not authenticate experimental stocks. No human status promotion
    is inferred.
  target_ids:
  - traitmech:000034
  evidence_ids:
  - source-2
  - source-3
- assessment_id: canonical-electron-transfer
  area: graph
  topic: Carrier order and reaction semantics
  outcome: supported
  summary: The water-oxidation process has water input and oxygen output. PSII reduces
    the quinone pool, whose reduced members supply cytochrome b6f; plastocyanin or
    cytochrome c6 explicitly mediates transfer to PSI and then ferredoxin. The FNR
    node is a molecular activity with oxidized NADP+ input and NADPH output, correcting
    the former claim that FNR reduces NADPH. Canonical chain statements are biochemical
    context in the inspected sources, not novel whole-cell flux measurements. The
    Utschig experiments instead use Ru-sensitized Fd/Fld biohybrids; their native-chain
    background is labeled accordingly.
  target_ids:
  - traitmech:000034
  evidence_ids:
  - source-2
  - source-7
  - source-11
  - source-12
  - source-15
- assessment_id: energy-coupling
  area: graph
  topic: A process separates gradient and ATP product
  outcome: supported
  summary: The light-reaction pathway generates proton motive force, which enables
    the ATP-synthesis process; the ATP synthase complex also enables that process,
    whose output is ATP. This corrects the chemical-as-process shortcut. GO complex
    identity and biochemical coupling context remain separate. No measured ATP/proton
    ratio, intracellular speciation, complete Calvin-cycle mechanism or whole-cell
    energy/carbon balance is claimed.
  target_ids:
  - traitmech:000034
  evidence_ids:
  - source-2
  - source-14
  - source-13
- assessment_id: d1-processing
  area: graph
  topic: Genetic and isolated-complex dependencies
  outcome: supported
  summary: CtpA enables precursor-D1 processing, which contributes to PSII donor-side
    water oxidation and promotes stable manganese/extrinsic-protein association. Anbudurai
    reports targeted insertion, larger precursor D1 and loss of water-derived electron
    acceptance despite retained reaction-center readouts. Roose distinguishes isolated
    mutant PSII from membranes retaining manganese and PsbO/PsbV. Processing-before-assembly
    is an arrested-complex inference, not directly timed kinetics. Shestakov provides
    independent mutation/complementation context without a direct D1 cleavage assay.
    No exact bond, universal processing requirement or Psb27 causal reaction is asserted.
  target_ids:
  - traitmech:000034
  evidence_ids:
  - source-6
  - source-5
  - source-4
- assessment_id: psi-independent-boundary
  area: evidence
  topic: Measured phenotype versus proposed molecular route
  outcome: supported
  summary: The full 2026 main paper supports PSI-less engineered/evolved photoautotrophy,
    bicarbonate incorporation and net oxygen release under stated conditions. FusA
    substitutions are background dependent; fresh Delta-psaAB plus I28T needs additional
    adaptation. The ndhB disruption was incompletely segregated. Reverse NDH-1 flux,
    oxidase allocation and FusA/LmbP molecular effects remain proposed, with modeled
    stoichiometries distinct from measurements. An anchored open discussion requests
    direction-specific flux and construct/segregation evidence before adding that
    alternative route. Moore abundance/activity relationships and growth thresholds
    remain study-specific.
  target_ids:
  - traitmech:000034
  evidence_ids:
  - source-2
  - source-1
- assessment_id: protein-reference
  area: grounding
  topic: D1 component and strain context
  outcome: supported
  summary: Reviewed P16033 entry 188/sequence 1 identifies a 360-aa Kazusa D1 reference
    with chain 1-344, propeptide 345-360 and proteome UP000001425. Both psbA2/slr1311
    and psbA3/sll1867 are native gene entries. The graph uses psbA2 as a representative
    label while explicitly excluding exact experimental locus/stock authentication.
    The accession is a component example on PSII, not a whole-complex identifier.
    The canonical organism example uses taxon 1148 while the registry reference uses
    1111708; the audit passes without treating these as exact experimental matches.
  target_ids:
  - traitmech:000034
  evidence_ids:
  - source-3
  - source-6
  - source-2
- assessment_id: semantic-grounding
  area: grounding
  topic: Native identity does not substitute for mechanism
  outcome: supported
  summary: GO photosystem and cytochrome-b6f identifiers denote complexes, GO:0004324
    denotes activity, and the ATP synthase term denotes the F-type complex. Their
    general definitions do not imply that every type-I/type-II system is oxygenic
    or establish strain-specific subunit counts. ChEBI entries distinguish substrate/product
    identities without imposing intracellular charge states. Three protein nodes remain
    reviewed label-only for exact-scope reasons. The retained METPO proton-motive-force
    identifier is identified as a repository proposal placeholder.
  target_ids:
  - traitmech:000034
  evidence_ids:
  - source-8
  - source-9
  - source-10
  - source-11
  - source-14
  - source-17
  - source-16
  - source-12
  - source-15
  - source-13
- assessment_id: provenance-and-validation
  area: provenance
  topic: Guarded mutation and exact committed products
  outcome: supported
  summary: Seventeen selected/reused source objects and local library records, 24
    exact snippet occurrences, guarded curation, per-record event, append-only history,
    18 maintained preparation commands, focused accession audit and exact-source full
    QC are verified. The graph and definition/search indexes match maintained data.
    All snippet and predicate findings are clear for this candidate. Drive publication
    remains pending. CBORG budget failures were respected and no paid call, independent
    review or human status promotion occurred.
  target_ids:
  - traitmech:000034
  evidence_ids:
  - source-2
  - source-6
  - source-5
  - source-7
  - source-3
findings: []
actions: []
links:
- research/oxygenic-photosynthesis-causal-research-2026-12-12.md
- research/oxygenic-photosynthesis-causal-sources-2026-12-12.json
- history/records/oxygenic_photosynthesis/2026-12-12T164532Z-codex-c0c6d0.yaml
limitations:
- Author self-review; no independent or human scientific sign-off and no mapping-status
  promotion.
- The canonical light-reaction chain is biochemical context in the inspected primary
  papers, not their novel experimental result. It does not alone establish carbon-assimilation
  sufficiency.
- All 15 main pages, seven figures and three tables of Ludwiczak 2026 were inspected.
  Supplements, raw datasets and individual construct sequences were not reviewed.
- PSI-independent photoautotrophy is demonstrated in engineered/evolved Synechocystis
  backgrounds. FusA effects depend on background, ndhB disruption was not fully segregated,
  and reverse NDH-1 transfer, oxidase allocation and whole-cell energy budgets remain
  proposed/model-based.
- Shestakov 1994, Anbudurai 1994, Roose 2004, Moore 2024 and Utschig 2022 were inspected
  as complete native abstracts. Full Methods and figure pixels were unavailable in
  the acquired evidence; failed lawful full-text routes are retained privately.
- CtpA processing support is genetic/immunoblot and isolated-complex evidence, not
  an inspected purified-enzyme cleavage assay, exact bond or directly timed assembly
  sequence. Manganese and extrinsic proteins in isolated PSII are distinct from their
  retention in mutant membranes. Psb27 association is not a demonstrated causal reaction.
- Utschig uses Ru-sensitized Fd/Fld biohybrids in its new experiments; the native
  PSI-to-FNR sequence in its abstract is biochemical background, not newly measured
  native whole-cell flux.
- D1 P16033 is a reviewed Kazusa component reference, entry 188/sequence 1, with both
  psbA2 and psbA3. It is neither the complete PSII complex nor authentication of a
  historical experimental stock or isoform.
- Native GO and ChEBI records establish semantic identities, not strain-specific experiments,
  dominant intracellular speciation or exact proton/ATP stoichiometry. GO:0004324
  is an activity; GO photosystem terms are broader than the oxygenic context.
- The existing synonym and parent relationship are preserved; their legacy cited originals
  were not independently reauthenticated. The definition and canonical taxon evidence
  were revised using the inspected 2026 paper.
- Seventeen selected/reused source objects and local library records are durable and
  hash-verified. Drive publication remains pending, not shared. The reused water object
  has no original provider-retrieval timestamp; library import time is separate.
- Existing CBORG Tavily, Valency and Context7 budget failures were retained without
  retries or budget/configuration changes. No paid research or author contact occurred.
tags:
- microbiology
- photosynthesis
- electron-transfer
- primary-evidence
```
