# Which observations establish a loss of self-propulsion?

- Review: 20261226T103452Z-nonmotile-alga-passive-spreading
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T10:26:39Z
- Finished UTC: 2026-12-26T10:34:52Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The algal observations support loss of swimming when flagellar assembly ends at the transition zone. The bacterial evidence distinguishes passive sliding from self-propulsion. The revision removes three links that reversed the effect of losing a structure and separates slower swimming from the absence of swimming.

## Scope And Provenance

Check both replacement graphs, the protein assignment, the two new soil examples, all 14 new excerpts and the logical direction of the older graph.

Selection: The previous graph assigned the wrong direction to loss of propulsion and combined reduced movement with an absence of motility. The archived sources allow a specific test of the distinction.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 24f3c64e54f90db8d2ef1c0f237cfd7ff54b9cec.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000703 | data/traits/morphology/non_motile.yaml | maintained | non motile |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000703 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000703 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000703 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000703 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000703 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000703 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000703 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000703 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000703 | The maintained command completed successfully. |
| ground nodes | passed | True | METPO:1000703 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000703 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000703 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000703 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000703 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000703 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000703 | The maintained command completed successfully. |
| validate history | passed | True | METPO:1000703 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000703 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | METPO:1000703 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | METPO:1000703 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | METPO:1000703 | All 320 focused tests passed, including swimming, UniProt grounding, example and graph audits, evidence checks and rendering. |
| history recheck | passed | True | METPO:1000703 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000703 | The individual record passed strict validation. |
| canonical structure | passed | True | METPO:1000703 | The corpus example audit passed with ontology resolution disabled. Both new species names and ranks matched the archived NCBI taxonomy records. The algal protein source matched the UniProt taxonomy record. |
| candidate | passed | True | METPO:1000703 | The isolated record passed the connectivity, citation, predicate, grounding, snippet and physical scope checks. All 14 new excerpts matched the archived article text, captions or abstracts. The graph audit produced the same findings across the corpus before and after this change. The two soil examples passed the example check with their archived taxonomy records. |
| product comparison | passed | True | METPO:1000703 | The page matches the seven nodes and five edges across the two graphs. The record and its rendered form agree on each protein, example and evidence item. The revised record has zero findings in the evidence snippet report. |
| archived protein | passed | True | METPO:1000703 | The maintained UniProt auditor used the unreviewed A8JCJ2 snapshot to check the new use. The entry version, sequence version and species match. The 611 previous uses were retained. Only the number of records using this accession changed for existing rows. |
| qc | passed | True | METPO:1000703 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | METPO:1000703 | The 103 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Does a change in position establish motility?

identity: supported. Targets: METPO:1000703.

An individual cell can move because a growing colony pushes it along a surface. The two reviews describe this as passive sliding. By contrast, a slow swimmer can still propel itself. Table II of Myster et al. reports 72.3 µm/s in cells lacking I1. This comparison rules out treating reduced speed alone as a loss of motility.

### Which observations support the new bacterial examples?

grounding: supported. Targets: METPO:1000703.

The species accounts explicitly report nonmotility in Yaniella soli JSM 070026 and Lactovum miscens anNAG3. NCBI Taxonomy gives the same species names for 587739 and 190387. The accounts identify the isolates. Neither establishes a lack of a particular locomotor structure or passive sliding.

### How can the reference protein be identified despite its generic name?

grounding: supported. Targets: METPO:1000703.

The two reported peptides each match only A8JCJ2 across the 18,840 proteins in UP000006906. The locus in two independent tables agrees with the reference entry. Entity 1 of 8BD7 identifies IFT88 and matches all 782 reference residues. The older sequence differs at one residue. These checks support the subunit assignment while leaving stock identity open.

### Which way does the effect on flagellar assembly run?

graph: supported. Targets: METPO:1000703.

Pazour et al. report structurally normal basal bodies with short stubs. Functional IFT88 prevents this defect. Figure 5 distinguishes the motility score by microscopy from the molecular comparison. Progeny without the wild-type gene were nonmotile and the complemented lines swam again. The short remnants cannot perform the normal paired stroke.

### How far does the algal evidence extend?

scope: supported. Targets: METPO:1000703.

