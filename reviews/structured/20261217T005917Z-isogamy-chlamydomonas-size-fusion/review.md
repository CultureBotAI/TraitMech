# How gamete size and fusion contribute to isogamy in Chlamydomonas

- Review: 20261217T005917Z-isogamy-chlamydomonas-size-fusion
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T08:24:31Z
- Finished UTC: 2026-12-17T00:59:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

In Chlamydomonas reinhardtii, MAT3 contributes to cell size through control of division. The association between that process and similarity across mating types is inferred from a perturbation on one side. HAP2 acts at a separate step in fusion.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 27bfe814c4223fb6606c10751ddb0a562a70d720.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000619 | data/traits/physiology/isogamy.yaml | maintained | isogamy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000619 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000619 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000619 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000619 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000619 | The source check verified 23 retained files and 15 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000619 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000619 | The live reference check passed for UniProtKB:A4GRC6. |
| live-abstract-attempt-1 | failed | False | traitmech:000619 | 9 absent from abstracts, 4 verified in abstracts, 2 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | passed | False | traitmech:000619 | 9 absent from abstracts, 6 verified in abstracts. The first lookup failed for the HAP2 localization paper. The retry resolved every DOI. The full texts, page images and indexed abstracts were checked separately, with one retained PDF text extraction for the MAT3 volume comparison. |

## Scientific And Domain Assessments

### Size and mating type

identity: supported. Targets: traitmech:000619.

The species is described as isogamous despite asymmetric placement of the mating apparatus. The supplemental data quantify position. They cannot give the sizes of partners at fusion.

### Gamete size after altered division

graph: supported. Targets: traitmech:000619.

MAT3 affects the number of divisions. The gamete volume comparison and rescue support a role in setting size in the plus background. Extension to size similarity across mating types is an inference.

### Strain labels and group sizes

evidence: supported. Targets: traitmech:000619.

The paper reports a smaller mutant plus group and apparently preserved mating. Its legend and text disagree on a control number. The methods, strain table and stock catalogue favor CC-621 for the minus control.

### Membrane merger after attachment

graph: supported. Targets: traitmech:000619.

The altered HAP2 forms distinguish localization, pairing and completed fusion. The observations support a role on the minus side of membrane merger without assigning control of partner size to HAP2.

### Protein identity and limits

grounding: supported. Targets: traitmech:000619.

The reviewed HAP2 entry is tied to the algal species. The MAT3 sequence agrees with the deposited translation, but the unreviewed entry lacks a linked proteome or experimental structure. The graph retains the protein family at that node.

### Source coverage and record history

provenance: supported. Targets: traitmech:000619.

