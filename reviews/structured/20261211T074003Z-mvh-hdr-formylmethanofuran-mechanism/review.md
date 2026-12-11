# Hydrogen coupling and formylmethanofuran formation in a bounded methanogenesis branch

- Review: 20261211T074003Z-mvh-hdr-formylmethanofuran-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T07:14:12Z
- Finished UTC: 2026-12-11T07:40:03Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Native Mvh-Hdr assays support hydrogen-dependent electron coupling, and a later Mvh-Hdr-Fmd/Fwd fraction incorporates CO2 into formylmethanofuran without added free ferredoxin. These experiments support the upstream branch with explicit assay, assembly and product-pool boundaries. The full methane-producing pathway and energy conservation remain OPEN.

## Scope And Provenance

Every new graph node/edge, protein/canonical example, grounding decision and changed discussion. Inherited definition and overview citations are preserved outside comprehensive revalidation.

Selection: One graphless microbiology metabolism record, with exact target/context/source inspection before guarded mutation and committed input verification after QC.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9dd30320982db7646cffcca16792d397698e9be6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000127 | data/traits/metabolism/hydrogenotrophic_methanogenesis.yaml | maintained | hydrogenotrophic methanogenesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-graphs | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-graph-protein-taxa | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-predicate-domains | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-snippets | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-uniprot | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| ground-nodes | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| ground-predicates | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-proposals | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| check-biolink-coverage | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| gen-pages | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| gen-priority-dashboard | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| gen-discussions-data | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| validate-history | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| validate-products | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| audit-writers | passed | True | traitmech:000127 | Maintained command passed on the curated target; corpus validation does not certify pre-existing scientific claims. |
| qc | passed | True | traitmech:000127 | Full repository QC passed on the exact source commit. |
| committed-inputs | passed | True | traitmech:000127 | Public input hashes match exact committed blobs; private source hashes and inspected scope are retained in the manifest. |
| source-canary | passed | True | traitmech:000127 | Private schema, graph, predicate, excerpt, identity and protein-coverage checks passed after short excerpts were repaired. Sixteen excerpts match retained source text. |
| derived-products | passed | True | traitmech:000127 | Search entry equals the curated record and rendered graph scientific fields match; unrelated changed pages contain corpus timestamps only. |
| Original Kaster PDF and supplementary material | unavailable | False | traitmech:000127 | Original PDF delivery was rejected captcha HTML, and the checked supplement route was inaccessible. Complete retained PMC main text and all native main figures/reactions were inspected. No supplemental growth-yield or FigureS4 claim is independently certified. |

## Scientific And Domain Assessments

### MvhA/HdrA, Mvh-Hdr activity and edges0–5

graph: supported. Targets: traitmech:000127.

Kaster Results, Methods and native main Figures1–4 support the six-subunit native assembly and hydrogen-dependent coupled heterodisulfide/ferredoxin reduction. The ferredoxin is clostridial, not an identified native archaeal partner. Hetero/homodimer mixtures and free-thiol controls, possible viologen bypass and artificial metronidazole correction are retained. Thiol uncertainty prevents exact physiological stoichiometry. Contribution to the native pathway is bounded; full sufficiency and measured ATP yield are not claimed.

### Combined assembly node and edge6

graph: supported. Targets: traitmech:000127.

Nomura native Figures3–6/Table1 support proteomic coelution and association with Fmd/Fwd in an approximately1MDa fraction. Both isoenzyme types occur. Apparent dimer size, partial dissociation and abundance estimates do not resolve atomic stoichiometry or demonstrate MvhB necessity. Occasional Kaster MvhB detection is retained, avoiding an unsupported blanket claim of prior absence.

### Coupled activity, chemical inputs/output and edges7–13

graph: supported. Targets: traitmech:000127.

Nomura Figure7 and LC-MS Methods show incorporation of labeled CO2 into formylmethanofuran with H2, cofactor and heterodisulfide, without added free ferredoxin. Total product declines because degradation exceeds synthesis, with pre-existing product in the cofactor preparation. The no-heterodisulfide control has faster product loss; isotope trajectories are complete-reaction time courses. Different fraction concentrations and ambiguously independent measurements limit quantitative/culture-level generalization. This supports the first carbon-reduction step, not net methane flux.

### Two reference subunits and DSM2133 canonical example

grounding: supported. Targets: traitmech:000127.