The study concerns swimming in the affected cells. Wood et al. measured whether daughter cells escaped the mother wall. Release alone cannot establish that the cells swam. The protein source is a normally motile alga and is not listed as a canonical nonmotile species. The evidence does not transfer the algal mechanism to the bacteria.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| ift88entry | source:uniprot:Q9FPW0-json; https://rest.uniprot.org/uniprotkb/Q9FPW0.json — UniProtKB Q9FPW0, accession and full sequence. | supports | The earlier algal IFT88 sequence has 782 residues. It has serine at 325 where A8JCJ2 has proline. The sequence difference is separate from the absence of functional IFT88 in the experiment. |
| iftrefentry | source:uniprot:A8JCJ2-json; https://rest.uniprot.org/uniprotkb/A8JCJ2.json — UniProtKB A8JCJ2, organism, ORF name, sequence, version and proteome link. | supports | The generic entry label is preserved. The reference lists CHLRE_07g335750v5, species 3055 and proteome UP000006906. The entry is unreviewed, version 98 and sequence version 1. |
| iftpdb | source:rcsb:8BD7-polymer-entity-1-json; https://data.rcsb.org/rest/v1/core/polymer_entity/8BD7/1 — PDB 8BD7, entity 1, polymer name, organism, accession mapping and full polymer sequence. | supports | The entry identifies IFT88 from Chlamydomonas reinhardtii and maps it to A8JCJ2. All 782 residues of the deposited sequence match. This comparison does not imply that each residue was resolved or that all the strains share one sequence. |
| ift88xml | doi:10.1083/jcb.151.3.709; https://pmc-oa-opendata.s3.amazonaws.com/PMC2185580.1/PMC2185580.1.xml — Pazour et al. (2000), abstract, Results on identity, ultrastructure and restoration of swimming, and captions to Figures 2, 3 and 5. | supports | Cells with impaired assembly retain basal bodies and short stubs. Progeny lacking wild-type IFT88 were nonmotile by microscopy. Swimming returned in complemented lines. The two reported peptides provide a check on the identity of the subunit. The figure captions and text were checked. The XML does not establish the image details independently. |
| locus2017xml | doi:10.1186/s13007-017-0183-5; https://pmc-oa-opendata.s3.amazonaws.com/PMC5430608.1/PMC5430608.1.xml — Cheng et al. (2017), Table 1, row DB23-09. | supports | The authors assign intraflagellar transport protein 88 to Cre07.g335750. This supports the locus identity independently of the generic label. |
| peptides2016xml | doi:10.1091/mbc.E16-03-0191; https://pmc-oa-opendata.s3.amazonaws.com/PMC4966982.1/PMC4966982.1.xml — Reck et al. (2016), Table 2, IFT88 row. | supports | The flagellar protein inventory maps IFT88 to the same locus. It does not test the swimming phenotype in the earlier paper. |
| cc503retry | source:uniprot:UP000006906-protein-fasta; https://rest.uniprot.org/uniprotkb/stream?query=%28proteome%3AUP000006906%29&amp;format=fasta — UniProtKB UP000006906, all 18,840 reference protein sequences, organism fields and two peptide matches. | supports | Each peptide reported by Pazour et al. matches only A8JCJ2. The reference sequence and the locus in its FASTA header agree with the entry. |
| ectosomes2013xml | doi:10.1016/j.cub.2013.04.019; https://pmc-oa-opendata.s3.amazonaws.com/PMC3850760.1/PMC3850760.1.xml — Wood et al. (2013), text on hatching of IFT88 sporangia and strain description. | context_only | The authors report release of the daughters when the wall is digested. Hatching and swimming are separate outcomes. Release alone cannot establish recovery of self-propulsion. |
| chlamytaxon | source:uniprot:taxonomy:3055:json; https://rest.uniprot.org/taxonomy/3055.json — UniProt taxonomy, active identifier, rank and species name. | supports | NCBITaxon:3055 is Chlamydomonas reinhardtii. It identifies the protein source. The normal species swims. |
| lactovum | doi:10.1016/j.resmic.2004.06.006; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=15567280&amp;retmode=xml — Matthies et al., indexed species description, PMID 15567280, scientific abstract. | supports | The authors identify the forest floor isolate anNAG3 as Lactovum miscens and report that its cells were nonmotile. This is an observation of the phenotype. |
| soilsoli | doi:10.1007/s10482-010-9453-1; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=20461464&amp;retmode=xml — Chen et al., indexed species description, PMID 20461464, scientific abstract. | supports | The authors describe Yaniella soli JSM 070026 as nonmotile and identify the forest soil isolate as the type strain. |
| mobnames | source:ncbi:taxonomy-movement-and-cell-morphology-species-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=504483,88058,269144,587739,190387,2725557&amp;retmode=xml — NCBI Taxonomy, scientific names and species ranks for 587739 and 190387. | supports | Both names match the primary descriptions. These are species identifiers. The strain designations come from the respective publications. |
| moveoverview | doi:10.1038/s41579-021-00626-4; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=34548639&amp;retmode=xml — Wadhwa and Berg, review abstract on surfaces and colony growth. | context_only | A growing colony can push nonmotile cells over a surface. A change of position need not reflect movement under a cell’s own power. |
| passive | doi:10.1111/1462-2920.13741; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=28370801&amp;retmode=xml — Hölscher and Kovács, review abstract on passive sliding. | context_only | Division can exert a pushing force on adjacent cells. The review also identifies other contributing factors. Neither cited soil isolate is assigned this behavior. |
| myster1999xml | doi:10.1083/jcb.146.4.801; https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.xml — Myster et al. (1999), Table II, outer arms present. | context_only | Cells lacking inner arm I1 still swam. The average speed of pf9-3 was 72.3 µm/s compared with 150.3 µm/s for wild type. Reduced speed alone cannot establish nonmotility. |
| swim2021xml | doi:10.1038/s41598-020-79887-7; https://pmc-oa-opendata.s3.amazonaws.com/PMC7801662.1/PMC7801662.1.xml — Coppola and Kantsler (2021), Introduction and Figure 2a caption. | supports | The normal alga uses both flagella for a breaststroke. The authors measured wild-type swimming speed after the pump stopped. Their comparison does not concern loss of IFT88. |

