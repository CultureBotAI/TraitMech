# Why the plastid stays inside Rapaza when other prey material leaves

- Review: 20261226T075035Z-rapaza-plastid-retention
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T07:43:47Z
- Finished UTC: 2026-12-26T07:50:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

After engulfing Tetraselmis, Rapaza separates the plastid from the material it expels. The time course supports the physical explanation for retention. The membrane model, donor recognition and the proteins responsible for sorting remain unresolved.

## Scope And Provenance

Review the physical explanation for initial selective retention in Rapaza viridis, all four existing excerpts and the identity of the host and donor.

Selection: The archived time course and the authors’ schematic address different stages of uptake and retention in the existing example of a graphless trait.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 93fce2dff7403169295acb66bffb8bcbdc2c6363.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000629 | data/traits/physiology/kleptoplasty.yaml | maintained | kleptoplasty |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000629 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000629 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000629 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000629 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000629 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000629 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000629 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000629 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000629 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000629 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000629 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000629 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000629 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000629 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000629 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000629 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000629 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000629 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000629 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000629 | The dashboard reflects the new curation timestamp and 944 records with graphs. |
| focused tests | passed | True | traitmech:000629 | All 201 focused tests passed, including the original kleptoplasty record writer and physical evidence checks. |
| history recheck | passed | True | traitmech:000629 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000629 | The individual record passed strict validation. |
| candidate | passed | True | traitmech:000629 | The isolated graph passed the connectivity, citation, predicate, grounding, snippet and physical scope checks. The three edge quotations and all four record quotations matched the archived sources. |
| product comparison | passed | True | traitmech:000629 | The record and the generated page agree on the physical driver, the edge and its three evidence items. The record remains a physical example with zero attributed proteins. |
| qc | passed | True | traitmech:000629 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000629 | The 90 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What must the host keep?

identity: supported. Targets: traitmech:000629.

The introduction cited in evidence[0] defines kleptoplasty by the different fates of prey plastids and other algal material. The report in evidence[3] describes a foraminifer with kleptoplasts but no measurable photosynthetic function in that comparison. Requiring photosynthesis would exclude that usage.

### How does a plastid escape expulsion?

graph: supported. Targets: traitmech:000629.

The single edge in rapaza_plastid_separation connects prey_plastid_segregation_inside_phagosome to kleptoplasty_trait. The host takes in the whole alga. As the plastid separates from other components, it stays outside the material expelled by the host. The physical effect is selective retention during that event. The Results on page 2 and Figure 1D–L on page 3 supply the sequence.

### What do the two figures contribute?

evidence: supported. Targets: traitmech:000629.

Figure 1 shows ingestion, expulsion and later subdivision. Panel M also identifies older plastids, so the mere presence of chlorophyll after feeding cannot identify the latest acquisition. The authors describe sorting during the first half hour and assign expulsion to the subsequent imaging interval. Figure 2B interprets where separation occurs. Its proposed membrane transitions have no independent edge. Both figures belong to the same study as evidence[1].

### Which host and prey support the edge?

grounding: supported. Targets: traitmech:000629.

The Methods assign NIES-4477 to Rapaza viridis and NIES-4478 to Tetraselmis sp. The archived taxonomy entry agrees with NCBITaxon:1112050 for the host. The nucleotide records give the same host strain. None of these checks resolves the collection alias discrepancy. The donor comparison also limits generalization beyond this pair.

### Does a photosynthetic phenotype identify the sorting mechanism?

scope: supported. Targets: traitmech:000629.

The study in evidence[2] reports impaired photosynthesis after loss of RvRbcS-like. That comparison does not assign this protein to the initial sorting event. The deposited host products have GenBank identifiers. The archived UniProtKB result lists other proteins. No accession was substituted and no protein node was introduced.

### How widely does the explanation apply?

scope: supported. Targets: traitmech:000629.

