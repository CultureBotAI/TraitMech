# Electron transport and sulfur metabolism in cable bacteria

- Review: 20261216T172000Z-cable-bacteria-conduction
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T02:08:44Z
- Finished UTC: 2026-12-16T17:20:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Experiments on living filaments support long-distance coupling. Electrode measurements localize conduction to the envelope. Protein assignments support an association with sulfur metabolism while the direction of the DsrAB reaction remains open.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4b6989afabafda56ce53836b20e1bedfd2dda215.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1002003 | data/traits/metabolism/cable_bacteria_metabolism.yaml | maintained | Cable bacteria metabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1002003 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1002003 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1002003 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1002003 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1002003 | The paired check verified 39 native files and 38 excerpt occurrences across the two records. |
| candidate-science | passed | True | METPO:1002003 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1002003 | The live reference check passed for UniProtKB:A0A521G5H7, UniProtKB:A0A521G566. |
| live-abstract-attempt-1 | passed | False | METPO:1002003 | 11 verified in abstracts, 4 unresolved, 12 absent from abstracts. Eleven excerpts matched indexed abstracts. Twelve additional passages matched original articles. The abstract service left all four excerpts from the 2017 field paper unresolved. Each matched the publisher XML. |

## Scientific And Domain Assessments

### One metabolism across several cells

identity: supported. Targets: METPO:1002003.

The field profiles and separate laboratory experiments support the trait at different scales. The two taxon examples retain their marine and freshwater contexts. The freshwater culture is a mixed community.

### Living responses and electrical measurements

graph: supported. Targets: METPO:1002003.

Oxygen withdrawal and cutting change cytochrome redox state in living filaments. The centimeter electrode result concerns dried material. Isolated sheaths retain conductivity.

### Conductive envelope fibers

graph: supported. Targets: METPO:1002003.

Redox manipulations, metal localization and spectroscopy support the participation of sulfur-coordinated nickel in the conducting network. The molecular current path remains open.

### Donor and net products

grounding: supported. Targets: METPO:1002003.

Hydrogen sulfide names the donor in the formal reaction. Dissolved sulfide speciation remains open. Spatially variable sulfate production and whole-community sulfate reduction are separate outcomes.

### Two subunits in the GS enrichment

grounding: supported. Targets: METPO:1002003.

Both full reference sequences match the deposited search proteins. Eleven and nine distinct assigned peptides support DsrA and DsrB respectively. Coverage is partial. No individual subunit is designated as the conductor.

### Alternative roles for DsrAB

evidence: supported. Targets: METPO:1002003.

Genomic content and transcription support a role in sulfur metabolism. A later model allows reductive catalysis during net oxidation. The two assembly accessions and the species used in the comparative proteomics are distinguished.

### Source coverage and record history

provenance: supported. Targets: METPO:1002003.

