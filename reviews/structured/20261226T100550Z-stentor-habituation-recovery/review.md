# Which response recovered in Stentor coeruleus?

- Review: 20261226T100550Z-stentor-habituation-recovery
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T09:57:38Z
- Finished UTC: 2026-12-26T10:05:50Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The alternating stimuli and recovery observations support Stentor coeruleus as a species example of behavioral habituation. A weaker electrical response and the later behavioral decline still lack a demonstrated causal connection.

## Scope And Provenance

Check the Stentor example, distinguish the two behavioral comparisons and review the proposed electrical mechanism.

Selection: An earlier review identified a missing taxon example and an unresolved link between receptor response and behavior. The species record and primary article can resolve the first question.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7a45b8646460a952845a9d373114d80afc97b0c7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000714 | data/traits/physiology/behavioral_habituation.yaml | maintained | behavioral habituation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000714 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000714 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000714 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000714 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000714 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000714 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000714 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000714 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000714 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000714 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000714 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000714 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000714 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000714 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000714 | All 301 focused tests passed, including behavioral habituation, contraction, canonical examples and physical evidence checks. |
| history recheck | passed | True | traitmech:000714 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000714 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000714 | The structural canonical example audit passed with ontology lookups disabled. The species name was checked separately against the archived taxonomy record. |
| candidate | passed | True | traitmech:000714 | The four retained Stentor excerpts and the recovery excerpt matched the local sources. The species name and rank match the ENA taxonomy record. No live taxonomy lookup was made. |
| product comparison | passed | True | traitmech:000714 | The generated page has the example, all seven evidence items and the updated question. The priority score decreased from 58 to 28 after the example was added. The graph reports were unchanged. |
| qc | passed | True | traitmech:000714 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000714 | The 100 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Does the evidence distinguish a declining response from general motor fatigue?

identity: supported. Targets: traitmech:000714.

When Rajan and Marshall alternated stronger and weaker taps, the response to weaker taps declined while the stronger response persisted. The capacity to contract was still present. The control timing differs between the Methods and the Figure 4F caption. No quantitative comparison here assumes identical intervals between weak taps.

### Which response recovered?

evidence: supported. Targets: traitmech:000714.

Figure 4I follows a different group comparison. After the cells had habituated to stronger taps they still received weaker taps. The final stronger stimulus elicited a response that the authors report as fully recovered. Counts in view varied from 37 to 92 across three experiments. These fractions alone cannot resolve the course of recovery for each cell.

### Which observation belongs to the species example?

grounding: supported. Targets: traitmech:000714.

The ENA entry for NCBITaxon:5963 gives the species name used in the 2025 paper. The supplier catalog number in the Methods identifies the material studied. The authors do not tie it to a sequenced strain. The comparison with Stentor stipatus has different cohorts and a changing denominator. It adds no strain identification.

### Does a change in receptor response explain the behavioral decline?

graph: concern. Targets: traitmech:000714.

The two Wood papers describe a correlation during a behavioral series and electrical comparisons of receptor responses. Electrical excitation affected receptor potentials and currents. The separate measurements do not establish that this change mediates the later decline in the probability of contraction. The original figures were unavailable for the present text check.

### Is a specific receptor established?

completeness: concern. Targets: traitmech:000714.

The receptor count in the model is an inferred variable. The later study describes its genetic comparison as exploratory and reports differences in feeding. The new example closes the taxon gap for this behavior. Direct attribution to a specific receptor remains open.

## Findings

### molecular-habituation-gap: The electrical and molecular links to contraction probability remain unresolved

major / open / confirmed; issue key: behavioral-habituation-molecular-attribution-and-original-assets-gap.

A cited example now anchors the behavioral observation in Stentor coeruleus. Evidence for an electrical response and a model of receptor availability still leave the causal link to behavior open. The original Wood figure images remain unverified.

## Recommended Actions And Acceptance Checks

### resolve-habituation-molecular-dependency

Check the original electrical recordings and the molecular evidence for a direct link to the behavioral endpoint.