## Limits And Additional Notes

- The mechanism applies to the affected algal cells in liquid. It makes no claim about other locomotion modes, a species-wide absence of motility or a molecular cause in the bacterial examples.
- The two soil observations and the two reviews of sliding were checked in indexed abstracts. The algal paper was checked in XML including figure captions. No new reading of the original image panels is claimed.
- The definition source, first evidence item and first two bacterial examples remain as previously recorded and were not independently reverified here.
- Fifteen earlier library receipts show publication pending. The remaining registration was not verified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T103452Z-nonmotile-alga-passive-spreading
kind: record
repository: CultureBotAI/TraitMech
title: Which observations establish a loss of self-propulsion?
started_at: '2026-12-26T10:26:39Z'
finished_at: '2026-12-26T10:34:52Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the archived text and captions, checked
    the independent locus and protein assignments, and checked the direction of each
    link against the saved record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The algal observations support loss of swimming when flagellar assembly ends
  at the transition zone. The bacterial evidence distinguishes passive sliding from
  self-propulsion. The revision removes three links that reversed the effect of losing
  a structure and separates slower swimming from the absence of swimming.
scope:
  description: Check both replacement graphs, the protein assignment, the two new
    soil examples, all 14 new excerpts and the logical direction of the older graph.
  selection: The previous graph assigned the wrong direction to loss of propulsion
    and combined reduced movement with an absence of motility. The archived sources
    allow a specific test of the distinction.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000703
  exclusions:
  - target: Definition source, original first excerpt and two earlier examples
    reason: These fields remain unchanged and were outside the new evidence review.
  - target: Mechanisms in bacteria and additional modes of locomotion
    reason: The bacterial descriptions establish the phenotype. The algal study addresses
      a particular failure of swimming.
