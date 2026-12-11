# Fumarate respiration: native genetics, reversible activity and sequence-linked references

- Review: 20261211T121404Z-fumarate-native-genetics-sequence-identity
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T11:16:02Z
- Finished UTC: 2026-12-11T12:14:04Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Native Frd genetics, extract/membrane activity and conditional growth support a bounded bacterial mechanism. Complete study-CDS translations resolve three reference component identities while preserving the experimental/reference strain distinction. Product balance, native quinol flux and energetic coupling remain open.

## Scope And Provenance

One graph with eight nodes, eight edges and three component references; canonical/discussion notes, curation histories and affected generated products.

Selection: One existing microbiology metabolism record selected after TMAO respiration. Primary articles, selected figures/supplements, native sequence deposit and identity records assessed. No paid research, batch expansion or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e3799aa8cbdbfd616991e6c94eedd71ab3ecdbbb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000196 | data/traits/metabolism/fumarate_respiration.yaml | maintained | fumarate respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-graphs | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-graph-protein-taxa | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-predicate-domains | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-snippets | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-uniprot | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| ground-nodes | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| ground-predicates | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-proposals | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| check-biolink-coverage | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| gen-pages | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| gen-priority-dashboard | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| gen-discussions-data | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| validate-history | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| validate-products | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-writers | passed | True | traitmech:000196 | Maintained validation or regeneration passed for the curated record and affected products. |
| qc | passed | True | traitmech:000196 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000196 | Every declared public input hash equals its committed blob. |
| derived-products | passed | True | traitmech:000196 | The search entry and rendered graph fields equal the maintained record; other changed pages contain only a corpus timestamp change. |
| source-identity-canary | passed | True | traitmech:000196 | Schema, graph, predicate, snippets and protein coverage checks passed. Eleven excerpts match retained primary evidence; complete native study-CDS translations and both UniProt sets were verified. Zero exact canonical/reference taxon matches are explicit rather than replaced by an unsupported strain phenotype. |

## Scientific And Domain Assessments

### Edge1: FrdCAB enables reversible activity

graph: supported. Targets: traitmech:000196.

Separate in-frame frdC/frdB deletions lose detectable extract FRD and reverse SDH signals while MDH remains. FRD uses fumarate-dependent NADH oxidation; SDH uses an artificial acceptor. Whole-operon restoration and later native-membrane deletion/restoration support the module without proving autonomous subunit catalysis or a purified whole-complex structure. Replication and residual-signal limits are explicit.

### Edges0,2,3: acceptor use and assigned reaction direction

graph: supported. Targets: traitmech:000196.

Fumarate is the supplied terminal acceptor. The reversible capability and pathway account support succinate as the assigned reduction product. The selected donor-oxidation assays do not quantify a new product mass balance, and direct NADH binding to terminal Frd is not inferred from the membrane-chain assay. Chemical grounding does not close a physiological proton balance.

### Edge4: native NADH dehydrogenase route

graph: supported. Targets: traitmech:000196.

NQR and NDH2 deletion/complementation establish membrane NADH oxidation and menadione reduction. Native frd deletion/restoration supports the terminal route. Menadione is an analog; pool composition, specificity assays and pathway models do not directly measure partner-to-partner native quinol transfer or ion pumping. NUO donor identity remains unresolved.

### Edges5,7: Frd contribution and organismal phenotype

graph: supported. Targets: traitmech:000196.

Native mutations impair haem-supported growth and dry-mass/glucose yield, and whole-operon rescue restores growth. Growth and activity jointly support the bounded physiological interpretation. Yield is not an ATP measurement, and low-oxygen growth demonstrates condition dependence rather than absolute viability dependence. The reference strain is not assigned an untested phenotype.

### Edge6: partial metabolite rescue

graph: supported. Targets: traitmech:000196.

Baughn Results and Figure2d caption report partial succinate rescue in the frd mutants. This does not restore the enzyme or distinguish energetic from biosynthetic contributions. A separate rescue endpoint has no confers edge to the respiratory trait. Figure images were inaccessible, so their visual assessment is not claimed.

### Three unreviewed reference components and the resolved identity gap

grounding: supported. Targets: traitmech:000196.

