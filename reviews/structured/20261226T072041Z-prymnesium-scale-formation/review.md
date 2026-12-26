# Silica scale formation before secretion in Prymnesium neolepis

- Review: 20261226T072041Z-prymnesium-scale-formation
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T07:13:32Z
- Finished UTC: 2026-12-26T07:20:41Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The TMR5 studies place silica precipitation inside a vesicle and show that mineralized scales can accumulate inside the cell before release. The cited studies leave open the molecular target of germanium and the mechanism that determines scale shape.

## Scope And Provenance

Assess deposition, secretion and strain identity in the TMR5 example. Edge numbers refer to the one-based order in prymnesium_scale_mineralization.

Selection: The previously graphless record had two studies of the same strain with distinct observations of new mineral and scale release. An additional silicon study identifies the same culture collection number.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7647fdf9ad313a8d0c53b1fdb72de3d00ed72bcd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000688 | data/traits/physiology/siliceous_scale_production.yaml | maintained | siliceous scale production |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000688 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000688 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000688 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000688 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000688 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000688 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000688 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000688 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000688 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000688 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000688 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000688 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000688 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000688 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000688 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000688 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000688 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000688 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000688 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000688 | The dashboard reflects the new curation timestamp and 941 records with graphs. |
| focused tests | passed | True | traitmech:000688 | All 210 focused tests passed, including the original siliceous scale record writer and physical evidence checks. |
| history recheck | passed | True | traitmech:000688 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000688 | The individual record passed strict validation. |
| candidate | passed | True | traitmech:000688 | The isolated graph passed the connectivity, citation, predicate, grounding, snippet and physical scope checks. All eight selected quotations matched the inspected text. |
| product comparison | passed | True | traitmech:000688 | The record and the generated page agree on the driver, two edges and their evidence. The record remains a physical example with zero attributed proteins. |
| qc | passed | True | traitmech:000688 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000688 | The 95 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What counts as producing a scale?

identity: supported. Targets: traitmech:000688.

The definition concerns new scales. Durak et al. (2017) observed newly labeled scales inside TMR5 cells that lacked labeled scales outside. They also described a change in orientation after release. Surface cover cannot distinguish formation from secretion, reorientation or loss. The earlier observations in Paulinella and Synura concern new scales in other lineages.

### What forms the mineral part of a scale?

graph: supported. Targets: traitmech:000688.

Edge 1 connects prymnesium_vesicular_silica_precipitation to siliceous_scale_production_trait. The first study reports precipitation in an acidic compartment. In the second, new mineral labels intact intracellular scales even when release is impaired. The text for Figure 3D separates retained scales from those already on the surface. Figure 4B counts both pools. The evidence establishes formation within the cell and leaves the contribution of pH to mineralization unresolved.

### How far does the germanium result reach?

graph: supported. Targets: traitmech:000688.

Edge 2 records the effect reported by Durak et al. (2016) for P. neolepis in the text citing Supplementary Figure 7. The study discusses competitive uptake in diatoms separately. The molecular target in TMR5 remains unknown. Ratcliffe et al. describe loss of surface cover as dissolved silicon falls in RCC3432. Surface counts alone cannot establish the inhibition of new mineral deposition.

### Which cultures supplied the observations and the sequences?

grounding: supported. Targets: traitmech:000688.

The Methods identify TMR5 in both primary studies and give RCC3432 for the physiological culture. The active species entry recognizes the older name Hyalolithus neolepis. The coding sequences KP793098 and KP793099 are from PZ241. The SIT1 and LPCL1 entries are unreviewed. Neither sequence evidence nor recovery of material from a mature scale identifies an essential protein in TMR5.

### How should records for MYN1 be interpreted?

scope: supported. Targets: traitmech:000688.