Native UniProt P60227 and Q50756 identify MvhA and HdrA in taxon79929, reference proteomeUP000000345 and assemblyGCA_000145295.1. Both are reviewed with protein-level existence; entry/sequence versions and primary references were independently checked. Native assembly proteomics supports the represented subunits, not isolated-subunit sufficiency or exact stock sequences. Kaster cultivation supports the canonical H2/CO2 methanogen without relying on uninspected supplemental yield methods.

### Native chemical identities and explicit label-only decisions

grounding: supported. Targets: traitmech:000127.

Active native chemical identities match H2, CO2 and heterodisulfide. Broader protein families, GO methanophenazine chemistry and partial Fmd reaction terms are not exact equivalents for the specific represented classes, assembly and whole coupled activity. GO0019386 lacks an H2 requirement and is not added as an exact trait xref. Extracted methanofuran/product preparations are not forced onto structural/protonation identities that were not independently certified.

### Source bundle, excerpts, guarded curation and history

provenance: supported. Targets: traitmech:000127.

Eighteen selected sources have verified local originals, library objects and native record/receipt identities. Pending receipts do not establish Drive publication. Sixteen short graph/protein excerpts match retained text. Native main figures/reactions and the published Nomura PDF were inspected within documented scope. Guarded writer, per-record event, append-only repository history and maintained regeneration preserve the target identity and PROPOSED status.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1111/febs.17115; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Ffebs.17115 | supports | Complete extracted body, Methods, references and data availability read. All seven native figures and Table1 visually inspected on pages3–7. Chromatographic assembly, isotope incorporation amid net product degradation, and proposed MvhB electron relay are distinguished. Other text-only native pages were not separately visually certified; additional on-request data were not acquired. |
| source-2 | source:pmc:PMC3041090-native-images; https://pmc.ncbi.nlm.nih.gov/articles/PMC3041090/ | supports | Complete retained PMC main text, Methods, authorship and references read; all five native figures and nine native reaction images visually inspected. Coupled ferredoxin reduction, corrected metronidazole assays, uncertain stoichiometry and model-based ATP yield are distinguished. Original PDF acquisition returned rejected captcha HTML and the attempted PMC cloud manifest returned404. Separate supplementary material has not been inspected. |
| source-3 | doi:10.1073/pnas.1016761108; https://pmc.ncbi.nlm.nih.gov/articles/PMC3041090/ | supports | Complete retained PMC main text, Methods, authorship and references read; all five native figures and nine native reaction images visually inspected. Coupled ferredoxin reduction, corrected metronidazole assays, uncertain stoichiometry and model-based ATP yield are distinguished. Original PDF acquisition returned rejected captcha HTML and the attempted PMC cloud manifest returned404. Separate supplementary material has not been inspected. |
| source-4 | source:ols:GO0051912-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0051912 | context_only | Active MF specifies methanophenazine/dihydromethanophenazine chemistry. Despite its superficially matching label and a UniProt annotation, it is not an exact function for the hydrogen-dependent bifurcating reaction. |
| source-5 | source:ols:GO0019386-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019386 | context_only | Active BP describes methane production from carbon dioxide but does not specify hydrogen as donor. It is not added as an exact xref for the narrower H2/CO2 trait. |
| source-6 | source:ols:CHEBI57727-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57727 | context_only | Specific N-formylmethanofuran pentacarboxylate identity, charge and structure inspected. Exact identity of the extracted experimental product/preparation is not certified; graph retains a bounded label. |
| source-7 | source:ols:CHEBI58151-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58151 | context_only | Specific methanofuran tetraanion identity, charge and structure inspected. Exact structural/protonation identity of the extracted assay preparation is not certified. |
| source-8 | source:ols:CHEBI58319-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58319 | context_only | Active coenzyme M monoanion identity and structure inspected as reaction context; no measured assay protonation or independently quantified net thiol output is inferred. |
| source-9 | source:ols:CHEBI58411-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58411 | context_only | Active CoM-S-S-CoB tetraanion identity and structure inspected for the represented substrate. It does not imply that the experimental mixture was chemically pure or its dominant protonation was measured. |
| source-10 | source:ols:CHEBI58596-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58596 | context_only | Active coenzyme B trianion identity and structure inspected as reaction context; no measured assay protonation or independently quantified net thiol output is inferred. |
| source-11 | source:interpro:IPR039650-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR039650/ | context_only | Native HdrA-like family includes a group of reductases and cites the selected Kaster primary study. It is broader than the specific Mvh-associated HdrA class, so exact equivalence and universal partner/functional specificity are not asserted. |
| source-12 | source:uniprot:UP000000345-proteome-json; https://rest.uniprot.org/proteomes/UP000000345.json | context_only | Native reference proteome, Marburg/DSM2133 taxon79929 and assemblyGCA_000145295.1 checked. Reference sequences do not certify every experimental culture/preparation. |
| source-13 | source:ols:GO0018493-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0018493 | context_only | Active MF describes the Fmd partial reaction with generic electron acceptor/donor convention and EC1.2.7.12. It does not describe all inputs of the whole coupled H2/heterodisulfide assembly activity. |
| source-14 | source:ols:GO0044678-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0044678 | context_only | Active CC mentions six-subunit archaeal systems but specifies methanophenazine chemistry in its definition. This inconsistent candidate is not asserted as an exact identity for the represented H2-dependent assembly. |
| source-15 | source:uniprot:h2co2-mvh-hdra-locus-search-json; https://rest.uniprot.org/uniprotkb/search?query=accession%3AP60227+OR+accession%3AQ50756&amp;format=json&amp;size=500 | context_only | Both native reviewed entries inspected for species/strain79929, gene/locus, protein-level existence, reference-proteome membership, sequence MD5, versions, functional/subunit annotations and source citations. Q50756 directly cites Kaster2011; both cite the earlier native complex study PMID8119281 and genome PMID20802048. Annotation does not establish isolated-subunit sufficiency, atomistic electron routing or exact sequences of every experimental preparation. |
| source-16 | source:ols:CHEBI18276-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18276 | context_only | Native active chemical identity, formula and charge re-inspected for the hydrogenotrophic branch. Reused unchanged source snapshot; source timestamp and pending publication state are preserved. |
| source-17 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Native active chemical identity, formula and charge re-inspected for the hydrogenotrophic branch. Reused unchanged source snapshot; source timestamp and pending publication state are preserved. |
| source-18 | source:interpro:IPR001501-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001501/ | context_only | Native broad nickel-dependent hydrogenase large-subunit family re-inspected. This is broader than the specific MvhA functional class and is not asserted as an exact identity or evidence for its coupled reaction. |