All 15 excerpt occurrences matched the retained sources. The manifest covers 23 files, with 19 awaiting receipt verification, 4 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s42003-022-04275-y; https://pmc-oa-opendata.s3.amazonaws.com/PMC9726906.1/PMC9726906.1.xml — Introduction and Figures 2–3 | supports | Size similarity defines the comparison. CC-3712 forms a tubule yet fails fusion and lacks FUS1. Tubule outgrowth and the position inferred from cytoskeletal markers do not measure gamete size. |
| source-2 | doi:10.1038/s42003-022-04275-y; https://pmc-oa-opendata.s3.amazonaws.com/PMC9726906.1/PMC9726906.1.pdf — Figures 2 and 3, Table 1 | context_only | The electron micrographs and fluorescence images show the tubule in relation to the flagellar roots in CC-125 and CC-3712. The measures tabulated in micrometres are root lengths. They do not quantify cell diameters. |
| source-3 | source:pmc:PMC9726906-42003_2022_4275_MOESM4_ESM-xlsx; https://pmc-oa-opendata.s3.amazonaws.com/PMC9726906.1/42003_2022_4275_MOESM4_ESM.xlsx — Fig 3b-c, C4:I16 and C20:I38 | context_only | Averaging percentages across five and eight independent observations reproduces the reported 77.4% and 68.5% for the 1s–2d position and 17.9% and 28.6% for 1s. Pooling individual cells changes these percentages. |
| source-4 | source:pmc:PMC9726906-42003_2022_4275_MOESM2_ESM-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC9726906.1/42003_2022_4275_MOESM2_ESM.pdf — Supplementary Figure 1 | context_only | The CC-3712 pair of lanes lacks the prominent signals seen for MID in CC-124 and FUS1 in CC-125. Both signals are visible for CC-3947. These comparisons qualify the interpretation of the failure of CC-3712 gametes to fuse. |
| source-5 | source:pmc:PMC9726906-42003_2022_4275_MOESM1_ESM-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC9726906.1/42003_2022_4275_MOESM1_ESM.pdf — Page 22, author response | context_only | The response explains the removal of the discussion and a figure about the evolution of anisogamy and oogamy to focus the manuscript on the role of MID in mating-structure position. |
| source-6 | doi:10.1111/evo.13427; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, sampling and selection | supports | This study covers ten lines of Chlamydomonas reinhardtii. It compares gametes with vegetative cells and reports correlated size responses when selecting for speed. |
| source-7 | doi:10.1101/gad.892101; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Primary abstract | supports | The authors identify a retinoblastoma homolog. Both the size threshold for commitment and the number of divisions differ in mutants, which still differentiate. |
| source-8 | DOI:10.1101/gad.892101; https://genesdev.cshlp.org/content/15/13/1652.full.pdf — Results and Figure 1 text, lines 32–56 | supports | The stable deletion phenotype was rescued. Recovery of the transcript accompanied a wild-type size profile. |
| source-9 | source:uniprot:mat3-3055-search-json; https://rest.uniprot.org/uniprotkb/search — Reference linked to the study | context_only | Q94FG7 alone cites PMID 11445540. It links to genomic DNA AF375824 and translation AAK68064.1. |
| source-10 | source:uniprot:Q94FG7-json; https://rest.uniprot.org/uniprotkb/Q94FG7.json — Entry version 92 | context_only | Mat3p is a 1,209-residue product of the deposited genomic sequence AF375824 from the Chlamydomonas retinoblastoma study. Sequence version 1 links to AAK68064.1. |
| source-11 | source:ena:AF375824-embl; https://www.ebi.ac.uk/ena/browser/api/embl/AF375824 — CDS and references | context_only | The genomic record links Mat3p to the 2001 article and taxon 3055. AAK68064.1 and Q94FG7 are identical across their full length. |
| source-12 | doi:10.1091/mbc.6.12.1807; https://pmc.ncbi.nlm.nih.gov/articles/PMC301334/ — Abstract | context_only | The plus-linked mutation affected cell size and organelle DNA content. The authors suggest size control as the primary defect. |
| source-13 | doi:10.1091/mbc.6.12.1807; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract | context_only | The authors describe smaller cells and suggest disrupted cell-size control underlies a second phenotype affecting organelle inheritance. |
| source-14 | source:pmc:PMC301334-mbc00081-p1808-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7078/301334/ba58f1280b6c/mbc00081-0200.png — Materials and Methods, Strains and Culture Conditions | context_only | The authors identify CC-620 as the wild-type plus strain and list CC-124 and CC-621 as the wild-type minus strains. They also specify separate plus mutant accessions. |
| source-15 | source:pmc:PMC301334-mbc00081-p1809-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7078/301334/750c941159b1/mbc00081-0201.png — Results, first subsection, both columns | supports | In the narrative the authors call the minus control CC-621. Mean gamete lengths are 6.6 micrometres for wild-type minus cells and 2.8 for small mat3 plus cells. Mating ability appeared intact. The plus-linked size phenotype could be suppressed. |
| source-16 | source:pmc:PMC301334-mbc00081-p1810-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7078/301334/6e614eec9d68/mbc00081-0202.png — Figure 1 and caption | context_only | Panel C compares 100 unsuppressed mutant plus gametes with 100 wild-type minus gametes. The thick line is concentrated near the smaller mean of 2.8 micrometres. The thin line is near 6.6 micrometres. Panel D concerns flagellar lengths. The caption identifies the minus wild type as CC-620. |
| source-17 | source:pmc:PMC301334-mbc00081-p1811-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7078/301334/1b32c925cd39/mbc00081-0203.png — Tables 1 and 2 | context_only | The last Table 1 cross identifies CC-621 as partner of mat3-2 plus. Twenty-eight small plus and twenty-nine large minus progeny were scored in that row. Other rows show both large and small plus progeny from suppressed parents. Table 2 concerns transmission of organelle markers. |
| source-18 | source:chlamycollection:CC-620-CC-621-catalog-p7-html; https://www.chlamycollection.org/products/strains/page/7/ — Strain descriptions | context_only | The catalogue calls CC-620 plus and CC-621 minus and describes them as subclones of Smith 137c selected for mating efficiency. |
| source-19 | source:uniprot:A4GRC6-json; https://rest.uniprot.org/uniprotkb/A4GRC6.json — Sequence and taxonomy | context_only | The reviewed entry describes the 1139-residue precursor at entry version 53, sequence version 2. The species agrees with the checked taxon 3055. |
| source-20 | doi:10.1242/dev.118844; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, cellular localization | supports | The authors distinguish surface expression from localization at the fusion site. A form that remained on the cell surface but failed to reach that patch failed to restore fusion. |
| source-21 | doi:10.7554/elife.39772; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6170185/fullTextXML — Results and Figure 7A–H | supports | HAP2 localizes to the minus mating structure. Adhesion and activation preceded fusion. The authors distinguished defects in pairing from later loss of fusion. |
| source-22 | doi:10.7554/elife.39772; https://pmc-oa-opendata.s3.amazonaws.com/PMC6170185.1/PMC6170185.1.pdf — Pages 12 and 13, Figure 7A–D | context_only | The panel labels distinguish the tagged wild type from the three altered forms. Staining at the minus mating structure persists. Panel D is a schematic of fertilization. |
| source-23 | source:uniprot:taxonomy:3055:json; https://rest.uniprot.org/taxonomy/3055.json — UniProt taxonomy3055 and second candidate query | context_only | The native taxonomy record is active at species rank for Chlamydomonas reinhardtii and lists Chlamydomonas smithii as a synonym. It lists several laboratory strains separately, including 137c/CC-125 and CC-620/621. This does not establish identity among experimental stocks. The second all-annotation query returns zero results and spelling suggestions for other names. Those suggestions are not accepted as FAP16/TRP15 replacements. A further bounded full-locus/alias query remains separate work. |