NIES lists the 2016 microscopy reference with strain 4060 and identifies MYN1 as P. micropora. The 2023 paper pairs those strain names. The thesis summary distinguishes the first visible peripheral deposit from an earlier elemental signal. The later shell study concerns the handling of scales already outside the cell. The current graph stays with TMR5. The scope discussion remains resolved and the molecular question stays open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| pssitxml | doi:10.1038/ncomms10543; https://pmc-oa-opendata.s3.amazonaws.com/PMC4742977.1/PMC4742977.1.xml — Durak et al. (2016), Results on silica precipitation and germanium, Figure 1 caption and Methods on the two strains. | supports | The authors identify an acidic deposition vesicle with a dye that marks nascent silica and report that germanium prevented scale production. TMR5 supplied the physiological observations and PZ241 the transcriptome. Supplementary Figure 7 was outside the review. |
| pscytoxml | doi:10.1038/s41598-017-15562-8; https://pmc-oa-opendata.s3.amazonaws.com/PMC5684398.1/PMC5684398.1.xml — Durak et al. (2017), Methods on strain provenance, Results and captions for Figures 1, 3 and 4, Discussion of cell division. | supports | TMR5 cells retained newly labeled intracellular scales when release was impaired. The combined count includes both intracellular and extracellular scales. A lower rate of formation can coexist with accumulation inside the cell. The authors describe scale inversion after secretion. |
| uptakexml | doi:10.1111/1462-2920.16280; https://pmc-oa-opendata.s3.amazonaws.com/PMC10098502.1/PMC10098502.1.xml — Ratcliffe et al., culture identities and Results on dissolved silicon depletion, cellular silicon and the Figure 5A caption. | context_only | The study identifies P. neolepis RCC3432. The culture continued growing with few or no visible scales after depleting dissolved silicon. Surface coverage and whole-cell silicon content cannot measure the production of individual new scales. |
| pstaxon | source:uniprot:taxonomy-284051-json; https://rest.uniprot.org/taxonomy/284051.json — Active taxon entry, scientific name, parent, rank and other names. | supports | Species 284051 is Prymnesium neolepis. Its names include Hyalolithus neolepis. The strain identifiers come from the primary studies. |
| psids | source:ncbi:nuccore-kp793098-kp793099-kr677451-summary-json; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=nuccore&amp;id=KP793098,KP793099,KR677451&amp;retmode=json — NCBI nucleotide summaries for KP793098, KP793099 and KR677451. | context_only | The SIT1 and LPCL1 coding sequences belong to PZ241. The third entry concerns Calcidiscus leptoporus. |
| psproteins | source:uniprot:284051-silica-scale-proteins-json; https://rest.uniprot.org/uniprotkb/search?query=%28taxonomy_id%3A284051%29&amp;format=json&amp;size=500 — Organism, accession and review status of the three entries, with submitted names for A0A140AY29 and A0A140AY30. | context_only | The unreviewed SIT1 and LPCL1 records identify candidates. A sequence assignment does not establish an effect on precipitation. |
| nomuramed | doi:10.1016/j.protis.2016.05.002; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=27348459&amp;retmode=xml — PubMed abstract, PMID 27348459, and article identifiers. | supports | The authors describe scales forming individually inside vesicles. They detected silicon in vesicles with immature scales. Their suggested role for microtubules remains tentative. |
| nomurapdf | source:tsukuba:35010-a7320-pdf; https://tsukuba.repo.nii.ac.jp/record/35010/files/A7320.pdf — Nomura thesis summary in Japanese, page 1 on MYN1 and peripheral deposition and page 2 on the elemental signal. | context_only | The summary places visible mineral deposition at the periphery after the vesicle takes shape. Silicon was also detected in younger vesicles. The summary has no primary image panels. |
| niesentry | source:nies:4060-entry; https://mcc.nbrp.jp/strainList.do?strainNumber=NIES-4060 — NIES collection entry 4060, current name, alternative strain number and the 2016 publication listing. | context_only | The collection lists MYN1 as Paulinella micropora and associates 4060 with PMID 27348459. |
| taxon | source:ncbi:taxonomy-1928728-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=1928728&amp;retmode=xml — NCBI taxonomy XML, identifier and scientific name. | context_only | Species 1928728 is Paulinella micropora. A species identifier alone cannot resolve historical isolates. |
| mynxml | doi:10.3389/fcell.2023.1232685; https://pmc-oa-opendata.s3.amazonaws.com/PMC10507277.1/PMC10507277.1.xml — Nomura et al. (2023), strain designation in Methods and Discussion of earlier shell observations. | context_only | The authors give NIES-4060 and MYN1 together. The later images concern handling of extracellular scales during shell construction. |
| sandgren1996cross | doi:10.1111/j.0022-3646.1996.00675.x; https://api.crossref.org/works/10.1111/j.0022-3646.1996.00675.x — Publisher abstract on Synura petersenii in the DOI record, silica limitation and recovery. | supports | New scales appeared during recovery before normal surface coverage returned. The culture regime changed along with silica availability. |