All 27 excerpt occurrences matched original files or indexed abstracts. The manifest covers 22 files, with 7 awaiting receipt verification, 15 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/j.syapm.2021.126236; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, strain GS | supports | The freshwater population contained one cable bacterium strain in a mixed microbial community. The authors report long-distance electron transport in that culture and assign GS to the proposed Candidatus Electronema aureum. |
| source-2 | source:uniprot:A0A521G5H7-json; https://rest.uniprot.org/uniprotkb/A0A521G5H7.json — Identity and provenance | context_only | Entry 25, sequence 1, 426 residues, predicted and unreviewed, under NCBITaxon 2005002. CDV28_10159 and the submitted DsrA label match the first subunit example. The entry refers to UP000316238, nucleotide NQJD01000001 and translated CDS TAA76161.1. |
| source-3 | source:uniprot:A0A521G566-json; https://rest.uniprot.org/uniprotkb/A0A521G566.json — Identity and provenance | context_only | Entry 25, sequence 1, 380 residues, predicted and unreviewed, under NCBITaxon 2005002. CDV28_10160 and the submitted DsrB label match the second subunit example. The entry refers to UP000316238, nucleotide NQJD01000001 and translated CDS TAA76162.1. |
| source-4 | source:uniprot:UP000316238-json; https://rest.uniprot.org/proteomes/UP000316238.json — Assembly and component | context_only | UP000316238 gives GCA_004284765.1. The component describes a Candidatus Electronema sp. GS WGS project under NQJD01000000. Both CDV28 protein examples reference NQJD01000001 and share the registered taxon. The proteome does not provide a dedicated strain value. |
| source-5 | doi:10.1038/s41467-019-12115-7; https://pmc-oa-opendata.s3.amazonaws.com/PMC6739318.1/PMC6739318.1.xml — Methods, Bacterial strains / Filament extraction / Electrical measurements | supports | The cable filaments were from a Rattekaai sediment enrichment. The comparison culture Thiofilum flexile is separate. Washed filaments were air dried for externally biased electrode measurements. Here intact means unextracted, and the assay does not demonstrate live respiration. |
| source-6 | doi:10.3389/fmars.2017.00028; https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2017.00028/xml/nlm — Introduction and Discussion | supports | The electron-source and acceptor description in the introduction summarizes earlier work. Oxygen is estimated to dominate in the studied sediment. The authors also discuss alternative acceptors. Avoid making oxygen universal. |
| source-7 | doi:10.1016/j.syapm.2016.05.006; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparative phylogeny | supports | The work places 16 filaments into two genus-level groups supported by 16S and dsrAB phylogenies. The proposed Candidatus Electrothrix group was mostly marine and Candidatus Electronema mostly freshwater. |
| source-8 | doi:10.1186/s12864-024-10594-7; https://pmc-oa-opendata.s3.amazonaws.com/PMC11247825.1/PMC11247825.1.xml — Methods, Cable bacteria genome dataset | supports | The study considered 51 genomes initially and retained 38 after quality filtering. The pathway interpretation in the closed-genome comparison concerns six closed genomes with two new assemblies in this work. Do not attribute the six-genome statement to every draft. |
| source-9 | doi:10.1073/pnas.1800367115; https://www.vliz.be/imisdocs/publications/332352.pdf — Introduction and Figure 1 | supports | The authors identify H2S as the electron donor and O2 as the acceptor. Microsensors resolve separated sulfide and oxygen zones across the chamber. This distinction describes the coupled system and leaves substrate speciation at a particular enzyme unresolved. |
| source-10 | doi:10.1073/pnas.1903514116; https://www.vliz.be/imisdocs/publications/344043.pdf — Page 19116 and Proteome Analysis | supports | The authors link strain GS to PRJNA389779 and the metaproteome to PXD012775. They matched mass spectrometry results from a sediment enrichment against the annotated GS draft genome. |
| source-11 | source:ena:GCA_004284765.1-xml; https://www.ebi.ac.uk/ena/browser/api/xml/GCA_004284765.1 — ASSEMBLY, SAMPLE_REF and STUDY_REF | context_only | ENA links GCA_004284765.1 to BioSample SAMN07236574 and BioProject PRJNA389779, which the 2019 article reports for the GS material. The sample and assembly agree with proteome UP000316238. |
| source-12 | source:pride:PXD012775-GS.fasta; https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/08/PXD012775/GS.fasta — G_00174 in GS.fasta | context_only | The deposited alpha subunit matches all 426 residues of UniProtKB A0A521G5H7 sequence version 1. It is the sole exact match in the 2,630-entry file after joining sequence lines. |
| source-13 | source:pride:PXD012775-files-json; https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD012775/files — GS.fasta and txt.zip | context_only | The project lists a 943,741-byte FASTA file and a 237,526,683-byte search-engine output archive. These provide a route to check the original identifiers against the annotated GS assembly and the paper. |
| source-14 | source:pride:PXD012775-txt.zip; https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/08/PXD012775/txt.zip — PRIDE inventory and MaxQuant parameters, summary and proteinGroups | supports | The reassembled archive matches the PRIDE byte count and SHA-1. MaxQuant version 1.6.3.4 lists GS.fasta and 0.01 PSM and protein FDR settings. The summary lists six raw files. The unfiltered proteinGroups table contains 339 rows. |
| source-15 | doi:10.1038/s41467-026-76989-0; https://pmc-oa-opendata.s3.amazonaws.com/PMC13534509.1/PMC13534509.1.xml — Results, Figures 1 and 2 | supports | Microscopy and metal maps support Ni-rich, intertwined nanoribbons in periplasmic fibres. The proposed copper-containing cell junction component is distinct from the fibre Ni/S entity. Metal detection alone cannot identify a protein conductor. |
| source-16 | doi:10.1038/s41467-026-76989-0; https://pmc-oa-opendata.s3.amazonaws.com/PMC13534509.1/PMC13534509.1.pdf — Figures 1–2 | supports | The Ni projections follow filament ridges and isolated fibres. Cu is concentrated at junctions. Sulfur shows greater background in the fluorescence images. The electron microscopy maps and line scans resolve Ni and S maxima within broader nitrogen profiles. This supports co-localization without establishing molecular connectivity. |
| source-17 | doi:10.3389/fmicb.2024.1208033; https://pmc-oa-opendata.s3.amazonaws.com/PMC10959288.1/PMC10959288.1.xml — Methods 2.1–2.2 | supports | The work contrasts native filaments from marine sediment with isolated fiber skeletons. The marine sampling context does not identify the accession of either freshwater sulfur protein. |
| source-18 | doi:10.1038/s41396-020-0607-5; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, freshwater sediment comparison | supports | The paper compares sediments with and without active cable bacteria. Sulfate concentration rose three- to tenfold and community sulfate reduction rose 4.5-fold in the presence of activity. The authors discuss both production and electric-field retention. Concentration therefore cannot be used as a quantitative readout of cellular production. |
| source-19 | doi:10.1186/s12864-026-12675-1; https://pmc-oa-opendata.s3.amazonaws.com/PMC13047784.1/PMC13047784.1.pdf — Figure 5A–C | supports | The dsrA and dsrB points for Ca. Electronema aureum are on the transcript plot in panel A. Its axes compare sulfide oxidation under two acceptor regimes. Panel B is a different taxon. Panel C measures protein abundance for a third organism, Dl. dissulfuricans. |
| source-20 | source:pmc:PMC13047784:MOESM1-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC13047784.1/12864_2026_12675_MOESM1_ESM.pdf — Figures S16 and S17 | context_only | Two unrooted phylogenies group DsrA and DsrB sequences from cable bacteria with sequences from Desulfobulbaceae. The panels concern relatedness. The raster labels are insufficient to authenticate an exact match to either registry entry. |
| source-21 | doi:10.1186/s12864-026-12675-1; https://pmc-oa-opendata.s3.amazonaws.com/PMC13047784.1/PMC13047784.1.xml — Gene expression methods and Figure 5A–C | supports | Electronema aureum evidence is reanalysis of metatranscriptomes from oxic and nitrate-reducing freshwater enrichments mapped to GCA_942492785.1. Three replicates are reported per condition. Proteomics in panel C is for Desulfolithobacter dissulfuricans. Do not attribute protein measurements or detected native DsrAB assembly to Electronema from this analysis. |
| source-22 | doi:10.1038/s41467-021-24312-4; https://pmc-oa-opendata.s3.amazonaws.com/PMC8238962.1/PMC8238962.1.xml — Methods, Cultivation and sample preparation | supports | The majority of measurements used thick filaments from a Rattekaai enrichment. Other samples enter spectral comparisons. Avoid strain-level transfer. |