## Limits And Additional Notes

- The size measurements compare groups. They do not resolve the two partners in individual wild-type fusions.
- The 1995 figure legend disagrees with the stock table and methods about the minus strain.
- The MAT3 volume comparison was rechecked in a text extraction from the published PDF. There is no native PDF copy of that article in this assessment.
- The MAT3 translation agrees with a database entry that lacks a linked proteome or experimental structure. The reviewed protein example supports HAP2 function only.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T005917Z-isogamy-chlamydomonas-size-fusion
kind: record
repository: culturebotai/TraitMech
title: How gamete size and fusion contribute to isogamy in Chlamydomonas
started_at: '2026-12-16T08:24:31Z'
finished_at: '2026-12-17T00:59:17Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: In Chlamydomonas reinhardtii, MAT3 contributes to cell size through control
  of division. The association between that process and similarity across mating types
  is inferred from a perturbation on one side. HAP2 acts at a separate step in fusion.
source:
  git_revision: 27bfe814c4223fb6606c10751ddb0a562a70d720
  state: git_commit
  inputs:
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
    sha256: 1181020d333b15463dc69dc742ee577cfd11c1812d2f369b0ff8f1af143612fe
    role: context
  - path: app/dashboard/priority.json
    sha256: 8f2627b44ed408e0d58bedf180a90c2fa2353869afd3474ba14bb7eb8441927b
    role: context
  - path: app/discussions/data.js
    sha256: d9cd8c894536d056239caa2d3cd26ea016edc96be904bbd934ec0e3f42c03922
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/morphology/cyanobacterial_multiseriate_trichome_formation.yaml
    sha256: e48c91aaa44eaa6dd60e0a27d3bb1c22d5cd23e27a4010ab2498be7745022b92
    role: context
  - path: data/traits/other/circular_colony.yaml
    sha256: 55aebc8512d2e0d7add9a2a3a2183176a81a7201ca30a622a715226046c2a789
    role: context
  - path: data/traits/other/colony_morphology.yaml
    sha256: 02a131c2b229cbba250a297e6a41d31c37445b9ec45b8632464be5240f585316
    role: context
  - path: data/traits/other/colony_shape.yaml
    sha256: 4c3c728b95faaf4be5a3d5f2fb98a5da50a3d366aa83850dfe4c70f4552b6fb5
    role: context
  - path: data/traits/other/epibiont_phenotype.yaml
    sha256: 4ce8136c4a7e707e2883daf1d3d1dd38008d1bc03a3985b5cb572380f1d7773e
    role: context
  - path: data/traits/other/fried_egg_shaped_colony.yaml
    sha256: f8dc584c554b92e35593935d154943d73d8396ad9be0f1806f4614e17eb5652f
    role: context
  - path: data/traits/other/irregular_colony.yaml
    sha256: be82c79f16886379fb7f0642935dfeb9a482803ae477f25ff003a868fe2879ac
    role: context
  - path: data/traits/other/punctiform_colony.yaml
    sha256: 004a70bf223a6e188097e0d9fc46d81ee94cb6fa6c981ae0c7859d8587b30bbc
    role: context
  - path: data/traits/other/rhizoid_colony.yaml
    sha256: b8501e1c7eededbfe50a03f6cb11e81db1872431bf66cd64566ed6cb83f9934d
    role: context
  - path: data/traits/physiology/cue_triggered_environmental_anticipation.yaml
    sha256: 4ea08c03cb6404a831f8990068ed3377fc08501dd1dbdb6cb52f42028962d9f8
    role: context
  - path: data/traits/physiology/extracellular_trail_based_spatial_memory.yaml
    sha256: f482b18fe3e1514b38f96f743cc7d06bd8c1f4ac13b98d3d1809896eec25a9b8
    role: context
  - path: data/traits/physiology/isogamy.yaml
    sha256: b3ceea7ae0ca74edb7155f3f85a475f04f22fe2093e49ee914dc998951c6ee0e
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/records/circular_colony/2026-09-11T115241Z-codex-af631d.yaml
    sha256: 9fe0dd5166247408a5292fa714abc39ef664487553f8dd15badc918f6a5b2f4d
    role: context
  - path: history/records/colony_shape/2026-09-11T113523Z-codex-521b15.yaml
    sha256: 372ca151a5932b9503364e308000a2bd0423dc0df03b0b26330eb59df74bbcb2
    role: context
  - path: history/records/cue_triggered_environmental_anticipation/2026-10-12T050936Z-codex-b6287b.yaml
    sha256: ab816444e06df679ba1a5a97596f4c8917850a6338ba281bad62d8bb07bf3736
    role: context
  - path: history/records/cyanobacterial_multiseriate_trichome_formation/2026-10-08T074944Z-codex-9157dc.yaml
    sha256: 6d3782503af335e5d04784595c666584919c68134b9d74361d1d94208fbb50a9
    role: context
  - path: history/records/epibiont_phenotype/2026-09-11T092043Z-codex-13273f.yaml
    sha256: 017bbd44bb8a76a3466dcea7caaaa9b3f4029e8aad1574f978bd14d73450af33
    role: context
  - path: history/records/extracellular_trail_based_spatial_memory/2026-10-13T064512Z-codex-64c936.yaml
    sha256: 48a433d49659a32e3bfc02672a050d6ade947d8d24b8e2b8d55fc17d3125b476
    role: context
  - path: history/records/irregular_colony/2026-09-11T121238Z-codex-2b674d.yaml
    sha256: 71fc8d26713bc5d6e6b5a4f4934f6f0ff6711e1d56df3a0573c01386f9863d93
    role: context
  - path: history/records/isogamy/2026-10-05T115429Z-codex-1e0bc7.yaml
    sha256: 84bb3e78c5dae18f16f90d45bdfa6f66b584897487af8e97275c502383964a5c
    role: context
  - path: history/records/isogamy/2026-12-16T235622Z-codex-466c79.yaml
    sha256: 4fffac30eb5755985914bba0ab8165625cb96e5a367991d55debbc5dc6bc41b8
    role: context
  - path: history/records/punctiform_colony/2026-09-11T131939Z-codex-04a7a3.yaml
    sha256: a03a313b0dd091055cc8e87d28345b9632aa113ccc6570ed72098feefda0c71d
    role: context
  - path: history/records/rhizoid_colony/2026-09-11T124801Z-codex-6fa972.yaml
    sha256: e729c6f13e4fb5cfed534e6b47f393f2c0b9fde219a62cc267594bbefff2fe05
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 2bac05f517fa9a8387309d91e823f6ba2d280b0afa1c424b6e3dccba6dd557a5
    role: context
  - path: pages/category/physiology.html
    sha256: 3aab6b7d5f81a6ec8efa17a49b43afc787240f886426a5381e3f9c7089abf822
    role: context
  - path: pages/data/traits.json
    sha256: 30f4977afcff13c8ef82f9686030b3864b69e0bb2f1083e556422b1b10d8e14c
    role: context
  - path: pages/traits/physiology/isogamy.html
    sha256: 7fe52d4c8c33dd453dc782f10c3da0c4b510825343a1b0f5cb8249fa32b36a68
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 08c94cde6f1b17d43d8775791f56a1a37cdb05a42fb28feaddf9e286db639ecc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9ebd7f002e9d954fc465f64192a69b2ef90a46726046ce640a3555043949276f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0589fd284b4dc60edc3c5873ce618420ee8f9d56bd80e5611bc296e550921705
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a3e696f4155a4779deb79b390ec4b64554229d4b7692771f3e17dcdf32cf8fdc
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: e2581d27536e0630e8cd91273fe7f7ba53999fb6cea52f76000384c22f212fa9
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 6f4dec928f80d18c256f02c365f832eda38a38642c69258321820fdb102a6529
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f01475804fe8d10545d0400d4aab3e5037def0cfe424b85a55fc6d38dfaf7dc3
    role: context
  - path: research/colony_morphology-causal-sources-2026-12-13.json
    sha256: 4979ba766909cb007f1ce89a8cb150d245f1f8a6cbf6dca0dfb86ac72e43b984
    role: context
  - path: research/filamentous_colony-causal-sources-2026-12-13.json
    sha256: d14f599e796748ade4ec01f7a042f75af153e81223ecfac95bc40e7ef8588e1e
    role: context
  - path: research/isogamy-causal-research-2026-12-16.md
    sha256: 4c252c9fe82d94b411bdd6ce7c7f47795da1cf893b4f116233c93fd6acca21b3
    role: context
  - path: research/isogamy-causal-sources-2026-12-16.json
    sha256: 4e46029d0bcbeea1a60368c5813c57616af7759e74ddf9354610eeb878387670
    role: context
  - path: research/sliding-causal-curation-2026-12-10.md
    sha256: 2a61f7aabf3642cb7c46cc9a777aa300fb803f75f2b966bd0bd3d97b618dfed6
    role: context
  - path: research/traits/morphology/triangular_shaped-deep-research-falcon.md
    sha256: dd9e0ef761ae22fb562e5fcfbd58f3e386c6d722ef98be4a40eaf0939f8787a6
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/extracellular_trail_based_spatial_memory-source-verification.json
    sha256: 65b79ec4590e6c80749c703e392d6da9db26ff5068a07cffe43b13ab7e5f404e
    role: context
  - path: reviews/structured/20261012T053931Z-environmental-anticipation/review.yaml
    sha256: 1b79a3e66623b8abeff87fd78ad6bb0fa6a3d8a726b5bd662b75855caaf5bd2a
    role: context
  - path: reviews/structured/20261013T070924Z-extracellular-trail-memory/review.yaml
    sha256: 8f65b752bfe6362d89eb57453421bfec6f9888f73d0dff620df3f39e465b8fdc
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: reviews/structured/20261216T031247Z-colony-shape-evidence-boundaries/review.yaml
    sha256: 3a1d3ec739eda3f577f02ef8828fd3f00c3e007794784fa9b29a25ded762b3a0
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_environmental_anticipation_trait.py
    sha256: 4b3f4a40302d2d534af9b5e4df429001387a4d2dd94a08fa122db31834f88d1d
    role: context
  - path: scripts/add_extracellular_trail_memory_trait.py
    sha256: 58e03fc80e042b3ecababe7475503dd09bec64095fdfc9c82d977fb8ed266098
    role: context
  - path: scripts/add_isogamy_trait.py
    sha256: d83634b5ddf44f53f606e43a3ef47b169bb79d109d9edfe529ad53a02dda7b67
    role: context
  - path: scripts/add_multiseriate_growth_trait.py
    sha256: 8a6eeb8718034328fb5ee2b6a7fca9029de783038e3974edd28ba69d4cc4d606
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
  - path: scripts/enrich_epibiont_phenotype_trait.py
    sha256: e0c188fadfce7fd98e891d986bd86f91a2ec6b0ab13577378ac3281a98010b84
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
- kind: maintained
  path: data/traits/physiology/isogamy.yaml
  target_id: traitmech:000619
  label: isogamy
  ownership_note: Assess evidence for fusion between similarly sized gametes, distinguishing
    gamete size from mating-type-specific recognition.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000619
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The evidence does not establish a partner-size sensor, a requirement for
      perfectly matched dimensions or the evolutionary origin of isogamy.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000619
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000619
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000619
  command: uv run --offline python .temp/causal-20261210/inspect_microbiology_final_v1.py
    microbiology v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000619
  command: uv run --offline python .temp/causal-20261210/verify_microbiology_products_v1.py
    microbiology v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 23 retained files and 15 excerpt occurrences
    for this record.
  target_ids:
  - traitmech:000619
  command: uv run --offline python .temp/causal-20261210/verify_microbiology_gametes_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - traitmech:000619
  command: uv run --offline python .temp/causal-20261210/check_microbiology_candidates_v1.py
    microbiology check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:A4GRC6.
  target_ids:
  - traitmech:000619
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/isog-canary --out .temp/causal-20261210/isog-canary-uniprot.tsv
    --accession A4GRC6
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 9 absent from abstracts, 4 verified in abstracts, 2 unresolved. The original-source
    checks are recorded separately.
  target_ids:
  - traitmech:000619
  command: just verify-snippets --record .temp/causal-20261210/isog-record-draft.yaml
    --out .temp/causal-20261210/isog-live-snippets.tsv --delay 65
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: passed
  required: false
  summary: 9 absent from abstracts, 6 verified in abstracts. The first lookup failed
    for the HAP2 localization paper. The retry resolved every DOI. The full texts,
    page images and indexed abstracts were checked separately, with one retained PDF
    text extraction for the MAT3 volume comparison.
  target_ids:
  - traitmech:000619
  command: just verify-snippets --record .temp/causal-20261210/isog-record-draft.yaml
    --out .temp/causal-20261210/isog-live-snippets-v2.tsv --delay 130
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s42003-022-04275-y
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9726906.1/PMC9726906.1.xml
    — Introduction and Figures 2–3
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: supports
  summary: Size similarity defines the comparison. CC-3712 forms a tubule yet fails
    fusion and lacks FUS1. Tubule outgrowth and the position inferred from cytoskeletal
    markers do not measure gamete size.
  snapshot_sha256: d80692d7d4138e835e72798707d1cc5de7d0f9047d7aa227020ab50c5586c634
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s42003-022-04275-y
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9726906.1/PMC9726906.1.pdf
    — Figures 2 and 3, Table 1
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: The electron micrographs and fluorescence images show the tubule in relation
    to the flagellar roots in CC-125 and CC-3712. The measures tabulated in micrometres
    are root lengths. They do not quantify cell diameters.
  snapshot_sha256: a321d922f02088ceb6f2c3f7fb9c3dd518e1364fa519ffa730ef42c71eb13df2
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:PMC9726906-42003_2022_4275_MOESM4_ESM-xlsx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9726906.1/42003_2022_4275_MOESM4_ESM.xlsx
    — Fig 3b-c, C4:I16 and C20:I38
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: Averaging percentages across five and eight independent observations reproduces
    the reported 77.4% and 68.5% for the 1s–2d position and 17.9% and 28.6% for 1s.
    Pooling individual cells changes these percentages.
  snapshot_sha256: 016f0f0fdc0a1dba33927d3e1dd1304ddc094d0ae67d676edab647e551ca8b42
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:PMC9726906-42003_2022_4275_MOESM2_ESM-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9726906.1/42003_2022_4275_MOESM2_ESM.pdf
    — Supplementary Figure 1
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: The CC-3712 pair of lanes lacks the prominent signals seen for MID in CC-124
    and FUS1 in CC-125. Both signals are visible for CC-3947. These comparisons qualify
    the interpretation of the failure of CC-3712 gametes to fuse.
  snapshot_sha256: 578df8a48fe359d79e7add659b1bce66a098077624061c6107917ab4e34b2576
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:PMC9726906-42003_2022_4275_MOESM1_ESM-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9726906.1/42003_2022_4275_MOESM1_ESM.pdf
    — Page 22, author response
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: The response explains the removal of the discussion and a figure about
    the evolution of anisogamy and oogamy to focus the manuscript on the role of MID
    in mating-structure position.
  snapshot_sha256: 9b8cd1f2f313cae41bde2b8b7d90402280c8a17193599c9daa7a7542c5c16b57
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1111/evo.13427
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, sampling
    and selection
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: supports
  summary: This study covers ten lines of Chlamydomonas reinhardtii. It compares gametes
    with vegetative cells and reports correlated size responses when selecting for
    speed.
  snapshot_sha256: 527fcec388cca597785385168640587de2868b76e513f7e5578af396fa62b6ff
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1101/gad.892101
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Primary abstract
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: supports
  summary: The authors identify a retinoblastoma homolog. Both the size threshold
    for commitment and the number of divisions differ in mutants, which still differentiate.
  snapshot_sha256: b46c920e97e01dd86e9b13a09356d96f45dfd8993ca4a6a95a7ffa39c3b3b362
