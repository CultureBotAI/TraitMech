# How sugar supports both energy metabolism and biosynthesis

- Review: 20261217T084619Z-growth-on-organic-carbon-and-energy
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T22:06:43Z
- Finished UTC: 2026-12-17T08:46:19Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The graph separates two sources of ATP from the routes that supply carbon to amino acids. The use of both energy and carbon from organic molecules defines the trait. A Pgi reaction illustrates one bacterial pathway.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8b7ec0c6356a2f0f9c9ec1d966c8d35ec6b94015.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000636 | data/traits/physiology/chemoheterotrophic.yaml | maintained | chemoheterotrophic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000636 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000636 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000636 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000636 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000636 | The original source check verified 18 retained files and 23 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000636 | The updated records passed graph, predicate and snippet checks. The earlier combined audit also checked grounding, discussion anchors and cross-record identifiers. |
| focused-uniprot | passed | True | METPO:1000636 | The live reference check passed for UniProtKB:P0A6T1. |
| live-abstract-attempt-1 | failed | False | METPO:1000636 | 23 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | METPO:1000636 | 23 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | METPO:1000636 | 23 unresolved. The isotope measurements, pathway diagram and the isomerase description were checked in the original articles. Reference databases supply the reaction forms. The live abstract service returned HTTP 503 across 3 attempts. The final check left 6 references unresolved. The independent source checks below provide the evidence for these excerpts. |

## Scientific And Domain Assessments

### Which carbon enters biomass

identity: supported. Targets: METPO:1000636.

The N47 study separates organic electron donation from the origin of biomass carbon. In its Table 2 and Figure 2 the authors compare labels from organic and inorganic substrates. The two roles can differ.

### What the KT2440 comparison demonstrates

graph: supported. Targets: METPO:1000636.

The taxonomy entry identifies the strain named in the paper. The authors report growth and estimate carbon allocation from the yield on glucose. The study also finds substantial oxidation to gluconate. A Pseudomonas example therefore need not pass through glycolysis in the direction illustrated for E. coli.

### Two sources of ATP

graph: supported. Targets: METPO:1000636.

The bacterial primer describes respiration and mixed-acid fermentation. The flux study distinguishes estimates of substrate-level ATP formation from estimates of respiratory phosphorylation. The two can both contribute under aerobic conditions.

### What the mannitol paper establishes

graph: supported. Targets: METPO:1000636.

The indexed abstract reports purification and properties of two enzymes. It does not establish the source of biomass carbon or a cellular energy balance. The revised example uses assays that directly address carbon allocation and estimates of ATP production.

### How the isomerase was identified

grounding: supported. Targets: METPO:1000636.

The MG1655 paper identifies Pgi by name and EC number. The reviewed record and the single matching K-12 result have the same sequence and locus b4025. MG1655 is a child of K-12. InterPro identifies the family and distinguishes it from an individual sequence.

### Which sugar phosphates the reaction uses

grounding: supported. Targets: METPO:1000636.

The article describes the reversible isomerization. UniProt and GO identify RHEA:11816. The two ChEBI species each have formula C6H11O9P and a charge of minus two. The structural forms come from the reaction annotation. The growth papers did not resolve individual anomers.

### Which observations establish incorporation

graph: supported. Targets: METPO:1000636.

Figure 1 maps expected pathways to products. Figure 3 reports carbon isotope measurements on individual amino acids. The separate flux paper follows sugar carbon into amino acids and other cellular fractions. These observations support organic carbon assimilation without implying a single route for every carbon atom.

### Source coverage and record history

provenance: supported. Targets: METPO:1000636.