The Hauerina study documents long persistence in a foraminifer. The Mesodinium study describes retention of a prey nucleus as well. These examples leave the duration and the fate of other organelles free to differ across organisms. All three existing discussions remain open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| eugleno2023xml | doi:10.1073/pnas.2220100120; https://pmc-oa-opendata.s3.amazonaws.com/PMC10041101.1/PMC10041101.1.xml — Karnkowska et al., scientific abstract, Results on plastid origin, Figure 1D–L and Figure 2B captions, Discussion and strain designations in Methods. | supports | Rapaza separates the plastid from the cytoplasm it expels. Later images show plastid material subdividing. The paper identifies the host as NIES-4477 and the prey as NIES-4478. |
| eugleno2023pdf | doi:10.1073/pnas.2220100120; https://pmc-oa-opendata.s3.amazonaws.com/PMC10041101.1/PMC10041101.1.pdf — Pages 2–4, time course, Figure 1 micrographs and Figure 2 schematic. | supports | Figure 1 shows ingestion, expulsion and subsequent plastid subdivision. The drawing in Figure 2 places the sorting step in the phagosome. The XML and PDF describe the same experiment. |
| definition2018xml | doi:10.1038/s41598-018-28455-1; https://pmc-oa-opendata.s3.amazonaws.com/PMC6031614.1/PMC6031614.1.xml — Introduction, definition of kleptoplasty. | supports | Separating the plastid from other prey components defines the phenomenon. The wording does not require measurable photosynthesis. |
| labradoricamed | doi:10.1111/1462-2920.14433; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A30277305%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Europe PMC abstract for PMID 30277305, physiological comparisons in Nonionellina labradorica. | supports | The authors describe a kleptoplastidic foraminifer without evidence of functioning photosynthetic pathways under the conditions studied. |
| chimera2026xml | doi:10.1038/s41467-026-70516-x; https://pmc-oa-opendata.s3.amazonaws.com/PMC13013580.1/PMC13013580.1.xml — Scientific abstract and Results on the phenotypes in Figure 4. | context_only | The RvRbcS-like comparison supports a contribution to photosynthetic output in Rapaza. The study distinguishes the milder RvRca-like phenotype. These results concern the use of acquired plastids. |
| chimera2026pdf | doi:10.1038/s41467-026-70516-x; https://pmc-oa-opendata.s3.amazonaws.com/PMC13013580.1/PMC13013580.1.pdf — Pages 5–6, protein names and caption for Figure 4. | context_only | The caption separates growth and photosynthetic measurements. This PDF represents the same study as the 2026 article XML. |
| viridis | source:uniprot:taxonomy-1112050-json; https://rest.uniprot.org/taxonomy/1112050.json — Archived UniProt Taxonomy response, taxon ID and scientific name. | supports | The response pairs Rapaza viridis with taxon 1112050. It cannot resolve the collection aliases. |
| rvloci | source:ncbi:nuccore-LC877979-LC877982-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=LC877979,LC877980,LC877981,LC877982&amp;rettype=gb&amp;retmode=text — GenBank LC877979.1 through LC877982.1, strain, taxon cross-reference, protein identifiers and product names. | context_only | The four NIES-4477 records give protein IDs BGG98004.1 through BGG98007.1. They describe small subunit-like and activase-like products. They provide no evidence of a sorting role. |
| rapazakb | source:uniprot:rapaza-viridis-1112050-proteins-json; https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A1112050&amp;format=json&amp;size=500 — Archived UniProtKB result for organism ID 1112050, three protein descriptions. | context_only | The returned proteins are two DNA polymerases and an S-adenosylmethionine synthase. The snapshot provides no matching identifier for the two photosynthesis proteins. |
| rvchoice | doi:10.1111/jeu.70077; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=41846251&amp;retmode=xml — PubMed abstract on prey specificity and the fate of acquired plastids. | context_only | The authors found that ingestion, functional retention and support for growth were restricted to donors in the subgenus Tetraselmis in their comparison. |
| hdretains | doi:10.1016/j.isci.2025.112028; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=40124518&amp;retmode=xml — PubMed abstract on plastid persistence in Hauerina diversa. | context_only | The foraminifer retained plastids for 50 days without heterotrophic feeding. This duration cannot be assigned to Rapaza. |
| mcorganelle | doi:10.1093/ismejo/wrag204; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=42550499&amp;retmode=xml — PubMed abstract on organelle acquisition by Mesodinium chamaeleon. | context_only | The ciliate also retains active prey nuclei. The fate of the prey nucleus in Rapaza cannot be generalized to all organisms that retain plastids. |

## Limits And Additional Notes