## Limits And Additional Notes

- Author self-review, without independent or human scientific sign-off; PROPOSED status preserved.
- The upstream graph does not establish the complete CO2-to-methane sequence, native electron relay, MvhB necessity, Fmd/Fwd isoform-specific requirement or energy yield. Downstream carriers, Mtr/Mcr and energy conservation remain OPEN.
- Kaster2011 uses clostridial ferredoxin and a hetero/homodimer disulfide mixture. Viologen contamination, artificial metronidazole and uncertain thiol quantification limit partner/stoichiometric generalization. ATP yield is model-dependent.
- Kaster main text, Methods, references and all native main figures/equations were inspected. Original PDF delivery was rejected captcha HTML. Supplement acquisition failed; supplemental growth-yield methods and subunit FigureS4 were not inspected.
- Nomura2024 supports isotope incorporation despite a declining product pool, not net product accumulation. Its cofactor contains pre-existing formylmethanofuran. Isotope-control series, independent cultures and equal-concentration intrinsic-rate comparison are not established.
- Native assembly association, apparent size and proteomics do not establish atomic architecture, fixed stoichiometry or a necessary MvhB route. Both Fmd and Fwd components occur; a coeluting contaminant receives no assigned role.
- Nomura published PDF main text/Methods/references and seven native figures/Table1 were inspected. Text-only pages were not separately visually certified. No exhaustive claim about absent supplements is made; additional data offered on request were not requested.
- Native reference proteins and proteome identify the source strain but do not certify every experimental stock sequence. Database carrier conventions are not substituted for experimental stoichiometry.
- Ontology family breadth and inconsistent/partial reaction semantics preclude exact protein/assembly/function equivalences. Extracted methanofuran/product structural and protonation identities remain bounded labels.
- Library pending receipts establish local durability only; Drive publication is not verified. Rejected acquisitions and the failed initial UniProt registration remain privately retained.
- This assessment covers the bounded new branch, not every known mechanism or every inherited record claim.
- Passing corpus checks do not certify pre-existing scientific or snippet baselines.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T074003Z-mvh-hdr-formylmethanofuran-mechanism
kind: record
repository: culturebotai/TraitMech
title: Hydrogen coupling and formylmethanofuran formation in a bounded methanogenesis
  branch