Native AY174185.1 identifies TM4000 and PMID12777495. Complete FrdA/B/C CDS translations match paper-linked Q7X479/478/480 and reference Q5L7E6/5/7; native MD5s, loci, taxon, versions, proteome and citation links were verified. The reference entries remain unreviewed, PE3/3/4 and without native gene symbols. Sequence equivalence bridges component identity without asserting historical stock identity, all construct sequences or NCTC9343 experimental phenotype.

### Chemical and activity identities; complex mapping boundary

grounding: supported. Targets: traitmech:000196.

Active CHEBI29806/30031 identify fumarate2-/succinate2-. GO0000104 captures the measured reversible activity; graph direction and assay bounds are explicit. GO0003954 represents upstream activity. Candidate GO0045283 defines four subunits and is rejected as an exact mapping to the three-subunit module. A reviewed contextual label is retained without asserting the absence of every possible external term.

### Twelve selected sources, eleven excerpts and generated products

provenance: supported. Targets: traitmech:000196.

Native originals, library objects/records and pending publication receipts were verified. Processed CBORG publisher text, unchanged Europe PMC package and task-created native-image bundle are explicitly distinguished. All Ito/Butler main figures and selected Ito table text were assessed; failed Butler supplement bodies are excluded. Source discrepancies, guarded history, regenerated products and exact-commit QC are retained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/mbio.03238-19; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7002350/fullTextXML | supports | Native JATS identity verified; main scientific text, Methods, captions and all six main figures assessed. Native NQR/NDH2 deletion and complementation support NADH oxidation/menadione reduction and conditional rich-medium growth. Figure6 is a model; sodium/proton coupling, native partner flux and NUO donor remain unmeasured. Figure1 NQR locus range differs from Methods. Selected supplementary strain/primer tables are scoped separately; raw growth/host data, image integrity and full bibliography unassessed. No host mechanism is added to the graph. |
| source-2 | doi:10.1128/jb.00389-22; https://pmc.ncbi.nlm.nih.gov/articles/PMC9879120/ | supports | Native PMC HTML title/DOI/PMID verified; all main scientific text, Methods, tables/captions and five main figures assessed. Whole-frd deletion and restoration affect native membrane fumarate-dependent NADH oxidation (Figure3A); residual deletion signal is not an alternative reductase proof. Low-oxygen growth is conditional; menaquinone pool composition does not measure electron flux. Cyd expression, tagged protein, oxygen activity and heme spectra remain separate. Methods misidentify the quinone chromatogram as Figure3C rather than Figure2C. Supplement retrieval failed signature validation; raw data and full bibliography unassessed. Copyright states all rights reserved; no open license is inferred. |
| source-3 | source:ols:CHEBI30031-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30031 | context_only | Active succinate(2-) identity, C4H4O4 and charge -2 verified; no product mass balance is inferred from chemical identity. |
| source-4 | source:ols:CHEBI29806-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29806 | context_only | Active fumarate(2-) identity, E-isomer, C4H2O4 and charge -2 verified; does not specify complete solution protonation or reaction stoichiometry. |
| source-5 | source:ols:GO0000104-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0000104 | context_only | Active generic succinate dehydrogenase molecular function. The Baughn study measures both FRD and reverse SDH capability; the graph represents the reduction direction without asserting the ontology equation as a physiological proton balance. |
| source-6 | source:ols:GO0003954-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003954 | context_only | Active generic NADH dehydrogenase activity; native membrane donor-oxidation experiments support this capability, without assigning direct NADH binding to terminal Frd or measuring ion pumping. |
| source-7 | source:ols:GO0045283-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045283 | context_only | Active fumarate reductase complex definition explicitly specifies four A/B/C/D subunits and includes subunit-D family prose. It is not used as an exact match to the three-subunit FrdCAB module. This is a semantic rejection of a candidate, not a claim that no other suitable term exists. |
| source-8 | source:uniprot:fumarate-frdcab-reference-json; https://rest.uniprot.org/uniprotkb/search?query=accession%3AQ7X479+OR+accession%3AQ7X478+OR+accession%3AQ7X480+OR+accession%3AQ5L7E5+OR+accession%3AQ5L7E6+OR+accession%3AQ5L7E7&amp;format=json&amp;size=500 | context_only | Six native unreviewed entries verified. NCTC9343 UP000006731 references Q5L7E6/5/7 correspond to FrdA/B/C by exact whole-CDS translations of AY174185.1 and equality to paper-linked Q7X479/478/480. Reference loci BF9343_4225/4226/4224, entry112/123/89, sequence1, lengths647/251/230; PE3/3/4 retained. Reference entries lack native gene symbols; named species-level entries lack proteomes. MD5s, taxon IDs, citations and deposit crossreferences checked. Sequence identity does not make the reference strain the experimental strain or certify all constructs/stocks. |
| source-9 | source:ncbi:AY174185-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AY174185&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native AY174185.1 4096bp TM4000 frdCAB deposit, taxon817 and PMID12777495 verified. Complete table11 CDS translations equal the deposited translations and both corresponding UniProt sets. FrdC AAO42599.1, FrdA AAO42600.1 and FrdB AAO42601.1 identities checked; no inference of whole historical stocks or all later constructs. |
| source-10 | source:tavily:doi-10.1099-mic.0.26247-0-fulltext-extract; https://doi.org/10.1099/mic.0.26247-0 | supports | Retained successful CBORG Tavily publisher-text extraction, not native publisher HTML. Main scientific text, Methods, Tables1-5 and both figure captions assessed; figure images inaccessible. Native access ladder and two observed public endpoints failed. Nonpolar frdC/frdB genetics, crude-extract FRD/SDH assays, growth rescue and dry-mass/glucose yields support a bounded mechanism; no direct ATP measurement. Abstract swaps A/B cofactor assignments and Table5 m7 annotation disagrees with body/Figure1. Exact source request time was not retained; retrieved_at is the retained-response file completion time. No host mechanism, raw-data reanalysis or full bibliography assessment. |
| source-11 | source:europepmc:PMC7002350-supplementary-archive; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7002350/supplementaryFiles | supports | Unchanged Europe PMC package. All six main figures visually assessed; Figure6 is a pathway/coupling model, Figure2C a topology illustration, and Figure5 host competition is outside graph scope. TablesS3/S4 text inspected: S3 distinguishes ADB77-derived mutants and thyA-restored strains; S4 is a primer list, not a verified complete-construct sequence. Raw growth/host XLSX files and host supplemental TIF were not assessed; their presence does not imply scientific review. |
| source-12 | source:pmc:PMC9879120-native-main-supplement-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC9879120/ | supports | Native PMC HTML title/DOI/PMID verified; all main scientific text, Methods, tables/captions and five main figures assessed. Whole-frd deletion and restoration affect native membrane fumarate-dependent NADH oxidation (Figure3A); residual deletion signal is not an alternative reductase proof. Low-oxygen growth is conditional; menaquinone pool composition does not measure electron flux. Cyd expression, tagged protein, oxygen activity and heme spectra remain separate. Methods misidentify the quinone chromatogram as Figure3C rather than Figure2C. Supplement retrieval failed signature validation; raw data and full bibliography unassessed. Copyright states all rights reserved; no open license is inferred. Five unchanged native main-figure JPEGs in a task-created bundle with manifest. Supplement request returned HTML and is excluded. Figure3A is the fumarate assay; Figure1 is conditional growth; Figure5 is a model. No image-integrity or raw-data analysis. |