- Figure 1 supports separation and selective expulsion. Figure 2 is a model of the process. The individual membranes were not traced, and the supplemental movies were outside this check.
- The graph explains initial sequestration for a single host and prey pair. It does not explain donor recognition, protein import, persistence or photosynthetic output. The collection alias conflict remains open.
- The donor study, both foraminifer comparisons and the ciliate study were assessed through abstracts. The separate definition came from the 2018 introduction. The identity checks relied on archived database responses.
- Eight archived registration receipts reported pending publication. Registration of the other four inputs was not verified here. Only local sources were checked.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T075035Z-rapaza-plastid-retention
kind: record
repository: CultureBotAI/TraitMech
title: Why the plastid stays inside Rapaza when other prey material leaves
started_at: '2026-12-26T07:43:47Z'
finished_at: '2026-12-26T07:50:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the archived article text with the original
    microscopy and schematic and checked the resulting edge against its rendered evidence.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: After engulfing Tetraselmis, Rapaza separates the plastid from the material
  it expels. The time course supports the physical explanation for retention. The
  membrane model, donor recognition and the proteins responsible for sorting remain
  unresolved.
scope:
  description: Review the physical explanation for initial selective retention in
    Rapaza viridis, all four existing excerpts and the identity of the host and donor.
  selection: The archived time course and the authors’ schematic address different
    stages of uptake and retention in the existing example of a graphless trait.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000629
  exclusions:
  - target: Mechanism of donor recognition, long-term maintenance and protein import
    reason: These require separate evidence. Later photosynthetic performance cannot
      identify the initiating event.
  - target: Collection aliases and hierarchy
    reason: The study identifies host and prey by their NIES numbers. The conflicting
      collection entries were outside this assessment.