All 23 excerpt occurrences matched the retained sources. The manifest covers 18 files, with 15 awaiting receipt verification, 3 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1099/mic.0.001694; https://pmc-oa-opendata.s3.amazonaws.com/PMC13095032.1/PMC13095032.1.xml — Aerobic metabolism | supports | Oxidation of glucose supplies reducing equivalents. Carriers convey electrons to a terminal oxidase. The proton gradient can drive ATP synthase. |
| source-2 | doi:10.1038/s42003-025-08172-y; https://pmc-oa-opendata.s3.amazonaws.com/PMC12137691.1/PMC12137691.1.xml — Introduction | supports | The authors distinguish energy conservation, the electron source and the carbon incorporated into biomass. They treat organotrophy as the choice of organic electron donors. |
| source-3 | doi:10.1038/s42003-025-08172-y; https://pmc-oa-opendata.s3.amazonaws.com/PMC12137691.1/PMC12137691.1.pdf — Page 3, Table 2 | context_only | In the organic tracer comparison the mass plus one signal exceeds mass plus two for all three amino acids listed. The inorganic tracer yields higher mass plus one values for these amino acids. |
| source-4 | source:uniprot:taxonomy-511145-json; https://rest.uniprot.org/taxonomy/511145.json — Scientific name and parent taxon | context_only | Strain MG1655 is a child of Escherichia coli K-12. The parent entry is a suitable reference for the enzyme. The record does not specify a different study strain. |
| source-5 | source:uniprot:P0A6T1-json; https://rest.uniprot.org/uniprotkb/P0A6T1.json — Locus and activity | context_only | The reviewed pgi product has the EC number of the protein in the article. The locus is b4025 and the RefSeq cross-reference is NP_418449.1. |
| source-6 | source:uniprot:ecoli-k12-pgi-reviewed-json; https://rest.uniprot.org/uniprotkb/search — Single reviewed hit | context_only | P0A6T1 has locus b4025 and EC 5.3.1.9. The protein is linked to glycolysis and to RefSeq NP_418449.1. |
| source-7 | source:interpro:IPR001672; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001672/ — Entry type and function | context_only | InterPro designates IPR001672 a family and links it to glucose-6-phosphate isomerase activity. |
| source-8 | source:chebi:58225-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/58225/ — Released compound entry | context_only | The entry gives the formula C6H11O9P and charge of minus two for this sugar phosphate. |
| source-9 | source:chebi:57634-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/57634/ — Released compound entry | context_only | The entry gives the formula C6H11O9P and charge of minus two for this sugar phosphate. |
| source-10 | doi:10.1186/1475-2859-11-87; https://pmc-oa-opendata.s3.amazonaws.com/PMC3778843.1/PMC3778843.1.xml — Introduction and Discussion | supports | The gene pgi encodes phosphoglucose isomerase. The authors identify glucose 6-phosphate as substrate and fructose 6-phosphate as product in the glycolytic direction. |
| source-11 | doi:10.3389/fmicb.2022.840167; https://pmc-oa-opendata.s3.amazonaws.com/PMC9335129.1/PMC9335129.1.xml — Introduction and Figure 1 | supports | The paper identifies the glycolytic enzyme Pgi by gene and EC number and distinguishes an alternative route via the pentose phosphate pathway. |
| source-12 | doi:10.3389/fmicb.2022.840167; https://pmc-oa-opendata.s3.amazonaws.com/PMC9335129.1/PMC9335129.1.pdf — Page 3, Figure 1 | context_only | The authors show how glycolysis, the pentose phosphate pathway and the TCA cycle supply several groups of metabolites. Relative arrow lengths indicate expectations. |
| source-13 | doi:10.1016/j.ymben.2016.11.003; https://pmc.ncbi.nlm.nih.gov/articles/PMC5845445/ — Cell growth | supports | The paper reports biomass yields on the two sugars in the presence and absence of oxygen. The methods name BW21135. |
| source-14 | doi:10.1016/j.ymben.2016.11.003; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, opening and concluding sentences | context_only | The study compares glucose and xylose metabolism in E. coli and quantifies energy and redox balances under different conditions. |
| source-15 | source:ncbi:taxonomy-160488-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — ScientificName, OtherNames and ParentTaxId | context_only | NCBI Taxonomy reports strain 160488 as Pseudomonas putida KT2440 under 303. Pseudomonas alloputida KT2440 is an equivalent name in this entry. |
| source-16 | doi:10.1074/jbc.m115.687749; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Title and abstract | context_only | The study names KT2440 and documents a cyclic route of glucose metabolism. Isotopic flux analysis points to conversion of much of the glucose to gluconate. |
| source-17 | doi:10.1074/jbc.m115.687749; https://pmc.ncbi.nlm.nih.gov/articles/PMC4646247/ — Abstract and interpretation of fluxes | supports | In KT2440 the authors found that most glucose first underwent oxidation to gluconate. |
| source-18 | doi:10.1128/jb.159.3.986-990.1984; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Enzyme identity | context_only | The authors distinguish mannitol phosphate dehydrogenase from the glucitol phosphate enzyme. The two E. coli enzymes have distinct substrate specificity. |

## Limits And Additional Notes

- The isomerase is an example of one route in E. coli. The glucose study in KT2440 describes a different distribution of flux through central metabolism.
- The earlier mannitol evidence was checked at abstract level. The energy contribution of respiration comes from a flux model.
- The specific sugar phosphate forms are the reference reaction convention. The labeling study reports measurements of carbon in biomass.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T084619Z-growth-on-organic-carbon-and-energy
kind: record
repository: culturebotai/TraitMech
title: How sugar supports both energy metabolism and biosynthesis
started_at: '2026-12-16T22:06:43Z'
finished_at: '2026-12-17T08:46:19Z'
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
summary: The graph separates two sources of ATP from the routes that supply carbon
  to amino acids. The use of both energy and carbon from organic molecules defines
  the trait. A Pgi reaction illustrates one bacterial pathway.