- evidence_id: source-8
  kind: primary_source
  reference: DOI:10.1101/gad.892101
  locator: https://genesdev.cshlp.org/content/15/13/1652.full.pdf — Results and Figure
    1 text, lines 32–56
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: supports
  summary: The stable deletion phenotype was rescued. Recovery of the transcript accompanied
    a wild-type size profile.
  snapshot_sha256: d8049d788b0a04cf59889d9f72bb619b772dc9e678573a366a33998856b4fd30
- evidence_id: source-9
  kind: database
  reference: source:uniprot:mat3-3055-search-json
  locator: https://rest.uniprot.org/uniprotkb/search — Reference linked to the study
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: Q94FG7 alone cites PMID 11445540. It links to genomic DNA AF375824 and
    translation AAK68064.1.
  snapshot_sha256: 2ea46d7f56ffa189f8ab1d4ec16941d62f370f5b3e73413eabe8d5e7916e42ee
- evidence_id: source-10
  kind: database
  reference: source:uniprot:Q94FG7-json
  locator: https://rest.uniprot.org/uniprotkb/Q94FG7.json — Entry version 92
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: Mat3p is a 1,209-residue product of the deposited genomic sequence AF375824
    from the Chlamydomonas retinoblastoma study. Sequence version 1 links to AAK68064.1.
  snapshot_sha256: 7bd5312cb9c9209b04954cca1eef369764cc6f1c5047dcfbc7363feca8d6a165