source:
  git_revision: 24f3c64e54f90db8d2ef1c0f237cfd7ff54b9cec
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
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
    sha256: 92e1be9cd303311062789bb52cdca164c54f5d9d8f467a29a51ad3e285270fcd
    role: context
  - path: app/dashboard/priority.json
    sha256: 719534de3fd187ed322501e7f64f90a6e2189ac98463da7fb8ff60f518cf7c85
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
    sha256: 3518bc6f7f42817268ff0de650dd4f052fe0a41a97ce0021753b7bf7fbfdab0c
    role: context
  - path: data/traits/morphology/motile.yaml
    sha256: 30a0170e8c345d8cff5af44132079765d6b1315a8529a0c8113ce6b996b14c0a
    role: context
  - path: data/traits/morphology/motility.yaml
    sha256: 9ed3f6793e6685dc63ef88ea0a01f5d1551f35bbcba289a7449b2efe33ef8147
    role: context
  - path: data/traits/morphology/non_motile.yaml
    sha256: 078d2415243f07037ccf7436389b7ccdb49b16a8007a0812baeb5a0ef4d1d819
    role: target
  - path: data/traits/morphology/palmelloid_formation.yaml
    sha256: 8f7b4430f6c3cc7fe84e6a8983bbfb20c8eee24469a5b4a33e052ef1358a1635
    role: context
  - path: data/traits/morphology/swimming_motility.yaml
    sha256: 9c18275bc484797071c332d273b5ca67f5691e0cf8b873f260bac51fc85cac50
    role: context
  - path: data/traits/physiology/eukaryotic_flagellar_resorption.yaml
    sha256: 65957644e830b10ed89319357145f7d113920bd2a61d642bc3e8f27927c6b8b2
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
  - path: history/records/non_motile/2026-12-26T102851Z-codex-0354c5.yaml
    sha256: cfb537cca7df3a39ab027e5fc524ed0e6bdc915a3c1bf3addcc9da612ad0a44d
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
    sha256: f67f00f261a1122b092f72c4d105471d7fd025f48c4680d3297c32d3eb62be42
    role: context
  - path: pages/category/ecology.html
    sha256: 99755acdf033f5399c10808950b9b0521d41ef7fc4222345add9d51d7271de68
    role: context
  - path: pages/category/environment.html
    sha256: 199650f489a9f89cf866d147559ca0ee0d622dc0e347c67f9d95d80c8cb80406
    role: context
  - path: pages/category/genomics.html
    sha256: 2390f5332a21bfa2e638b98ecad9f2f20e3dab0e38030e107abe8b310e0da05e
    role: context
  - path: pages/category/metabolism.html
    sha256: 63b88a42736744cb5d1e50b8f2c51cda8432bad6039560a8383c5f6d74793620
    role: context
  - path: pages/category/morphology.html
    sha256: 5599dbe8678ff6a9a35339737c8f5c38e5f502d9c50cf9ae1305ff59cb184ac1
    role: context
  - path: pages/category/observation.html
    sha256: 83db80e2b75e15babc7b699cf9fe0b25102698a8ceece50161ebfa2ae37e1cd2
    role: context
  - path: pages/category/other.html
    sha256: 987c10a828d3a0a6bc639b64409a51309446cb91d81a575c9d0c040a89ac8463
    role: context
  - path: pages/category/physiology.html
    sha256: edfae314fddf334de702b48003a7a714443fcaaf9c4d9d89e96e2cd72957e257
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 2e4696817b3be8e9f71a7e87a46ec96afd975ddfdba4b9fa1864ec8f7ca42352
    role: context
  - path: pages/category/upper.html
    sha256: d92549e5cee4a7f672baf81d27cdef9764bd9b56741ebc814734c25774e7103f
    role: context
  - path: pages/data/traits.json
    sha256: a880ee929d26f4e98232fd7f3c6332a5c8d8f77e2fe0e9b78407464552d76840
    role: context
  - path: pages/graph.html
    sha256: d8810b2c043b44f80221487b9aee7dcc56a7827a13b003fc0460d1837b608aae
    role: context
  - path: pages/index.html
    sha256: 42e4f8addf033a0ad15faff30d1ab0b14d07e3681032e05a5cdf1546369fa91d
    role: context
  - path: pages/map.html
    sha256: 083c050628abce240000028dd3a61b84ab1e7e976452cf07518327f268c2b627
    role: context
  - path: pages/sequence-map.html
    sha256: 92deefa13903f928ad4f3d0c420f5aa4112bec6eb7f01ced24ba3959bbf89dd9
    role: context
  - path: pages/traits/morphology/motility.html
    sha256: 2636fe9ab7e5c55f4249e5a3c9d86d6aee6f7854c48070e2419dfa052f8a52c9
    role: context
  - path: pages/traits/morphology/non_motile.html
    sha256: 987a64658767e4005f13ddc6cc3dc8aea18725cc9003dcdf23e119ee937b7560
    role: context
  - path: pages/umap.html
    sha256: 2909e96757f811015c5c708bbf6eff018ae181ef53bc6353f2f56fddf38a349c
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 6811a11a6c71c735cef6c7bf85106b600dcc4bb14ee31d5129795aae7b995372
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9ea04c57626cd92f49276ddfa412e482695bc5452c7f2d4ed1c016d0b992e363
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8a2a4abc954f0b25a976ed31661ef9540bb2c444ea3b517c42d2117fd52d9812
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 96e55d8bbfb9041a9349e164d12437c4c92ff63c84ae72def473e6aa938cd5e4
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: c7e5f88e3d60c7dde3c2e3419cb6af932716d0a02b8c6da701bc3a62a7d1ff4f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: dcd64fbf4dff977d55715a999ec1f1c4d9b3a051ffd1c242ebdd6f3c441414cf
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7d1bd809142687eb6711074a167b0d036fb5362393e92c8ca6b412edddce91fb
    role: context
  - path: research/gravitaxis-causal-sources-2026-12-16.json
    sha256: 9c72e97856358dd17b35fd9e399e5350fb12912040a0a8f218b5d26677e88e54
    role: context
  - path: research/motility-causal-research-2026-12-26.md
    sha256: be3481ef0930c5d370f120a025579bef9c1d823d8b5330815f40ace60b7002db
    role: context
  - path: research/motility-causal-sources-2026-12-26.json
    sha256: 524a53d2d0756fe3b17b2bf0770bf32fbe3f3818b4437d1e1202d2c01fb86815
    role: context
  - path: research/non_motile-causal-research-2026-12-26.md
    sha256: 5ab7431bd9b2eb90b11ea70ab1b6dbb5485d47be21e7d0437e3258e71fe25179
    role: context
  - path: research/non_motile-causal-sources-2026-12-26.json
    sha256: 6bd404c63164d79d2251ba82edb2fbd5483add40cdafa33023b4d1991dabb2f4
    role: context
  - path: research/palmelloid_formation-causal-research-2026-12-16.md
    sha256: cf9a3749a6ea440ef02873a93a2aa478030c8ae329941c5faf9f9e4afd5043aa
    role: context
  - path: research/palmelloid_formation-causal-sources-2026-12-16.json
    sha256: 34aef382ba3fc09d6bcb23a38c71eb8d4772b4152845a72ae21b746bb0833bf7
    role: context
  - path: research/traits/morphology/non_motile-deep-research-falcon.md
    sha256: d1639479ba94e14f1006fc4d66650f4acd1ab19daa84e0eecac33c544cd4f8a6
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_morphology_motility_exemplars.py
    sha256: 2e908ab31cac7092e80b8e7a9a9092786075851e7073c942faaed02ce3b96035
    role: context
  - path: scripts/add_swimming_motility_trait.py
    sha256: 517ce4f20c14210cd0b639cd8c3dc42a53f037189b66d67e629239283a7540b5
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
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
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
  - path: tests/test_add_expansion_driven_sliding_motility_trait.py
    sha256: 0ee382e20161a69418d33ba64bd7833bebe7f2c3fbc53b732f3ff312d31bd1d0
    role: context
  - path: tests/test_add_palmelloid_formation_trait.py
    sha256: 29aa6a6101aaa361b739b906e64fdeda7c0a39939b47bced49cd13e3046b67c2
    role: context
  - path: tests/test_add_swimming_motility_trait.py
    sha256: 76ea1368232a9c5711d7486ddc79d0b916c6442124cf1295f3808fe9c7d35076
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
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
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
  path: data/traits/morphology/non_motile.yaml
  target_id: METPO:1000703
  label: non motile
  ownership_note: Review the direction and scope of the nonmotility graph. Distinguish
    passive displacement, reduced swimming and absence of self-propulsion. Check the
    evidence for one algal example of failed flagellar assembly. Preserve the independent
    status of the original examples.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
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
  - METPO:1000703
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
  - METPO:1000703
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
  - METPO:1000703
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 320 focused tests passed, including swimming, UniProt grounding, example
    and graph audits, evidence checks and rendering.
  target_ids:
  - METPO:1000703
  command: uv run --offline pytest -q --tb=short tests/test_add_swimming_motility_trait.py
    tests/test_add_palmelloid_formation_trait.py tests/test_add_expansion_driven_sliding_motility_trait.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py
    tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py
    tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py tests/test_write_validated_round_trip.py
    tests/test_qc_dashboard_artifacts.py tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - METPO:1000703
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - METPO:1000703
  command: just validate-strict data/traits/morphology/non_motile.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The corpus example audit passed with ontology resolution disabled. Both
    new species names and ranks matched the archived NCBI taxonomy records. The algal
    protein source matched the UniProt taxonomy record.
  target_ids:
  - METPO:1000703
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The isolated record passed the connectivity, citation, predicate, grounding,
    snippet and physical scope checks. All 14 new excerpts matched the archived article
    text, captions or abstracts. The graph audit produced the same findings across
    the corpus before and after this change. The two soil examples passed the example
    check with their archived taxonomy records.
  target_ids:
  - METPO:1000703
  command: .venv/bin/python .temp/causal-20261210/nonmotile-alga-m5-v1657/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The page matches the seven nodes and five edges across the two graphs.
    The record and its rendered form agree on each protein, example and evidence item.
    The revised record has zero findings in the evidence snippet report.
  target_ids:
  - METPO:1000703
  command: .venv/bin/python .temp/causal-20261210/nonmotile-alga-m5-v1657/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: archived-protein
  name: archived protein
  status: passed
  required: true
  summary: The maintained UniProt auditor used the unreviewed A8JCJ2 snapshot to check
    the new use. The entry version, sequence version and species match. The 611 previous
    uses were retained. Only the number of records using this accession changed for
    existing rows.
  target_ids:
  - METPO:1000703
  command: .venv/bin/python .temp/causal-20261210/nonmotile-alga-m5-v1657/uniprot.py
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
  - METPO:1000703
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 103 recorded inputs matched their Git blobs.
  target_ids:
  - METPO:1000703
  command: .venv/bin/python .temp/causal-20261210/nonmotile-alga-m5-v1657/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: ift88entry
  kind: database
  reference: source:uniprot:Q9FPW0-json
  locator: https://rest.uniprot.org/uniprotkb/Q9FPW0.json — UniProtKB Q9FPW0, accession
    and full sequence.
  accessed_at: '2026-12-26T10:29:37Z'
  support: supports
  summary: The earlier algal IFT88 sequence has 782 residues. It has serine at 325
    where A8JCJ2 has proline. The sequence difference is separate from the absence
    of functional IFT88 in the experiment.
  snapshot_sha256: 2317af7a1a68536f1c6ca22036f78420bb40ae73394e48d681b1edc7ee1a6f82