source:
  git_revision: 8b7ec0c6356a2f0f9c9ec1d966c8d35ec6b94015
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
    sha256: 81d78ed49948f376f06321a25d55d3cafe94c396ba8e3d7ab265ccaf90ff6c16
    role: context
  - path: app/dashboard/priority.json
    sha256: 91df9847b34e04a0a4fdecf35113a9a7a8e96b0f7d15a0421f1f912109e78011
    role: context
  - path: app/discussions/data.js
    sha256: 0a60357cf457212c00f69da4e82d52622c18b0ad3af0fe2d9bd5cda891151dcb
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/physiology/chemoheterotrophic.yaml
    sha256: 48c6752466fc3ae94eb9386462546bd13a43e8b80549db2561daf9e18f2fcc36
    role: target
  - path: data/traits/physiology/chemoorganoheterotrophic.yaml
    sha256: f18ce57fa604ff3d6c76c1704c1a4b7bd4cc1f9f4c449d15034e081f9269b1ae
    role: context
  - path: data/traits/physiology/chemoorganotrophic.yaml
    sha256: ac1bfd58962d49a3b34712475117ba3202ba8a0b4fc9f3a3d18c86d0ca6912fa
    role: context
  - path: data/traits/physiology/chemotrophic.yaml
    sha256: 88e8ff5ab18b7d06a4ca3e5ca9286f524c85a3400a7988002dfe3bc17583bdcb
    role: context
  - path: data/traits/physiology/heterotrophic.yaml
    sha256: e24b9f402b1afab9f833757edca37013c6e8770b558e1459d578dd64328ef234
    role: context
  - path: data/traits/physiology/organoheterotrophic.yaml
    sha256: 7c94b7f8b5abfd53194156871f6a025045952f7fe0fd2c4380a717d79392f5d9
    role: context
  - path: data/traits/physiology/organotrophic.yaml
    sha256: 8b15c1cb838afaa5f11b9f0929104ec7515e936f1585415787b5da699a72a2b9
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
  - path: history/records/chemoheterotrophic/2026-08-31T104602Z-codex-207515.yaml
    sha256: 1f1bcc57be44a86f8399e81ff071c1a639ebcefa9ec23798eab04ac4832daa70
    role: context
  - path: history/records/chemoheterotrophic/2026-12-17T071104Z-codex-82517d.yaml
    sha256: ecd77047ba1c8b7f7096f459d376e332e9f9664ec33dffffb9b25ca59a87ab70
    role: context
  - path: history/records/chemoorganoheterotrophic/2026-08-22T024137Z-claude-e82064.yaml
    sha256: 85fdd44e86282aba92297ed92dd9d724f87f8f26a937903e50323ca949a78e97
    role: context
  - path: history/records/chemoorganoheterotrophic/2026-08-31T104603Z-codex-533dda.yaml
    sha256: e70309612d613f3b087dee32fa2e1e803764a2c97ca8c84827c4d1dd6edc949b
    role: context
  - path: history/records/chemoorganotrophic/2026-08-31T114602Z-codex-436c12.yaml
    sha256: f4819378d744e75dbcc06a4787b62cb99b1aaa6d1e80306bab6a869aff61a249
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 3c97a46799df2afacb39191c5ae8c129705472d07933051c1baad9f35f415195
    role: context
  - path: pages/category/physiology.html
    sha256: 610f25201175fece37b7a7ab130da3b1749e4fbf364a8f007de5b872628fc12f
    role: context
  - path: pages/data/traits.json
    sha256: e9653f5b1d82f23bea7d3d594156a56c3ac90bf1be5b63275db46bb884a11cc1
    role: context
  - path: pages/traits/physiology/chemoheterotrophic.html
    sha256: e8c4843ce1022800b587a88a0f17397710cf3c1cc2ea5c7c6a4f06da3fa29c75
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: deef1cfc2d5d1e80436874445122cfb79a279f9319d5d44a7988eecf4e9a139b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 3ed9fde76115e2f54db4a5887a46693084f93d7b9012bb789b54256d572624d0
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 131f4de35bdb8d2cabdbce8f769cb80d79b08eb791da26c5ec5dab92b393836d
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: eba7b71b60794da0f65f9737aa62f344194c9fb8163d26548ea7fe0d3170347d
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b9367042752de34795fada926dd56f4dc8ff9f40885c3365d211177731fb4fec
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 68733582ad49605624a1c96598c536d868c0297679b3ca144f2db2a6d89ebf87
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 422caca5e405c81c92732cedebf3ec653e2325352982e3fc783c25e791f9a1b9
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: fe2429ab0700ef3047b9fa9606080dc7755cff32946156b985dec3af21675add
    role: context
  - path: research/aerobic-anoxygenic-phototrophy-causal-sources-2026-12-12.json
    sha256: 3749577c2fc216f0043bc8bc58810368b652886d1cc22b5de2f1adc02f1d9a24
    role: context
  - path: research/aerobic-causal-research-2026-12-12.md
    sha256: 7ef6f94e17466d456dc3f0a29980b9fe2d6a7617eeb1971284b56453e04d89e2
    role: context
  - path: research/aerobic-causal-sources-2026-12-12.json
    sha256: 700a2750e6a2be31cd994f9d7327e441a45008259e2dd66d0b4e4dabf9b1855f
    role: context
  - path: research/chemoheterotrophic-causal-research-2026-12-17.md
    sha256: 4a0a263b75efaf19f337f2740e0119cc7927c0554a7d8fd2ee91b3a904b8d754
    role: context
  - path: research/chemoheterotrophic-causal-sources-2026-12-17.json
    sha256: cb46cfc8fede45270c027ce876f061ea54c59bd36f201b4cbbf96c401ca339b5
    role: context
  - path: research/dmso-causal-sources-2026-12-11.json
    sha256: 586fb7843e57f0f284827f0540bda8e39f81238288ab5424b9da2af524f45ffa
    role: context
  - path: research/metabolism-causal-research-2026-12-12.md
    sha256: 3e8593b9df71d4ef7936721e0654541348a4f2ddcb053dd324643dc8b0dcb9ce
    role: context
  - path: research/metabolism-causal-sources-2026-12-12.json
    sha256: ea343eb1acd0a92cc76677dabc6620cc4d8992bae52d8c9dd2d5a730ee483c82
    role: context
  - path: research/oxphos-causal-research-2026-12-12.md
    sha256: e015d34b15abc00132d80679bdd56540f6ef70e535d7ad4f3072a4d661302e11
    role: context
  - path: research/oxphos-causal-sources-2026-12-12.json
    sha256: 74f727546e7e07e6dc6e4c5ab89207739cf5eb3eee229939d1d90091a1930ee4
    role: context
  - path: research/phagocytosis-causal-sources-2026-12-14.json
    sha256: ed3a1d7fed73fe99ec14364e4c46d056d4abad8cf2cc00811b2d1a16acd060e6
    role: context
  - path: research/photoheterotrophic-causal-research-2026-12-12.md
    sha256: 7e6519579406762d884899e0a6906869d65aed16c5cdd2a87b9d8ac2f4bb9f53
    role: context
  - path: research/photoheterotrophic-causal-sources-2026-12-12.json
    sha256: 82957ccbfba3cf7130439ef46b455635d33aa3780eae8e696ae8090a4c1251b0
    role: context
  - path: research/photoorganoheterotrophic-causal-research-2026-12-12.md
    sha256: 0bcfa7121c9635cd68438a4019ddb8117514e53e376dfd2d54c47934e2507b68
    role: context
  - path: research/photoorganoheterotrophic-causal-sources-2026-12-12.json
    sha256: ebdeff745d0f3d2c02fee2b8c646358d09db3c1e9e4d22495de6493b593927b3
    role: context
  - path: research/phototrophic-causal-sources-2026-12-12.json
    sha256: f3053e30ffb7f403405fe2e7627a26c0963a707927a1a186e69fb8d9a390e67d
    role: context
  - path: research/respiration-causal-research-2026-12-12.md
    sha256: db5a26e6e006ba6fee506ea751c60a6b67bb2403153d10318912204209d39030
    role: context
  - path: research/respiration-causal-sources-2026-12-12.json
    sha256: ef1ea67fd2e881b26ce045060509c396bdb750c0a2791845baf1149846e0438c
    role: context
  - path: research/three-hydroxypropionate-bicycle-causal-sources-2026-12-12.json
    sha256: f6fcd2fd78a3e701e230a2a2a98b544445cda205073c0322facca9a5e7621f1d
    role: context
  - path: research/three-hydroxypropionate-four-hydroxybutyrate-causal-sources-2026-12-12.json
    sha256: a60aa0bd1fd046d179d2cb4aa3a80896242573d0524f44903e7cc362c7a2f87d
    role: context
  - path: research/traits/environment/extreme_hyperthermophilic-deep-research-falcon.md
    sha256: f2329ea4ed1800b1d27535955cf19c6f5bbadc0ad5894460840201fddab2a0af
    role: context
  - path: research/traits/environment/facultatively_acidophilic-deep-research-falcon.md
    sha256: befabd655371153fb4506a76d90899d468d470644d0a44b9bd8f501f18e46719
    role: context
  - path: research/traits/environment/microaerotolerant-deep-research-falcon.md
    sha256: bdebcec9da0b72c05b4f211242d2ad4ae62bde1e63327ffb63234789d5f4d704
    role: context
  - path: research/traits/environment/nacl_delta-deep-research-falcon.md
    sha256: d9eac78ee213a4dc9648fbcbf8fb49730701eabdddbff5baf4459e1a7e89cfda
    role: context
  - path: research/traits/metabolism/acetogenesis-deep-research-falcon.md
    sha256: aedfc63b2c3e312527f9a3f0df5a5d9b159a824c283fb22c07bc2297e7d8e460
    role: context
  - path: research/traits/metabolism/aerobic_respiration-deep-research-falcon.md
    sha256: e2e3062f2c310e5f438c01eea2cdc0b4e34326ab0e47e00a8f50d38e28c4b8ef
    role: context
  - path: research/traits/metabolism/aerobic_respiration-edison-literature-protein-taxon-pilot-meta.yaml
    sha256: 3c3cfd501f9fbe33f90944cd1db892ec85efd1e92aaa7a592026a4bb58ea606a
    role: context
  - path: research/traits/metabolism/carbon_fixation-deep-research-falcon.md
    sha256: 8342c5b0fd79ba3376826555388ba98f9bbf2139b3865369289fed9fc000e1a4
    role: context
  - path: research/traits/metabolism/denitrification-deep-research-falcon.md
    sha256: d84320369a2ecbe0a972cfd28dc6cbfd3f7f7249af0c4aa7b5bc8cd3cdd0d2e9
    role: context
  - path: research/traits/metabolism/dicarboxylate_four_hydroxybutyrate_cycle-deep-research-falcon.md
    sha256: ec228125a053247b8b732c2cd957c5e86a2faba4e123e829198d3240b2c30e5c
    role: context
  - path: research/traits/metabolism/dissimilatory_manganese_reduction-deep-research-falcon.md
    sha256: 5a41e60792774cd56215785c4abb0238e4ef87b892f5aaf89ea58bf8b0298a90
    role: context
  - path: research/traits/metabolism/electron_transfer-deep-research-falcon.md
    sha256: 796bd8d89fcdf7933dccf1d1beeb55c811e39ebaaedd2282629413f3ed159aa4
    role: context
  - path: research/traits/metabolism/respiration-deep-research-falcon.md
    sha256: d7e48eecdfc2ed624424f1218c566f1c74921789aa13cf540372678d7ddcf57f
    role: context
  - path: research/traits/metabolism/wood_ljungdahl_pathway-deep-research-falcon.md
    sha256: 41ea6b687c8d5ec828ee5d7eac86be88efb54047511c9f99853c7f1b360405ed
    role: context
  - path: research/traits/morphology/gas_vesicle-deep-research-falcon.md
    sha256: a81fd08fc3f7459db4dba16a542ec449adf2e068b7c8dc36895aaab4bcb48d6d
    role: context
  - path: research/traits/morphology/heterocyst-deep-research-falcon.md
    sha256: be35462d1cd193bb0768dea2c33290fbfe867dcd50228e55c3b084f683584861
    role: context
  - path: research/traits/morphology/sulfur_globule-deep-research-falcon.md
    sha256: 989fc28727c9d1f4ef8c7a8b6e1b7505b9b9b174ff5a1ebf9cf882554f30571a
    role: context
  - path: research/traits/physiology/autotrophic-deep-research-falcon.md
    sha256: e8b2d51357f6121f37ef0a720f32d6fda59b4b27d6e50d498b846c18666e8a6f
    role: context
  - path: research/traits/physiology/chemoheterotrophic-deep-research-falcon.md
    sha256: 7dc6a613e8d3102770bfcf3b12dd3f72864edd3e7bbe7f376933940b14a36b58
    role: context
  - path: research/traits/physiology/chemolithoheterotrophic-deep-research-falcon.md
    sha256: b51af77c071d1242580b933d595dedc9fec7ab78ad522745140f4ff1b27feaf2
    role: context
  - path: research/traits/physiology/chemolithotrophic-deep-research-falcon.md
    sha256: acccab940e50f3e45a87200281c9c507c9324f5c9981ff65869c17abf951971d
    role: context
  - path: research/traits/physiology/chemoorganoheterotrophic-deep-research-falcon.md
    sha256: 199ee4c9ac7b6daaf3d1d1febdc1305eab59a2a45c5db4d81345bd07de078db9
    role: context
  - path: research/traits/physiology/chemoorganotrophic-deep-research-falcon.md
    sha256: 49be77196d6089056d193f04c0317dae9ca9f17ff824d2002f592807de7fc475
    role: context
  - path: research/traits/physiology/chemotrophic-deep-research-falcon.md
    sha256: 82540367a5d65a57111a5997ec1408ef772d76d3c04d46755a0fc8491f33663d
    role: context
  - path: research/traits/physiology/dormancy-deep-research-falcon.md
    sha256: 9ceda2bc5429e20d987cd362bd194047f54c964327a01a0ce25ef2bb0b232f45
    role: context
  - path: research/traits/physiology/heterotrophic-deep-research-falcon.md
    sha256: 9e12fb2940d10ba6dd935746ca310daa01550f053ebdaf20d1b4088f4eca5178
    role: context
  - path: research/traits/physiology/lithoautotrophic-deep-research-falcon.md
    sha256: fe809b468adc1ba1fd5acd192e63e69c4a9b86040c59b21161f65b92ebff15e8
    role: context
  - path: research/traits/physiology/lithoheterotrophic-deep-research-falcon.md
    sha256: 9658a23e6acbbc6f15351fa0aeda834770c0b09d5cdee56329257a14192c48f3
    role: context
  - path: research/traits/physiology/lithotrophic-deep-research-falcon.md
    sha256: 55264a779fc1e9badbf78a7e8761af55814b0f30b257a42faa186ae8e47a1af6
    role: context
  - path: research/traits/physiology/mixotrophic-deep-research-falcon.md
    sha256: b81062244fc3208369cd4cfe1ff486084b79d6148099752a6435ec4acaf3d47f
    role: context
  - path: research/traits/physiology/nutrient_adaptation-deep-research-falcon.md
    sha256: ebda338359e6e220e4060eda883cea5a2b6f8500f431c4015634dbd7e74741f4
    role: context
  - path: research/traits/physiology/oligotrophic-deep-research-falcon.md
    sha256: e6fa641f2fec5ce37472fe6d534987ce913991311d6b66526b822d806d9c07f0
    role: context
  - path: research/traits/physiology/organoheterotrophic-deep-research-falcon.md
    sha256: 1ac9a269b8803bc23eeea56057d9bb0fddd674f6568cbb2be38b648a8387da09
    role: context
  - path: research/traits/physiology/organotrophic-deep-research-falcon.md
    sha256: 2ce3e9c1a599e6d1bef3ffbd50b4acbb252ecea6e4e5702d2394ce5d8eaf479d
    role: context
  - path: research/traits/physiology/photoheterotrophic-deep-research-falcon.md
    sha256: 50952fdef6b1c63e9694827e080f18edc59f9d26e484ad245e50d7d3aa809446
    role: context
  - path: research/traits/physiology/photoorganoheterotrophic-deep-research-falcon.md
    sha256: afa7a5b610815b04abae0ecdeef176080804dbc85a61e819cba8571312e4002f
    role: context
  - path: research/traits/physiology/phototrophic-deep-research-falcon.md
    sha256: b2128f1d1d27e45e043898112f839ec28162cdf0f4afd5af8b25e186ceedde85
    role: context
  - path: research/traits/physiology/trophic_type-deep-research-falcon.md
    sha256: 33a07c3fa89e9e8f92a38b381676ceabd2c3c92f388990b061f03e604cb643c3
    role: context
  - path: research/traits/upper/biological_process-deep-research-falcon.md
    sha256: 9fde45ef6544bae54779142c28e77d597c6ce8e7d88072f95c096803d888a17f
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
  path: data/traits/physiology/chemoheterotrophic.yaml
  target_id: METPO:1000636
  label: chemoheterotrophic
  ownership_note: Check energy conservation and assimilation of organic carbon and
    reassess the mannitol example.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000636
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: Purification of an individual mannitol enzyme does not demonstrate carbon
      allocation or ATP formation during growth. The mannitol study remains a check
      on the scope of the old example.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000636
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000636
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000636
  command: uv run --offline python .temp/causal-20261210/inspect_nutrition_final_v3.py
    nutrition v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000636
  command: uv run --offline python .temp/causal-20261210/verify_nutrition_products_v3.py
    nutrition v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The original source check verified 18 retained files and 23 excerpt occurrences
    for this record.
  target_ids:
  - METPO:1000636
  command: uv run --offline python .temp/causal-20261210/verify_nutrition_carbon_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: The updated records passed graph, predicate and snippet checks. The earlier
    combined audit also checked grounding, discussion anchors and cross-record identifiers.
  target_ids:
  - METPO:1000636
  command: uv run --offline python .temp/causal-20261210/verify_cotoxid_coupling_v1.py
    nutrition v2 test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P0A6T1.
  target_ids:
  - METPO:1000636
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/chtgrowth-canary-v2 --out .temp/causal-20261210/chtgrowth-canary-uniprot-v2.tsv
    --accession P0A6T1
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 23 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000636
  command: just verify-snippets --record .temp/causal-20261210/chtgrowth-record-draft-v2.yaml
    --out .temp/causal-20261210/chtgrowth-live-snippets.tsv --delay 327
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 23 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000636
  command: just verify-snippets --record .temp/causal-20261210/chtgrowth-record-draft-v2.yaml
    --out .temp/causal-20261210/chtgrowth-live-snippets-v2.tsv --delay 491
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 23 unresolved. The isotope measurements, pathway diagram and the isomerase
    description were checked in the original articles. Reference databases supply
    the reaction forms. The live abstract service returned HTTP 503 across 3 attempts.
    The final check left 6 references unresolved. The independent source checks below
    provide the evidence for these excerpts.
  target_ids:
  - METPO:1000636
  command: just verify-snippets --record .temp/causal-20261210/chtgrowth-record-draft-v2.yaml
    --out .temp/causal-20261210/chtgrowth-live-snippets-v3.tsv --delay 655
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: doi:10.1099/mic.0.001694
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13095032.1/PMC13095032.1.xml
    — Aerobic metabolism
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: supports
  summary: Oxidation of glucose supplies reducing equivalents. Carriers convey electrons
    to a terminal oxidase. The proton gradient can drive ATP synthase.
  snapshot_sha256: 3b1e1edf1e6b4adc7202abaeabd367147214b10bbd6d7ad3da28337387c03901
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s42003-025-08172-y
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12137691.1/PMC12137691.1.xml
    — Introduction
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: supports
  summary: The authors distinguish energy conservation, the electron source and the
    carbon incorporated into biomass. They treat organotrophy as the choice of organic
    electron donors.
  snapshot_sha256: 8eb8279e69a79a16c8def522045cda4fe4e5f076a7ca95857f1590032ae67afd
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1038/s42003-025-08172-y
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12137691.1/PMC12137691.1.pdf
    — Page 3, Table 2
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: context_only
  summary: In the organic tracer comparison the mass plus one signal exceeds mass
    plus two for all three amino acids listed. The inorganic tracer yields higher
    mass plus one values for these amino acids.
  snapshot_sha256: da8aace7f15cb706f1e88fd912ad2acff0ac5a667968bcfca05774773d00fd63
