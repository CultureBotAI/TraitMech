# Sulfate reduction: distinct activation, DsrC loading and sulfide release

- Review: 20261211T193901Z-sulfate-activation-dsrc-loading-and-terminal-reduction
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T18:22:37Z
- Finished UTC: 2026-12-11T19:39:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Representative bacterial activation, Apr activity and QmoA perturbation evidence connect to separately bounded archaeal DsrC loading and terminal reduction. Proteins,activities,chemical intermediates and cellular phenotypes remain distinct.

## Scope And Provenance

One graph with20 nodes,26 edges,two refreshed structural protein examples,four primary record-evidence additions,an OPEN gap,both history layers and affected products.

Selection: One existing microbiology sulfate-reduction record selected after denitrification. Four primary articles and native sequence,structure and ontology evidence support the bounded pathway. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d07c7907337829f1ee81dbcf9b5a7af178ce4e03.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000105 | data/traits/metabolism/dissimilatory_sulfate_reduction.yaml | maintained | dissimilatory sulfate reduction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000105 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000105 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000105 | Every declared public input matches its exact committed blob. |
| derived-products | passed | True | traitmech:000105 | Rendered graph scientific fields and search entry equal the record; other changed pages are timestamp-only. |
| source-canary | passed | True | traitmech:000105 | All32 excerpt occurrences match acquired originals or visually assessed scans with their OCR derivative, case-sensitively after Unicode/whitespace normalization. No new graph,predicate,snippet or grounding findings; two inherited definition-context missing snippets remain. Each source contributes fewer than25 quoted words. The first failed private canary is retained. |
| protein-identity | passed | True | traitmech:000105 | Native reviewed P45574/P45573 entries148/143,sequences3/2 and full2V4J polymer equality verified. Modeled ranges and deposited Cys104 cross-links are distinct from an archaeal trisulfide construct. |
| focused-uniprot | passed | True | traitmech:000105 | The maintained live UniProt audit passed for both examples with zero findings. |

## Scientific And Domain Assessments

### Edges0–4: sulfate and ATP enter the APS-forming activity

graph: supported. Targets: traitmech:000105.

Akagi page1199 traces35S-sulfate into an APS-co-migrating nucleotide with ATP,Mg and yeast pyrophosphatase at30C. Tables1–2 retain the partially purified historical stock context. The routine molybdate/Pi assay and Table7 reverse32P incorporation are distinct experiments. No modern product mass spectrum,absolute nucleotide specificity or whole-cell ATP yield is claimed.

### Edges5–8: AprAB activity and APS-to-sulfite direction

graph: supported. Targets: traitmech:000105.

Ramos purifies ATCC27774 AprAB by following sulfite oxidation and assays both reaction directions with ferricyanide or Zn-reduced methyl viologen. The represented product assignment follows the activity and reported reversible reaction; it is not a new independent sulfite mass spectrum. Artificial-donor assays do not establish native Qmo-to-Apr electron delivery.

### Edges9–13: DsrAB-dependent sulfur loading of DsrC

graph: supported. Targets: traitmech:000105.

Barbosa Methods and Figure4B support sulfite-dependent loading with archaeal DsrAB and engineered C77A/C85A His-tagged DsrC at60C,pH7. Terminal Cys103/Cys114 remain intact. Residual reduced and disulfide species make the substrate a mixed preparation; peptide intensities do not quantify their abundance. Dsr-protein presence is not sufficient evidence of an organismal sulfate phenotype.

### Edges14–18: complex-dependent sulfide release and DsrC regeneration

graph: supported. Targets: traitmech:000105.

Menadiol oxidation,omission controls and substrate restarts support DsrMKJOP-dependent reduction. MalPEG and peptide alkylation support regenerated DsrC; HPLC identifies sulfide. Recovery of40–50%,gas escape and indirect trisulfide quantification limit stoichiometry. DsrP was not visible in the preparation,SPR lacked steady state,and no ATP synthesis or proton translocation was measured. Proposed residue chemistry and energy coupling remain excluded.

### Edge19 and DsrA/DsrC examples: partner structure and native identities

grounding: supported. Targets: traitmech:000105.

Oliveira distinguishes DsrC from a constitutive DsrAB subunit. Current reviewed PE1 Hildenborough P45574/P45573 references match complete2V4J polymer sequences; modeled ranges are2–437 and3–105. The Cys104–siroheme cross-link is not a trisulfide,its oxygen origin is unresolved,and the historical persulfide/disulfide proposal is not adopted. No equivalence to the engineered archaeal assay stock is inferred.

### Edge20: QmoA-associated AprAB binding

graph: supported. Targets: traitmech:000105.

Reciprocal co-IP,SPR and cross-linked far-Western in ATCC27774 complement Hildenborough tagged-QmoA pull-down. Control retention and negative reverse blots constrain interpretation. Native quinol/APS electron-transfer tests were unsuccessful,so the graph makes only the supported physical-association claim. Confurcation and third donors remain hypotheses.