- evidence_id: iftrefentry
  kind: database
  reference: source:uniprot:A8JCJ2-json
  locator: https://rest.uniprot.org/uniprotkb/A8JCJ2.json — UniProtKB A8JCJ2, organism,
    ORF name, sequence, version and proteome link.
  accessed_at: '2026-12-26T10:29:37Z'
  support: supports
  summary: The generic entry label is preserved. The reference lists CHLRE_07g335750v5,
    species 3055 and proteome UP000006906. The entry is unreviewed, version 98 and
    sequence version 1.
  snapshot_sha256: 2d39db431af8f37ba8cb6f36256ce740a41eeb2c30a617f5ef7e330aafdb3d7c
- evidence_id: iftpdb
  kind: database
  reference: source:rcsb:8BD7-polymer-entity-1-json
  locator: https://data.rcsb.org/rest/v1/core/polymer_entity/8BD7/1 — PDB 8BD7, entity
    1, polymer name, organism, accession mapping and full polymer sequence.
  accessed_at: '2026-12-26T10:29:37Z'
  support: supports
  summary: The entry identifies IFT88 from Chlamydomonas reinhardtii and maps it to
    A8JCJ2. All 782 residues of the deposited sequence match. This comparison does
    not imply that each residue was resolved or that all the strains share one sequence.
  snapshot_sha256: 0d4e5070c97f8bfdf2edd63834cc2d38eb612f866272d39d3a71677dfca3154c