started_at: '2026-12-11T07:14:12Z'
finished_at: '2026-12-11T07:40:03Z'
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
summary: Native Mvh-Hdr assays support hydrogen-dependent electron coupling, and a
  later Mvh-Hdr-Fmd/Fwd fraction incorporates CO2 into formylmethanofuran without
  added free ferredoxin. These experiments support the upstream branch with explicit
  assay, assembly and product-pool boundaries. The full methane-producing pathway
  and energy conservation remain OPEN.
source:
  git_revision: 9dd30320982db7646cffcca16792d397698e9be6
  state: git_commit
  inputs:
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: af6d5d54e27cb64f332136348aa0fd0a6391dcd9cd6dec38190d1b06d01757c7
    role: context
  - path: app/dashboard/priority.json
    sha256: 442f14024f7648c87c247d03fdd0a29426c2d8a1b3656fc6c98b6ef33fb60355
    role: context
  - path: app/discussions/data.js
    sha256: 97178fd5562da786ffb1394e6f9e89b7f49f19c7997621b39fb9dbc20fbbaa56
    role: context
  - path: data/traits/metabolism/hydrogenotrophic_methanogenesis.yaml
    sha256: ced4ae63eb04cd1f0106d0e8b178a3940667be07128d9c25262170f415ea54d7
    role: target
  - path: data/traits/metabolism/methanogenesis.yaml
    sha256: 84595431d4026c5d2dee03b9c9fad279aed018336fd649adc7153a4d2b8b8e1f
    role: context
  - path: data/traits/physiology/hydrogenotrophic.yaml
    sha256: 81ade8fb25d6a2819f7a3a9acf7294af6824db01c0b5b7db8375655bf513d261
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
  - path: history/records/hydrogenotrophic_methanogenesis/2026-12-11T071445Z-codex-1f4ce3.yaml
    sha256: 8b1d610821abe9ffeb9e2256d06bb1f039ef6423c6b9f0d376a75689104f81f8
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 219eee116d9c8dab1bdb3c523edeaed095bb06fb224ef60b9f2868a9c8954bbb
    role: context
  - path: pages/traits/metabolism/hydrogenotrophic_methanogenesis.html
    sha256: 5eba360aab5c600168dbe269fc5ae888795fe16eb0732fcc54dcc34eeaba4252
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: d099bfca712eec03924719198d651763d12e0e75265afe5844dca78db6a261f0
    role: context
  - path: research/h2co2-causal-research-2026-12-11.md
    sha256: 8325d8541d2066b9a23907fb7be618ce38f86ab1fc3f43f45e0bcae006f0575d
    role: context
  - path: research/h2co2-causal-sources-2026-12-11.json
    sha256: 0e1626a825f4f93ccd53477b28cf8c28465ed2871627b3f82e732754deb01eca
    role: context
  - path: research/traits/metabolism/methanogenesis-deep-research-falcon.md
    sha256: ffa0ee4cf8003190b8acf904e17f12b1b5a1ca2b59e6353b4fc90c0049aff69e
    role: context
  - path: research/traits/physiology/hydrogenotrophic-deep-research-falcon.md
    sha256: da651f04e67adad6ba07f808397e867334061f066835b4c6818af43dc5f61b3c
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000127
  path: data/traits/metabolism/hydrogenotrophic_methanogenesis.yaml
  label: hydrogenotrophic methanogenesis
  kind: maintained
  ownership_note: Hand-curated source TraitRecord; guarded writer and per-record plus
    repository history required.