### Edges21–25: conditional qmoA growth effects and sulfate acceptor

graph: supported. Targets: traitmech:000105.

Hildenborough IPAR02 loses lactate/sulfate growth while retaining lactate/sulfite growth; sequence-checked tagged-qmoA plasmid complementation in IPAR03 restores the sulfate condition. These results support conditional participation without universal gene sufficiency,quantitative growth curves or an isolated catalytic lesion. Archaeal sulfate/thiosulfate cultures are not used as sole-acceptor evidence.

### Distinct chemical reference forms,activities and operational sulfide pool

grounding: supported. Targets: traitmech:000105.

Native ontology identities distinguish sulfate,sulfite,APS and ATP from their reaction roles. GO0004781 and GO0009973 denote activities rather than proteins. The aqueous sulfide product pool is deliberately not grounded to bare sulfide(2-),and assay metal binding/protonation fractions are not asserted. DsrC output denotes regeneration rather than protein synthesis.

### Four primary articles,14 selected objects,32 excerpts and guarded derived products

provenance: supported. Targets: traitmech:000105.

Twelve new and two reused objects have verified originals,immutable records and current receipts. DOI normalization is explicit; failed cached-get commands do not become successful retrieval claims. Akagi ZIP packaging preserves unchanged scans,with OCR separately identified. Failed access and the rejected browser-challenge page remain excluded. The final writer,history,regeneration,product equality and source-commit QC pass; publication remains pending and review is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.2313650121; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10861901/fullTextXML | supports | Complete main scientific text, Methods and captions1–5 assessed; pixels and supplements unassessed. A. fulgidus VC-16/DSM4304 membrane complex acts on a recombinant C77A/C85A His-tagged DsrC preparation. Menadiol oxidation, MalPEG shifts, peptide MS and sulfide HPLC support terminal chemistry; mixed substrate states and40–50% sulfide recovery preclude exact stoichiometry. SPR lacked steady state. DsrP was not seen on SDS-PAGE. Proton pumping, residue chemistry and exact energy coupling remain proposed. Growth medium also contains thiosulfate. |
| source-2 | doi:10.1074/jbc.M805643200; https://pmc.ncbi.nlm.nih.gov/articles/PMC2662231/ | supports | Complete main scientific text, Table1 and captions1–4 assessed; pixels, supplements, raw diffraction and independent refinement unassessed. D.vulgaris Hildenborough/DSM644 DsrAB binds separate DsrC in the2.1A structure. DsrB contains the catalytic cofactor. The DsrC–siroheme cross-link is observed; its proposed oxygen-dependent origin remains unresolved. The historical persulfide/disulfide mechanism is proposed, not the later experimentally detected trisulfide pathway. Current sequence and PDB identity checks remain pending. Native UniProt/PDB checks subsequently confirmed complete polymer equality and modeled ranges; see protein_identity_verification. The acquisition-time scope is preserved above. |
| source-3 | doi:10.3389/fmicb.2012.00137; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3333476/fullTextXML | supports | Complete main scientific text, Methods, Figures1–4 and Scheme1 captions assessed; pixels and raw data unassessed. D.desulfuricans ATCC27774 purified Qmo/Apr reciprocal co-IP, SPR and cross-linked far-Western support physical association. Nonspecific control retention, failed reverse blot and model-dependent binding parameters remain explicit. Hildenborough qmoA deletion IPAR02 loses sulfate growth while retaining sulfite growth; plasmid STF-qmoA complementation IPAR03 restores sulfate growth and co-elutes AprA. No quantitative growth curve is presented. Native quinol/APS electron-transfer tests failed; confurcation, third donors and energetic stoichiometry are proposed. The paper misassigns the Fritz Apr DOI; the correct primary identity is retained separately. |
| source-4 | source:traitmech:sulfate-akagi1962-main-scans-20261211; https://pmc.ncbi.nlm.nih.gov/articles/PMC278045/ | supports | All eight original main-paper page images, printed1194–1201, visually assessed, including Tables1–7 and Figures1–4. Task-created ZIP preserves unchanged native PMC PNGs plus the landing HTML and acquisition provenance. OCR is a separately retained search derivative and does not replace the scans. Partly purified ATP sulfurylases from historical C.nigrificans8351 and D.desulfuricans8303; no asserted equivalence to a modern reference strain. Routine molybdate/Pi assays are distinguished from direct35S-sulfate incorporation into a nucleotide co-migrating with authentic APS at30C for1h with ATP,Mg and yeast pyrophosphatase. Table7 assays the reverse32P-pyrophosphate incorporation into ATP under equilibrium assumptions. No modern mass-spectral product confirmation, exact ATP specificity, whole-cell energy stoichiometry or universal pathway sufficiency is inferred. |
| source-5 | source:uniprot:P45574-json; https://rest.uniprot.org/uniprotkb/P45574.json | context_only | Reviewed PE1 Hildenborough DsrA reference, taxon882, entry148/sequence3,437aa, primary dsvA with dsrA synonym. Complete 2V4J polymer sequence matches; modeled alpha residues2–437. This alpha component is not the whole DsrAB complex or a complete sulfate-respiration phenotype. No equivalence to the archaeal assay construct is asserted. |
| source-6 | source:uniprot:P45573-json; https://rest.uniprot.org/uniprotkb/P45573.json | context_only | Reviewed PE1 Hildenborough DsrC/gamma reference, taxon882, entry143/sequence2,105aa,dsvC. Complete 2V4J polymer sequence matches; modeled gamma residues3–105. Cys93/Cys104 identities are verified. Legacy gamma nomenclature does not establish constitutive DsrAB membership. This is not the C77A/C85A-tagged A.fulgidus assay construct. |
| source-7 | source:pdb:2V4J-mmcif; https://files.rcsb.org/download/2V4J.cif | context_only | Native Hildenborough X-ray2.10A deposition and Oliveira2008 DOI linkage verified. DsrA/P45574 and DsrC/P45573 complete polymer sequences match current UniProt references. Alpha modeled residues2–437 and DsrC3–105; deposited Cys104–siroheme meso-carbon connections verified. Those connections are not a DsrC trisulfide or proof of oxygen causation. Raw diffraction, independent refinement and assay-stock resequencing unassessed. |
| source-8 | source:ols:GO0004781-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004781 | context_only | Active sulfate adenylyltransferase (ATP) activity, molecular_function, RHEA18133. Reaction specifies sulfate and ATP to APS and diphosphate; this identifies an activity, not a Sat protein sequence or an organismal phenotype. |
| source-9 | source:ols:GO0009973-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009973 | context_only | Active adenylyl-sulfate reductase activity, molecular_function, RHEA24240/EC1.8.99.2. The ontology reaction is written toward APS formation; physiological direction must come from experiments. This is not an AprAB protein or complex identity. |
| source-10 | source:ols:CHEBI58243-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58243 | context_only | Active 5-prime-adenylyl sulfate dianion reference, C10H12N5O10PS charge-2. Native definition identifies the major species at pH7.3. Identity alone does not establish enzyme direction or pathway activity. |
| source-11 | source:ols:CHEBI15138-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15138 | context_only | Active sulfide(2-) identity identifies the bare S2- dianion, not the mixed aqueous H2S/HS- pool assayed at pH7. Its inherited grounding is rejected for that experimental product pool. |
| source-12 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616 | context_only | Active ATP(4-) molecular reference. This identifies a defined chemical form of supplied ATP; the assays require divalent cations and do not resolve all metal-complex or protonation fractions. |
| source-13 | source:ols:CHEBI16189-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16189 | context_only | Active sulfate dianion reference identity O4S charge-2, reused after direct original/object/record/receipt integrity checks. Identity does not demonstrate a biological reaction. |
| source-14 | source:ols:CHEBI17359-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17359 | context_only | Active sulfite dianion reference identity O3S charge-2. The source assays supply sodium sulfite in buffer; this ontology identity does not resolve assay protonation fractions or prove reaction flux. |