- Locate and inspect the original figures and controls with their sampling and temperature limits.
- Keep recorded receptor signals, inferred receptor availability and observed contraction probability distinct. Require primary evidence for each proposed causal step and a taxon-matched reference for a molecular attribution.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| rajan2025xml | doi:10.1016/j.cub.2025.05.071; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13499368&amp;retmode=xml — Rajan and Marshall, Results on response recovery, Figure 4F and 4I captions and Methods on the cells and stimulus comparisons. | supports | The authors identify Stentor coeruleus from Ward’s Science. The response to weaker stimuli declined while responses to stronger stimuli persisted in an alternating series. A separate series showed return of the stronger response after intervening weaker stimulation. The model predicts a change in receptor number. The experiment measured contraction. |
| stentortaxon | source:ena:taxonomy:5963:json; https://www.ebi.ac.uk/ena/taxonomy/rest/tax-id/5963 — European Nucleotide Archive taxonomy, scientific name, lineage and rank for taxon 5963. | supports | The species name is Stentor coeruleus. The species identifier cannot authenticate a laboratory strain. |
| wood1988axml | doi:10.1523/JNEUROSCI.08-07-02248.1988; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=6569516&amp;retmode=xml — Wood 1988a, PMC abstract, PMID 3249222. | supports | The abstract relates a fall in contraction probability to a decrease in receptor potential amplitude. It also reports a reduction in receptor current following voltage steps. |
| wood1988bxml | doi:10.1523/JNEUROSCI.08-07-02254.1988; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=6569508&amp;retmode=xml — Wood 1988b, PMC abstract, PMID 3249223. | supports | The paper compares the voltage dependence of receptor currents before and after habituation. Its explanation of the change in receptor potentials depends on the measured current relation. |
| woodprimarytexts | source:researchgate:wood-1988:primary-text:json; https://www.researchgate.net/publication/19907531_Habituation_in_Stentor_Produced_by_mechanoreceptor_channel_modification — Wood 1988a, Results and captions for Figures 1 and 2 and Discussion. Wood 1988b, Discussion on page 2258. Retained text extracts of both articles. | supports | The behavioral series relates response probability to receptor potential amplitude. The separate electrical comparisons examine receptor responses. Their combination leaves open which electrical change mediates the behavioral decline. The second paper gives an interpretation of the current change. The source excerpts contain line markers and soft word breaks. The check removed those markers and normalized whitespace. |
| rajan2026xml | doi:10.1016/j.cub.2026.03.080; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13192338&amp;retmode=xml — Rajan et al., Results paragraph P11 and discussion of experimental limitations in paragraph P96. | context_only | The authors describe differences in behavioral responses. They call their gene comparisons exploratory, report differences in feeding and leave the degree of depletion for future work. The observations do not identify a particular receptor. |
| stipnative | doi:10.1038/s41598-026-40277-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13022238&amp;retmode=xml — Species description of Stentor stipatus, Figure 3 caption and discussion of the two cohorts. | context_only | The study compares anchored cells of two species. Counts in view vary. A comparison between cohorts cannot establish the history of a particular cell. |
| stipphoto | doi:10.1038/s41598-026-40277-0; https://pmc-oa-opendata.s3.amazonaws.com/PMC13022238.1/PMC13022238.1.pdf — Same species description, original PDF, printed page 9, Figure 3 caption in the text layer. | context_only | The caption confirms that counts refer to visible anchored cells. The PDF and XML are two representations of one paper. This check did not remeasure the plot. |

## Limits And Additional Notes

- The species example comes from a particular laboratory culture. The supplier number does not establish the genotype. The alternating trial and the recovery series had different designs. The timing of the weak control differs between caption and Methods.
- The review checked five Stentor excerpts. The slime mould example and the terminology paper retain their previous checks. Original images of the Wood figures remain unverified.
- No graph was added. A change in electrical responsiveness supports a physiological observation. Its causal link to the later behavior and the molecular identity of the receptor remain unresolved.
- All eight source captures were already local. Earlier registration receipts recorded pending publication. The offline catalog queries returned no matching rows. No external action was taken.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T100550Z-stentor-habituation-recovery
kind: record
repository: CultureBotAI/TraitMech
title: Which response recovered in Stentor coeruleus?
started_at: '2026-12-26T09:57:38Z'
finished_at: '2026-12-26T10:05:50Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the species entry, the archived experimental
    Results, Methods and captions, the electrophysiology extracts and the rendered
    record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The alternating stimuli and recovery observations support Stentor coeruleus
  as a species example of behavioral habituation. A weaker electrical response and
  the later behavioral decline still lack a demonstrated causal connection.