## Limits And Additional Notes

- The graph covers deposition inside P. neolepis TMR5. No particular transporter, organic matrix component, pH requirement or mechanism for shaping the scale is established.
- The cited results and figure captions were checked in archived article XML. The figure images, movies and Supplementary Figure 7 were outside the review. Germanium inhibition is reported in the main text. Its magnitude and molecular target remain unresolved.
- The original 2016 Paulinella and 1996 Synura observations were checked at abstract level. The MYN1 thesis summary and collection entry clarify provenance. The full 2016 microscopy methods remain unchecked.
- Ten archived registration receipts record pending publication. Registration of the Nomura and Sandgren abstracts and current publication status remain unverified. The review used only local objects.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T072041Z-prymnesium-scale-formation
kind: record
repository: CultureBotAI/TraitMech
title: Silica scale formation before secretion in Prymnesium neolepis
started_at: '2026-12-26T07:13:32Z'
finished_at: '2026-12-26T07:20:41Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the archived studies, strain identifiers
    and cited observations, then compared the saved graph with its rendered evidence.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The TMR5 studies place silica precipitation inside a vesicle and show that
  mineralized scales can accumulate inside the cell before release. The cited studies
  leave open the molecular target of germanium and the mechanism that determines scale
  shape.
scope:
  description: Assess deposition, secretion and strain identity in the TMR5 example.
    Edge numbers refer to the one-based order in prymnesium_scale_mineralization.
  selection: The previously graphless record had two studies of the same strain with
    distinct observations of new mineral and scale release. An additional silicon
    study identifies the same culture collection number.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000688
  exclusions:
  - target: Conservation across algae and amoebae
    reason: The sources describe distinct organisms and endpoints. No common protein
      mechanism follows from the mineral composition.
  - target: Individual proteins and exact phenotype mappings
    reason: The sequence records from PZ241 cannot establish a causal protein in TMR5.
      The scope of the phenotype and its existing parent are unchanged.