source:
  git_revision: 93fce2dff7403169295acb66bffb8bcbdc2c6363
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
    sha256: 1266ffe09b230b1b47e691d43d57eea41ec3445fb9341c58813ecb5b736bbc6d
    role: context
  - path: app/dashboard/priority.html
    sha256: 20300baca8af87178d158e8e5f461b86636cde9aec6ccc3dc11abe24a4e23bb4
    role: context
  - path: app/dashboard/priority.json
    sha256: ee08c8b5826af3431beafb4a9471eac764e01f18d7137d62d29a2f94e9515c5a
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
    sha256: 0681aed233321bc8d13ebc53d3a10afd0a9d5c3bb4b181ccadb8aca788854e4f
    role: context
  - path: dashboard/index.html
    sha256: 5f8933b8034495dde296caa0929e07900ea53930d7ff3761e105be03fd25025b
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: 117f62a3300097a6f49a7366d4d929bb0b45366b01a5d78ee861c240e7781d24
    role: context
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 6a4656b459e606af5accc36d52cc9f21f1d8f361a3b5319b9293eb57886c1cd0
    role: target
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
    role: context
  - path: data/traits/physiology/phototrophic.yaml
    sha256: d3d1e0753b809ac806d81a163e38a059a90ca0c05a1cf6ddae1941ed6a36c91a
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
  - path: history/records/kleptoplasty/2026-10-05T225046Z-codex-937be5.yaml
    sha256: 99b4432401a98d988ecdb6689d6576a2d3300b24ef3595979cd456dec7a8f9ec
    role: context
  - path: history/records/kleptoplasty/2026-12-26T074521Z-codex-0218c0.yaml
    sha256: f469deb187272bc1ba498bf419fa22c4d6b6cd6a96c2851dc14ec5d7d009f367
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
    sha256: 314ba5554426b5357e2292c2423016258210b54e9e62ff8fde15c1d9c3c795a0
    role: context
  - path: pages/category/ecology.html
    sha256: 018a07c4ce857f659c15d03c45af90c15f1f3e46fa5889871fa86e3540fdc8c9
    role: context
  - path: pages/category/environment.html
    sha256: 6b30c39ab310d0a00bbe1132d4ef8f7503eab9a752830f515991d37315c8b166
    role: context
  - path: pages/category/genomics.html
    sha256: 6145f2d970b35174edbca334324d8c527c24e7f2d3ace421d8f08e1632d9cf6e
    role: context
  - path: pages/category/metabolism.html
    sha256: c9297ba88a214964e727797f739a90e856bc4b17d38d4b1cbf90b4a4fd8df881
    role: context
  - path: pages/category/morphology.html
    sha256: afe7c5972e8f2b54f515e62aee7d4efda4c1df719a8fc2e87b8f48018f0bc837
    role: context
  - path: pages/category/observation.html
    sha256: a78abecbe9757e9e2f808cd5cec822e7d5fcc03becc933452e66de97aceb1ea9
    role: context
  - path: pages/category/other.html
    sha256: 94143eb92245f8829b3b22ef7f188524dee24b3c6c57a465e903e448c59addfb
    role: context
  - path: pages/category/physiology.html
    sha256: 4613255595c08a690f792d2827c253d8fb99c4e57425d4f6e52beeff5a0fcfdf
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 7b8fa70d960723f10c0dd84c4d4166b53f57c088e95c5421626ec3e9f3408d20
    role: context
  - path: pages/category/upper.html
    sha256: 26a02ef729fa79e902af9e7c25abfde728fb85325dd2abdb21f44f554fb01bc4
    role: context
  - path: pages/data/traits.json
    sha256: 29974f5164b0de95fe04d1c329b9866a73623fa4cf37fde1211718c036c3ced5
    role: context
  - path: pages/graph.html
    sha256: ff6c4e679751f039663e946695fbc7d78b57c91c2367b5f9fc17e011e62c2203
    role: context
  - path: pages/index.html
    sha256: 915a3921ad7e56a4b42b61df0d27ffed4e736edc46c5a507725501102b836ee6
    role: context
  - path: pages/map.html
    sha256: a02b52d14ef2acc9502ffaa2d299a74c77f99e349d05331fbef9adcad15b152d
    role: context
  - path: pages/sequence-map.html
    sha256: 9c22ece23430c121b329f40d7ad7475817ed9fdefcf167c69944c716186f053d
    role: context
  - path: pages/traits/physiology/kleptoplasty.html
    sha256: 322f6923db8b52a1e57f094b67c32d10b782e90f5e0c6f3ce9ad9a111704fbaa
    role: context
  - path: pages/umap.html
    sha256: c78d610ee8a7016dc7e84e44a25675d24c897dd09af279d7b9a27d83eb959c0b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a77e21c105a3fd86ce990ab2bede6a014565eab78bc76400517d95e31af2ae8a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4fdf3e3d4ebf8c35147cefb71a6b099f319724fef5a89bbc07753e4e74d56545
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b523084dff04ba09c0a32614f39ad2a7b1bf0ebb7e4a2888c13065d801635b5a
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3e5d387dd12dfc6a105321a1402e3316b2248ae7b7c9e76b7562e3a016deebcc
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/kleptoplasty-causal-research-2026-12-26.md
    sha256: 155623dd3b8dc8b66f6e7361626e83d2ff0a7747328f134c65e63bea7281e864
    role: context
  - path: research/kleptoplasty-causal-sources-2026-12-26.json
    sha256: 573e1c0a299a6f7866f4bcb8cff4645b0b132d686977017bac32cc644e4dba9c
    role: context
  - path: research/kleptoplasty-mechanism-assessment-2026-12-17.json
    sha256: 91187f5a6a1a80d654b71777d7a06d92849de4eda7183b430a42310a468c465e
    role: context
  - path: research/kleptoplasty-mechanism-assessment-2026-12-17.md
    sha256: b7bf93ddd57e4ad2754e954ec4609d502c20bc0fdf55d1a8b9314647be7829a8
    role: context
  - path: research/kleptoplasty-mechanism-followup-2026-12-18.json
    sha256: 74376f4a8825a570e3e56c0a7bfed0f61493e122cd2c59a7aaded20ec6c45a97
    role: context
  - path: research/kleptoplasty-mechanism-followup-2026-12-18.md
    sha256: 61805bb1f3a66512c10c9c734c5645b5c0ee91ebad525188441facf41173b0af
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_kleptoplasty_trait.py
    sha256: fcfab3e0948fa53f820f8ddfecd020ffb7390c47b7bd368e44e4a25284fe4b5e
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
  - path: tests/test_add_kleptoplasty_trait.py
    sha256: b63835995d8fcca199c6fa42e608f900398637cf539612e8780dd1bd63ab55e0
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
  path: data/traits/physiology/kleptoplasty.yaml
  target_id: traitmech:000629
  label: kleptoplasty
  ownership_note: Separate experimental support for plastid maintenance and photosynthetic
    function from predictions of transit, assembly or long-term integration.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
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
  - traitmech:000629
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
  - traitmech:000629
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 944 records with
    graphs.
  target_ids:
  - traitmech:000629
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 201 focused tests passed, including the original kleptoplasty record
    writer and physical evidence checks.
  target_ids:
  - traitmech:000629
  command: uv run --offline pytest -q --tb=short tests/test_add_kleptoplasty_trait.py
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
  - traitmech:000629
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000629
  command: just validate-strict data/traits/physiology/kleptoplasty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The isolated graph passed the connectivity, citation, predicate, grounding,
    snippet and physical scope checks. The three edge quotations and all four record
    quotations matched the archived sources.
  target_ids:
  - traitmech:000629
  command: .venv/bin/python .temp/causal-20261210/plastid-m5-v1636/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The record and the generated page agree on the physical driver, the edge
    and its three evidence items. The record remains a physical example with zero
    attributed proteins.
  target_ids:
  - traitmech:000629
  command: .venv/bin/python .temp/causal-20261210/plastid-m5-v1636/verify_products.py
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
  - traitmech:000629
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 90 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000629
  command: .venv/bin/python .temp/causal-20261210/plastid-m5-v1636/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: eugleno2023xml
  kind: primary_source
  reference: doi:10.1073/pnas.2220100120
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10041101.1/PMC10041101.1.xml
    — Karnkowska et al., scientific abstract, Results on plastid origin, Figure 1D–L
    and Figure 2B captions, Discussion and strain designations in Methods.
  accessed_at: '2026-12-26T07:45:50Z'
  support: supports
  summary: Rapaza separates the plastid from the cytoplasm it expels. Later images
    show plastid material subdividing. The paper identifies the host as NIES-4477
    and the prey as NIES-4478.
  snapshot_sha256: cd368f04c3b5bc6f76db173b8a5fdba65f945222a09dc223a8cdb8050642da0e