scope:
  description: Check the Stentor example, distinguish the two behavioral comparisons
    and review the proposed electrical mechanism.
  selection: An earlier review identified a missing taxon example and an unresolved
    link between receptor response and behavior. The species record and primary article
    can resolve the first question.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000714
  exclusions:
  - target: Physarum and the terminology paper
    reason: The review concerns five Stentor excerpts and leaves the two other retained
      excerpts unchanged.
  - target: Reconstruction of individual response histories
    reason: The reported counts of cells in the field of view vary during the trials.
source:
  git_revision: 7a45b8646460a952845a9d373114d80afc97b0c7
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
  - path: app/dashboard/priority.html
    sha256: 3c487061b1e83fa4563f00b61f3e14473ad1fdaf132a3d65a1b61f9280e5f65a
    role: context
  - path: app/dashboard/priority.json
    sha256: b61d81c8a088470bd97916a3ccbb868868c2e752ea037cfa0b6d65d1bc8f98ab
    role: context
  - path: app/discussions/data.js
    sha256: 40eecfa34fe361861b67cc887b59c989c6c93918736c71a42c0ff1c45cc916eb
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
    sha256: ad5230742b359e8b091e03add9ddab743383fa2d4677bfc3c17ff4818e4b31c9
    role: context
  - path: data/traits/physiology/behavioral_habituation.yaml
    sha256: c9634b4db01a3c09b7425318cd026860899d68e6c87e4593c86676dc7eb15961
    role: target
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: c1c20a84087a4a2a011a538a0ff5ba870d4a1db2915420a0c83e5fc7a6cbe4b8
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: f05e6d39f7a8e7cf0922d0065a9ab82c642ad36f6a8f5bd6608a52da103ad289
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
  - path: history/records/behavioral_habituation/2026-10-13T044851Z-codex-a7c22a.yaml
    sha256: 9fbc5acc85558262c7ffa9aaaf68ea8aba4f2f0808682be080dc8fab1c5cc386
    role: context
  - path: history/records/behavioral_habituation/2026-12-16T005411Z-codex-6c22a0.yaml
    sha256: 4c67b13f585117b427bcc4e5f2223826304e40f80242edb68796badde45f09b4
    role: context
  - path: history/records/behavioral_habituation/2026-12-26T100003Z-codex-b49716.yaml
    sha256: 508d28c9534af27aa2a7e8d0ac37c6c59638e274c974bef3c7f64994d299850a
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
    sha256: 0b733e375da26cce5602a3c29742a0c2a6694c92f62ecf94a3b132ae585d6e82
    role: context
  - path: pages/category/ecology.html
    sha256: 9625805838f52e573538cbd633af6fe066ce853608966fdd3a1979dd28c2c67a
    role: context
  - path: pages/category/environment.html
    sha256: 47a893ab2b16b77532a57ab25d18fa29bb8e7a7b5c463b867a502d2fab9c0285
    role: context
  - path: pages/category/genomics.html
    sha256: ffa8495b4db845d592e24fb4e99f41ad1a3f70d9b87f547d012d0589f27ce59c
    role: context
  - path: pages/category/metabolism.html
    sha256: 090594caf6e9210e10d90b37d6445df5a3a7f53f8556797301eda480d303c4d1
    role: context
  - path: pages/category/morphology.html
    sha256: 6473e4efc364d8306a5f16a610ac00b823f4d079bfbe311a8017a0c3b55d1c6d
    role: context
  - path: pages/category/observation.html
    sha256: b4936267a8bd7cf56cffbb46c29e200d0ae61d520e2fac6682b683f28c54b850
    role: context
  - path: pages/category/other.html
    sha256: b87fa2d88540bced69b6cf58e003eccd2dcf40fcf81319e05e267680d3a26f1d
    role: context
  - path: pages/category/physiology.html
    sha256: 21b7209028876c1be0135a9ecd233f23cc9089bf4a4775536ec156b36142e837
    role: context
  - path: pages/category/quantitative_property.html
    sha256: e8457fba8f3cfd21ba27bd1c9d1c974a91d4326aa3f8554053190be68142c7c4
    role: context
  - path: pages/category/upper.html
    sha256: e8488d4c93b520ba157b006bc303fd9462dc0384d894aa17c693501a4192ee82
    role: context
  - path: pages/data/traits.json
    sha256: 9b1cf376e69937977bf8eac653e9addc097f4604b147695ebfc80a4aeabbbf9c
    role: context
  - path: pages/graph.html
    sha256: 6f38bdb86975c10c8d4077fc7c16bfca4e4b1d53182aa7c0b00dcde08fde4f5f
    role: context
  - path: pages/index.html
    sha256: ef2627ef10f8f2f8b85a05fba1a378a5f147217861dfdc20fe058ba6ffb049bd
    role: context
  - path: pages/map.html
    sha256: 1f2b903fb273a31e7cd8d7dbfa8c9fb2432486680e44e7ce86a454ca76d4817e
    role: context
  - path: pages/sequence-map.html
    sha256: b88d8e121f7d74a44c71eaecf412edc99d89a52d59a39626a16d5a9e31a8701e
    role: context
  - path: pages/traits/physiology/behavioral_habituation.html
    sha256: 9e6b3445651e6e51275e43370fcfd1d8495f4e6b3a3243c921520ca6e265d8f7
    role: context
  - path: pages/umap.html
    sha256: 74af51e7cfab7ae10577ecd2c7f64b5fb49fb382e2d46275c123da562ab68613
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 5648449f485c645402273c631fe9c6dec34959683f7c87c314aa8a4155acc680
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 1736a6b9409702e4cb7dc9a1092481953012de37d9271d620a88aafdfa8a1b16
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0fec60380467fe8e89e2af3b6f755b191be8dce1e30b14b3120462ae08ffb46e
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/behavioral_habituation-causal-research-2026-12-15.md
    sha256: c01ee2fe0c677bb80969e6f8a6dd8db2645937fc5a921e4ab1b2bf3e40bf0e44
    role: context
  - path: research/behavioral_habituation-causal-sources-2026-12-15.json
    sha256: 6ec51a08ed772f2cac1bf478359099091b5eded6123519c1476fbe9eadedb6bf
    role: context
  - path: research/behavioral_habituation-example-research-2026-12-26.md
    sha256: c3719ba8c9d630c1fbfb4cbc91c78dcb2491168e7a02a13b72e5508de0867837
    role: context
  - path: research/behavioral_habituation-example-sources-2026-12-26.json
    sha256: 2d0461b3bfcfe8c65a3bc271d9feda9a69fecafad420bd0de0c5e14e8deedb14
    role: context
  - path: research/behavioral_habituation-mechanism-followup-2026-12-18.json
    sha256: 14b7707fd767c5b265adffbfd1a72f5c262281729b075e92b9882ee298b66e0f
    role: context
  - path: research/behavioral_habituation-mechanism-followup-2026-12-18.md
    sha256: cbb933982e8ea30f3a46d087c5177c23b7f87f82611b4aeedb6c65fae9c5f615
    role: context
  - path: research/behavioral_habituation-mechanism-followup-2026-12-19.json
    sha256: 10092448a50178e9be5f809b41ca86110a6fbc75af268d89eb2f49af3cd0d42d
    role: context
  - path: research/behavioral_habituation-mechanism-followup-2026-12-19.md
    sha256: 24230ba25a4bfbf9426ccfc5ab7baa8417726b28fc5e4d1b7aee6a10b0a50c40
    role: context
  - path: research/cell_body_contraction-causal-sources-2026-12-15.json
    sha256: e375577b7437ab965b53228b590e56a8ab5459accac7d5ec2aa3c4c639bf0581
    role: context
  - path: research/cellular_contraction-causal-research-2026-12-26.md
    sha256: 5b09b8ae16455b3629b5f9f865d4f00eece1d1815d2155e1f4f5a215e08b1875
    role: context
  - path: research/traits/physiology/behavioral_habituation-source-verification.json
    sha256: 5749d4d2e44321b842d568bcfcba14a560881a840e8d88f5fbd2f263d2b438f0
    role: context
  - path: reviews/structured/20261216T014646Z-behavioral-habituation-physiology-and-molecular-gap/review.md
    sha256: a8074b3b707ceac8443e9405c22d248ee98e07440b5ff847f53a20d0cda2f3a5
    role: context
  - path: reviews/structured/20261216T014646Z-behavioral-habituation-physiology-and-molecular-gap/review.yaml
    sha256: 7c827c99e4778b44c6e84ba40a46b620e0584da965fc6ce3000961ed2234718c
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_behavioral_habituation_trait.py
    sha256: d10694ecc93aa91cf26c8e082573e67b28d0d8cb111b0deae762684da8d4b43a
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
  - path: tests/test_add_behavioral_habituation_trait.py
    sha256: 96a88e1b7625fb9de122755692f7990d4d06664d78e8953fab320da3d0259f89
    role: context
  - path: tests/test_add_cell_body_contraction_trait.py
    sha256: 6bc91e9fdb3db3d758ef7095a8e666d78c3d8157a0ba3dadac0cc2ec7539466b
    role: context
  - path: tests/test_add_cellular_contraction_trait.py
    sha256: c1033b542bd17f14ce7663a2af2de674613b7778798c3c9d3699df241e6e949c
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
  path: data/traits/physiology/behavioral_habituation.yaml
  target_id: traitmech:000714
  label: behavioral habituation
  ownership_note: Authorized microbial habituation research. Distinguish direct gene
    perturbations, multi-target pharmacology, response decrement, motor fatigue and
    modeled receptor dynamics.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The default adapter locations require uncached resources. The correspondence
    policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000714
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
  - traitmech:000714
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
  - traitmech:000714
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 301 focused tests passed, including behavioral habituation, contraction,
    canonical examples and physical evidence checks.
  target_ids:
  - traitmech:000714
  command: uv run --offline pytest -q --tb=short tests/test_add_behavioral_habituation_trait.py
    tests/test_add_cell_body_contraction_trait.py tests/test_add_cellular_contraction_trait.py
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
  - traitmech:000714
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000714
  command: just validate-strict data/traits/physiology/behavioral_habituation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    The species name was checked separately against the archived taxonomy record.
  target_ids:
  - traitmech:000714
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The four retained Stentor excerpts and the recovery excerpt matched the
    local sources. The species name and rank match the ENA taxonomy record. No live
    taxonomy lookup was made.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-m5-v1655/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The generated page has the example, all seven evidence items and the updated
    question. The priority score decreased from 58 to 28 after the example was added.
    The graph reports were unchanged.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-m5-v1655/verify_products.py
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
  - traitmech:000714
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 100 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-m5-v1655/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: rajan2025xml
  kind: primary_source
  reference: doi:10.1016/j.cub.2025.05.071
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13499368&retmode=xml
    — Rajan and Marshall, Results on response recovery, Figure 4F and 4I captions
    and Methods on the cells and stimulus comparisons.
  accessed_at: '2026-12-26T10:00:32Z'
  support: supports
  summary: The authors identify Stentor coeruleus from Ward’s Science. The response
    to weaker stimuli declined while responses to stronger stimuli persisted in an
    alternating series. A separate series showed return of the stronger response after
    intervening weaker stimulation. The model predicts a change in receptor number.
    The experiment measured contraction.
  snapshot_sha256: 46e22b6de6f2d04cd4ec4fd9078b1de7a9e45157b5a15ae13c8820519b3cb11b