source:
  git_revision: 7647fdf9ad313a8d0c53b1fdb72de3d00ed72bcd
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
    sha256: aaae5776a2d5b2158e8601c22d0d92016277e6c594b7cd31a2302edfa6ecd053
    role: context
  - path: app/dashboard/priority.html
    sha256: b84df45a2aec1cc021fdfe5230beb6da71b16769bef68c43f6de17d30b1bf0e4
    role: context
  - path: app/dashboard/priority.json
    sha256: 6838e6742c208aa82347e1edda53299a33ff778c7f7db3f20f38caa9ddf63a29
    role: context
  - path: app/discussions/data.js
    sha256: 5732eaea5d2fcb507b893a30ac3996271e1e9ed6f0df23088657cb0baac6a912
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
  - path: dashboard/coverage.png
    sha256: 49a2ec49d3ebfdf6f3aa5a1265c82060f7e384376c68b20176436bf3e627f31c
    role: context
  - path: dashboard/index.html
    sha256: 2b49cbb67a47b29ac699ae2fb3ac086c21e634bcfa88a7839e996432be9e1480
    role: context
  - path: data/traits/physiology/biomineralization.yaml
    sha256: 6860ad8d4ea9635bc5fd9d7bcc2090c5903c0a46c2bce0db18fa358dccf4f55d
    role: context
  - path: data/traits/physiology/diatom_perizonium_production.yaml
    sha256: 25b6c9a02d399e1013aec179770deec4b6791a84748c2d40f6f9ce5537c37473
    role: context
  - path: data/traits/physiology/diatom_seta_production.yaml
    sha256: 36aecc4c2cc9a701db2d100dae915afc677eb79c4838c37fdf6871183ae58ec7
    role: context
  - path: data/traits/physiology/siliceous_scale_production.yaml
    sha256: 2444a855a414faa8e7ec90ea9516c3f5a0e0322c7618d6f9b245496f79531a97
    role: target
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
  - path: history/records/siliceous_scale_production/2026-10-10T050443Z-codex-dabe1a.yaml
    sha256: ae66bf6bb32f2d850bf2e60c032313a4d6ee09ff8e8de82d79adff1dea2218d3
    role: context
  - path: history/records/siliceous_scale_production/2026-10-10T080731Z-codex-9d54aa.yaml
    sha256: a766fb059fb0379ebe82c5d752cebd3a12f9f784366b2ca786fa3a192188273d
    role: context
  - path: history/records/siliceous_scale_production/2026-12-26T071604Z-codex-88c9aa.yaml
    sha256: 5c325a0cfaf25ecf3ac8534be98875c7f77389aa28a81b7bf1e1d9066c44c149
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
    sha256: 2c42afec113e88230bd7272497e045e83415711974d290a7252d169f462a9f23
    role: context
  - path: pages/category/ecology.html
    sha256: e3699acc60ff645f4684bd03649e5f208406dd58e5554b40e3680e46df28f019
    role: context
  - path: pages/category/environment.html
    sha256: 13f1cc31f7497fd595812f94f47f645e075e921071fbc488b15f968e2265f4b8
    role: context
  - path: pages/category/genomics.html
    sha256: e83bd980e2239b615efb95cea57da8fb88968f113971f42ea9d9d7eba64bc0b3
    role: context
  - path: pages/category/metabolism.html
    sha256: 22fd3a3754be655434920e4129c4c2fd9cd5dfbe081c5dbcedc5c2a291c0c16f
    role: context
  - path: pages/category/morphology.html
    sha256: c6aaf8e59219650e6c825ed42149be5ac43a123d661df6573b9f5ebc296627a8
    role: context
  - path: pages/category/observation.html
    sha256: 5f07344afab04c58679951ba2df9e25d81a3800d7b0433f7aca4465c0dab6589
    role: context
  - path: pages/category/other.html
    sha256: 4dd20dc68024efd1fdd0c7d21f78ff3f4613e4c50f86fd68369d848db3b47b49
    role: context
  - path: pages/category/physiology.html
    sha256: 2c6684c08e2b0f7316a6447a1a469a5d2f9d98237d519c12cb3dcafd4f54d047
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 2af95e2cc4aa808b20d7ea147d1bfe2c140e0834436f7901c70cc75ea9ba39be
    role: context
  - path: pages/category/upper.html
    sha256: b4f4890504b4803a71d158e6c64b43d9ce4d586c0271e9093b6efe2e07fb610c
    role: context
  - path: pages/data/traits.json
    sha256: 08ca2061204dee5e9d5def756a0e11dd0cc59225f38a5146dc076ad4e3f5e053
    role: context
  - path: pages/graph.html
    sha256: 0411d283ee6791d004d1327a3b1c676004d55eefb78c87186f56a7bd8cf62e2a
    role: context
  - path: pages/index.html
    sha256: 40886c100ee080b37d178635025f2c6bb2b2875a74fcd9c3dc6b30e41e562c71
    role: context
  - path: pages/map.html
    sha256: 7b9d21b971efe56243709911efe75c632a96c3f47918997a8c440bd659454336
    role: context
  - path: pages/sequence-map.html
    sha256: d16561caf19506f4ca9bc7c291bfe4832def45990359b0e3d57a05922d2ed5a7
    role: context
  - path: pages/traits/physiology/siliceous_scale_production.html
    sha256: 81445f68531c34e3e4be4dbd713553e50adbc9669a73d251078d1a5922c15843
    role: context
  - path: pages/umap.html
    sha256: b98700792dc2ea1538af282b3a74e3fdd8a9e3c888b841e039a6104b7d5a2dc5
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 7809f6f76a6d245d86c611b97fc2da4b0f031c9436d2cd8045220f863d3cfbe4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 61a7ed77e17de7bb90697acbb076fe19e8a9892d514b8633d18682ca8429bb94
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 9dfc6c5d5b5c713ed14bcd0bd840dec32d0e584fb07f0bafd4d7d3e44ad8d9c6
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ada24eca3fee27ba8f987adc8246f89de970c5914acea1bb20fdaf1774f16a61
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: c5d57123526a187fe9bb89e0fd73fc40d841ca97dc92bbffab0349c5a988653c
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/siliceous_scale_production-causal-research-2026-12-26.md
    sha256: 9349c51e88d7b68df9126fce4b93575755ad22c4af38b5806370c592fa4ecaf7
    role: context
  - path: research/siliceous_scale_production-causal-sources-2026-12-26.json
    sha256: 1358d954bc1940c06d1d95b477e535a1cad01a6e9db4307b8ac577a90f543b4b
    role: context
  - path: research/siliceous_scale_production-mechanism-assessment-2026-12-17.json
    sha256: 47491a602fe5f612239ca99d549d2e47bdecd4267cb8940226093ac8279e7880
    role: context
  - path: research/siliceous_scale_production-mechanism-assessment-2026-12-17.md
    sha256: d4f5abb52103a32be67f4bfe163c770a9c5a812e6e1f3189ab9524d361a6b8e8
    role: context
  - path: research/siliceous_scale_production-mechanism-followup-2026-12-18.json
    sha256: 62f16c2d76fedfa7408ec1c6c84a003466a6a7e9f5f1a81f7d996fe44fff2ee2
    role: context
  - path: research/siliceous_scale_production-mechanism-followup-2026-12-18.md
    sha256: 8e89d914d67c254ab76e5add890b3029036d4b2bf5f6c37fe02b6efd5ab02308
    role: context
  - path: research/siliceous_scale_production-mechanism-followup-2026-12-19.json
    sha256: e6deec2deff7562952d777e76acb5fd878a4dde6bb01f9f91ae0a84154bdb63e
    role: context
  - path: research/siliceous_scale_production-mechanism-followup-2026-12-19.md
    sha256: c299250812dec2523f7ef6ad027f2b763d0787c1a105c634c3762b4b64b3b336
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_siliceous_scale_production_trait.py
    sha256: 6cf8e95f44bd02bf6b9575096f512cb49b0032279267fd049e985960ff2c3df3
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
  - path: tests/test_add_siliceous_scale_production_trait.py
    sha256: c1ca168ca369853dc84335a92e67ece4f54b47ab0348e2b0eae7c544f8d590b9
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
  path: data/traits/physiology/siliceous_scale_production.yaml
  target_id: traitmech:000688
  label: siliceous scale production
  ownership_note: Check scale production inside a vesicle independently of scale shape,
    matrix composition or placement on the cell.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000688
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
  - traitmech:000688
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
  - traitmech:000688
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 941 records with
    graphs.
  target_ids:
  - traitmech:000688
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 210 focused tests passed, including the original siliceous scale record
    writer and physical evidence checks.
  target_ids:
  - traitmech:000688
  command: uv run --offline pytest -q --tb=short tests/test_add_siliceous_scale_production_trait.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000688
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000688
  command: just validate-strict data/traits/physiology/siliceous_scale_production.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The isolated graph passed the connectivity, citation, predicate, grounding,
    snippet and physical scope checks. All eight selected quotations matched the inspected
    text.
  target_ids:
  - traitmech:000688
  command: .venv/bin/python .temp/causal-20261210/scale-m5-v1630/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The record and the generated page agree on the driver, two edges and their
    evidence. The record remains a physical example with zero attributed proteins.
  target_ids:
  - traitmech:000688
  command: .venv/bin/python .temp/causal-20261210/scale-m5-v1630/verify_products.py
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
  - traitmech:000688
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 95 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000688
  command: .venv/bin/python .temp/causal-20261210/scale-m5-v1630/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: pssitxml
  kind: primary_source
  reference: doi:10.1038/ncomms10543
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4742977.1/PMC4742977.1.xml
    — Durak et al. (2016), Results on silica precipitation and germanium, Figure 1
    caption and Methods on the two strains.
  accessed_at: '2026-12-26T07:16:39Z'
  support: supports
  summary: The authors identify an acidic deposition vesicle with a dye that marks
    nascent silica and report that germanium prevented scale production. TMR5 supplied
    the physiological observations and PZ241 the transcriptome. Supplementary Figure
    7 was outside the review.
  snapshot_sha256: 76f61007848f83104f83c05a12b99c55d11414a452571129bf1343626983481a