- evidence_id: source-11
  kind: database
  reference: source:ena:AF375824-embl
  locator: https://www.ebi.ac.uk/ena/browser/api/embl/AF375824 — CDS and references
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: The genomic record links Mat3p to the 2001 article and taxon 3055. AAK68064.1
    and Q94FG7 are identical across their full length.
  snapshot_sha256: a405f18335ae82a0cfb403f95145e2f2346eed2f69af98bf16203c1f531e48de
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1091/mbc.6.12.1807
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC301334/ — Abstract
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: The plus-linked mutation affected cell size and organelle DNA content.
    The authors suggest size control as the primary defect.
  snapshot_sha256: c61b60f8e3036305c3e944694d252ca2aa3d034ae47afe832378a1c30a1f6451
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1091/mbc.6.12.1807
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: The authors describe smaller cells and suggest disrupted cell-size control
    underlies a second phenotype affecting organelle inheritance.
  snapshot_sha256: cfb00ace098ec6bd1e56dcfaa7d9f7e8c7801e174c7aca23f5d998133793a7b6
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:PMC301334-mbc00081-p1808-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7078/301334/ba58f1280b6c/mbc00081-0200.png
    — Materials and Methods, Strains and Culture Conditions
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: The authors identify CC-620 as the wild-type plus strain and list CC-124
    and CC-621 as the wild-type minus strains. They also specify separate plus mutant
    accessions.
  snapshot_sha256: e8c499e473f6c2700175213928958b309dbd31a64e83be8f19ebbfd7a2b70de3
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:PMC301334-mbc00081-p1809-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7078/301334/750c941159b1/mbc00081-0201.png
    — Results, first subsection, both columns
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: supports
  summary: In the narrative the authors call the minus control CC-621. Mean gamete
    lengths are 6.6 micrometres for wild-type minus cells and 2.8 for small mat3 plus
    cells. Mating ability appeared intact. The plus-linked size phenotype could be
    suppressed.
  snapshot_sha256: 28718f8359a3692f4814aab2470c20e8aa14932aaf73451d4ba50ec11194729f