- evidence_id: stentortaxon
  kind: database
  reference: source:ena:taxonomy:5963:json
  locator: https://www.ebi.ac.uk/ena/taxonomy/rest/tax-id/5963 — European Nucleotide
    Archive taxonomy, scientific name, lineage and rank for taxon 5963.
  accessed_at: '2026-12-26T10:00:32Z'
  support: supports
  summary: The species name is Stentor coeruleus. The species identifier cannot authenticate
    a laboratory strain.
  snapshot_sha256: e66b4bd1362354340ef4683fab0f80bead40dfcfe41f4814c3b7283f96193813
- evidence_id: wood1988axml
  kind: primary_source
  reference: doi:10.1523/JNEUROSCI.08-07-02248.1988
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6569516&retmode=xml
    — Wood 1988a, PMC abstract, PMID 3249222.
  accessed_at: '2026-12-26T10:00:32Z'
  support: supports
  summary: The abstract relates a fall in contraction probability to a decrease in
    receptor potential amplitude. It also reports a reduction in receptor current
    following voltage steps.
  snapshot_sha256: db0894d64f0bd8d3c90bd696190124fc1ae6bd524a0eb94883d6c7c8ad8cdeb9
- evidence_id: wood1988bxml
  kind: primary_source
  reference: doi:10.1523/JNEUROSCI.08-07-02254.1988
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6569508&retmode=xml
    — Wood 1988b, PMC abstract, PMID 3249223.
  accessed_at: '2026-12-26T10:00:32Z'
  support: supports
  summary: The paper compares the voltage dependence of receptor currents before and
    after habituation. Its explanation of the change in receptor potentials depends
    on the measured current relation.
  snapshot_sha256: 396de14a2586ff78b989272f64440c43eec2fb70ef52093232ad50746b66aea4