## Limits And Additional Notes

- In living filaments the redox measurements cover millimeters. A separate electrical study reports conduction over a centimeter in dried material under an applied bias.
- The nickel-bearing fibers participate in conduction. The precise current path, an obligatory protein ligand, the terminal oxidase and the role of cytochromes in transport remain unresolved.
- DsrA and DsrB peptides support protein detection in an enrichment. They leave the direction of catalysis and assembly of the complex open. The reference and transcript studies used different genome assemblies.
- Community sulfate turnover includes other organisms. Neither a field profile nor the occurrence of the trait in one genus establishes flux in an individual cell.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T172000Z-cable-bacteria-conduction
kind: record
repository: culturebotai/TraitMech
title: Electron transport and sulfur metabolism in cable bacteria
started_at: '2026-12-16T02:08:44Z'
finished_at: '2026-12-16T17:20:00Z'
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
summary: Experiments on living filaments support long-distance coupling. Electrode
  measurements localize conduction to the envelope. Protein assignments support an
  association with sulfur metabolism while the direction of the DsrAB reaction remains
  open.
source:
  git_revision: 4b6989afabafda56ce53836b20e1bedfd2dda215
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: .gitignore
    sha256: cc4ba9ad8d436655b9864f010d15f1532e0ae7071e7bf057df2ffb0634f3a05b
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 0ec766b2ae944c59f87e98cebda6e6594e8d387e8273a8ca9ceff372861c3a92
    role: context
  - path: app/dashboard/priority.json
    sha256: d33a4010ea062b6665c0206046290d4a09aaa884f681cb70d20b26cb6f0eaad7
    role: context
  - path: app/discussions/data.js
    sha256: 9a15ea4f73b5038f236aa45ad1ee32056f82f55c563066e66c5b20890f2f75cb
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/cable_bacteria_metabolism.yaml
    sha256: a00a45c65d1aaadead992fba2afd37bae2e8e52f202c88a07fcb8fd6ff7ed36f
    role: target
  - path: data/traits/morphology/coenobium_formation.yaml
    sha256: 6d821167cae82819375d2998972332084d0149f0db5b0d00719543ebedb04960
    role: context
  - path: data/traits/morphology/palmelloid_formation.yaml
    sha256: 8f7b4430f6c3cc7fe84e6a8983bbfb20c8eee24469a5b4a33e052ef1358a1635
    role: context
  - path: data/traits/other/osmotic_tolerance.yaml
    sha256: 2b31b5a7cdbfcb980b48fec465c33e2da46e46fb5d3509b88d0a8ca30b63c99f
    role: context
  - path: data/traits/physiology/chemokinesis.yaml
    sha256: 2f4699c8c3d4f79baacf38f5725f48397fc46504b784437affd97daf5bb241cf
    role: context
  - path: data/traits/physiology/gravitaxis.yaml
    sha256: 836349c900d024f21fd32144851f9c2434cc2cd3898fedb8de858bb8efd69349
    role: context
  - path: data/traits/physiology/gravitropism.yaml
    sha256: 5716face21faea6c62807b4162342d6c5ef21e41e7ab7d277ef9f77d6ae82d32
    role: context
  - path: data/traits/physiology/viscotaxis.yaml
    sha256: c4c43c7199bd098ed1fc2f0845521a24d735a7b538569d1b37d9fb5047effb08
    role: context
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
  - path: history/records/cable_bacteria_metabolism/2026-12-16T162423Z-codex-77be8e.yaml
    sha256: bb629a97d4412f27bf0114276827909d3ac4cf7b0653925ebd3dd5f6feea6f2d
    role: context
  - path: history/records/chemokinesis/2026-10-04T040839Z-codex-444061.yaml
    sha256: 7f325781fbc0e72e1828ac2c3ee1443c176d409a2bac9c154e666744908fbd1c
    role: context
  - path: history/records/coenobium_formation/2026-10-07T015950Z-codex-37e330.yaml
    sha256: e7471a71e5a8fad9071620e61fd37e7b89838b236234da1db1be86203d855cc9
    role: context
  - path: history/records/gravitaxis/2026-10-04T022236Z-codex-1a0ec7.yaml
    sha256: f0650b3b7dbb9416f0e0e61b32091b3014fef834210d7db74bc662ead23267fb
    role: context
  - path: history/records/gravitropism/2026-10-04T153928Z-codex-c87cd2.yaml
    sha256: 00356d12115a0bf145a8575fde10871db05f3821388d7784afde9ed271d30544
    role: context
  - path: history/records/gravitropism/2026-10-04T160925Z-codex-57a28c.yaml
    sha256: f88dbf4e2dd4d669254f1c07c94d7519ff3e782105fadb015108d3b5b78e383d
    role: context
  - path: history/records/osmotic_tolerance/2026-09-11T105145Z-codex-afc23f.yaml
    sha256: 3324b4420757211d2bb854a9acfbbface19cd046523023892800478cf1fc8802
    role: context
  - path: history/records/palmelloid_formation/2026-10-07T004714Z-codex-8e7daa.yaml
    sha256: 512a0aba5e59d510c6efa8a7ca08c0a4dccb6e83aa16f0e8eb1d98ba8dae4bac
    role: context
  - path: history/records/palmelloid_formation/2026-10-07T005927Z-codex-f28435.yaml
    sha256: 3982819291e37f479b742cc825fddba95ba90ef48d76673b1efe1272dc0a2991
    role: context
  - path: history/records/viscotaxis/2026-10-04T093658Z-codex-392fd5.yaml
    sha256: 3d93515b416a515ff0a26c55b6ee68234e759e146f93a5d5122ffd16da55bff9
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 5dd6c9b4480ca227a221a8a16a9163dad603c7bbf6388560eb03e401e04107ce
    role: context
  - path: pages/category/physiology.html
    sha256: 0332a954b14695f436f5f6e1f4ebb044331cd9cafc94350104aecc217a98bbe0
    role: context
  - path: pages/data/traits.json
    sha256: a8313d2a2586ffbcb20ff8c68688ae1891a6d3b9b4cff4776420bf7247aa88fb
    role: context
  - path: pages/traits/metabolism/cable_bacteria_metabolism.html
    sha256: a59b65ffd572de5daffa6b641064aa08f3cd9af4e61aa3731d895873cc334235
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 77cebd0b884b88b87a32ee7b466a8fa13f9a54cfad0f45d258e242e0f199cbe3
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: a89ad91bcafd224704bd57c22844a10ba52f155a4893b6d132a194a71440c1fb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 68b1f7037afe6214b88e73d1931a77cb327891e5a6ae753a608a56990846b123
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 796fde4c91c00628dbf263d1407d714de45dbfc33d54b26b7e12e5afeccc39f7
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 056e1706a14d77e8a23ea2420a6a1c6b50637baad70a056c5bdcba853c71ccf0
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 88b78cdd60df74880c4a82e6d9a243c23326f02dcf9e159a5aab45b773c14aaf
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 3b51e72e93dd9b5014fa138f7e0f8234d892b531faf2295084d4d6bd3321950c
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
  - path: reports/trait_graph_audit_manifest.tsv
    sha256: 6a3af8921d07875e64a711649ce8fbb3cd0e036681ab525c582140de5c2a28eb
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: b3cd4ad4c1bfb192e63d64b6c8b222dd9a7bc7a333ce9ac3a8049ac9a0e939be
    role: context
  - path: research/cable_bacteria_metabolism-causal-research-2026-12-16.md
    sha256: 104e26368456abf9f8dd08d8169e7e81fc1f1144ddbcbf33072962444157baae
    role: context
  - path: research/cable_bacteria_metabolism-causal-sources-2026-12-16.json
    sha256: dcc46b74b905a37ad6a64760ed2fa1b624465a0ce481776360ad9f29ce6d1bd7
    role: context
  - path: research/photokinesis-causal-sources-2026-12-12.json
    sha256: a6fa8bf1cd5f18f7f973dd93a4739aaab9d16c9ae8e06d8a39b0c1548c17b8cd
    role: context
  - path: research/traits/ecology/free_living-deep-research-rosalind.md
    sha256: 7d624729048be7da41dc80c7653832552e9b797cdcea09ebfec5065a191c53a0
    role: context
  - path: research/traits/ecology/nitrogen_fixing_symbiosis-deep-research-falcon.md
    sha256: 572ea0c6910655f00cbb4e862082f151761d4f59f05599d7aaeef3d073b2539d
    role: context
  - path: research/traits/ecology/soil_dwelling-deep-research-falcon.md
    sha256: 10a039398e81d05e5867fe98daa30280131deb2f233e2fcf2547b27938b1e951
    role: context
  - path: research/traits/environment/euryhaline-deep-research-falcon.md
    sha256: 1dc40f51615ce21409d15e2cded8a87cf25cbe21ba528ac38275583b51273b06
    role: context
  - path: research/traits/environment/halophily_preference-deep-research-falcon.md
    sha256: 91b50dd3ee25112e982658beebd3c16f98ae85b77e76e144be0c62e7c91c9dbe
    role: context
  - path: research/traits/environment/halotolerant-deep-research-falcon.md
    sha256: 21918dcda47254d435804be36612295c0c6052677007c87b14853c07e18cc08f
    role: context
  - path: research/traits/environment/salinity_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: fa9148f286bf731a9a98aade9dc523ee4809fe4a9bf77e23da129af7b1eabf9d
    role: context
  - path: research/traits/environment/xerophilic-deep-research-falcon.md
    sha256: c1640b4ec0c5e59b76be2b674d9b85c899ed27fa2fb275422e6b49ac622baa50
    role: context
  - path: research/traits/metabolism/cable_bacteria_metabolism-deep-research-falcon.md
    sha256: 48ca40d4b7401830bc64253487dceead5bf4e7d01ca0cf2f167c48f35ac2d3e1
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/chemotaxis-deep-research-falcon.md
    sha256: 86b3b35bf2b7c2ddb22b643347fb86ade295421e67ca905be097a70b89c0981a
    role: context
  - path: research/traits/physiology/eukaryotic_flagellar_resorption-source-verification.json
    sha256: 546ed21f2c6b3abed59883db4a357a64e31641d97c319cca08c11cf1fa1995bd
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
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_chemokinesis_trait.py
    sha256: e401798a923b8076bb5c9f2a3c50c31dad457c117af6698a94ded638ec8ed511
    role: context
  - path: scripts/add_coenobium_formation_trait.py
    sha256: f5a158fcc7be20ee0dca037427c5f34562715d789cbaaa9f3c276b95c2659f38
    role: context
  - path: scripts/add_gravitaxis_trait.py
    sha256: 8ba86487020ce98517ec57272d80abaec41400a5d3cbe835768bbfd286ae2b11
    role: context
  - path: scripts/add_gravitropism_trait.py
    sha256: df2a50ede719c008e4315e15d17a750b4e373f1f0c6dc41f6fcb45f5a1cccd30
    role: context
  - path: scripts/add_palmelloid_formation_trait.py
    sha256: 451f36e0648aa1f7d0a82010cba249b17479c370ad51d0f64f3da8d60b54b6bf
    role: context
  - path: scripts/add_viscotaxis_trait.py
    sha256: 639b40289488a88028d2a1a8362d437cc133fc1262520cbead84cdb49f37dda9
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
  - path: scripts/enrich_osmotic_tolerance_trait.py
    sha256: e9bd97c1de4b68f3fce654c5dd57c39cd6eac80f6e82f6d2a2409a9b89427783
    role: context
  - path: scripts/fulltext_access.py
    sha256: f03026be6bc017fa4b765dc056098dd306b82bbb4719b4b415b1c832c5bec54b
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
  - path: templates/trait_causal_graph_research.md
    sha256: 2593b0f04b5a6c10e285c235672e6bd9f9e347389108579883b3b4de69a41a59
    role: context