## Limits And Additional Notes

- Native genetic and activity evidence is from ADB77/TM4000/638R backgrounds. NCTC9343 references have identical complete protein sequences but are not reference-strain phenotype demonstrations; exact canonical/reference taxon matches are not fabricated.
- The reference entries remain unreviewed, with PE3/PE3/PE4 and no native gene symbols. Sequence identity does not certify all historical stocks or complete later constructs.
- Fumarate-dependent NADH oxidation and reverse artificial-acceptor SDH assays do not directly measure physiological quinol flux or product/ATP/proton balances. Succinate product is a biochemical assignment; partial growth rescue does not separate biosynthetic and energetic effects. Its distinct endpoint has no confers edge to the respiratory trait.
- GO0045283 was rejected as an exact whole-module identity. Full FrdCAB architecture and direct ion coupling remain unresolved; pathway diagrams are models.
- Baughn publisher text is a retained processed CBORG extraction, not native HTML; figure images were inaccessible. The abstract swaps A/B assignments and Table5 disagrees with body/Figure1 about m7. Growth yields lack displayed dispersion.
- All six Ito and five Butler main images were assessed. Ito TablesS3/S4 were text-inspected; raw XLSX/host TIF, Butler supplements, full bibliographies, raw-data/image-integrity analysis and complete construct verification were not assessed. Failed Butler package/PDF bodies are excluded.
- Ito Figure1 NQR locus range differs from Methods. Butler Methods misidentify the quinone chromatogram figure. These discrepancies are preserved without silent correction.
- Exact receipt states are recorded; durable deferred ingestion does not establish successful Drive publication. Inherited definition, hierarchy, status and record-level evidence are outside comprehensive revalidation. Author self-review is not independent or human scientific approval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T121404Z-fumarate-native-genetics-sequence-identity
kind: record
repository: culturebotai/TraitMech
title: 'Fumarate respiration: native genetics, reversible activity and sequence-linked
  references'