- evidence_id: eugleno2023pdf
  kind: primary_source
  reference: doi:10.1073/pnas.2220100120
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10041101.1/PMC10041101.1.pdf
    — Pages 2–4, time course, Figure 1 micrographs and Figure 2 schematic.
  accessed_at: '2026-12-26T07:45:50Z'
  support: supports
  summary: Figure 1 shows ingestion, expulsion and subsequent plastid subdivision.
    The drawing in Figure 2 places the sorting step in the phagosome. The XML and
    PDF describe the same experiment.
  snapshot_sha256: cfaf01d72619fc17188ed87e28153c03af9a7cb4f638de4b51242efcf7dd1fbb
- evidence_id: definition2018xml
  kind: primary_source
  reference: doi:10.1038/s41598-018-28455-1
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6031614.1/PMC6031614.1.xml
    — Introduction, definition of kleptoplasty.
  accessed_at: '2026-12-26T07:45:50Z'
  support: supports
  summary: Separating the plastid from other prey components defines the phenomenon.
    The wording does not require measurable photosynthesis.
  snapshot_sha256: 19dd2473651d4a8fbe4f090d0948715d71d09a33d15d3fa175687ce2d79d6629
- evidence_id: labradoricamed
  kind: primary_source
  reference: doi:10.1111/1462-2920.14433
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A30277305%20AND%20SRC%3AMED&resultType=core&format=json
    — Europe PMC abstract for PMID 30277305, physiological comparisons in Nonionellina
    labradorica.
  accessed_at: '2026-12-26T07:45:50Z'
  support: supports
  summary: The authors describe a kleptoplastidic foraminifer without evidence of
    functioning photosynthetic pathways under the conditions studied.
  snapshot_sha256: d39a1aff75a3c0e7db755878130b6b8a25808d5c11eead99eb2d45dc4529b2c5
- evidence_id: chimera2026xml
  kind: primary_source
  reference: doi:10.1038/s41467-026-70516-x
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13013580.1/PMC13013580.1.xml
    — Scientific abstract and Results on the phenotypes in Figure 4.
  accessed_at: '2026-12-26T07:45:50Z'
  support: context_only
  summary: The RvRbcS-like comparison supports a contribution to photosynthetic output
    in Rapaza. The study distinguishes the milder RvRca-like phenotype. These results
    concern the use of acquired plastids.
  snapshot_sha256: ece666c98c86cea748e06897982bbb943b2b464077dcbd7b0557735574b894fd