targets:
- kind: maintained
  path: data/traits/metabolism/cable_bacteria_metabolism.yaml
  target_id: METPO:1002003
  label: Cable bacteria metabolism
  ownership_note: Review the complete existing graph, including endpoints whose short
    excerpts do not resolve the claimed relation. Treat the existing provider text
    only as a discovery aid.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1002003
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The review does not infer direct current through a particular protein,
      establish DsrAB catalytic direction, rescore raw spectra or extrapolate community
      rates to individual cells.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1002003
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1002003
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1002003
  command: uv run --offline python .temp/causal-20261210/inspect_responses_final_v1.py
    responses v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1002003
  command: uv run --offline python .temp/causal-20261210/verify_responses_products_v1.py
    responses v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 39 native files and 38 excerpt occurrences across
    the two records.
  target_ids:
  - METPO:1002003
  command: uv run --offline python .temp/causal-20261210/verify_responses_collectives_sources_v1.py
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
  - METPO:1002003
  command: uv run --offline python .temp/causal-20261210/check_responses_candidates_v1.py
    responses check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:A0A521G5H7, UniProtKB:A0A521G566.
  target_ids:
  - METPO:1002003
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/cable-canary-v2 --out .temp/causal-20261210/cable-canary-uniprot.tsv
    --accession A0A521G5H7,A0A521G566
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 11 verified in abstracts, 4 unresolved, 12 absent from abstracts. Eleven
    excerpts matched indexed abstracts. Twelve additional passages matched original
    articles. The abstract service left all four excerpts from the 2017 field paper
    unresolved. Each matched the publisher XML.
  target_ids:
  - METPO:1002003
  command: just verify-snippets --record .temp/causal-20261210/cable-record-draft-v2.yaml
    --out .temp/causal-20261210/cable-live-snippets.tsv --delay 4
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/j.syapm.2021.126236
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, strain
    GS
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The freshwater population contained one cable bacterium strain in a mixed
    microbial community. The authors report long-distance electron transport in that
    culture and assign GS to the proposed Candidatus Electronema aureum.
  snapshot_sha256: 94012dcfdc00e7cfaf72242f00706cf869e0b311c9e531d65974ea3f4ad832db