## Limits And Additional Notes

- The graph combines distinct historical bacterial preparations, ATCC27774 purified Apr/Qmo, Hildenborough structural/genetic evidence and engineered A.fulgidus catalytic assays; no common stock or complete reconstitution is asserted.
- Akagi product identity rests on radiolabel and paper-electrophoretic co-migration; routine molybdate/Pi assays are separate. Apr product assignment follows reversible enzyme activity and reported reaction chemistry rather than a new independent sulfite product mass spectrum.
- DsrC substrate preparations contain mixed redox states. Sulfide recovery of40–50%, possible gas loss and indirect trisulfide quantification preclude exact mass balance, stoichiometry or physiological kinetic constants.
- Physical Qmo/Apr interaction and conditional qmoA deletion/rescue do not demonstrate the full native electron-transfer chain. No quantitative growth curve or universal gene sufficiency is claimed.
- Native donors, sulfate transport, alternate Dsr architectures, DsrJOP function, detailed residue chemistry, proton pumping and ATP yield remain OPEN rather than inferred from artificial-donor assays.
- Barbosa,Oliveira and Ramos figure pixels, supplements and raw datasets remain unassessed. Akagi main scans were visually assessed; OCR is only a derivative. Full inaccessible Santos,Fritz and Duarte texts are not supporting primary evidence.
- Twelve new and two reused source objects are verified against immutable records and current receipts. Deferred publication remains pending, not successful Drive sharing; originals stay outside tracked research prose.
- Definition,hierarchy,canonical example,REVIEWED status and two inherited definition-context reviews are retained without a new full review. Two unchanged missing-snippet warnings remain. Scientific review independence is author self-review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T193901Z-sulfate-activation-dsrc-loading-and-terminal-reduction
kind: record
repository: culturebotai/TraitMech
title: 'Sulfate reduction: distinct activation, DsrC loading and sulfide release'
started_at: '2026-12-11T18:22:37Z'
finished_at: '2026-12-11T19:39:01Z'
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
summary: Representative bacterial activation, Apr activity and QmoA perturbation evidence
  connect to separately bounded archaeal DsrC loading and terminal reduction. Proteins,activities,chemical
  intermediates and cellular phenotypes remain distinct.