- evidence_id: chimera2026pdf
  kind: primary_source
  reference: doi:10.1038/s41467-026-70516-x
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13013580.1/PMC13013580.1.pdf
    — Pages 5–6, protein names and caption for Figure 4.
  accessed_at: '2026-12-26T07:45:50Z'
  support: context_only
  summary: The caption separates growth and photosynthetic measurements. This PDF
    represents the same study as the 2026 article XML.
  snapshot_sha256: e5043ab468ab2cd16b9087f2a644ab0da607eb059c8f4213161aad82d84f7890
- evidence_id: viridis
  kind: database
  reference: source:uniprot:taxonomy-1112050-json
  locator: https://rest.uniprot.org/taxonomy/1112050.json — Archived UniProt Taxonomy
    response, taxon ID and scientific name.
  accessed_at: '2026-12-26T07:45:50Z'
  support: supports
  summary: The response pairs Rapaza viridis with taxon 1112050. It cannot resolve
    the collection aliases.
  snapshot_sha256: b3abb5109401652df2881c7b2798fafd31157539f9f894b6ac69a4125629a393
- evidence_id: rvloci
  kind: database
  reference: source:ncbi:nuccore-LC877979-LC877982-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=LC877979,LC877980,LC877981,LC877982&rettype=gb&retmode=text
    — GenBank LC877979.1 through LC877982.1, strain, taxon cross-reference, protein
    identifiers and product names.
  accessed_at: '2026-12-26T07:45:50Z'
  support: context_only
  summary: The four NIES-4477 records give protein IDs BGG98004.1 through BGG98007.1.
    They describe small subunit-like and activase-like products. They provide no evidence
    of a sorting role.
  snapshot_sha256: a2cc85d74dc2d1cf408b01aaf095644f2df7944ff4358d08bae59e4f38a71693
- evidence_id: rapazakb
  kind: database
  reference: source:uniprot:rapaza-viridis-1112050-proteins-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A1112050&format=json&size=500
    — Archived UniProtKB result for organism ID 1112050, three protein descriptions.
  accessed_at: '2026-12-26T07:45:50Z'
  support: context_only
  summary: The returned proteins are two DNA polymerases and an S-adenosylmethionine
    synthase. The snapshot provides no matching identifier for the two photosynthesis
    proteins.
  snapshot_sha256: 19b7c92f3ecf3deeec77a23c63cc65f8943f585d4cb157f5fcc453df9b8e2794
- evidence_id: rvchoice
  kind: primary_source
  reference: doi:10.1111/jeu.70077
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=41846251&retmode=xml
    — PubMed abstract on prey specificity and the fate of acquired plastids.
  accessed_at: '2026-12-26T07:45:50Z'
  support: context_only
  summary: The authors found that ingestion, functional retention and support for
    growth were restricted to donors in the subgenus Tetraselmis in their comparison.
  snapshot_sha256: 299328180b6f9ff3d6c041ab63919aded4735cabe4150b5356d6d134c8af64f4
- evidence_id: hdretains
  kind: primary_source
  reference: doi:10.1016/j.isci.2025.112028
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=40124518&retmode=xml
    — PubMed abstract on plastid persistence in Hauerina diversa.
  accessed_at: '2026-12-26T07:45:50Z'
  support: context_only
  summary: The foraminifer retained plastids for 50 days without heterotrophic feeding.
    This duration cannot be assigned to Rapaza.
  snapshot_sha256: edb930857f859a09eea405d5e2ed91aadba7339e0a9c33b418827d6b26cf3ff7
- evidence_id: mcorganelle
  kind: primary_source
  reference: doi:10.1093/ismejo/wrag204
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42550499&retmode=xml
    — PubMed abstract on organelle acquisition by Mesodinium chamaeleon.
  accessed_at: '2026-12-26T07:45:50Z'
  support: context_only
  summary: The ciliate also retains active prey nuclei. The fate of the prey nucleus
    in Rapaza cannot be generalized to all organisms that retain plastids.
  snapshot_sha256: 6db52bf39f603f022255567b56d2a58306d5092d181b2e53b6d1819f5780c36b