- evidence_id: source-2
  kind: database
  reference: source:uniprot:A0A521G5H7-json
  locator: https://rest.uniprot.org/uniprotkb/A0A521G5H7.json — Identity and provenance
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: context_only
  summary: Entry 25, sequence 1, 426 residues, predicted and unreviewed, under NCBITaxon
    2005002. CDV28_10159 and the submitted DsrA label match the first subunit example.
    The entry refers to UP000316238, nucleotide NQJD01000001 and translated CDS TAA76161.1.
  snapshot_sha256: 5ac06c42623e00d3327b8834f07deb6babbff9da53cca270f616fc2762c86b11
- evidence_id: source-3
  kind: database
  reference: source:uniprot:A0A521G566-json
  locator: https://rest.uniprot.org/uniprotkb/A0A521G566.json — Identity and provenance
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: context_only
  summary: Entry 25, sequence 1, 380 residues, predicted and unreviewed, under NCBITaxon
    2005002. CDV28_10160 and the submitted DsrB label match the second subunit example.
    The entry refers to UP000316238, nucleotide NQJD01000001 and translated CDS TAA76162.1.
  snapshot_sha256: 26339f2413a18dad598d91e6ef829069b049f7ee95b3988d33b296c864d7de0d
- evidence_id: source-4
  kind: database
  reference: source:uniprot:UP000316238-json
  locator: https://rest.uniprot.org/proteomes/UP000316238.json — Assembly and component
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: context_only
  summary: UP000316238 gives GCA_004284765.1. The component describes a Candidatus
    Electronema sp. GS WGS project under NQJD01000000. Both CDV28 protein examples
    reference NQJD01000001 and share the registered taxon. The proteome does not provide
    a dedicated strain value.
  snapshot_sha256: bcd6fad88ce4051400f2e2b11105f863d1c6d2d2d59817f842260bc4b455131d
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1038/s41467-019-12115-7
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6739318.1/PMC6739318.1.xml
    — Methods, Bacterial strains / Filament extraction / Electrical measurements
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The cable filaments were from a Rattekaai sediment enrichment. The comparison
    culture Thiofilum flexile is separate. Washed filaments were air dried for externally
    biased electrode measurements. Here intact means unextracted, and the assay does
    not demonstrate live respiration.
  snapshot_sha256: a72f0c6e4508a504631649a31210244bc0283cb555db5384a13bc683dbb10df9
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.3389/fmars.2017.00028
  locator: https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2017.00028/xml/nlm
    — Introduction and Discussion
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The electron-source and acceptor description in the introduction summarizes
    earlier work. Oxygen is estimated to dominate in the studied sediment. The authors
    also discuss alternative acceptors. Avoid making oxygen universal.
  snapshot_sha256: d1ad0be14654c6119a48cd968fec18bd9bf417a0e5006861b1ff139709cf4e44
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1016/j.syapm.2016.05.006
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparative
    phylogeny
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The work places 16 filaments into two genus-level groups supported by 16S
    and dsrAB phylogenies. The proposed Candidatus Electrothrix group was mostly marine
    and Candidatus Electronema mostly freshwater.
  snapshot_sha256: fc4d6ed07cc539585dabf54a9b5a3c979353631a87d37f86925ee540ce88ffd0
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1186/s12864-024-10594-7
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11247825.1/PMC11247825.1.xml
    — Methods, Cable bacteria genome dataset
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The study considered 51 genomes initially and retained 38 after quality
    filtering. The pathway interpretation in the closed-genome comparison concerns
    six closed genomes with two new assemblies in this work. Do not attribute the
    six-genome statement to every draft.
  snapshot_sha256: 02def0cce2cb7a25a4dd1650d9221aafaf719ad5583eb72bee35d243f955d5a8
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1073/pnas.1800367115
  locator: https://www.vliz.be/imisdocs/publications/332352.pdf — Introduction and
    Figure 1
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The authors identify H2S as the electron donor and O2 as the acceptor.
    Microsensors resolve separated sulfide and oxygen zones across the chamber. This
    distinction describes the coupled system and leaves substrate speciation at a
    particular enzyme unresolved.
  snapshot_sha256: d40b2dcf637e20128273b960ed3f59c1ebc57ed66d9eb4e0b4f0a56eaaf22e97
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1073/pnas.1903514116
  locator: https://www.vliz.be/imisdocs/publications/344043.pdf — Page 19116 and Proteome
    Analysis
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The authors link strain GS to PRJNA389779 and the metaproteome to PXD012775.
    They matched mass spectrometry results from a sediment enrichment against the
    annotated GS draft genome.
  snapshot_sha256: 53bcb44516ada351a9558fc4e8be00bd9e0cf0e20b10a1fe372c94084c1568a2