started_at: '2026-12-11T11:16:02Z'
finished_at: '2026-12-11T12:14:04Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review without independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Native Frd genetics, extract/membrane activity and conditional growth support
  a bounded bacterial mechanism. Complete study-CDS translations resolve three reference
  component identities while preserving the experimental/reference strain distinction.
  Product balance, native quinol flux and energetic coupling remain open.
source:
  git_revision: e3799aa8cbdbfd616991e6c94eedd71ab3ecdbbb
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
    sha256: cf27ca89113ac06b14a2bbe13088d18748ea82fd528bc682546107fbfebd6ed6
    role: context
  - path: app/dashboard/priority.json
    sha256: f64b76ca906082a61cf6b8883c42d61b65dd7053c79607aa897c722fdcad1435
    role: context
  - path: app/discussions/data.js
    sha256: 817946e7edac7896da9f7063c6194a51f8200b688b8f333c922d05efd8fa7fc5
    role: context
  - path: data/traits/metabolism/fumarate_respiration.yaml
    sha256: 0f23d681b91e862dbcf6808e58211a81705badf6eef624fe5b0ff77279aa9b95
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/fumarate_respiration/2026-09-15T002553Z-codex-389845.yaml
    sha256: f85c236e6eabde0d2c7a731e7893c36284d7a62aeea7d2109bc9de0328742bc8
    role: context
  - path: history/records/fumarate_respiration/2026-12-11T114613Z-codex-a1740e.yaml
    sha256: 1f17b2cac410718099a14197f31899211da07ab1dcc7db411e5ef170b73b234a
    role: context
  - path: history/records/fumarate_respiration/2026-12-11T115724Z-codex-f238f9.yaml
    sha256: e2c12d6e3cce90df3eff8d83aca1975f9f80196edbc7b36dc2a54200d52ca4b7
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: a0d35758db470cf976fd03bc3f1c9580752d9342af7a9fbfe244e0b918a2cbf4
    role: context
  - path: pages/traits/metabolism/fumarate_respiration.html
    sha256: 614864690b2cd496e55f9ccf965be322e16b4fdf3364ce4d1b6e085338792877
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8584a4d1c0e6668f9f85ea2790548e8efe1671087caf98c7add92d51dab13efb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 757288b63c50a7921b387762bf51bb566711cfca5f5ec849c5b33f754784281f
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d7037e4444305ff86e43a6426967e2d2af0b187a7212d44e5ea739cf59221045
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 370238a6b16eab4938ad4c13ebb3eda39efe4159943f56bf1f7719caf3db60ad
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 045d9fca3b774e0a0b51b762208cc8e0ec29c4d6d7e4a66c9f48cc74c3830953
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 78280e9843fd65562158e5c16f552f4a476df0d03bfb11bb064262fd92819fa3
    role: context
  - path: research/fumarate-causal-research-2026-12-11.md
    sha256: 73c248272493948788827e7cb9cf996330165c860f59a3b3229f75dca6724d1d
    role: context
  - path: research/fumarate-causal-sources-2026-12-11.json
    sha256: a5130f98a604c9a2488738e3f702ac963ca3e601ff33e0318af2ef094a84b42c
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_fumarate_respiration_trait.py
    sha256: ce55e178c3b67b572ccb145b279d187f062f4b4da7165a3fc24d20cab71e4350
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000196
  path: data/traits/metabolism/fumarate_respiration.yaml
  label: fumarate respiration
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: One graph with eight nodes, eight edges and three component references;
    canonical/discussion notes, curation histories and affected generated products.
  selection: One existing microbiology metabolism record selected after TMAO respiration.
    Primary articles, selected figures/supplements, native sequence deposit and identity
    records assessed. No paid research, batch expansion or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000196
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Inherited definition, synonym, hierarchy, PROPOSED status and record-level
      overview evidence
    reason: Preserved outside comprehensive revalidation.
  - target: Direct native quinol flux, product/ATP/proton balance, complete FrdCAB
      structure and host mechanisms
    reason: Not established by selected experiments; an OPEN gap remains.
  - target: Baughn figure images, Butler supplements, Ito raw XLSX/host TIF, raw datasets,
      full bibliographies, image integrity and complete constructs
    reason: Inaccessible or outside the assessed evidence scope.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just audit-uniprot --merge-existing --accession Q5L7E6 --accession Q5L7E5
    --accession Q5L7E7
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000196
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000196
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input hash equals its committed blob.
  target_ids:
  - traitmech:000196
  command: uv run --offline python .temp/causal-20261210/inspect_fumarate_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The search entry and rendered graph fields equal the maintained record;
    other changed pages contain only a corpus timestamp change.
  target_ids:
  - traitmech:000196
  command: uv run --offline python .temp/causal-20261210/verify_fumarate_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-identity-canary
  name: source-identity-canary
  status: passed
  required: true
  summary: Schema, graph, predicate, snippets and protein coverage checks passed.
    Eleven excerpts match retained primary evidence; complete native study-CDS translations
    and both UniProt sets were verified. Zero exact canonical/reference taxon matches
    are explicit rather than replaced by an unsupported strain phenotype.
  target_ids:
  - traitmech:000196
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_fumarate_refinement.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/mbio.03238-19
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7002350/fullTextXML
  accessed_at: '2026-12-11T11:19:14.407014Z'
  support: supports
  summary: Native JATS identity verified; main scientific text, Methods, captions
    and all six main figures assessed. Native NQR/NDH2 deletion and complementation
    support NADH oxidation/menadione reduction and conditional rich-medium growth.
    Figure6 is a model; sodium/proton coupling, native partner flux and NUO donor
    remain unmeasured. Figure1 NQR locus range differs from Methods. Selected supplementary
    strain/primer tables are scoped separately; raw growth/host data, image integrity
    and full bibliography unassessed. No host mechanism is added to the graph.
  snapshot_sha256: 3162941bb843211910fff618557c461db37104671d205e4faa0ace19014d8124
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/jb.00389-22
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9879120/
  accessed_at: '2026-12-11T11:19:47.251899Z'
  support: supports
  summary: Native PMC HTML title/DOI/PMID verified; all main scientific text, Methods,
    tables/captions and five main figures assessed. Whole-frd deletion and restoration
    affect native membrane fumarate-dependent NADH oxidation (Figure3A); residual
    deletion signal is not an alternative reductase proof. Low-oxygen growth is conditional;
    menaquinone pool composition does not measure electron flux. Cyd expression, tagged
    protein, oxygen activity and heme spectra remain separate. Methods misidentify
    the quinone chromatogram as Figure3C rather than Figure2C. Supplement retrieval
    failed signature validation; raw data and full bibliography unassessed. Copyright
    states all rights reserved; no open license is inferred.
  snapshot_sha256: b56e0c88e57644033e7769a9ca2152d78d7d2dfb600ef903425269a4c5002ab7