- evidence_id: source-4
  kind: database
  reference: source:uniprot:taxonomy-511145-json
  locator: https://rest.uniprot.org/taxonomy/511145.json — Scientific name and parent
    taxon
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: context_only
  summary: Strain MG1655 is a child of Escherichia coli K-12. The parent entry is
    a suitable reference for the enzyme. The record does not specify a different study
    strain.
  snapshot_sha256: 8c7240ff98ba3f1a09ede2ff2d6f6f3e61d4b7de276f8126112586f92685c931
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P0A6T1-json
  locator: https://rest.uniprot.org/uniprotkb/P0A6T1.json — Locus and activity
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: context_only
  summary: The reviewed pgi product has the EC number of the protein in the article.
    The locus is b4025 and the RefSeq cross-reference is NP_418449.1.
  snapshot_sha256: 4aafb9be823689db7f4eb165ce7f29285ec14c93939e555497a7b7b503b3f07b
- evidence_id: source-6
  kind: database
  reference: source:uniprot:ecoli-k12-pgi-reviewed-json
  locator: https://rest.uniprot.org/uniprotkb/search — Single reviewed hit
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: context_only
  summary: P0A6T1 has locus b4025 and EC 5.3.1.9. The protein is linked to glycolysis
    and to RefSeq NP_418449.1.
  snapshot_sha256: d76866e39e5fefaf91eea651a80d13a2fa02e11c3c4da03b9cdac917498fdd67
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR001672
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001672/ — Entry type
    and function
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: context_only
  summary: InterPro designates IPR001672 a family and links it to glucose-6-phosphate
    isomerase activity.
  snapshot_sha256: cbd321f1bd4ec3743cf53a25f6d1576e25f53ca1632d3700671caf3a53550c75