- evidence_id: pscytoxml
  kind: primary_source
  reference: doi:10.1038/s41598-017-15562-8
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5684398.1/PMC5684398.1.xml
    — Durak et al. (2017), Methods on strain provenance, Results and captions for
    Figures 1, 3 and 4, Discussion of cell division.
  accessed_at: '2026-12-26T07:16:39Z'
  support: supports
  summary: TMR5 cells retained newly labeled intracellular scales when release was
    impaired. The combined count includes both intracellular and extracellular scales.
    A lower rate of formation can coexist with accumulation inside the cell. The authors
    describe scale inversion after secretion.
  snapshot_sha256: 4c536e46dceb68a87aa88dcc284144e60ce966854c0fbe127221a50560a3cb00
- evidence_id: uptakexml
  kind: primary_source
  reference: doi:10.1111/1462-2920.16280
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10098502.1/PMC10098502.1.xml
    — Ratcliffe et al., culture identities and Results on dissolved silicon depletion,
    cellular silicon and the Figure 5A caption.
  accessed_at: '2026-12-26T07:16:39Z'
  support: context_only
  summary: The study identifies P. neolepis RCC3432. The culture continued growing
    with few or no visible scales after depleting dissolved silicon. Surface coverage
    and whole-cell silicon content cannot measure the production of individual new
    scales.
  snapshot_sha256: 0b6cca49c6c153c1d0313d64dea0c5eb7db562b7b79700033f516c39d78b960c