source:
  git_revision: d07c7907337829f1ee81dbcf9b5a7af178ce4e03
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
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 183ede8e2fdcd37b5cd7ad1bc086d05850e58dfaf4c777abe6402a23954470d7
    role: context
  - path: app/dashboard/priority.json
    sha256: 4498c61f8afd2161a6cce058899dcef401c8ff7b3d6c443ed805e79510a9622c
    role: context
  - path: app/discussions/data.js
    sha256: 9e90e6bfd7ffe507b90541c11b83372fe4d6dae6f788bc7edccf4c9de7231cff
    role: context
  - path: data/traits/metabolism/dissimilatory_sulfate_reduction.yaml
    sha256: 32ea14e50ba6431b3e37b165034bf50e8542519649026954bcbfdfc30992b43a
    role: target
  - path: data/traits/metabolism/metabolism.yaml
    sha256: 3075426b0b6ce34b064ea16b6aaf0dee6ef701d076b1b6afdbc007c52cc05783
    role: context
  - path: data/traits/metabolism/respiration_of_sulfur_compounds.yaml
    sha256: 2c87b3165a0a1cfc1ebf8d2430aa73653bc6db9e6f1920031456e1396de8822d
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
  - path: history/records/dissimilatory_sulfate_reduction/2026-12-11T190642Z-codex-e76b91.yaml
    sha256: 2b4714b0004811329f373f015f9a0b5b904a8dd5b5d2ebe6330bef131a9d8c6b
    role: context
  - path: history/records/iodate_respiration/2026-09-15T035345Z-codex-4bddaf.yaml
    sha256: f381527827218e931d0870077c63301f0f32dc25a6f909d69d7775172ce62755
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 791a826cfda74d091f852ae2546a3ca8a20c226a81e1027aa7ad880709e69a5f
    role: context
  - path: pages/traits/metabolism/dissimilatory_sulfate_reduction.html
    sha256: afd346e3f227220f8dada507610d8695cd67ac87afdb867f5c4ad779b8374d71
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 6d8189cbcd85d1b48cb3e07fc1d3c0881dd1c050fe14205d6c1b1e8d77ca43c0
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 90a32ecf95d4b2f318a8a47e6e16e0de620864a8cdeea75f2e0e6232cc51ee38
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: dd69a8bd5ea682073287babd6c22187458a5fcee405a118d17e318fc59d00d73
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: fc92749ca0ced306d81f28440751789fc70192fe3cda9c6bbb641765ce1e8aff
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: db1a989d003b35fd9eb3282e9b55e188102cec5448b05f66c6e9be8a03468c3c
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b610ace03459e71fb2fa299240d0f0f389739ceab37889ae2e766761d7c48251
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: aae963f6390a2bf5fabe61dc69468a96370677e8f835e02d8f22a862f4b90b0d
    role: context
  - path: research/sulfate-causal-research-2026-12-11.md
    sha256: ca1d9fdac5126a43eb6713c999c5dd6094ca5ed2dd32611e20e152825cbb9644
    role: context
  - path: research/sulfate-causal-sources-2026-12-11.json
    sha256: acc4570202f3a710af45fe6c8922be372e19278986bf303eaaf7570c3eb5575e
    role: context
  - path: research/traits/metabolism/dissimilatory_sulfate_reduction-deep-research-falcon.md
    sha256: 512b1f20ded4b982bc68f5d3f9b071eaa1217b98573b9439b24edb55d80ef24c
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_iodate_respiration_trait.py
    sha256: 88a5a174543f73b87d358b5e7201d644dc4fb948428057dddca17e2200434314
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000105
  path: data/traits/metabolism/dissimilatory_sulfate_reduction.yaml
  label: dissimilatory sulfate reduction
  kind: maintained
  ownership_note: Maintained TraitRecord; use guarded writer and both history layers
    for changes.