- evidence_id: source-8
  kind: database
  reference: source:chebi:58225-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/58225/ — Released
    compound entry
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: context_only
  summary: The entry gives the formula C6H11O9P and charge of minus two for this sugar
    phosphate.
  snapshot_sha256: dbb34ce32d740d58c9c02f460ccab4152fdf603b1bc1f5c866ed86b7060ce71b
- evidence_id: source-9
  kind: database
  reference: source:chebi:57634-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/57634/ — Released
    compound entry
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: context_only
  summary: The entry gives the formula C6H11O9P and charge of minus two for this sugar
    phosphate.
  snapshot_sha256: 21625d93e5a4b104dff936340adad882fc0ccc7dee4e096e3a159eed1cc4612c
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1186/1475-2859-11-87
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3778843.1/PMC3778843.1.xml
    — Introduction and Discussion
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: supports
  summary: The gene pgi encodes phosphoglucose isomerase. The authors identify glucose
    6-phosphate as substrate and fructose 6-phosphate as product in the glycolytic
    direction.
  snapshot_sha256: 847da415abcda5a68251e187330b68b8349b337311ca5e4599f003ea2d4cf69c
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.3389/fmicb.2022.840167
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9335129.1/PMC9335129.1.xml
    — Introduction and Figure 1
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: supports
  summary: The paper identifies the glycolytic enzyme Pgi by gene and EC number and
    distinguishes an alternative route via the pentose phosphate pathway.
  snapshot_sha256: 50090ddc7b45a91d4b7fee3ba1898b3ebe05033826ee548dc879c091c90e4704
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.3389/fmicb.2022.840167
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9335129.1/PMC9335129.1.pdf
    — Page 3, Figure 1
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: context_only
  summary: The authors show how glycolysis, the pentose phosphate pathway and the
    TCA cycle supply several groups of metabolites. Relative arrow lengths indicate
    expectations.
  snapshot_sha256: a113e3c1fe675dc45d92146734071dfccf7ad83fb61fc30d5ff00512a8fd05d2
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1016/j.ymben.2016.11.003
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5845445/ — Cell growth
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: supports
  summary: The paper reports biomass yields on the two sugars in the presence and
    absence of oxygen. The methods name BW21135.
  snapshot_sha256: 4734a6e2184c52ea17aadc719529c0f51b40e952d664387464afe85369a76f6b
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1016/j.ymben.2016.11.003
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, opening
    and concluding sentences
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: context_only
  summary: The study compares glucose and xylose metabolism in E. coli and quantifies
    energy and redox balances under different conditions.
  snapshot_sha256: 90d294a0194be8b97a7001f54ce4a16504f81ee04cbe9cbe074fd8ee26617893