- evidence_id: pstaxon
  kind: database
  reference: source:uniprot:taxonomy-284051-json
  locator: https://rest.uniprot.org/taxonomy/284051.json — Active taxon entry, scientific
    name, parent, rank and other names.
  accessed_at: '2026-12-26T07:16:39Z'
  support: supports
  summary: Species 284051 is Prymnesium neolepis. Its names include Hyalolithus neolepis.
    The strain identifiers come from the primary studies.
  snapshot_sha256: 1bd77c56adf3a1ab4ee6c7e310800875b6613d745491b4e67e6c6520476ee18d
- evidence_id: psids
  kind: database
  reference: source:ncbi:nuccore-kp793098-kp793099-kr677451-summary-json
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=nuccore&id=KP793098,KP793099,KR677451&retmode=json
    — NCBI nucleotide summaries for KP793098, KP793099 and KR677451.
  accessed_at: '2026-12-26T07:16:39Z'
  support: context_only
  summary: The SIT1 and LPCL1 coding sequences belong to PZ241. The third entry concerns
    Calcidiscus leptoporus.
  snapshot_sha256: 07744f4e83971e7a552ed941db2279e439b27921904c2458f7af3d7ca2f347d7
- evidence_id: psproteins
  kind: database
  reference: source:uniprot:284051-silica-scale-proteins-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28taxonomy_id%3A284051%29&format=json&size=500
    — Organism, accession and review status of the three entries, with submitted names
    for A0A140AY29 and A0A140AY30.
  accessed_at: '2026-12-26T07:16:39Z'
  support: context_only
  summary: The unreviewed SIT1 and LPCL1 records identify candidates. A sequence assignment
    does not establish an effect on precipitation.
  snapshot_sha256: a725a08865569854f69bd8a28864a940ee4c7f631916372b63b01d2498d1d238