- evidence_id: source-16
  kind: primary_source
  reference: source:pmc:PMC301334-mbc00081-p1810-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7078/301334/6e614eec9d68/mbc00081-0202.png
    — Figure 1 and caption
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: Panel C compares 100 unsuppressed mutant plus gametes with 100 wild-type
    minus gametes. The thick line is concentrated near the smaller mean of 2.8 micrometres.
    The thin line is near 6.6 micrometres. Panel D concerns flagellar lengths. The
    caption identifies the minus wild type as CC-620.
  snapshot_sha256: 7ffc9982cb4fe74a62cd29b3912de8ec7460a2afa325fcc807e5c3bba7e9f493
- evidence_id: source-17
  kind: primary_source
  reference: source:pmc:PMC301334-mbc00081-p1811-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7078/301334/1b32c925cd39/mbc00081-0203.png
    — Tables 1 and 2
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: The last Table 1 cross identifies CC-621 as partner of mat3-2 plus. Twenty-eight
    small plus and twenty-nine large minus progeny were scored in that row. Other
    rows show both large and small plus progeny from suppressed parents. Table 2 concerns
    transmission of organelle markers.
  snapshot_sha256: 29c1c5abc0d769b29b6b0dee90460c30e9a7b25aa6b9a92648cb8076705e2099