scope:
  description: One graph with20 nodes,26 edges,two refreshed structural protein examples,four
    primary record-evidence additions,an OPEN gap,both history layers and affected
    products.
  selection: One existing microbiology sulfate-reduction record selected after denitrification.
    Four primary articles and native sequence,structure and ontology evidence support
    the bounded pathway. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000105
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition,hierarchy,canonical genome example,REVIEWED status and two
      inherited definition-context reviews
    reason: Preserved without a new full assessment; two unchanged missing-snippet
      warnings remain.
  - target: Native electron donors,sulfate transport,complete energy coupling and
      alternative lineages
    reason: Not established by the representative experiments; retained as an OPEN
      discussion.
  - target: Full inaccessible Santos,Fritz and Duarte papers,unassessed supplements
      and raw data
    reason: Discovery and failed access are retained,not treated as supporting full-text
      evidence.
  - target: Barbosa,Oliveira and Ramos figure pixels
    reason: Main text and captions were assessed; only the Akagi main scans received
      visual inspection.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just audit-uniprot --merge-existing --accession P45573 --accession P45574
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000105
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000105
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input matches its exact committed blob.
  target_ids:
  - traitmech:000105
  command: uv run --offline python .temp/causal-20261210/inspect_sulfate_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph scientific fields and search entry equal the record; other
    changed pages are timestamp-only.
  target_ids:
  - traitmech:000105
  command: uv run --offline python .temp/causal-20261210/verify_sulfate_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: All32 excerpt occurrences match acquired originals or visually assessed
    scans with their OCR derivative, case-sensitively after Unicode/whitespace normalization.
    No new graph,predicate,snippet or grounding findings; two inherited definition-context
    missing snippets remain. Each source contributes fewer than25 quoted words. The
    first failed private canary is retained.
  target_ids:
  - traitmech:000105
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_sulfate_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-identity
  name: protein-identity
  status: passed
  required: true
  summary: Native reviewed P45574/P45573 entries148/143,sequences3/2 and full2V4J
    polymer equality verified. Modeled ranges and deposited Cys104 cross-links are
    distinct from an archaeal trisulfide construct.
  target_ids:
  - traitmech:000105
  command: uv run --offline --with biopython==1.88 python .temp/causal-20261210/verify_sulfate_protein_identity.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The maintained live UniProt audit passed for both examples with zero findings.
  target_ids:
  - traitmech:000105
  command: uv run --offline python .temp/causal-20261210/run_sulfate_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.2313650121
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10861901/fullTextXML
  accessed_at: '2026-12-11T18:31:51.137840Z'
  support: supports
  summary: Complete main scientific text, Methods and captions1–5 assessed; pixels
    and supplements unassessed. A. fulgidus VC-16/DSM4304 membrane complex acts on
    a recombinant C77A/C85A His-tagged DsrC preparation. Menadiol oxidation, MalPEG
    shifts, peptide MS and sulfide HPLC support terminal chemistry; mixed substrate
    states and40–50% sulfide recovery preclude exact stoichiometry. SPR lacked steady
    state. DsrP was not seen on SDS-PAGE. Proton pumping, residue chemistry and exact
    energy coupling remain proposed. Growth medium also contains thiosulfate.
  snapshot_sha256: ac11b9d4bf02f3d88edf98ebb9d72d70522b105fcb7a6664e74fa23737e44251
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1074/jbc.M805643200
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2662231/
  accessed_at: '2026-12-11T18:31:51.426658Z'
  support: supports
  summary: Complete main scientific text, Table1 and captions1–4 assessed; pixels,
    supplements, raw diffraction and independent refinement unassessed. D.vulgaris
    Hildenborough/DSM644 DsrAB binds separate DsrC in the2.1A structure. DsrB contains
    the catalytic cofactor. The DsrC–siroheme cross-link is observed; its proposed
    oxygen-dependent origin remains unresolved. The historical persulfide/disulfide
    mechanism is proposed, not the later experimentally detected trisulfide pathway.
    Current sequence and PDB identity checks remain pending. Native UniProt/PDB checks
    subsequently confirmed complete polymer equality and modeled ranges; see protein_identity_verification.
    The acquisition-time scope is preserved above.
  snapshot_sha256: 420ad6ea26615a9e38975a91a1af7bf00c29eb3ebe1035d713c0278f44ed5dd1
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.3389/fmicb.2012.00137
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3333476/fullTextXML
  accessed_at: '2026-12-11T18:56:19.721735Z'
  support: supports
  summary: Complete main scientific text, Methods, Figures1–4 and Scheme1 captions
    assessed; pixels and raw data unassessed. D.desulfuricans ATCC27774 purified Qmo/Apr
    reciprocal co-IP, SPR and cross-linked far-Western support physical association.
    Nonspecific control retention, failed reverse blot and model-dependent binding
    parameters remain explicit. Hildenborough qmoA deletion IPAR02 loses sulfate growth
    while retaining sulfite growth; plasmid STF-qmoA complementation IPAR03 restores
    sulfate growth and co-elutes AprA. No quantitative growth curve is presented.
    Native quinol/APS electron-transfer tests failed; confurcation, third donors and
    energetic stoichiometry are proposed. The paper misassigns the Fritz Apr DOI;
    the correct primary identity is retained separately.
  snapshot_sha256: 4f0be2c11e4f7898259511e0a25daffd73bf24b52d7f06c7b97a22b8b550781d