- evidence_id: source-3
  kind: database
  reference: source:ols:CHEBI30031-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30031
  accessed_at: '2026-12-11T11:22:49.216606Z'
  support: context_only
  summary: Active succinate(2-) identity, C4H4O4 and charge -2 verified; no product
    mass balance is inferred from chemical identity.
  snapshot_sha256: 678f611ccae15fba06ccef837754c191856e5f2dbd6ff02f69b88cb33a679f01
- evidence_id: source-4
  kind: database
  reference: source:ols:CHEBI29806-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29806
  accessed_at: '2026-12-11T11:32:44.724552Z'
  support: context_only
  summary: Active fumarate(2-) identity, E-isomer, C4H2O4 and charge -2 verified;
    does not specify complete solution protonation or reaction stoichiometry.
  snapshot_sha256: 51ab423c411ce6ea8634328bed6f0b96d79aedaf2cecb42a59395eb27fad26e8
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0000104-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0000104
  accessed_at: '2026-12-11T11:22:50.282927Z'
  support: context_only
  summary: Active generic succinate dehydrogenase molecular function. The Baughn study
    measures both FRD and reverse SDH capability; the graph represents the reduction
    direction without asserting the ontology equation as a physiological proton balance.
  snapshot_sha256: a0c64cd9fb481829cb8ed875e60d88fe367e75c4ecb5f3dfe8d79f49273fae3f
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0003954-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003954
  accessed_at: '2026-12-11T11:24:57.840123Z'
  support: context_only
  summary: Active generic NADH dehydrogenase activity; native membrane donor-oxidation
    experiments support this capability, without assigning direct NADH binding to
    terminal Frd or measuring ion pumping.
  snapshot_sha256: 479705cd97af2a0089439ac6c2c8f16afe0b04a6d3f128edc58fff239058e7d3
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0045283-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045283
  accessed_at: '2026-12-11T11:32:59.643706Z'
  support: context_only
  summary: Active fumarate reductase complex definition explicitly specifies four
    A/B/C/D subunits and includes subunit-D family prose. It is not used as an exact
    match to the three-subunit FrdCAB module. This is a semantic rejection of a candidate,
    not a claim that no other suitable term exists.
  snapshot_sha256: b0aa2940d8bd7af4c2ca4f9393a9a3d2af59df1a0b51820cbda1a993ce4f2725