- evidence_id: woodprimarytexts
  kind: primary_source
  reference: source:researchgate:wood-1988:primary-text:json
  locator: https://www.researchgate.net/publication/19907531_Habituation_in_Stentor_Produced_by_mechanoreceptor_channel_modification
    — Wood 1988a, Results and captions for Figures 1 and 2 and Discussion. Wood 1988b,
    Discussion on page 2258. Retained text extracts of both articles.
  accessed_at: '2026-12-26T10:00:32Z'
  support: supports
  summary: The behavioral series relates response probability to receptor potential
    amplitude. The separate electrical comparisons examine receptor responses. Their
    combination leaves open which electrical change mediates the behavioral decline.
    The second paper gives an interpretation of the current change. The source excerpts
    contain line markers and soft word breaks. The check removed those markers and
    normalized whitespace.
  snapshot_sha256: e3d2bc51051e57a6b9843c10e9a4027105cec56e08a82a826ead2f40837bc111
- evidence_id: rajan2026xml
  kind: primary_source
  reference: doi:10.1016/j.cub.2026.03.080
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13192338&retmode=xml
    — Rajan et al., Results paragraph P11 and discussion of experimental limitations
    in paragraph P96.
  accessed_at: '2026-12-26T10:00:32Z'
  support: context_only
  summary: The authors describe differences in behavioral responses. They call their
    gene comparisons exploratory, report differences in feeding and leave the degree
    of depletion for future work. The observations do not identify a particular receptor.
  snapshot_sha256: 6c4ed35344664a0ce7891db16fc33792a16ea79c2c002336321fe11c6a7a4c60