scope:
  description: Every new graph node/edge, protein/canonical example, grounding decision
    and changed discussion. Inherited definition and overview citations are preserved
    outside comprehensive revalidation.
  selection: One graphless microbiology metabolism record, with exact target/context/source
    inspection before guarded mutation and committed input verification after QC.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000127
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Downstream methyl-carrier reactions, Mtr/Mcr and complete energy conservation
    reason: Outside this supported branch; OPEN follow-up retained.
  - target: Native internal electron relay and obligatory MvhB/isoform/assembly stoichiometry
    reason: Not established by the selected experiments.
  - target: Unacquired Kaster original PDF/supplement and additional data available
      on request
    reason: No dependent claim is certified.
  - target: Inherited definition, synonym and overview citations
    reason: Outside comprehensive revalidation of this new-graph assessment.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just audit-uniprot --merge-existing --accession P60227 --accession Q50756
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed on the curated target; corpus validation does
    not certify pre-existing scientific claims.
  target_ids:
  - traitmech:000127
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed on the exact source commit.
  target_ids:
  - traitmech:000127
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public input hashes match exact committed blobs; private source hashes
    and inspected scope are retained in the manifest.
  target_ids:
  - traitmech:000127
  command: uv run python .temp/causal-20261210/inspect_h2co2_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Private schema, graph, predicate, excerpt, identity and protein-coverage
    checks passed after short excerpts were repaired. Sixteen excerpts match retained
    source text.
  target_ids:
  - traitmech:000127
  command: uv run python .temp/causal-20261210/check_h2co2_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Search entry equals the curated record and rendered graph scientific fields
    match; unrelated changed pages contain corpus timestamps only.
  target_ids:
  - traitmech:000127
  command: uv run python .temp/causal-20261210/verify_h2co2_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: kaster-supplement
  name: Original Kaster PDF and supplementary material
  status: unavailable
  required: false
  target_ids:
  - traitmech:000127
  summary: Original PDF delivery was rejected captcha HTML, and the checked supplement
    route was inaccessible. Complete retained PMC main text and all native main figures/reactions
    were inspected. No supplemental growth-yield or FigureS4 claim is independently
    certified.
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1111/febs.17115
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Ffebs.17115
  accessed_at: '2026-12-11T06:36:37.147625Z'
  support: supports
  summary: Complete extracted body, Methods, references and data availability read.
    All seven native figures and Table1 visually inspected on pages3–7. Chromatographic
    assembly, isotope incorporation amid net product degradation, and proposed MvhB
    electron relay are distinguished. Other text-only native pages were not separately
    visually certified; additional on-request data were not acquired.
  snapshot_sha256: 73985f26917fb348a67c25e2347c7ca20e0830cbc9f5b72eeaccdaca7c389af9
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:PMC3041090-native-images
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3041090/
  accessed_at: '2026-12-11T06:50:39.928856Z'
  support: supports
  summary: Complete retained PMC main text, Methods, authorship and references read;
    all five native figures and nine native reaction images visually inspected. Coupled
    ferredoxin reduction, corrected metronidazole assays, uncertain stoichiometry
    and model-based ATP yield are distinguished. Original PDF acquisition returned
    rejected captcha HTML and the attempted PMC cloud manifest returned404. Separate
    supplementary material has not been inspected.
  snapshot_sha256: a222f6529678397e4af0751de9aca0090b17af0a5ac898d07df88adff494ab22
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1073/pnas.1016761108
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3041090/
  accessed_at: '2026-12-11T06:35:20.625993Z'
  support: supports
  summary: Complete retained PMC main text, Methods, authorship and references read;
    all five native figures and nine native reaction images visually inspected. Coupled
    ferredoxin reduction, corrected metronidazole assays, uncertain stoichiometry
    and model-based ATP yield are distinguished. Original PDF acquisition returned
    rejected captcha HTML and the attempted PMC cloud manifest returned404. Separate
    supplementary material has not been inspected.
  snapshot_sha256: 1707a518ccdb2398f1cc7e6878e2eb6020e33073d75a937d912cec538fe0eb20
- evidence_id: source-4
  kind: database
  reference: source:ols:GO0051912-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0051912
  accessed_at: '2026-12-11T06:53:25.745642Z'
  support: context_only
  summary: Active MF specifies methanophenazine/dihydromethanophenazine chemistry.
    Despite its superficially matching label and a UniProt annotation, it is not an
    exact function for the hydrogen-dependent bifurcating reaction.
  snapshot_sha256: d950616e4d5d736616aa4d4046688780420b3a5d6164f8e43438fb59ea6650d6
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0019386-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019386
  accessed_at: '2026-12-11T06:53:26.506182Z'
  support: context_only
  summary: Active BP describes methane production from carbon dioxide but does not
    specify hydrogen as donor. It is not added as an exact xref for the narrower H2/CO2
    trait.
  snapshot_sha256: 96cb46e893d95a2514055b7b6fb05b4b3e9b7eb1bb4ba5af3feca67ef5893da7