- evidence_id: source-4
  kind: primary_source
  reference: source:traitmech:sulfate-akagi1962-main-scans-20261211
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC278045/
  accessed_at: '2026-12-11T19:04:01.301308Z'
  support: supports
  summary: All eight original main-paper page images, printed1194–1201, visually assessed,
    including Tables1–7 and Figures1–4. Task-created ZIP preserves unchanged native
    PMC PNGs plus the landing HTML and acquisition provenance. OCR is a separately
    retained search derivative and does not replace the scans. Partly purified ATP
    sulfurylases from historical C.nigrificans8351 and D.desulfuricans8303; no asserted
    equivalence to a modern reference strain. Routine molybdate/Pi assays are distinguished
    from direct35S-sulfate incorporation into a nucleotide co-migrating with authentic
    APS at30C for1h with ATP,Mg and yeast pyrophosphatase. Table7 assays the reverse32P-pyrophosphate
    incorporation into ATP under equilibrium assumptions. No modern mass-spectral
    product confirmation, exact ATP specificity, whole-cell energy stoichiometry or
    universal pathway sufficiency is inferred.
  snapshot_sha256: 08a76afcdcb6d18ce02111b3165e1746ebd4f47456e13ade69b7cc7cfbe34f1b
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P45574-json
  locator: https://rest.uniprot.org/uniprotkb/P45574.json
  accessed_at: '2026-12-11T18:57:23.659245Z'
  support: context_only
  summary: Reviewed PE1 Hildenborough DsrA reference, taxon882, entry148/sequence3,437aa,
    primary dsvA with dsrA synonym. Complete 2V4J polymer sequence matches; modeled
    alpha residues2–437. This alpha component is not the whole DsrAB complex or a
    complete sulfate-respiration phenotype. No equivalence to the archaeal assay construct
    is asserted.
  snapshot_sha256: 180fa457dfa77b97386c82a15c1f9297cf1a0e8ec7cdf3793db837c14d5cffb6
- evidence_id: source-6
  kind: database
  reference: source:uniprot:P45573-json
  locator: https://rest.uniprot.org/uniprotkb/P45573.json
  accessed_at: '2026-12-11T18:57:23.660320Z'
  support: context_only
  summary: Reviewed PE1 Hildenborough DsrC/gamma reference, taxon882, entry143/sequence2,105aa,dsvC.
    Complete 2V4J polymer sequence matches; modeled gamma residues3–105. Cys93/Cys104
    identities are verified. Legacy gamma nomenclature does not establish constitutive
    DsrAB membership. This is not the C77A/C85A-tagged A.fulgidus assay construct.
  snapshot_sha256: 093c7e9de6a01ca60df8d7b30ac21e2669edb118cf7a94c0d7f33923c759fee7
- evidence_id: source-7
  kind: database
  reference: source:pdb:2V4J-mmcif
  locator: https://files.rcsb.org/download/2V4J.cif
  accessed_at: '2026-12-11T18:57:23.667951Z'
  support: context_only
  summary: Native Hildenborough X-ray2.10A deposition and Oliveira2008 DOI linkage
    verified. DsrA/P45574 and DsrC/P45573 complete polymer sequences match current
    UniProt references. Alpha modeled residues2–437 and DsrC3–105; deposited Cys104–siroheme
    meso-carbon connections verified. Those connections are not a DsrC trisulfide
    or proof of oxygen causation. Raw diffraction, independent refinement and assay-stock
    resequencing unassessed.
  snapshot_sha256: 77cd6b851c110dca5ecc4381c913cca3e959dd0e527e82ffd5f15487088d4294
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0004781-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004781
  accessed_at: '2026-12-11T18:57:23.669079Z'
  support: context_only
  summary: Active sulfate adenylyltransferase (ATP) activity, molecular_function,
    RHEA18133. Reaction specifies sulfate and ATP to APS and diphosphate; this identifies
    an activity, not a Sat protein sequence or an organismal phenotype.
  snapshot_sha256: 7c6115444bdcb7748cd06da1602b5358e99dc8e0fc7185c488717ae4a9bc5533
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0009973-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009973
  accessed_at: '2026-12-11T18:57:23.669899Z'
  support: context_only
  summary: Active adenylyl-sulfate reductase activity, molecular_function, RHEA24240/EC1.8.99.2.
    The ontology reaction is written toward APS formation; physiological direction
    must come from experiments. This is not an AprAB protein or complex identity.
  snapshot_sha256: 681841fae9f1333c50cd425e60d0e6da399cb9653f37ed92155b9009d565945d
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI58243-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58243
  accessed_at: '2026-12-11T18:57:23.670673Z'
  support: context_only
  summary: Active 5-prime-adenylyl sulfate dianion reference, C10H12N5O10PS charge-2.
    Native definition identifies the major species at pH7.3. Identity alone does not
    establish enzyme direction or pathway activity.
  snapshot_sha256: 9b39ea8d428306071457618bb332d6e0c572d872edf2ab76cea3dde8feb3aae6
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI15138-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15138
  accessed_at: '2026-12-11T18:57:23.671322Z'
  support: context_only
  summary: Active sulfide(2-) identity identifies the bare S2- dianion, not the mixed
    aqueous H2S/HS- pool assayed at pH7. Its inherited grounding is rejected for that
    experimental product pool.
  snapshot_sha256: ffde2fcfccfd715a55a94abc9c3d9513cf76f5231448e03c8426648587d09097
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616
  accessed_at: '2026-12-11T18:57:23.671878Z'
  support: context_only
  summary: Active ATP(4-) molecular reference. This identifies a defined chemical
    form of supplied ATP; the assays require divalent cations and do not resolve all
    metal-complex or protonation fractions.
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI16189-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16189
  accessed_at: '2026-12-11T18:44:41.742850Z'
  support: context_only
  summary: Active sulfate dianion reference identity O4S charge-2, reused after direct
    original/object/record/receipt integrity checks. Identity does not demonstrate
    a biological reaction.
  snapshot_sha256: abe9e3e485c59c95f4cea4e75fc8344091d966a6e5965a2ce8d6ca73fb322fe6
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI17359-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17359
  accessed_at: '2026-12-11T18:46:07.862966Z'
  support: context_only
  summary: Active sulfite dianion reference identity O3S charge-2. The source assays
    supply sodium sulfite in buffer; this ontology identity does not resolve assay
    protonation fractions or prove reaction flux.
  snapshot_sha256: 357e2d26b27794c190d70df44206c73a5c5112f8aab365b14b2ea5d4dfeac81a