assessments:
- assessment_id: identity
  area: identity
  topic: What must the host keep?
  outcome: supported
  summary: The introduction cited in evidence[0] defines kleptoplasty by the different
    fates of prey plastids and other algal material. The report in evidence[3] describes
    a foraminifer with kleptoplasts but no measurable photosynthetic function in that
    comparison. Requiring photosynthesis would exclude that usage.
  target_ids:
  - traitmech:000629
  evidence_ids:
  - definition2018xml
  - labradoricamed
- assessment_id: sorting
  area: graph
  topic: How does a plastid escape expulsion?
  outcome: supported
  summary: The single edge in rapaza_plastid_separation connects prey_plastid_segregation_inside_phagosome
    to kleptoplasty_trait. The host takes in the whole alga. As the plastid separates
    from other components, it stays outside the material expelled by the host. The
    physical effect is selective retention during that event. The Results on page
    2 and Figure 1D–L on page 3 supply the sequence.
  target_ids:
  - traitmech:000629
  evidence_ids:
  - eugleno2023xml
  - eugleno2023pdf
- assessment_id: images
  area: evidence
  topic: What do the two figures contribute?
  outcome: supported
  summary: Figure 1 shows ingestion, expulsion and later subdivision. Panel M also
    identifies older plastids, so the mere presence of chlorophyll after feeding cannot
    identify the latest acquisition. The authors describe sorting during the first
    half hour and assign expulsion to the subsequent imaging interval. Figure 2B interprets
    where separation occurs. Its proposed membrane transitions have no independent
    edge. Both figures belong to the same study as evidence[1].
  target_ids:
  - traitmech:000629
  evidence_ids:
  - eugleno2023pdf
  - eugleno2023xml
- assessment_id: strain
  area: grounding
  topic: Which host and prey support the edge?
  outcome: supported
  summary: The Methods assign NIES-4477 to Rapaza viridis and NIES-4478 to Tetraselmis
    sp. The archived taxonomy entry agrees with NCBITaxon:1112050 for the host. The
    nucleotide records give the same host strain. None of these checks resolves the
    collection alias discrepancy. The donor comparison also limits generalization
    beyond this pair.
  target_ids:
  - traitmech:000629
  evidence_ids:
  - eugleno2023xml
  - viridis
  - rvloci
  - rvchoice
- assessment_id: proteins
  area: scope
  topic: Does a photosynthetic phenotype identify the sorting mechanism?
  outcome: supported
  summary: The study in evidence[2] reports impaired photosynthesis after loss of
    RvRbcS-like. That comparison does not assign this protein to the initial sorting
    event. The deposited host products have GenBank identifiers. The archived UniProtKB
    result lists other proteins. No accession was substituted and no protein node
    was introduced.
  target_ids:
  - traitmech:000629
  evidence_ids:
  - chimera2026xml
  - chimera2026pdf
  - rvloci
  - rapazakb
- assessment_id: limits
  area: scope
  topic: How widely does the explanation apply?
  outcome: supported
  summary: The Hauerina study documents long persistence in a foraminifer. The Mesodinium
    study describes retention of a prey nucleus as well. These examples leave the
    duration and the fate of other organelles free to differ across organisms. All
    three existing discussions remain open.
  target_ids:
  - traitmech:000629
  evidence_ids:
  - hdretains
  - mcorganelle
findings: []
actions: []
links:
- research/kleptoplasty-causal-sources-2026-12-26.json
- research/kleptoplasty-causal-research-2026-12-26.md
- history/records/kleptoplasty/2026-12-26T074521Z-codex-0218c0.yaml
- research/kleptoplasty-mechanism-assessment-2026-12-17.json
- research/kleptoplasty-mechanism-followup-2026-12-18.json
- research/kleptoplasty-mechanism-assessment-2026-12-17.md
- research/kleptoplasty-mechanism-followup-2026-12-18.md
limitations:
- Figure 1 supports separation and selective expulsion. Figure 2 is a model of the
  process. The individual membranes were not traced, and the supplemental movies were
  outside this check.
- The graph explains initial sequestration for a single host and prey pair. It does
  not explain donor recognition, protein import, persistence or photosynthetic output.
  The collection alias conflict remains open.
- The donor study, both foraminifer comparisons and the ciliate study were assessed
  through abstracts. The separate definition came from the 2018 introduction. The
  identity checks relied on archived database responses.
- Eight archived registration receipts reported pending publication. Registration
  of the other four inputs was not verified here. Only local sources were checked.
tags:
- microbiology
- protists
- physical-mechanism
```