- evidence_id: source-8
  kind: database
  reference: source:uniprot:fumarate-frdcab-reference-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=accession%3AQ7X479+OR+accession%3AQ7X478+OR+accession%3AQ7X480+OR+accession%3AQ5L7E5+OR+accession%3AQ5L7E6+OR+accession%3AQ5L7E7&format=json&size=500
  accessed_at: '2026-12-11T11:26:49.608108Z'
  support: context_only
  summary: Six native unreviewed entries verified. NCTC9343 UP000006731 references
    Q5L7E6/5/7 correspond to FrdA/B/C by exact whole-CDS translations of AY174185.1
    and equality to paper-linked Q7X479/478/480. Reference loci BF9343_4225/4226/4224,
    entry112/123/89, sequence1, lengths647/251/230; PE3/3/4 retained. Reference entries
    lack native gene symbols; named species-level entries lack proteomes. MD5s, taxon
    IDs, citations and deposit crossreferences checked. Sequence identity does not
    make the reference strain the experimental strain or certify all constructs/stocks.
  snapshot_sha256: 820582a6399d85163a6cbfa37a17133678ca175419f67604d46dcc3eae031d66
- evidence_id: source-9
  kind: database
  reference: source:ncbi:AY174185-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=AY174185&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T11:28:07.808407Z'
  support: context_only
  summary: Native AY174185.1 4096bp TM4000 frdCAB deposit, taxon817 and PMID12777495
    verified. Complete table11 CDS translations equal the deposited translations and
    both corresponding UniProt sets. FrdC AAO42599.1, FrdA AAO42600.1 and FrdB AAO42601.1
    identities checked; no inference of whole historical stocks or all later constructs.
  snapshot_sha256: 1d3eab82a8f6c5abc645a159d3107df0c46ffcad1151db35283ff430a34e6c8e
- evidence_id: source-10
  kind: primary_source
  reference: source:tavily:doi-10.1099-mic.0.26247-0-fulltext-extract
  locator: https://doi.org/10.1099/mic.0.26247-0
  accessed_at: '2026-12-11T11:17:04.209770Z'
  support: supports
  summary: Retained successful CBORG Tavily publisher-text extraction, not native
    publisher HTML. Main scientific text, Methods, Tables1-5 and both figure captions
    assessed; figure images inaccessible. Native access ladder and two observed public
    endpoints failed. Nonpolar frdC/frdB genetics, crude-extract FRD/SDH assays, growth
    rescue and dry-mass/glucose yields support a bounded mechanism; no direct ATP
    measurement. Abstract swaps A/B cofactor assignments and Table5 m7 annotation
    disagrees with body/Figure1. Exact source request time was not retained; retrieved_at
    is the retained-response file completion time. No host mechanism, raw-data reanalysis
    or full bibliography assessment.
  snapshot_sha256: 39567cf26c6f610238d7b45b6f173240d2037ce38311d8330ac13d60e2160fd7