assessments:
- assessment_id: activation
  area: graph
  topic: 'Edges0–4: sulfate and ATP enter the APS-forming activity'
  outcome: supported
  summary: Akagi page1199 traces35S-sulfate into an APS-co-migrating nucleotide with
    ATP,Mg and yeast pyrophosphatase at30C. Tables1–2 retain the partially purified
    historical stock context. The routine molybdate/Pi assay and Table7 reverse32P
    incorporation are distinct experiments. No modern product mass spectrum,absolute
    nucleotide specificity or whole-cell ATP yield is claimed.
  target_ids:
  - traitmech:000105
  evidence_ids:
  - source-4
- assessment_id: apr-activity
  area: graph
  topic: 'Edges5–8: AprAB activity and APS-to-sulfite direction'
  outcome: supported
  summary: Ramos purifies ATCC27774 AprAB by following sulfite oxidation and assays
    both reaction directions with ferricyanide or Zn-reduced methyl viologen. The
    represented product assignment follows the activity and reported reversible reaction;
    it is not a new independent sulfite mass spectrum. Artificial-donor assays do
    not establish native Qmo-to-Apr electron delivery.
  target_ids:
  - traitmech:000105
  evidence_ids:
  - source-3
- assessment_id: dsrc-loading
  area: graph
  topic: 'Edges9–13: DsrAB-dependent sulfur loading of DsrC'
  outcome: supported
  summary: Barbosa Methods and Figure4B support sulfite-dependent loading with archaeal
    DsrAB and engineered C77A/C85A His-tagged DsrC at60C,pH7. Terminal Cys103/Cys114
    remain intact. Residual reduced and disulfide species make the substrate a mixed
    preparation; peptide intensities do not quantify their abundance. Dsr-protein
    presence is not sufficient evidence of an organismal sulfate phenotype.
  target_ids:
  - traitmech:000105
  evidence_ids:
  - source-1
- assessment_id: terminal-reduction
  area: graph
  topic: 'Edges14–18: complex-dependent sulfide release and DsrC regeneration'
  outcome: supported
  summary: Menadiol oxidation,omission controls and substrate restarts support DsrMKJOP-dependent
    reduction. MalPEG and peptide alkylation support regenerated DsrC; HPLC identifies
    sulfide. Recovery of40–50%,gas escape and indirect trisulfide quantification limit
    stoichiometry. DsrP was not visible in the preparation,SPR lacked steady state,and
    no ATP synthesis or proton translocation was measured. Proposed residue chemistry
    and energy coupling remain excluded.
  target_ids:
  - traitmech:000105
  evidence_ids:
  - source-1
- assessment_id: dsrab-dsrc-identity
  area: grounding
  topic: 'Edge19 and DsrA/DsrC examples: partner structure and native identities'
  outcome: supported
  summary: Oliveira distinguishes DsrC from a constitutive DsrAB subunit. Current
    reviewed PE1 Hildenborough P45574/P45573 references match complete2V4J polymer
    sequences; modeled ranges are2–437 and3–105. The Cys104–siroheme cross-link is
    not a trisulfide,its oxygen origin is unresolved,and the historical persulfide/disulfide
    proposal is not adopted. No equivalence to the engineered archaeal assay stock
    is inferred.
  target_ids:
  - traitmech:000105
  evidence_ids:
  - source-2
  - source-5
  - source-6
  - source-7