- evidence_id: stipnative
  kind: primary_source
  reference: doi:10.1038/s41598-026-40277-0
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13022238&retmode=xml
    — Species description of Stentor stipatus, Figure 3 caption and discussion of
    the two cohorts.
  accessed_at: '2026-12-26T10:00:32Z'
  support: context_only
  summary: The study compares anchored cells of two species. Counts in view vary.
    A comparison between cohorts cannot establish the history of a particular cell.
  snapshot_sha256: 0536f97d65efc27683417cb505c9649465141d300f33bbd5f920ef529ff5309f
- evidence_id: stipphoto
  kind: primary_source
  reference: doi:10.1038/s41598-026-40277-0
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13022238.1/PMC13022238.1.pdf
    — Same species description, original PDF, printed page 9, Figure 3 caption in
    the text layer.
  accessed_at: '2026-12-26T10:00:32Z'
  support: context_only
  summary: The caption confirms that counts refer to visible anchored cells. The PDF
    and XML are two representations of one paper. This check did not remeasure the
    plot.
  snapshot_sha256: 5a52c25dde035a0c8ced57927722d2b0f2b69d76e39bebfe920cb49f8319535f
assessments:
- assessment_id: behavior
  area: identity
  topic: Does the evidence distinguish a declining response from general motor fatigue?
  outcome: supported
  summary: When Rajan and Marshall alternated stronger and weaker taps, the response
    to weaker taps declined while the stronger response persisted. The capacity to
    contract was still present. The control timing differs between the Methods and
    the Figure 4F caption. No quantitative comparison here assumes identical intervals
    between weak taps.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - rajan2025xml