- evidence_id: source-11
  kind: database
  reference: source:ena:GCA_004284765.1-xml
  locator: https://www.ebi.ac.uk/ena/browser/api/xml/GCA_004284765.1 — ASSEMBLY, SAMPLE_REF
    and STUDY_REF
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: context_only
  summary: ENA links GCA_004284765.1 to BioSample SAMN07236574 and BioProject PRJNA389779,
    which the 2019 article reports for the GS material. The sample and assembly agree
    with proteome UP000316238.
  snapshot_sha256: f2a666348f12b8d131e9c28e6ed0b5154953a04aaf71be46e9673b82bba609e1
- evidence_id: source-12
  kind: database
  reference: source:pride:PXD012775-GS.fasta
  locator: https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/08/PXD012775/GS.fasta
    — G_00174 in GS.fasta
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: context_only
  summary: The deposited alpha subunit matches all 426 residues of UniProtKB A0A521G5H7
    sequence version 1. It is the sole exact match in the 2,630-entry file after joining
    sequence lines.
  snapshot_sha256: ca8a7c95731557125e70e415cb07b93b96aab498a55960ba87d9da14ab22712e
- evidence_id: source-13
  kind: database
  reference: source:pride:PXD012775-files-json
  locator: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD012775/files — GS.fasta
    and txt.zip
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: context_only
  summary: The project lists a 943,741-byte FASTA file and a 237,526,683-byte search-engine
    output archive. These provide a route to check the original identifiers against
    the annotated GS assembly and the paper.
  snapshot_sha256: 9bfed05b92a9926f1ce35b5c82a30cc1a8a7fe8f29221e4107a57b22afc2dec5