- evidence_id: source-6
  kind: database
  reference: source:ols:CHEBI57727-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57727
  accessed_at: '2026-12-11T06:53:27.252215Z'
  support: context_only
  summary: Specific N-formylmethanofuran pentacarboxylate identity, charge and structure
    inspected. Exact identity of the extracted experimental product/preparation is
    not certified; graph retains a bounded label.
  snapshot_sha256: 481fd9f4e685d340987291653da936ec9260e2b501ef9684d1ae35a4526588f4
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI58151-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58151
  accessed_at: '2026-12-11T06:53:27.946637Z'
  support: context_only
  summary: Specific methanofuran tetraanion identity, charge and structure inspected.
    Exact structural/protonation identity of the extracted assay preparation is not
    certified.
  snapshot_sha256: 314957b66acb89fcda9615f7d8c471fe7394c3ffabf77294e302d828df0c8f7c
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI58319-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58319
  accessed_at: '2026-12-11T06:55:36.952697Z'
  support: context_only
  summary: Active coenzyme M monoanion identity and structure inspected as reaction
    context; no measured assay protonation or independently quantified net thiol output
    is inferred.
  snapshot_sha256: a1ca203697b83fcbcfad74662f5cb6f555eddf9d0d317b3c470156687075aa92
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI58411-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58411
  accessed_at: '2026-12-11T06:55:37.859518Z'
  support: context_only
  summary: Active CoM-S-S-CoB tetraanion identity and structure inspected for the
    represented substrate. It does not imply that the experimental mixture was chemically
    pure or its dominant protonation was measured.
  snapshot_sha256: be3cd13619a676443a503dbdbee367da85f1ff9158c9adcafff1782fd0679520
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI58596-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58596
  accessed_at: '2026-12-11T06:55:38.714925Z'
  support: context_only
  summary: Active coenzyme B trianion identity and structure inspected as reaction
    context; no measured assay protonation or independently quantified net thiol output
    is inferred.
  snapshot_sha256: ed01771afe75f410de3c08d9308e2cecad4e4de403a92e11715434b8b42e351d
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR039650-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR039650/
  accessed_at: '2026-12-11T06:56:01.178088Z'
  support: context_only
  summary: Native HdrA-like family includes a group of reductases and cites the selected
    Kaster primary study. It is broader than the specific Mvh-associated HdrA class,
    so exact equivalence and universal partner/functional specificity are not asserted.
  snapshot_sha256: 4135d0943154d2a1716fbd4e0e767b8712ec10b00778fd18f1cbad0e9c3d4347
- evidence_id: source-12
  kind: database
  reference: source:uniprot:UP000000345-proteome-json
  locator: https://rest.uniprot.org/proteomes/UP000000345.json
  accessed_at: '2026-12-11T06:56:01.862890Z'
  support: context_only
  summary: Native reference proteome, Marburg/DSM2133 taxon79929 and assemblyGCA_000145295.1
    checked. Reference sequences do not certify every experimental culture/preparation.
  snapshot_sha256: faededaaf9956f606fb7f283dc76ffb48581ccf05a0cad1565436b90ff6deb67
- evidence_id: source-13
  kind: database
  reference: source:ols:GO0018493-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0018493
  accessed_at: '2026-12-11T06:58:42.767389Z'
  support: context_only
  summary: Active MF describes the Fmd partial reaction with generic electron acceptor/donor
    convention and EC1.2.7.12. It does not describe all inputs of the whole coupled
    H2/heterodisulfide assembly activity.
  snapshot_sha256: b03ee4a234c3bd675e882cd12bfc93134e92e7acb224af0a81c0a81871aa4bca
- evidence_id: source-14
  kind: database
  reference: source:ols:GO0044678-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0044678
  accessed_at: '2026-12-11T06:58:43.621884Z'
  support: context_only
  summary: Active CC mentions six-subunit archaeal systems but specifies methanophenazine
    chemistry in its definition. This inconsistent candidate is not asserted as an
    exact identity for the represented H2-dependent assembly.
  snapshot_sha256: 6b565ef3c62b4cafd76ddd6bf9b57ea09bc3867bfdceb1a6a7ca8a7f2ef0ad29