- evidence_id: ift88xml
  kind: primary_source
  reference: doi:10.1083/jcb.151.3.709
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2185580.1/PMC2185580.1.xml
    — Pazour et al. (2000), abstract, Results on identity, ultrastructure and restoration
    of swimming, and captions to Figures 2, 3 and 5.
  accessed_at: '2026-12-26T10:29:37Z'
  support: supports
  summary: Cells with impaired assembly retain basal bodies and short stubs. Progeny
    lacking wild-type IFT88 were nonmotile by microscopy. Swimming returned in complemented
    lines. The two reported peptides provide a check on the identity of the subunit.
    The figure captions and text were checked. The XML does not establish the image
    details independently.
  snapshot_sha256: 1f53aa3359d34135c6220764793de7bb3846cdf16e67102d91b322984983c159
- evidence_id: locus2017xml
  kind: primary_source
  reference: doi:10.1186/s13007-017-0183-5
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5430608.1/PMC5430608.1.xml
    — Cheng et al. (2017), Table 1, row DB23-09.
  accessed_at: '2026-12-26T10:29:37Z'
  support: supports
  summary: The authors assign intraflagellar transport protein 88 to Cre07.g335750.
    This supports the locus identity independently of the generic label.
  snapshot_sha256: a714c2e93fe12421731dea97296274e1aa16f47f02d84ef52dd772e4b9e0d278
- evidence_id: peptides2016xml
  kind: primary_source
  reference: doi:10.1091/mbc.E16-03-0191
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4966982.1/PMC4966982.1.xml
    — Reck et al. (2016), Table 2, IFT88 row.
  accessed_at: '2026-12-26T10:29:37Z'
  support: supports
  summary: The flagellar protein inventory maps IFT88 to the same locus. It does not
    test the swimming phenotype in the earlier paper.
  snapshot_sha256: d402b36ea090713902d8b8ac8da233d17e4b99511cc86a3f5215c857f3cc885b
- evidence_id: cc503retry
  kind: database
  reference: source:uniprot:UP000006906-protein-fasta
  locator: https://rest.uniprot.org/uniprotkb/stream?query=%28proteome%3AUP000006906%29&format=fasta
    — UniProtKB UP000006906, all 18,840 reference protein sequences, organism fields
    and two peptide matches.
  accessed_at: '2026-12-26T10:29:37Z'
  support: supports
  summary: Each peptide reported by Pazour et al. matches only A8JCJ2. The reference
    sequence and the locus in its FASTA header agree with the entry.
  snapshot_sha256: e727da43fa35a3f384537cf9324aaaf27654aa3101ce4293fd53839d3c48f387