- evidence_id: nomuramed
  kind: primary_source
  reference: doi:10.1016/j.protis.2016.05.002
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=27348459&retmode=xml
    — PubMed abstract, PMID 27348459, and article identifiers.
  accessed_at: '2026-12-26T07:16:39Z'
  support: supports
  summary: The authors describe scales forming individually inside vesicles. They
    detected silicon in vesicles with immature scales. Their suggested role for microtubules
    remains tentative.
  snapshot_sha256: 0845209d109f7e29bc3bb780451c93eb4b6dfcd2af05e2cb921075ca1347ccda
- evidence_id: nomurapdf
  kind: primary_source
  reference: source:tsukuba:35010-a7320-pdf
  locator: https://tsukuba.repo.nii.ac.jp/record/35010/files/A7320.pdf — Nomura thesis
    summary in Japanese, page 1 on MYN1 and peripheral deposition and page 2 on the
    elemental signal.
  accessed_at: '2026-12-26T07:16:39Z'
  support: context_only
  summary: The summary places visible mineral deposition at the periphery after the
    vesicle takes shape. Silicon was also detected in younger vesicles. The summary
    has no primary image panels.
  snapshot_sha256: db8ed79ea342abb0a9a5877757f0388d61f7353224eb79ebc1205b8230aedbd2
- evidence_id: niesentry
  kind: database
  reference: source:nies:4060-entry
  locator: https://mcc.nbrp.jp/strainList.do?strainNumber=NIES-4060 — NIES collection
    entry 4060, current name, alternative strain number and the 2016 publication listing.
  accessed_at: '2026-12-26T07:16:39Z'
  support: context_only
  summary: The collection lists MYN1 as Paulinella micropora and associates 4060 with
    PMID 27348459.
  snapshot_sha256: 5554e7440b4a720c5190b03ba901063017ef3c57f775e34f3abd3d5c7af04428
- evidence_id: taxon
  kind: database
  reference: source:ncbi:taxonomy-1928728-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=1928728&retmode=xml
    — NCBI taxonomy XML, identifier and scientific name.
  accessed_at: '2026-12-26T07:16:39Z'
  support: context_only
  summary: Species 1928728 is Paulinella micropora. A species identifier alone cannot
    resolve historical isolates.
  snapshot_sha256: 2f2e7233bdc433783d00cad3282718053aede6475365923951ebb27347860997
- evidence_id: mynxml
  kind: primary_source
  reference: doi:10.3389/fcell.2023.1232685
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10507277.1/PMC10507277.1.xml
    — Nomura et al. (2023), strain designation in Methods and Discussion of earlier
    shell observations.
  accessed_at: '2026-12-26T07:16:39Z'
  support: context_only
  summary: The authors give NIES-4060 and MYN1 together. The later images concern
    handling of extracellular scales during shell construction.
  snapshot_sha256: 7228780838110450c0c7f342123a7430dc9aade8deae06979f4633a82acd80b4
- evidence_id: sandgren1996cross
  kind: primary_source
  reference: doi:10.1111/j.0022-3646.1996.00675.x
  locator: https://api.crossref.org/works/10.1111/j.0022-3646.1996.00675.x — Publisher
    abstract on Synura petersenii in the DOI record, silica limitation and recovery.
  accessed_at: '2026-12-26T07:16:39Z'
  support: supports
  summary: New scales appeared during recovery before normal surface coverage returned.
    The culture regime changed along with silica availability.
  snapshot_sha256: 9827095d35cf34cda5cf7b0346b3e5c3d35cad9219e924e02e30af5c1678eea8
assessments:
- assessment_id: endpoint
  area: identity
  topic: What counts as producing a scale?
  outcome: supported
  summary: The definition concerns new scales. Durak et al. (2017) observed newly
    labeled scales inside TMR5 cells that lacked labeled scales outside. They also
    described a change in orientation after release. Surface cover cannot distinguish
    formation from secretion, reorientation or loss. The earlier observations in Paulinella
    and Synura concern new scales in other lineages.
  target_ids:
  - traitmech:000688
  evidence_ids:
  - pscytoxml
  - nomuramed
  - sandgren1996cross