- evidence_id: source-15
  kind: database
  reference: source:ncbi:taxonomy-160488-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — ScientificName,
    OtherNames and ParentTaxId
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: context_only
  summary: NCBI Taxonomy reports strain 160488 as Pseudomonas putida KT2440 under
    303. Pseudomonas alloputida KT2440 is an equivalent name in this entry.
  snapshot_sha256: c488474850621b344f1aa7766c97a0269bab3fb74783da9c859c19327e9e4424
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1074/jbc.m115.687749
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Title and abstract
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: context_only
  summary: The study names KT2440 and documents a cyclic route of glucose metabolism.
    Isotopic flux analysis points to conversion of much of the glucose to gluconate.
  snapshot_sha256: 4e0b79d3881b47e738aa7b6ab96bbf6c93d39a6f78c40e284aa06425bfdc3393
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.1074/jbc.m115.687749
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4646247/ — Abstract and interpretation
    of fluxes
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: supports
  summary: In KT2440 the authors found that most glucose first underwent oxidation
    to gluconate.
  snapshot_sha256: 40e8e9b8bdc748189b93440db4736f95b85a2f90df73991a9eaaa6f9b256d8e8
- evidence_id: source-18
  kind: primary_source
  reference: doi:10.1128/jb.159.3.986-990.1984
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Enzyme identity
  accessed_at: '2026-12-17T07:06:14.650303Z'
  support: context_only
  summary: The authors distinguish mannitol phosphate dehydrogenase from the glucitol
    phosphate enzyme. The two E. coli enzymes have distinct substrate specificity.
  snapshot_sha256: 66886e05d0994ffbd76146e1cdafaac5b581785dc66f58185b3c469e6212d9b5