- evidence_id: ectosomes2013xml
  kind: primary_source
  reference: doi:10.1016/j.cub.2013.04.019
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3850760.1/PMC3850760.1.xml
    — Wood et al. (2013), text on hatching of IFT88 sporangia and strain description.
  accessed_at: '2026-12-26T10:29:37Z'
  support: context_only
  summary: The authors report release of the daughters when the wall is digested.
    Hatching and swimming are separate outcomes. Release alone cannot establish recovery
    of self-propulsion.
  snapshot_sha256: 149d72f52616c1a1b493a50d3f17b3ae606a8e7d30402fc18c99bdc32d122814
- evidence_id: chlamytaxon
  kind: database
  reference: source:uniprot:taxonomy:3055:json
  locator: https://rest.uniprot.org/taxonomy/3055.json — UniProt taxonomy, active
    identifier, rank and species name.
  accessed_at: '2026-12-26T10:29:37Z'
  support: supports
  summary: NCBITaxon:3055 is Chlamydomonas reinhardtii. It identifies the protein
    source. The normal species swims.
  snapshot_sha256: 0be9844bd6667ea384bc979e24930541ec08ccd3595f0ef83d92ebd7bebac38b
- evidence_id: lactovum
  kind: primary_source
  reference: doi:10.1016/j.resmic.2004.06.006
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=15567280&retmode=xml
    — Matthies et al., indexed species description, PMID 15567280, scientific abstract.
  accessed_at: '2026-12-26T10:29:37Z'
  support: supports
  summary: The authors identify the forest floor isolate anNAG3 as Lactovum miscens
    and report that its cells were nonmotile. This is an observation of the phenotype.
  snapshot_sha256: 03f4a1a8d841107bf18fa4bbdb130fb82d6cfe9621da7fc44e80f6f3fcb52191
- evidence_id: soilsoli
  kind: primary_source
  reference: doi:10.1007/s10482-010-9453-1
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20461464&retmode=xml
    — Chen et al., indexed species description, PMID 20461464, scientific abstract.
  accessed_at: '2026-12-26T10:29:37Z'
  support: supports
  summary: The authors describe Yaniella soli JSM 070026 as nonmotile and identify
    the forest soil isolate as the type strain.
  snapshot_sha256: ce2ae0f5a5dbc39ced2996036a134f051bff56951987f912ccf2a5b2f3fd8432
- evidence_id: mobnames
  kind: database
  reference: source:ncbi:taxonomy-movement-and-cell-morphology-species-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=504483,88058,269144,587739,190387,2725557&retmode=xml
    — NCBI Taxonomy, scientific names and species ranks for 587739 and 190387.
  accessed_at: '2026-12-26T10:29:37Z'
  support: supports
  summary: Both names match the primary descriptions. These are species identifiers.
    The strain designations come from the respective publications.
  snapshot_sha256: d62c20f756db3e22115c11b0c139e62a0e200ac1cb7f549b9e2a62b8dbbe4971
- evidence_id: moveoverview
  kind: prior_review
  reference: doi:10.1038/s41579-021-00626-4
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34548639&retmode=xml
    — Wadhwa and Berg, review abstract on surfaces and colony growth.
  accessed_at: '2026-12-26T10:29:37Z'
  support: context_only
  summary: A growing colony can push nonmotile cells over a surface. A change of position
    need not reflect movement under a cell’s own power.
  snapshot_sha256: 77dfe7f7d5fbccacc39c4307c6bc4376eb716953ee65cb61bce69b25cafd3529
- evidence_id: passive
  kind: prior_review
  reference: doi:10.1111/1462-2920.13741
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=28370801&retmode=xml
    — Hölscher and Kovács, review abstract on passive sliding.
  accessed_at: '2026-12-26T10:29:37Z'
  support: context_only
  summary: Division can exert a pushing force on adjacent cells. The review also identifies
    other contributing factors. Neither cited soil isolate is assigned this behavior.
  snapshot_sha256: 9d914f67abfd7f983f7d2611938e91669c40bc6b12c45e3c2c675e55b8c134af
- evidence_id: myster1999xml
  kind: primary_source
  reference: doi:10.1083/jcb.146.4.801
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.xml
    — Myster et al. (1999), Table II, outer arms present.
  accessed_at: '2026-12-26T10:29:37Z'
  support: context_only
  summary: Cells lacking inner arm I1 still swam. The average speed of pf9-3 was 72.3
    µm/s compared with 150.3 µm/s for wild type. Reduced speed alone cannot establish
    nonmotility.
  snapshot_sha256: 55ddabac60b4f08565aa844ba37a6dc573351e58a92ecc51685f0478a17a53f8