- evidence_id: source-15
  kind: database
  reference: source:uniprot:h2co2-mvh-hdra-locus-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=accession%3AP60227+OR+accession%3AQ50756&format=json&size=500
  accessed_at: '2026-12-11T06:47:52.450714Z'
  support: context_only
  summary: Both native reviewed entries inspected for species/strain79929, gene/locus,
    protein-level existence, reference-proteome membership, sequence MD5, versions,
    functional/subunit annotations and source citations. Q50756 directly cites Kaster2011;
    both cite the earlier native complex study PMID8119281 and genome PMID20802048.
    Annotation does not establish isolated-subunit sufficiency, atomistic electron
    routing or exact sequences of every experimental preparation.
  snapshot_sha256: 305643a259c9388f5f9cc7b9c54ea911cb4b9ee4c2206aa638025737e102fbac
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI18276-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18276
  accessed_at: '2026-12-11T05:35:05.029941Z'
  support: context_only
  summary: Native active chemical identity, formula and charge re-inspected for the
    hydrogenotrophic branch. Reused unchanged source snapshot; source timestamp and
    pending publication state are preserved.
  snapshot_sha256: f7d397d8173862f8c448f1c00cf8595d93531a56b090becf85b33f3fa0ec3434
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-11T06:18:53.448418Z'
  support: context_only
  summary: Native active chemical identity, formula and charge re-inspected for the
    hydrogenotrophic branch. Reused unchanged source snapshot; source timestamp and
    pending publication state are preserved.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
- evidence_id: source-18
  kind: database
  reference: source:interpro:IPR001501-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001501/
  accessed_at: '2026-12-11T05:35:07.123009Z'
  support: context_only
  summary: Native broad nickel-dependent hydrogenase large-subunit family re-inspected.
    This is broader than the specific MvhA functional class and is not asserted as
    an exact identity or evidence for its coupled reaction.
  snapshot_sha256: 908f703765c52d7fa02a151594b43811834dfddc5c5d42c598cf907872bf9d5c
assessments:
- assessment_id: mvh-hdr-coupling
  area: graph
  topic: MvhA/HdrA, Mvh-Hdr activity and edges0–5
  outcome: supported
  summary: Kaster Results, Methods and native main Figures1–4 support the six-subunit
    native assembly and hydrogen-dependent coupled heterodisulfide/ferredoxin reduction.
    The ferredoxin is clostridial, not an identified native archaeal partner. Hetero/homodimer
    mixtures and free-thiol controls, possible viologen bypass and artificial metronidazole
    correction are retained. Thiol uncertainty prevents exact physiological stoichiometry.
    Contribution to the native pathway is bounded; full sufficiency and measured ATP
    yield are not claimed.
  target_ids:
  - traitmech:000127
  evidence_ids:
  - source-3
  - source-2
- assessment_id: native-assembly
  area: graph
  topic: Combined assembly node and edge6
  outcome: supported
  summary: Nomura native Figures3–6/Table1 support proteomic coelution and association
    with Fmd/Fwd in an approximately1MDa fraction. Both isoenzyme types occur. Apparent
    dimer size, partial dissociation and abundance estimates do not resolve atomic
    stoichiometry or demonstrate MvhB necessity. Occasional Kaster MvhB detection
    is retained, avoiding an unsupported blanket claim of prior absence.
  target_ids:
  - traitmech:000127
  evidence_ids:
  - source-1
  - source-3
- assessment_id: formylmfr-chemistry
  area: graph
  topic: Coupled activity, chemical inputs/output and edges7–13
  outcome: supported
  summary: Nomura Figure7 and LC-MS Methods show incorporation of labeled CO2 into
    formylmethanofuran with H2, cofactor and heterodisulfide, without added free ferredoxin.
    Total product declines because degradation exceeds synthesis, with pre-existing
    product in the cofactor preparation. The no-heterodisulfide control has faster
    product loss; isotope trajectories are complete-reaction time courses. Different
    fraction concentrations and ambiguously independent measurements limit quantitative/culture-level
    generalization. This supports the first carbon-reduction step, not net methane
    flux.
  target_ids:
  - traitmech:000127
  evidence_ids:
  - source-1