- evidence_id: source-18
  kind: primary_source
  reference: source:chlamycollection:CC-620-CC-621-catalog-p7-html
  locator: https://www.chlamycollection.org/products/strains/page/7/ — Strain descriptions
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: The catalogue calls CC-620 plus and CC-621 minus and describes them as
    subclones of Smith 137c selected for mating efficiency.
  snapshot_sha256: 2713a77ef46cb7078be398fa61e28f248d386aba3615b4326a8af676438f2b05
- evidence_id: source-19
  kind: database
  reference: source:uniprot:A4GRC6-json
  locator: https://rest.uniprot.org/uniprotkb/A4GRC6.json — Sequence and taxonomy
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: The reviewed entry describes the 1139-residue precursor at entry version
    53, sequence version 2. The species agrees with the checked taxon 3055.
  snapshot_sha256: 6227b5fa1acd682a233d4395c71c4f93f281f9b5028f07183049acc649aa4233
- evidence_id: source-20
  kind: primary_source
  reference: doi:10.1242/dev.118844
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, cellular
    localization
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: supports
  summary: The authors distinguish surface expression from localization at the fusion
    site. A form that remained on the cell surface but failed to reach that patch
    failed to restore fusion.
  snapshot_sha256: 431822fdd1f8f7045422192d055ce07d2528f12df2a66a0fd9d966d88b35cc1d