- evidence_id: source-14
  kind: primary_source
  reference: source:pride:PXD012775-txt.zip
  locator: https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/08/PXD012775/txt.zip
    — PRIDE inventory and MaxQuant parameters, summary and proteinGroups
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The reassembled archive matches the PRIDE byte count and SHA-1. MaxQuant
    version 1.6.3.4 lists GS.fasta and 0.01 PSM and protein FDR settings. The summary
    lists six raw files. The unfiltered proteinGroups table contains 339 rows.
  snapshot_sha256: 7850035d01618fb6d8b0788ff0ae7ed0e29a30f50775310a5034533ede10ee1a
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1038/s41467-026-76989-0
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13534509.1/PMC13534509.1.xml
    — Results, Figures 1 and 2
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: Microscopy and metal maps support Ni-rich, intertwined nanoribbons in periplasmic
    fibres. The proposed copper-containing cell junction component is distinct from
    the fibre Ni/S entity. Metal detection alone cannot identify a protein conductor.
  snapshot_sha256: 1be814784bbc93f34574df7140775e4e7039e53863714b44326b7cef6bed6bf9
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1038/s41467-026-76989-0
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13534509.1/PMC13534509.1.pdf
    — Figures 1–2
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The Ni projections follow filament ridges and isolated fibres. Cu is concentrated
    at junctions. Sulfur shows greater background in the fluorescence images. The
    electron microscopy maps and line scans resolve Ni and S maxima within broader
    nitrogen profiles. This supports co-localization without establishing molecular
    connectivity.
  snapshot_sha256: 41236e9439bec22e1ddd0add50ccfa5ee9acf9bb09d22770fd67e6752122e255
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.3389/fmicb.2024.1208033
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10959288.1/PMC10959288.1.xml
    — Methods 2.1–2.2
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The work contrasts native filaments from marine sediment with isolated
    fiber skeletons. The marine sampling context does not identify the accession of
    either freshwater sulfur protein.
  snapshot_sha256: 18c28ba8b1fd88e6a1264dcd545e5e1de5c6adaf3dc6dca0a403c3601b409edd
- evidence_id: source-18
  kind: primary_source
  reference: doi:10.1038/s41396-020-0607-5
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, freshwater
    sediment comparison
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The paper compares sediments with and without active cable bacteria. Sulfate
    concentration rose three- to tenfold and community sulfate reduction rose 4.5-fold
    in the presence of activity. The authors discuss both production and electric-field
    retention. Concentration therefore cannot be used as a quantitative readout of
    cellular production.
  snapshot_sha256: 3c27c46e0da7dbffc8779b7c4dcde0b78e514a5915f94405da26c7b0c7710a0f
- evidence_id: source-19
  kind: primary_source
  reference: doi:10.1186/s12864-026-12675-1
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13047784.1/PMC13047784.1.pdf
    — Figure 5A–C
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The dsrA and dsrB points for Ca. Electronema aureum are on the transcript
    plot in panel A. Its axes compare sulfide oxidation under two acceptor regimes.
    Panel B is a different taxon. Panel C measures protein abundance for a third organism,
    Dl. dissulfuricans.
  snapshot_sha256: a9564d5bba96b162abc7d2589ad8f7c4476a1e4795b3613cc59c73fd012cf134
- evidence_id: source-20
  kind: primary_source
  reference: source:pmc:PMC13047784:MOESM1-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13047784.1/12864_2026_12675_MOESM1_ESM.pdf
    — Figures S16 and S17
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: context_only
  summary: Two unrooted phylogenies group DsrA and DsrB sequences from cable bacteria
    with sequences from Desulfobulbaceae. The panels concern relatedness. The raster
    labels are insufficient to authenticate an exact match to either registry entry.
  snapshot_sha256: b03a0d498099b509320ef97412d7ac7908dcf3b29a23fca85433a8c07daf9775