assessments:
- assessment_id: criteria
  area: identity
  topic: Which carbon enters biomass
  outcome: supported
  summary: The N47 study separates organic electron donation from the origin of biomass
    carbon. In its Table 2 and Figure 2 the authors compare labels from organic and
    inorganic substrates. The two roles can differ.
  target_ids:
  - METPO:1000636
  evidence_ids:
  - source-2
  - source-3
- assessment_id: strain
  area: graph
  topic: What the KT2440 comparison demonstrates
  outcome: supported
  summary: The taxonomy entry identifies the strain named in the paper. The authors
    report growth and estimate carbon allocation from the yield on glucose. The study
    also finds substantial oxidation to gluconate. A Pseudomonas example therefore
    need not pass through glycolysis in the direction illustrated for E. coli.
  target_ids:
  - METPO:1000636
  evidence_ids:
  - source-15
  - source-17
  - source-16
- assessment_id: energy
  area: graph
  topic: Two sources of ATP
  outcome: supported
  summary: The bacterial primer describes respiration and mixed-acid fermentation.
    The flux study distinguishes estimates of substrate-level ATP formation from estimates
    of respiratory phosphorylation. The two can both contribute under aerobic conditions.
  target_ids:
  - METPO:1000636
  evidence_ids:
  - source-1
  - source-13
  - source-14