- assessment_id: protein-canonical-identity
  area: grounding
  topic: Two reference subunits and DSM2133 canonical example
  outcome: supported
  summary: Native UniProt P60227 and Q50756 identify MvhA and HdrA in taxon79929,
    reference proteomeUP000000345 and assemblyGCA_000145295.1. Both are reviewed with
    protein-level existence; entry/sequence versions and primary references were independently
    checked. Native assembly proteomics supports the represented subunits, not isolated-subunit
    sufficiency or exact stock sequences. Kaster cultivation supports the canonical
    H2/CO2 methanogen without relying on uninspected supplemental yield methods.
  target_ids:
  - traitmech:000127
  evidence_ids:
  - source-1
  - source-3
  - source-15
  - source-12
- assessment_id: ontology-semantics
  area: grounding
  topic: Native chemical identities and explicit label-only decisions
  outcome: supported
  summary: Active native chemical identities match H2, CO2 and heterodisulfide. Broader
    protein families, GO methanophenazine chemistry and partial Fmd reaction terms
    are not exact equivalents for the specific represented classes, assembly and whole
    coupled activity. GO0019386 lacks an H2 requirement and is not added as an exact
    trait xref. Extracted methanofuran/product preparations are not forced onto structural/protonation
    identities that were not independently certified.
  target_ids:
  - traitmech:000127
  evidence_ids:
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-13
  - source-14
  - source-16
  - source-17
  - source-18
- assessment_id: source-provenance
  area: provenance
  topic: Source bundle, excerpts, guarded curation and history
  outcome: supported
  summary: Eighteen selected sources have verified local originals, library objects
    and native record/receipt identities. Pending receipts do not establish Drive
    publication. Sixteen short graph/protein excerpts match retained text. Native
    main figures/reactions and the published Nomura PDF were inspected within documented
    scope. Guarded writer, per-record event, append-only repository history and maintained
    regeneration preserve the target identity and PROPOSED status.
  target_ids:
  - traitmech:000127
  evidence_ids:
  - source-3
  - source-2
  - source-1
findings: []
actions: []
links:
- research/h2co2-causal-research-2026-12-11.md
- research/h2co2-causal-sources-2026-12-11.json
- history/records/hydrogenotrophic_methanogenesis/2026-12-11T071445Z-codex-1f4ce3.yaml
limitations:
- Author self-review, without independent or human scientific sign-off; PROPOSED status
  preserved.
- The upstream graph does not establish the complete CO2-to-methane sequence, native
  electron relay, MvhB necessity, Fmd/Fwd isoform-specific requirement or energy yield.
  Downstream carriers, Mtr/Mcr and energy conservation remain OPEN.
- Kaster2011 uses clostridial ferredoxin and a hetero/homodimer disulfide mixture.
  Viologen contamination, artificial metronidazole and uncertain thiol quantification
  limit partner/stoichiometric generalization. ATP yield is model-dependent.
- Kaster main text, Methods, references and all native main figures/equations were
  inspected. Original PDF delivery was rejected captcha HTML. Supplement acquisition
  failed; supplemental growth-yield methods and subunit FigureS4 were not inspected.
- Nomura2024 supports isotope incorporation despite a declining product pool, not
  net product accumulation. Its cofactor contains pre-existing formylmethanofuran.
  Isotope-control series, independent cultures and equal-concentration intrinsic-rate
  comparison are not established.
- Native assembly association, apparent size and proteomics do not establish atomic
  architecture, fixed stoichiometry or a necessary MvhB route. Both Fmd and Fwd components
  occur; a coeluting contaminant receives no assigned role.
- Nomura published PDF main text/Methods/references and seven native figures/Table1
  were inspected. Text-only pages were not separately visually certified. No exhaustive
  claim about absent supplements is made; additional data offered on request were
  not requested.
- Native reference proteins and proteome identify the source strain but do not certify
  every experimental stock sequence. Database carrier conventions are not substituted
  for experimental stoichiometry.
- Ontology family breadth and inconsistent/partial reaction semantics preclude exact
  protein/assembly/function equivalences. Extracted methanofuran/product structural
  and protonation identities remain bounded labels.
- Library pending receipts establish local durability only; Drive publication is not
  verified. Rejected acquisitions and the failed initial UniProt registration remain
  privately retained.
- This assessment covers the bounded new branch, not every known mechanism or every
  inherited record claim.
- Passing corpus checks do not certify pre-existing scientific or snippet baselines.
tags:
- microbiology
- hydrogenotrophic-methanogenesis
- mvh-hdr
- formylmethanofuran
- causal-graphs
- primary-evidence
```