- assessment_id: qmo-interaction
  area: graph
  topic: 'Edge20: QmoA-associated AprAB binding'
  outcome: supported
  summary: Reciprocal co-IP,SPR and cross-linked far-Western in ATCC27774 complement
    Hildenborough tagged-QmoA pull-down. Control retention and negative reverse blots
    constrain interpretation. Native quinol/APS electron-transfer tests were unsuccessful,so
    the graph makes only the supported physical-association claim. Confurcation and
    third donors remain hypotheses.
  target_ids:
  - traitmech:000105
  evidence_ids:
  - source-3
- assessment_id: qmo-phenotype
  area: graph
  topic: 'Edges21–25: conditional qmoA growth effects and sulfate acceptor'
  outcome: supported
  summary: Hildenborough IPAR02 loses lactate/sulfate growth while retaining lactate/sulfite
    growth; sequence-checked tagged-qmoA plasmid complementation in IPAR03 restores
    the sulfate condition. These results support conditional participation without
    universal gene sufficiency,quantitative growth curves or an isolated catalytic
    lesion. Archaeal sulfate/thiosulfate cultures are not used as sole-acceptor evidence.
  target_ids:
  - traitmech:000105
  evidence_ids:
  - source-3
- assessment_id: chemical-and-activity-semantics
  area: grounding
  topic: Distinct chemical reference forms,activities and operational sulfide pool
  outcome: supported
  summary: Native ontology identities distinguish sulfate,sulfite,APS and ATP from
    their reaction roles. GO0004781 and GO0009973 denote activities rather than proteins.
    The aqueous sulfide product pool is deliberately not grounded to bare sulfide(2-),and
    assay metal binding/protonation fractions are not asserted. DsrC output denotes
    regeneration rather than protein synthesis.
  target_ids:
  - traitmech:000105
  evidence_ids:
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
- assessment_id: provenance-products
  area: provenance
  topic: Four primary articles,14 selected objects,32 excerpts and guarded derived
    products
  outcome: supported
  summary: Twelve new and two reused objects have verified originals,immutable records
    and current receipts. DOI normalization is explicit; failed cached-get commands
    do not become successful retrieval claims. Akagi ZIP packaging preserves unchanged
    scans,with OCR separately identified. Failed access and the rejected browser-challenge
    page remain excluded. The final writer,history,regeneration,product equality and
    source-commit QC pass; publication remains pending and review is author self-review.
  target_ids:
  - traitmech:000105
  evidence_ids:
  - source-4
  - source-3
  - source-1
  - source-2
  - source-5
  - source-6
  - source-7
findings: []
actions: []
links:
- research/sulfate-causal-research-2026-12-11.md
- research/sulfate-causal-sources-2026-12-11.json
- history/records/dissimilatory_sulfate_reduction/2026-12-11T190642Z-codex-e76b91.yaml
limitations:
- The graph combines distinct historical bacterial preparations, ATCC27774 purified
  Apr/Qmo, Hildenborough structural/genetic evidence and engineered A.fulgidus catalytic
  assays; no common stock or complete reconstitution is asserted.
- Akagi product identity rests on radiolabel and paper-electrophoretic co-migration;
  routine molybdate/Pi assays are separate. Apr product assignment follows reversible
  enzyme activity and reported reaction chemistry rather than a new independent sulfite
  product mass spectrum.
- DsrC substrate preparations contain mixed redox states. Sulfide recovery of40–50%,
  possible gas loss and indirect trisulfide quantification preclude exact mass balance,
  stoichiometry or physiological kinetic constants.
- Physical Qmo/Apr interaction and conditional qmoA deletion/rescue do not demonstrate
  the full native electron-transfer chain. No quantitative growth curve or universal
  gene sufficiency is claimed.
- Native donors, sulfate transport, alternate Dsr architectures, DsrJOP function,
  detailed residue chemistry, proton pumping and ATP yield remain OPEN rather than
  inferred from artificial-donor assays.
- Barbosa,Oliveira and Ramos figure pixels, supplements and raw datasets remain unassessed.
  Akagi main scans were visually assessed; OCR is only a derivative. Full inaccessible
  Santos,Fritz and Duarte texts are not supporting primary evidence.
- Twelve new and two reused source objects are verified against immutable records
  and current receipts. Deferred publication remains pending, not successful Drive
  sharing; originals stay outside tracked research prose.
- Definition,hierarchy,canonical example,REVIEWED status and two inherited definition-context
  reviews are retained without a new full review. Two unchanged missing-snippet warnings
  remain. Scientific review independence is author self-review.
tags:
- microbiology
- sulfate-reduction
- dsrc
- primary-evidence
```