- evidence_id: source-21
  kind: primary_source
  reference: doi:10.7554/elife.39772
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6170185/fullTextXML
    — Results and Figure 7A–H
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: supports
  summary: HAP2 localizes to the minus mating structure. Adhesion and activation preceded
    fusion. The authors distinguished defects in pairing from later loss of fusion.
  snapshot_sha256: 854f46f4de17c6cda585b14dd851aa20863c49cb28cb82d636b11a6b1e649ff9
- evidence_id: source-22
  kind: primary_source
  reference: doi:10.7554/elife.39772
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6170185.1/PMC6170185.1.pdf
    — Pages 12 and 13, Figure 7A–D
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: The panel labels distinguish the tagged wild type from the three altered
    forms. Staining at the minus mating structure persists. Panel D is a schematic
    of fertilization.
  snapshot_sha256: 23f13673232ed637c7b6a167c7031c62b4e64e7134ce7f06d43b71e4448c262b
- evidence_id: source-23
  kind: database
  reference: source:uniprot:taxonomy:3055:json
  locator: https://rest.uniprot.org/taxonomy/3055.json — UniProt taxonomy3055 and
    second candidate query
  accessed_at: '2026-12-16T23:51:43.671709Z'
  support: context_only
  summary: The native taxonomy record is active at species rank for Chlamydomonas
    reinhardtii and lists Chlamydomonas smithii as a synonym. It lists several laboratory
    strains separately, including 137c/CC-125 and CC-620/621. This does not establish
    identity among experimental stocks. The second all-annotation query returns zero
    results and spelling suggestions for other names. Those suggestions are not accepted
    as FAP16/TRP15 replacements. A further bounded full-locus/alias query remains
    separate work.
  snapshot_sha256: 0be9844bd6667ea384bc979e24930541ec08ccd3595f0ef83d92ebd7bebac38b
assessments:
- assessment_id: definition
  area: identity
  topic: Size and mating type
  outcome: supported
  summary: The species is described as isogamous despite asymmetric placement of the
    mating apparatus. The supplemental data quantify position. They cannot give the
    sizes of partners at fusion.
  target_ids:
  - traitmech:000619
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
- assessment_id: division
  area: graph
  topic: Gamete size after altered division
  outcome: supported
  summary: MAT3 affects the number of divisions. The gamete volume comparison and
    rescue support a role in setting size in the plus background. Extension to size
    similarity across mating types is an inference.
  target_ids:
  - traitmech:000619
  evidence_ids:
  - source-7
  - source-8
  - source-15
- assessment_id: stock
  area: evidence
  topic: Strain labels and group sizes
  outcome: supported
  summary: The paper reports a smaller mutant plus group and apparently preserved
    mating. Its legend and text disagree on a control number. The methods, strain
    table and stock catalogue favor CC-621 for the minus control.
  target_ids:
  - traitmech:000619
  evidence_ids:
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
- assessment_id: fusion
  area: graph
  topic: Membrane merger after attachment
  outcome: supported
  summary: The altered HAP2 forms distinguish localization, pairing and completed
    fusion. The observations support a role on the minus side of membrane merger without
    assigning control of partner size to HAP2.
  target_ids:
  - traitmech:000619
  evidence_ids:
  - source-20
  - source-21
  - source-22
- assessment_id: reference
  area: grounding
  topic: Protein identity and limits
  outcome: supported
  summary: The reviewed HAP2 entry is tied to the algal species. The MAT3 sequence
    agrees with the deposited translation, but the unreviewed entry lacks a linked
    proteome or experimental structure. The graph retains the protein family at that
    node.
  target_ids:
  - traitmech:000619
  evidence_ids:
  - source-19
  - source-23
  - source-9
  - source-10
  - source-11
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 15 excerpt occurrences matched the retained sources. The manifest covers
    23 files, with 19 awaiting receipt verification, 4 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000619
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
  - source-15
  - source-16
  - source-17
  - source-18
  - source-19
  - source-20
  - source-21
  - source-22
  - source-23
findings: []
actions: []
links:
- research/isogamy-causal-sources-2026-12-16.json
- research/isogamy-causal-research-2026-12-16.md
- history/records/isogamy/2026-12-16T235622Z-codex-466c79.yaml
limitations:
- The size measurements compare groups. They do not resolve the two partners in individual
  wild-type fusions.
- The 1995 figure legend disagrees with the stock table and methods about the minus
  strain.
- The MAT3 volume comparison was rechecked in a text extraction from the published
  PDF. There is no native PDF copy of that article in this assessment.
- The MAT3 translation agrees with a database entry that lacks a linked proteome or
  experimental structure. The reviewed protein example supports HAP2 function only.
tags:
- microbiology
- microbial-eukaryotes
- isogamy
- primary-evidence
```