- evidence_id: source-21
  kind: primary_source
  reference: doi:10.1186/s12864-026-12675-1
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13047784.1/PMC13047784.1.xml
    — Gene expression methods and Figure 5A–C
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: Electronema aureum evidence is reanalysis of metatranscriptomes from oxic
    and nitrate-reducing freshwater enrichments mapped to GCA_942492785.1. Three replicates
    are reported per condition. Proteomics in panel C is for Desulfolithobacter dissulfuricans.
    Do not attribute protein measurements or detected native DsrAB assembly to Electronema
    from this analysis.
  snapshot_sha256: d5df760201100c728dfc1668b8c29d9047ed0a0c9094f388439279daf7e837e6
- evidence_id: source-22
  kind: primary_source
  reference: doi:10.1038/s41467-021-24312-4
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8238962.1/PMC8238962.1.xml
    — Methods, Cultivation and sample preparation
  accessed_at: '2026-12-16T16:20:21.527618Z'
  support: supports
  summary: The majority of measurements used thick filaments from a Rattekaai enrichment.
    Other samples enter spectral comparisons. Avoid strain-level transfer.
  snapshot_sha256: a36328d0c1c414a2894286b18e962962254ae0b31645489043bfa4b45f08ed54
assessments:
- assessment_id: scope
  area: identity
  topic: One metabolism across several cells
  outcome: supported
  summary: The field profiles and separate laboratory experiments support the trait
    at different scales. The two taxon examples retain their marine and freshwater
    contexts. The freshwater culture is a mixed community.
  target_ids:
  - METPO:1002003
  evidence_ids:
  - source-7
  - source-1
  - source-6
- assessment_id: continuity
  area: graph
  topic: Living responses and electrical measurements
  outcome: supported
  summary: Oxygen withdrawal and cutting change cytochrome redox state in living filaments.
    The centimeter electrode result concerns dried material. Isolated sheaths retain
    conductivity.
  target_ids:
  - METPO:1002003
  evidence_ids:
  - source-9
  - source-5
- assessment_id: material
  area: graph
  topic: Conductive envelope fibers
  outcome: supported
  summary: Redox manipulations, metal localization and spectroscopy support the participation
    of sulfur-coordinated nickel in the conducting network. The molecular current
    path remains open.
  target_ids:
  - METPO:1002003
  evidence_ids:
  - source-22
  - source-15
  - source-16
  - source-17
- assessment_id: chemistry
  area: grounding
  topic: Donor and net products
  outcome: supported
  summary: Hydrogen sulfide names the donor in the formal reaction. Dissolved sulfide
    speciation remains open. Spatially variable sulfate production and whole-community
    sulfate reduction are separate outcomes.
  target_ids:
  - METPO:1002003
  evidence_ids:
  - source-9
  - source-6
  - source-18
- assessment_id: peptides
  area: grounding
  topic: Two subunits in the GS enrichment
  outcome: supported
  summary: Both full reference sequences match the deposited search proteins. Eleven
    and nine distinct assigned peptides support DsrA and DsrB respectively. Coverage
    is partial. No individual subunit is designated as the conductor.
  target_ids:
  - METPO:1002003
  evidence_ids:
  - source-10
  - source-13
  - source-12
  - source-14
  - source-11
  - source-4
  - source-2
  - source-3
- assessment_id: direction
  area: evidence
  topic: Alternative roles for DsrAB
  outcome: supported
  summary: Genomic content and transcription support a role in sulfur metabolism.
    A later model allows reductive catalysis during net oxidation. The two assembly
    accessions and the species used in the comparative proteomics are distinguished.
  target_ids:
  - METPO:1002003
  evidence_ids:
  - source-8
  - source-21
  - source-19
  - source-20
  - source-10
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 27 excerpt occurrences matched original files or indexed abstracts.
    The manifest covers 22 files, with 7 awaiting receipt verification, 15 locally
    imported with publication pending. Each record has its own event history and a
    linked source revision. The check compared generated pages and search entries
    with the written records.
  target_ids:
  - METPO:1002003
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
findings: []
actions: []
links:
- research/cable_bacteria_metabolism-causal-sources-2026-12-16.json
- research/cable_bacteria_metabolism-causal-research-2026-12-16.md
- history/records/cable_bacteria_metabolism/2026-12-16T162423Z-codex-77be8e.yaml
limitations:
- In living filaments the redox measurements cover millimeters. A separate electrical
  study reports conduction over a centimeter in dried material under an applied bias.
- The nickel-bearing fibers participate in conduction. The precise current path, an
  obligatory protein ligand, the terminal oxidase and the role of cytochromes in transport
  remain unresolved.
- DsrA and DsrB peptides support protein detection in an enrichment. They leave the
  direction of catalysis and assembly of the complex open. The reference and transcript
  studies used different genome assemblies.
- Community sulfate turnover includes other organisms. Neither a field profile nor
  the occurrence of the trait in one genus establishes flux in an individual cell.
tags:
- microbiology
- multicellularity
- cable-bacteria
- primary-evidence
```