- evidence_id: source-11
  kind: primary_source
  reference: source:europepmc:PMC7002350-supplementary-archive
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7002350/supplementaryFiles
  accessed_at: '2026-12-11T11:31:11.641733Z'
  support: supports
  summary: 'Unchanged Europe PMC package. All six main figures visually assessed;
    Figure6 is a pathway/coupling model, Figure2C a topology illustration, and Figure5
    host competition is outside graph scope. TablesS3/S4 text inspected: S3 distinguishes
    ADB77-derived mutants and thyA-restored strains; S4 is a primer list, not a verified
    complete-construct sequence. Raw growth/host XLSX files and host supplemental
    TIF were not assessed; their presence does not imply scientific review.'
  snapshot_sha256: 129398a251c5d6e9b96a7f314ec0b450d8dd02b6a7c3d32f6961a6eb6298ce02
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:PMC9879120-native-main-supplement-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9879120/
  accessed_at: '2026-12-11T11:33:35.552041Z'
  support: supports
  summary: Native PMC HTML title/DOI/PMID verified; all main scientific text, Methods,
    tables/captions and five main figures assessed. Whole-frd deletion and restoration
    affect native membrane fumarate-dependent NADH oxidation (Figure3A); residual
    deletion signal is not an alternative reductase proof. Low-oxygen growth is conditional;
    menaquinone pool composition does not measure electron flux. Cyd expression, tagged
    protein, oxygen activity and heme spectra remain separate. Methods misidentify
    the quinone chromatogram as Figure3C rather than Figure2C. Supplement retrieval
    failed signature validation; raw data and full bibliography unassessed. Copyright
    states all rights reserved; no open license is inferred. Five unchanged native
    main-figure JPEGs in a task-created bundle with manifest. Supplement request returned
    HTML and is excluded. Figure3A is the fumarate assay; Figure1 is conditional growth;
    Figure5 is a model. No image-integrity or raw-data analysis.
  snapshot_sha256: 52f56cbaca962a5e4e5a3a480d4ba5b0fe8d479cfc12de4ed66c93a3a5828db3
assessments:
- assessment_id: terminal-genetics
  area: graph
  topic: 'Edge1: FrdCAB enables reversible activity'
  outcome: supported
  summary: Separate in-frame frdC/frdB deletions lose detectable extract FRD and reverse
    SDH signals while MDH remains. FRD uses fumarate-dependent NADH oxidation; SDH
    uses an artificial acceptor. Whole-operon restoration and later native-membrane
    deletion/restoration support the module without proving autonomous subunit catalysis
    or a purified whole-complex structure. Replication and residual-signal limits
    are explicit.
  target_ids:
  - traitmech:000196
  evidence_ids:
  - source-10
  - source-2
  - source-12
- assessment_id: input-output
  area: graph
  topic: 'Edges0,2,3: acceptor use and assigned reaction direction'
  outcome: supported
  summary: Fumarate is the supplied terminal acceptor. The reversible capability and
    pathway account support succinate as the assigned reduction product. The selected
    donor-oxidation assays do not quantify a new product mass balance, and direct
    NADH binding to terminal Frd is not inferred from the membrane-chain assay. Chemical
    grounding does not close a physiological proton balance.
  target_ids:
  - traitmech:000196
  evidence_ids:
  - source-1
  - source-10
  - source-2
  - source-12
- assessment_id: upstream-supply
  area: graph
  topic: 'Edge4: native NADH dehydrogenase route'
  outcome: supported
  summary: NQR and NDH2 deletion/complementation establish membrane NADH oxidation
    and menadione reduction. Native frd deletion/restoration supports the terminal
    route. Menadione is an analog; pool composition, specificity assays and pathway
    models do not directly measure partner-to-partner native quinol transfer or ion
    pumping. NUO donor identity remains unresolved.
  target_ids:
  - traitmech:000196
  evidence_ids:
  - source-1
  - source-11
  - source-2
  - source-12
- assessment_id: conditional-growth
  area: graph
  topic: 'Edges5,7: Frd contribution and organismal phenotype'
  outcome: supported
  summary: Native mutations impair haem-supported growth and dry-mass/glucose yield,
    and whole-operon rescue restores growth. Growth and activity jointly support the
    bounded physiological interpretation. Yield is not an ATP measurement, and low-oxygen
    growth demonstrates condition dependence rather than absolute viability dependence.
    The reference strain is not assigned an untested phenotype.
  target_ids:
  - traitmech:000196
  evidence_ids:
  - source-10
  - source-2
  - source-12
- assessment_id: succinate-rescue
  area: graph
  topic: 'Edge6: partial metabolite rescue'
  outcome: supported
  summary: Baughn Results and Figure2d caption report partial succinate rescue in
    the frd mutants. This does not restore the enzyme or distinguish energetic from
    biosynthetic contributions. A separate rescue endpoint has no confers edge to
    the respiratory trait. Figure images were inaccessible, so their visual assessment
    is not claimed.
  target_ids:
  - traitmech:000196
  evidence_ids:
  - source-10