- evidence_id: swim2021xml
  kind: primary_source
  reference: doi:10.1038/s41598-020-79887-7
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7801662.1/PMC7801662.1.xml
    — Coppola and Kantsler (2021), Introduction and Figure 2a caption.
  accessed_at: '2026-12-26T10:29:37Z'
  support: supports
  summary: The normal alga uses both flagella for a breaststroke. The authors measured
    wild-type swimming speed after the pump stopped. Their comparison does not concern
    loss of IFT88.
  snapshot_sha256: 605bfc619b99beabeac89d3a695f771acd4361f2a97bf997e821c8862adbf5c8
assessments:
- assessment_id: endpoint
  area: identity
  topic: Does a change in position establish motility?
  outcome: supported
  summary: An individual cell can move because a growing colony pushes it along a
    surface. The two reviews describe this as passive sliding. By contrast, a slow
    swimmer can still propel itself. Table II of Myster et al. reports 72.3 µm/s in
    cells lacking I1. This comparison rules out treating reduced speed alone as a
    loss of motility.
  target_ids:
  - METPO:1000703
  evidence_ids:
  - moveoverview
  - passive
  - myster1999xml
- assessment_id: examples
  area: grounding
  topic: Which observations support the new bacterial examples?
  outcome: supported
  summary: The species accounts explicitly report nonmotility in Yaniella soli JSM
    070026 and Lactovum miscens anNAG3. NCBI Taxonomy gives the same species names
    for 587739 and 190387. The accounts identify the isolates. Neither establishes
    a lack of a particular locomotor structure or passive sliding.
  target_ids:
  - METPO:1000703
  evidence_ids:
  - mobnames
  - soilsoli
  - lactovum
- assessment_id: identity
  area: grounding
  topic: How can the reference protein be identified despite its generic name?
  outcome: supported
  summary: The two reported peptides each match only A8JCJ2 across the 18,840 proteins
    in UP000006906. The locus in two independent tables agrees with the reference
    entry. Entity 1 of 8BD7 identifies IFT88 and matches all 782 reference residues.
    The older sequence differs at one residue. These checks support the subunit assignment
    while leaving stock identity open.
  target_ids:
  - METPO:1000703
  evidence_ids:
  - ift88xml
  - iftrefentry
  - ift88entry
  - cc503retry
  - iftpdb
  - locus2017xml
  - peptides2016xml
  - chlamytaxon
- assessment_id: sign
  area: graph
  topic: Which way does the effect on flagellar assembly run?
  outcome: supported
  summary: Pazour et al. report structurally normal basal bodies with short stubs.
    Functional IFT88 prevents this defect. Figure 5 distinguishes the motility score
    by microscopy from the molecular comparison. Progeny without the wild-type gene
    were nonmotile and the complemented lines swam again. The short remnants cannot
    perform the normal paired stroke.
  target_ids:
  - METPO:1000703
  evidence_ids:
  - ift88xml
  - swim2021xml
- assessment_id: qualification
  area: scope
  topic: How far does the algal evidence extend?
  outcome: supported
  summary: The study concerns swimming in the affected cells. Wood et al. measured
    whether daughter cells escaped the mother wall. Release alone cannot establish
    that the cells swam. The protein source is a normally motile alga and is not listed
    as a canonical nonmotile species. The evidence does not transfer the algal mechanism
    to the bacteria.
  target_ids:
  - METPO:1000703
  evidence_ids:
  - ectosomes2013xml
  - ift88xml
  - swim2021xml
  - soilsoli
  - lactovum
findings: []
actions: []
links:
- research/non_motile-causal-sources-2026-12-26.json
- research/non_motile-causal-research-2026-12-26.md
- history/records/non_motile/2026-12-26T102851Z-codex-0354c5.yaml
- research/palmelloid_formation-causal-sources-2026-12-16.json
- research/motility-causal-sources-2026-12-26.json
limitations:
- The mechanism applies to the affected algal cells in liquid. It makes no claim about
  other locomotion modes, a species-wide absence of motility or a molecular cause
  in the bacterial examples.
- The two soil observations and the two reviews of sliding were checked in indexed
  abstracts. The algal paper was checked in XML including figure captions. No new
  reading of the original image panels is claimed.
- The definition source, first evidence item and first two bacterial examples remain
  as previously recorded and were not independently reverified here.
- Fifteen earlier library receipts show publication pending. The remaining registration
  was not verified.
tags:
- microbiology
- motility
- green-algae
```