- assessment_id: control
  area: graph
  topic: What the mannitol paper establishes
  outcome: supported
  summary: The indexed abstract reports purification and properties of two enzymes.
    It does not establish the source of biomass carbon or a cellular energy balance.
    The revised example uses assays that directly address carbon allocation and estimates
    of ATP production.
  target_ids:
  - METPO:1000636
  evidence_ids:
  - source-18
  - source-13
- assessment_id: enzyme
  area: grounding
  topic: How the isomerase was identified
  outcome: supported
  summary: The MG1655 paper identifies Pgi by name and EC number. The reviewed record
    and the single matching K-12 result have the same sequence and locus b4025. MG1655
    is a child of K-12. InterPro identifies the family and distinguishes it from an
    individual sequence.
  target_ids:
  - METPO:1000636
  evidence_ids:
  - source-11
  - source-4
  - source-5
  - source-6
  - source-7
- assessment_id: reaction
  area: grounding
  topic: Which sugar phosphates the reaction uses
  outcome: supported
  summary: The article describes the reversible isomerization. UniProt and GO identify
    RHEA:11816. The two ChEBI species each have formula C6H11O9P and a charge of minus
    two. The structural forms come from the reaction annotation. The growth papers
    did not resolve individual anomers.
  target_ids:
  - METPO:1000636
  evidence_ids:
  - source-5
  - source-8
  - source-9
  - source-10
- assessment_id: precursors
  area: graph
  topic: Which observations establish incorporation
  outcome: supported
  summary: Figure 1 maps expected pathways to products. Figure 3 reports carbon isotope
    measurements on individual amino acids. The separate flux paper follows sugar
    carbon into amino acids and other cellular fractions. These observations support
    organic carbon assimilation without implying a single route for every carbon atom.
  target_ids:
  - METPO:1000636
  evidence_ids:
  - source-11
  - source-12
  - source-13
  - source-14
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 23 excerpt occurrences matched the retained sources. The manifest covers
    18 files, with 15 awaiting receipt verification, 3 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000636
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
findings: []
actions: []
links:
- research/chemoheterotrophic-causal-sources-2026-12-17.json
- research/chemoheterotrophic-causal-research-2026-12-17.md
- history/records/chemoheterotrophic/2026-12-17T071104Z-codex-82517d.yaml
limitations:
- The isomerase is an example of one route in E. coli. The glucose study in KT2440
  describes a different distribution of flux through central metabolism.
- The earlier mannitol evidence was checked at abstract level. The energy contribution
  of respiration comes from a flux model.
- The specific sugar phosphate forms are the reference reaction convention. The labeling
  study reports measurements of carbon in biomass.
tags:
- microbiology
- microbial-physiology
- chemoheterotrophic
- primary-evidence
```