- assessment_id: mineral
  area: graph
  topic: What forms the mineral part of a scale?
  outcome: supported
  summary: Edge 1 connects prymnesium_vesicular_silica_precipitation to siliceous_scale_production_trait.
    The first study reports precipitation in an acidic compartment. In the second,
    new mineral labels intact intracellular scales even when release is impaired.
    The text for Figure 3D separates retained scales from those already on the surface.
    Figure 4B counts both pools. The evidence establishes formation within the cell
    and leaves the contribution of pH to mineralization unresolved.
  target_ids:
  - traitmech:000688
  evidence_ids:
  - pssitxml
  - pscytoxml
- assessment_id: constraint
  area: graph
  topic: How far does the germanium result reach?
  outcome: supported
  summary: Edge 2 records the effect reported by Durak et al. (2016) for P. neolepis
    in the text citing Supplementary Figure 7. The study discusses competitive uptake
    in diatoms separately. The molecular target in TMR5 remains unknown. Ratcliffe
    et al. describe loss of surface cover as dissolved silicon falls in RCC3432. Surface
    counts alone cannot establish the inhibition of new mineral deposition.
  target_ids:
  - traitmech:000688
  evidence_ids:
  - pssitxml
  - uptakexml
- assessment_id: taxon
  area: grounding
  topic: Which cultures supplied the observations and the sequences?
  outcome: supported
  summary: The Methods identify TMR5 in both primary studies and give RCC3432 for
    the physiological culture. The active species entry recognizes the older name
    Hyalolithus neolepis. The coding sequences KP793098 and KP793099 are from PZ241.
    The SIT1 and LPCL1 entries are unreviewed. Neither sequence evidence nor recovery
    of material from a mature scale identifies an essential protein in TMR5.
  target_ids:
  - traitmech:000688
  evidence_ids:
  - pssitxml
  - pscytoxml
  - pstaxon
  - psids
  - psproteins
- assessment_id: comparison
  area: scope
  topic: How should records for MYN1 be interpreted?
  outcome: supported
  summary: NIES lists the 2016 microscopy reference with strain 4060 and identifies
    MYN1 as P. micropora. The 2023 paper pairs those strain names. The thesis summary
    distinguishes the first visible peripheral deposit from an earlier elemental signal.
    The later shell study concerns the handling of scales already outside the cell.
    The current graph stays with TMR5. The scope discussion remains resolved and the
    molecular question stays open.
  target_ids:
  - traitmech:000688
  evidence_ids:
  - nomuramed
  - nomurapdf
  - mynxml
  - taxon
  - niesentry
findings: []
actions: []
links:
- research/siliceous_scale_production-causal-sources-2026-12-26.json
- research/siliceous_scale_production-causal-research-2026-12-26.md
- history/records/siliceous_scale_production/2026-12-26T071604Z-codex-88c9aa.yaml
- research/siliceous_scale_production-mechanism-assessment-2026-12-17.json
- research/siliceous_scale_production-mechanism-followup-2026-12-18.json
- research/siliceous_scale_production-mechanism-followup-2026-12-19.json
- research/siliceous_scale_production-mechanism-assessment-2026-12-17.md
- research/siliceous_scale_production-mechanism-followup-2026-12-18.md
- research/siliceous_scale_production-mechanism-followup-2026-12-19.md
limitations:
- The graph covers deposition inside P. neolepis TMR5. No particular transporter,
  organic matrix component, pH requirement or mechanism for shaping the scale is established.
- The cited results and figure captions were checked in archived article XML. The
  figure images, movies and Supplementary Figure 7 were outside the review. Germanium
  inhibition is reported in the main text. Its magnitude and molecular target remain
  unresolved.
- The original 2016 Paulinella and 1996 Synura observations were checked at abstract
  level. The MYN1 thesis summary and collection entry clarify provenance. The full
  2016 microscopy methods remain unchecked.
- Ten archived registration receipts record pending publication. Registration of the
  Nomura and Sandgren abstracts and current publication status remain unverified.
  The review used only local objects.
tags:
- microbiology
- haptophytes
- physical-mechanism
```