- assessment_id: recovery
  area: evidence
  topic: Which response recovered?
  outcome: supported
  summary: Figure 4I follows a different group comparison. After the cells had habituated
    to stronger taps they still received weaker taps. The final stronger stimulus
    elicited a response that the authors report as fully recovered. Counts in view
    varied from 37 to 92 across three experiments. These fractions alone cannot resolve
    the course of recovery for each cell.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - rajan2025xml
- assessment_id: species
  area: grounding
  topic: Which observation belongs to the species example?
  outcome: supported
  summary: The ENA entry for NCBITaxon:5963 gives the species name used in the 2025
    paper. The supplier catalog number in the Methods identifies the material studied.
    The authors do not tie it to a sequenced strain. The comparison with Stentor stipatus
    has different cohorts and a changing denominator. It adds no strain identification.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - stentortaxon
  - rajan2025xml
  - stipnative
  - stipphoto
- assessment_id: electrical
  area: graph
  topic: Does a change in receptor response explain the behavioral decline?
  outcome: concern
  summary: The two Wood papers describe a correlation during a behavioral series and
    electrical comparisons of receptor responses. Electrical excitation affected receptor
    potentials and currents. The separate measurements do not establish that this
    change mediates the later decline in the probability of contraction. The original
    figures were unavailable for the present text check.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - wood1988axml
  - wood1988bxml
  - woodprimarytexts
- assessment_id: molecular
  area: completeness
  topic: Is a specific receptor established?
  outcome: concern
  summary: The receptor count in the model is an inferred variable. The later study
    describes its genetic comparison as exploratory and reports differences in feeding.
    The new example closes the taxon gap for this behavior. Direct attribution to
    a specific receptor remains open.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - rajan2025xml
  - rajan2026xml
  - woodprimarytexts
findings:
- finding_id: molecular-habituation-gap
  issue_key: behavioral-habituation-molecular-attribution-and-original-assets-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The electrical and molecular links to contraction probability remain unresolved
  description: A cited example now anchors the behavioral observation in Stentor coeruleus.
    Evidence for an electrical response and a model of receptor availability still
    leave the causal link to behavior open. The original Wood figure images remain
    unverified.
  target_ids:
  - traitmech:000714
  field_paths:
  - causal_graphs
  - discussions#habituation-evidence-and-mechanism-limits
  evidence_ids:
  - wood1988axml
  - wood1988bxml
  - woodprimarytexts
  - rajan2025xml
  - rajan2026xml
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/behavioral_habituation.yaml
    role: authoritative trait record
actions:
- action_id: resolve-habituation-molecular-dependency
  description: Check the original electrical recordings and the molecular evidence
    for a direct link to the behavioral endpoint.
  finding_ids:
  - molecular-habituation-gap
  target_ids:
  - traitmech:000714
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/behavioral_habituation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Locate and inspect the original figures and controls with their sampling and temperature
    limits.
  - Keep recorded receptor signals, inferred receptor availability and observed contraction
    probability distinct. Require primary evidence for each proposed causal step and
    a taxon-matched reference for a molecular attribution.
links:
- research/behavioral_habituation-example-sources-2026-12-26.json
- research/behavioral_habituation-example-research-2026-12-26.md
- history/records/behavioral_habituation/2026-12-26T100003Z-codex-b49716.yaml
- reviews/structured/20261216T014646Z-behavioral-habituation-physiology-and-molecular-gap/review.yaml
- research/behavioral_habituation-causal-sources-2026-12-15.json
- research/behavioral_habituation-mechanism-followup-2026-12-19.json
- research/cell_body_contraction-causal-sources-2026-12-15.json
- research/behavioral_habituation-causal-research-2026-12-15.md
- research/behavioral_habituation-mechanism-followup-2026-12-19.md
limitations:
- The species example comes from a particular laboratory culture. The supplier number
  does not establish the genotype. The alternating trial and the recovery series had
  different designs. The timing of the weak control differs between caption and Methods.
- The review checked five Stentor excerpts. The slime mould example and the terminology
  paper retain their previous checks. Original images of the Wood figures remain unverified.
- No graph was added. A change in electrical responsiveness supports a physiological
  observation. Its causal link to the later behavior and the molecular identity of
  the receptor remain unresolved.
- All eight source captures were already local. Earlier registration receipts recorded
  pending publication. The offline catalog queries returned no matching rows. No external
  action was taken.
tags:
- microbiology
- ciliates
- habituation
```