- assessment_id: protein-identity
  area: grounding
  topic: Three unreviewed reference components and the resolved identity gap
  outcome: supported
  summary: Native AY174185.1 identifies TM4000 and PMID12777495. Complete FrdA/B/C
    CDS translations match paper-linked Q7X479/478/480 and reference Q5L7E6/5/7; native
    MD5s, loci, taxon, versions, proteome and citation links were verified. The reference
    entries remain unreviewed, PE3/3/4 and without native gene symbols. Sequence equivalence
    bridges component identity without asserting historical stock identity, all construct
    sequences or NCTC9343 experimental phenotype.
  target_ids:
  - traitmech:000196
  evidence_ids:
  - source-10
  - source-8
  - source-9
- assessment_id: grounding
  area: grounding
  topic: Chemical and activity identities; complex mapping boundary
  outcome: supported
  summary: Active CHEBI29806/30031 identify fumarate2-/succinate2-. GO0000104 captures
    the measured reversible activity; graph direction and assay bounds are explicit.
    GO0003954 represents upstream activity. Candidate GO0045283 defines four subunits
    and is rejected as an exact mapping to the three-subunit module. A reviewed contextual
    label is retained without asserting the absence of every possible external term.
  target_ids:
  - traitmech:000196
  evidence_ids:
  - source-4
  - source-3
  - source-5
  - source-6
  - source-7
- assessment_id: provenance-products
  area: provenance
  topic: Twelve selected sources, eleven excerpts and generated products
  outcome: supported
  summary: Native originals, library objects/records and pending publication receipts
    were verified. Processed CBORG publisher text, unchanged Europe PMC package and
    task-created native-image bundle are explicitly distinguished. All Ito/Butler
    main figures and selected Ito table text were assessed; failed Butler supplement
    bodies are excluded. Source discrepancies, guarded history, regenerated products
    and exact-commit QC are retained.
  target_ids:
  - traitmech:000196
  evidence_ids:
  - source-1
  - source-10
  - source-2
  - source-11
  - source-12
  - source-8
  - source-9
findings: []
actions: []
links:
- research/fumarate-causal-research-2026-12-11.md
- research/fumarate-causal-sources-2026-12-11.json
- history/records/fumarate_respiration/2026-12-11T114613Z-codex-a1740e.yaml
- history/records/fumarate_respiration/2026-12-11T115724Z-codex-f238f9.yaml
limitations:
- Native genetic and activity evidence is from ADB77/TM4000/638R backgrounds. NCTC9343
  references have identical complete protein sequences but are not reference-strain
  phenotype demonstrations; exact canonical/reference taxon matches are not fabricated.
- The reference entries remain unreviewed, with PE3/PE3/PE4 and no native gene symbols.
  Sequence identity does not certify all historical stocks or complete later constructs.
- Fumarate-dependent NADH oxidation and reverse artificial-acceptor SDH assays do
  not directly measure physiological quinol flux or product/ATP/proton balances. Succinate
  product is a biochemical assignment; partial growth rescue does not separate biosynthetic
  and energetic effects. Its distinct endpoint has no confers edge to the respiratory
  trait.
- GO0045283 was rejected as an exact whole-module identity. Full FrdCAB architecture
  and direct ion coupling remain unresolved; pathway diagrams are models.
- Baughn publisher text is a retained processed CBORG extraction, not native HTML;
  figure images were inaccessible. The abstract swaps A/B assignments and Table5 disagrees
  with body/Figure1 about m7. Growth yields lack displayed dispersion.
- All six Ito and five Butler main images were assessed. Ito TablesS3/S4 were text-inspected;
  raw XLSX/host TIF, Butler supplements, full bibliographies, raw-data/image-integrity
  analysis and complete construct verification were not assessed. Failed Butler package/PDF
  bodies are excluded.
- Ito Figure1 NQR locus range differs from Methods. Butler Methods misidentify the
  quinone chromatogram figure. These discrepancies are preserved without silent correction.
- Exact receipt states are recorded; durable deferred ingestion does not establish
  successful Drive publication. Inherited definition, hierarchy, status and record-level
  evidence are outside comprehensive revalidation. Author self-review is not independent
  or human scientific approval.
tags:
- microbiology
- fumarate
- respiration
- native-genetics
- primary-evidence
```
