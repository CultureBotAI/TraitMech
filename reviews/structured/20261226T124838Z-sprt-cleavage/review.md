# How specific is Streptomyces griseus trypsin?

- Review: 20261226T124838Z-sprt-cleavage
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T12:40:11Z
- Finished UTC: 2026-12-26T12:48:38Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The mature SprT chain agrees with the gene study. The supported preference for cleavage after basic residues permits additional aromatic sites. The graph distinguishes the observed peptide products from the comparative evidence about water.

## Scope And Provenance

Check the six edges, scope of the seven nodes, precursor and mature lengths, and both organism examples.

Selection: The earlier graph lacked the protein substrate, role of water and direct evidence of exceptions to the cleavage preference.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a5e8dd07a01cfd361749979950a9e3c37db743b1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000158 | data/traits/physiology/trypsin_activity.yaml | maintained | trypsin activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000158 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000158 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000158 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000158 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000158 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000158 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000158 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000158 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000158 | The amended protein use was checked against the P00775 archive. The incremental audit found zero findings in 612 uses. |
| ground nodes | passed | True | traitmech:000158 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000158 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000158 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000158 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000158 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000158 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000158 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000158 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000158 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000158 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000158 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000158 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000158 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000158 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000158 | The structural canonical example audit passed with ontology lookups disabled. Live NCBITaxon resolution was skipped. The archived P00775 protein supplies the Streptomyces griseus identifier. The other taxon retains its earlier identification. |
| candidate | passed | True | traitmech:000158 | The candidate passed the guarded write and round trip, graph, predicate, snippet and discussion checks. All 19 excerpts matched their archived sources. The single protein example matches the cited S. griseus taxon. |
| reaction and chain | passed | True | traitmech:000158 | Verified the two functional and three chemical graph terms, the obsolete term and replacement, and the broader parents. The three precursor regions are contiguous and have a combined length of 259 residues. The mature chain has 223 residues. |
| protein snapshots | passed | True | traitmech:000158 | Only the SprT use changed. The native UniProt resolver read the archived P00775 entry. The remaining inventory rows were unchanged. |
| product comparison | passed | True | traitmech:000158 | The rendered page reproduces all seven nodes and six edges, the protein example and the scope. The record and priority indexes changed only for this trait. The protein coverage report remained unchanged. |
| qc | passed | True | traitmech:000158 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000158 | The 115 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What determines the trypsin phenotype?

identity: supported. Targets: traitmech:000158.

GO:0004252 covers hydrolysis of internal peptide bonds by a serine endopeptidase. The EC entry and P00775 provide the preference for sites after basic residues. The trait describes a cell exhibiting the activity. The broader function does not establish an exact METPO match.

### Why do the two reported lengths differ?

grounding: supported. Targets: traitmech:000158.

P00775 identifies sprT, taxon 1911 and the Kim study. The 259-residue precursor contains a signal peptide of 32 residues and a propeptide of four. The chain from 37 through 259 contains the 223 residues reported for the mature enzyme. This comparison leaves the mechanism of processing open.

### Can an S1A family match alone identify trypsin activity?

grounding: supported. Targets: traitmech:000158.

The family includes inactive homologues. The sequence record and gene study identify the active example. The species study describes extracellular trypsin and reports the activity of gene fragments in S. lividans, a different host.

### Are arginine and lysine the only sites?

graph: supported. Targets: traitmech:000158.

The bacterial entry gives a preference for those sites. In protein digests Stosová and colleagues also found products of cleavage after phenylalanine, tyrosine and tryptophan. The evidence is for the bacterial enzyme and does not assign an accession to the specific preparation.

### Which steps have direct bacterial evidence?

graph: supported. Targets: traitmech:000158.

The digestion study directly identifies peptides from protein substrates. The serine endopeptidase classification and structural comparison support hydrolysis and the role of water. The structural paper is indexed for cattle. It supplies no SprT-specific structural observation.

### What does the positive assay establish?

scope: supported. Targets: traitmech:000158.

The species description reports a positive panel reaction in Flexibacterium corallicola. This is separate evidence of the phenotype. It does not establish the enzyme identity, family or cleavage sites in that organism.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| sgstudy | doi:10.1016/0006-291x(91)91248-b; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=1755852&amp;retmode=xml — Kim et al., PMID 1755852, abstract. | supports | The authors describe an extracellular trypsin of Streptomyces griseus, its precursor and a mature enzyme of 223 residues. They report the gene fragment activity in Streptomyces lividans. Their suggestion about processing remains a hypothesis. |
| digest | doi:10.1016/j.ab.2008.01.016; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=18261455&amp;retmode=xml — Stosová et al., PMID 18261455, abstract. | supports | Analysis of peptides from protein standards showed tryptic products and some cleavage after phenylalanine, tyrosine and tryptophan. The study concerns purified S. griseus trypsin and provides no accession for that preparation in the abstract. |
| hydrolysis | doi:10.1073/pnas.0601910103; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16636277&amp;retmode=xml — Radisky et al., PMID 16636277, abstract and subject headings. | supports | The structural comparison identifies the role of water during deacylation. The indexing includes cattle. This is comparative support for trypsin chemistry and does not identify a bacterial structure. |
| classdef | source:iubmb:ec-3-4-21-4-html; https://iubmb.qmul.ac.uk/enzyme/EC3/4/21/4.html — EC 3.4.21.4, name, reaction and comments. | supports | The entry identifies trypsin, places cleavage symbols after arginine and lysine and includes S. griseus among its sources. The archived HTML contains image references at those positions. The reaction text in P00775 confirms the placement independently. |
| bactprot | source:uniprot:p00775-json; https://rest.uniprot.org/uniprotkb/P00775.json — UniProtKB P00775, version 133, sequence version 2. Gene, organism, features, catalytic activity, references and cross-references. | supports | The reviewed entry associates sprT and EC 3.4.21.4 with taxon 1911. The signal peptide spans residues 1 to 32 and the propeptide spans 33 to 36. The chain from 37 to 259 matches the mature length reported by Kim et al. The entry cites that study. |
| proteasefam | source:interpro:ipr001314-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001314/ — InterPro IPR001314, entry type, preferred label and description. | supports | The S1A family includes non-peptidase homologues. The activity assignment depends on the evidence for this particular member. |
| panel | doi:10.1371/journal.pone.0322500; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12080928/fullTextXML — Park et al., PMC12080928, section sec026, species description. | supports | The API ZYM panel includes trypsin among positive activities of Flexibacterium corallicola. The observation identifies neither a protein sequence nor a cleavage site. |
| metpo | METPO 2026-06-12; Pinned METPO terms 1000059 | supports | The physiological parent describes an organismal phenotype. An enzyme function alone does not establish an equivalent class. |
| chebi | CHEBI 254; Pinned CHEBI terms 15841, 15377, 16670 | supports | A polypeptide is a peptide with ten or more residues. The broader peptide class describes fragments without imposing that minimum. Water is an input to hydrolysis. |
| go | GO releases/2026-07-26; Pinned GO terms 0004252, 0006508, 0004295, 0004175, 0008236 | supports | GO:0004295 is obsolete. Its replacement GO:0004252 describes a broader serine endopeptidase activity. The cleavage of internal peptide bonds contributes to proteolysis. |

## Limits And Additional Notes

- The three studies on enzyme identity, digestion and hydrolysis were checked at abstract level. An accession for the specific digestion preparation, a native substrate and the route of precursor processing remain outside this assessment.
- The structural comparison supports the general role of water. The study does not directly establish this step in SprT. The graph gives product classes and carries no stoichiometric count of fragments.
- The local catalog returned no matches for these seven identifiers. A prior receipt for the panel records pending publication. No external lookup or registration was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T124838Z-sprt-cleavage
kind: record
repository: CultureBotAI/TraitMech
title: How specific is Streptomyces griseus trypsin?
started_at: '2026-12-26T12:40:11Z'
finished_at: '2026-12-26T12:48:38Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the gene study and protein features, checked
    the digestion results against the annotated preference, and separated the structural
    comparison from the species panel.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The mature SprT chain agrees with the gene study. The supported preference
  for cleavage after basic residues permits additional aromatic sites. The graph distinguishes
  the observed peptide products from the comparative evidence about water.
scope:
  description: Check the six edges, scope of the seven nodes, precursor and mature
    lengths, and both organism examples.
  selection: The earlier graph lacked the protein substrate, role of water and direct
    evidence of exceptions to the cleavage preference.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000158
  exclusions:
  - target: Exact precursor processing route
    reason: The gene study presents processing as a suggestion.
  - target: Physiological substrate and native rate
    reason: The bacterial digestion study used protein standards.
source:
  git_revision: a5e8dd07a01cfd361749979950a9e3c37db743b1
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
  - path: app/dashboard/priority.json
    sha256: 324ba8851fa0c304effce4c8e5ca20264f0ac251f7ff406ee402dd83cc7a07a8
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
    sha256: 1db1a746a0ceeb753907f792238b13d718d24e2ad111b1a909307860a6f9358e
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/physiology/trypsin_activity.yaml
    sha256: 737f296a0257068d89786bda54a0ad2f1a219a22c7eec72e2a91bf03225c1a03
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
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
  - path: history/records/trypsin_activity/2026-09-12T043726Z-codex-ec5852.yaml
    sha256: 1ae5915e5b813bdcdce98e00abf4f4460028a5557743d0ef9669362103cf58a4
    role: context
  - path: history/records/trypsin_activity/2026-09-12T054824Z-codex-194e8e.yaml
    sha256: d4c1652c647fac60bf50bd642ff455b028971f614af175b5a9f4b765221f0800
    role: context
  - path: history/records/trypsin_activity/2026-09-12T060152Z-codex-aa443d.yaml
    sha256: f05f2784eb1dbab3af595f93a1bae724904c94a3b237af846427b2b399ec8a5f
    role: context
  - path: history/records/trypsin_activity/2026-12-26T124156Z-codex-b67a4c.yaml
    sha256: 52f9617dea99f0096e7e6fdc1a31a8da74c037c8c0cb29cbe48ddd254800bfec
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
    sha256: 661888fd05b7f28cd9caaa78f9572d136d4abc7e5c273c57d4370f09a3d4f7ba
    role: context
  - path: pages/category/ecology.html
    sha256: bec86f18db3802e22ca4ca6314f8eac9092cb8d08c23d71350b9c0ce661ccc05
    role: context
  - path: pages/category/environment.html
    sha256: d01c4ae5ea4f23af37931f4597448720cf0c507cd54a368306b363bd8eca0de6
    role: context
  - path: pages/category/genomics.html
    sha256: 5fad232a797d63383f827271e4adff42128b2c44be7904f7afeaf57558c0ed86
    role: context
  - path: pages/category/metabolism.html
    sha256: c00af3db8c136c7453381af3b76273600826f2aa2c9a4354e3cab6b76aea5dea
    role: context
  - path: pages/category/morphology.html
    sha256: c8f13526d81580f6f9042762fe2df0d7d30f59aed62db97a0193d05f103c11cc
    role: context
  - path: pages/category/observation.html
    sha256: 21b9cf3e562010749eb688f46bc58936715e2eecf379b4b54f0fef3e85cedb71
    role: context
  - path: pages/category/other.html
    sha256: 6143621fdf94919f6fd620d46ea567ebe4710ba117d38a9f5e0e7a5fd8fc9650
    role: context
  - path: pages/category/physiology.html
    sha256: e946c273f2e5ae6bc84158b83a37540f8da5f44693b277021012c5d9908a6187
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 5cc774bf24950a054a27e057060c9fd41823a871cca7add2dc71fe3d7ef6e68b
    role: context
  - path: pages/category/upper.html
    sha256: 7bd8c2f68b097321071f28f621b85a6741b08f3596cf7626199925f1e6ca9f7d
    role: context
  - path: pages/data/traits.json
    sha256: 4616a1bf254b813e07846d0faa889811adc99544b5b4222d7241bb3e8204f714
    role: context
  - path: pages/graph.html
    sha256: c5269af30a7657766e7210044ad52c26dfac6ae29a85b4122fdd7a10d63e5011
    role: context
  - path: pages/index.html
    sha256: c6803ae4d58402539fc5aab0c95681ef95ed2861f35d27122f98a46adca9b155
    role: context
  - path: pages/map.html
    sha256: 02caf2f8edf66d68d2c7f48c4e36cc192a920fcea0b0a0ee656fde79f7e9c38b
    role: context
  - path: pages/sequence-map.html
    sha256: fa10ef905da531bcddf032a706c43a76620938a2f3e16df807538df5121c265a
    role: context
  - path: pages/traits/physiology/trypsin_activity.html
    sha256: 55f380e43d3bd8b57b77ec49c6ba01e0cd96f6d5e175c2d90dac25a26e2d7bf9
    role: context
  - path: pages/umap.html
    sha256: 8272479c6c8295af2869907c75e367770c0a0bbf9cf387fbd47761fb5aaaeae8
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 7222959c6e554e80bf690011e77c2fef1951d13df6d19628eb1005f1e7e254a4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f3da77304655cc4cf2e9cd2433f248a76d8670795827cf5673ab1338e3dcada2
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e827959b57901229e1ecc4da0b25f25fb9daa109074b22d5d044214c821668a5
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 2f28b3f09237c7cb7fe417337abaac92a232ea6fbb296da1a89a594306bf47c6
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 2de1000da8999c4bab6463809cd722d36b25c00ccca86bf8ce7b148a6f2f85c7
    role: context
  - path: research/alpha_glucosidase_activity-causal-research-2026-12-13.md
    sha256: 167b00f95bbe9c787bb9aeb2429976c0ae5d1d6ef999c4760da56855e6242e17
    role: context
  - path: research/alpha_glucosidase_activity-causal-sources-2026-12-13.json
    sha256: 5af2332773b240c544f72a1429aea6d1e3a022a9a037ad778203133d435e8d31
    role: context
  - path: research/traits/genomics/crispr_cas_system-deep-research-falcon.md
    sha256: ff60d4d4672c6cf914270c251dda6d8a6c978547fcd63dd07fbe1417e5496c95
    role: context
  - path: research/trypsin_activity-causal-research-2026-12-26.md
    sha256: 771133d16ee9982aea554c09e2842b014191da5d918dde7044e05e0d6e4d623e
    role: context
  - path: research/trypsin_activity-causal-sources-2026-12-26.json
    sha256: 2b37e230c7d3ac36ca21cf6a60a0a7b2100221742a7f7e953a2140d24120d639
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
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_alpha_chymotrypsin_activity_trait.py
    sha256: 8e3888367fe71da4c7604350972dac6214abcf46d8bb291162f70d32a7992bda
    role: context
  - path: scripts/add_alpha_glucosidase_activity_trait.py
    sha256: edec338f4890b5a1c6bd3faf1f8619d08342ef1f09631d621b4b130183a4a3a0
    role: context
  - path: scripts/add_enzyme_activity_groundings.py
    sha256: 66d294260af1fda0d56ed43cadfc19e76789719d4558e0c093b10b766a32289f
    role: context
  - path: scripts/add_trypsin_activity_trait.py
    sha256: cd346e9af4d84a01bce95ef173995c5245fc3e88d568b0e7cf05c02e6f72983d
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
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: scripts/finalize_metpo_2026_06_12_review.py
    sha256: b850b386183b2d86647dada43f7f157059017dbb881f7e1fb2e220ae697d3bea
    role: context
  - path: scripts/fix_iubmb_serine_endopeptidase_snippets.py
    sha256: 2ea2d84938972887284d30a1b8ef74904eeba0fe875265b7c655991d87d02c02
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/tighten_serine_endopeptidase_definitions.py
    sha256: 19d66260e70bceb065aab5accd8df343da2630cc7da7c35c747dec7998047896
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
  - path: tests/test_audit_predicate_domains.py
    sha256: b0caff744a3f15038264a208dc795c2f91696ccd53dc83c80b2ad54dbfcc4ab2
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_ground_causal_nodes.py
    sha256: ffabd715356cac3873189ab2382678404bcbcb44152b63ad61117c27c4c5d1fd
    role: context
  - path: tests/test_ground_causal_predicates.py
    sha256: 2263b2ac30e309f775341ec0e7c527a4fb61dede0bdf96592aaafdc07f40bb16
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
  path: data/traits/physiology/trypsin_activity.yaml
  target_id: traitmech:000158
  label: trypsin activity
  ownership_note: Separate a panel observation from direct evidence of cleavage specificity
    in an identified bacterial enzyme.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The amended protein use was checked against the P00775 archive. The incremental
    audit found zero findings in 612 uses.
  target_ids:
  - traitmech:000158
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000158
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000158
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
  - traitmech:000158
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
  - traitmech:000158
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 321 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation and guarded writes.
  target_ids:
  - traitmech:000158
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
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
  - traitmech:000158
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000158
  command: just validate-strict data/traits/physiology/trypsin_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    Live NCBITaxon resolution was skipped. The archived P00775 protein supplies the
    Streptomyces griseus identifier. The other taxon retains its earlier identification.
  target_ids:
  - traitmech:000158
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the guarded write and round trip, graph, predicate,
    snippet and discussion checks. All 19 excerpts matched their archived sources.
    The single protein example matches the cited S. griseus taxon.
  target_ids:
  - traitmech:000158
  command: .venv/bin/python .temp/causal-20261210/sprt-cleavage-m5-v1669/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: reaction-and-chain
  name: reaction and chain
  status: passed
  required: true
  summary: Verified the two functional and three chemical graph terms, the obsolete
    term and replacement, and the broader parents. The three precursor regions are
    contiguous and have a combined length of 259 residues. The mature chain has 223
    residues.
  target_ids:
  - traitmech:000158
  command: .venv/bin/python .temp/causal-20261210/sprt-cleavage-m5-v1669/terms.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-snapshots
  name: protein snapshots
  status: passed
  required: true
  summary: Only the SprT use changed. The native UniProt resolver read the archived
    P00775 entry. The remaining inventory rows were unchanged.
  target_ids:
  - traitmech:000158
  command: .venv/bin/python .temp/causal-20261210/sprt-cleavage-m5-v1669/local_protein.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page reproduces all seven nodes and six edges, the protein
    example and the scope. The record and priority indexes changed only for this trait.
    The protein coverage report remained unchanged.
  target_ids:
  - traitmech:000158
  command: .venv/bin/python .temp/causal-20261210/sprt-cleavage-m5-v1669/verify_products.py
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
  - traitmech:000158
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 115 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000158
  command: .venv/bin/python .temp/causal-20261210/sprt-cleavage-m5-v1669/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: sgstudy
  kind: primary_source
  reference: doi:10.1016/0006-291x(91)91248-b
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=1755852&retmode=xml
    — Kim et al., PMID 1755852, abstract.
  accessed_at: '2026-12-26T12:40:11Z'
  support: supports
  summary: The authors describe an extracellular trypsin of Streptomyces griseus,
    its precursor and a mature enzyme of 223 residues. They report the gene fragment
    activity in Streptomyces lividans. Their suggestion about processing remains a
    hypothesis.
  snapshot_sha256: efec416f73d96220473e5d644d8565131b081f1c9af0b40825f50537db012b6a
- evidence_id: digest
  kind: primary_source
  reference: doi:10.1016/j.ab.2008.01.016
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18261455&retmode=xml
    — Stosová et al., PMID 18261455, abstract.
  accessed_at: '2026-12-26T12:40:11Z'
  support: supports
  summary: Analysis of peptides from protein standards showed tryptic products and
    some cleavage after phenylalanine, tyrosine and tryptophan. The study concerns
    purified S. griseus trypsin and provides no accession for that preparation in
    the abstract.
  snapshot_sha256: f7b0c2c652a1b2a2fc25d04105d1a9621877787e4073abe2538c42d5c4bd75be
- evidence_id: hydrolysis
  kind: primary_source
  reference: doi:10.1073/pnas.0601910103
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16636277&retmode=xml
    — Radisky et al., PMID 16636277, abstract and subject headings.
  accessed_at: '2026-12-26T12:40:11Z'
  support: supports
  summary: The structural comparison identifies the role of water during deacylation.
    The indexing includes cattle. This is comparative support for trypsin chemistry
    and does not identify a bacterial structure.
  snapshot_sha256: 1fccd61e997167882924f8ce473465731d7179749f4d4a4ce21bc93196a4016a
- evidence_id: classdef
  kind: authority
  reference: source:iubmb:ec-3-4-21-4-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC3/4/21/4.html — EC 3.4.21.4, name, reaction
    and comments.
  accessed_at: '2026-12-26T12:40:11Z'
  support: supports
  summary: The entry identifies trypsin, places cleavage symbols after arginine and
    lysine and includes S. griseus among its sources. The archived HTML contains image
    references at those positions. The reaction text in P00775 confirms the placement
    independently.
  snapshot_sha256: a266c555e4efda9e1971a57620555e403e102414fa2d509837357d8fa0c22bde
- evidence_id: bactprot
  kind: database
  reference: source:uniprot:p00775-json
  locator: https://rest.uniprot.org/uniprotkb/P00775.json — UniProtKB P00775, version
    133, sequence version 2. Gene, organism, features, catalytic activity, references
    and cross-references.
  accessed_at: '2026-12-26T12:40:11Z'
  support: supports
  summary: The reviewed entry associates sprT and EC 3.4.21.4 with taxon 1911. The
    signal peptide spans residues 1 to 32 and the propeptide spans 33 to 36. The chain
    from 37 to 259 matches the mature length reported by Kim et al. The entry cites
    that study.
  snapshot_sha256: b6688cce76f9ff2258c557d6986bdb51b4ec7b017a4795ed5f5402a70e172b74
- evidence_id: proteasefam
  kind: database
  reference: source:interpro:ipr001314-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001314/ — InterPro
    IPR001314, entry type, preferred label and description.
  accessed_at: '2026-12-26T12:40:11Z'
  support: supports
  summary: The S1A family includes non-peptidase homologues. The activity assignment
    depends on the evidence for this particular member.
  snapshot_sha256: 8c32f447f73bcd63e7d0b34f1209d2e32f1012759aa2ce9bd1f240e8aa49077d
- evidence_id: panel
  kind: primary_source
  reference: doi:10.1371/journal.pone.0322500
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12080928/fullTextXML
    — Park et al., PMC12080928, section sec026, species description.
  accessed_at: '2026-12-26T12:40:11Z'
  support: supports
  summary: The API ZYM panel includes trypsin among positive activities of Flexibacterium
    corallicola. The observation identifies neither a protein sequence nor a cleavage
    site.
  snapshot_sha256: 6ff0e76f0372d8077ca01f48d15f829e476cf10a3d5edbe7c5b2d01527d2f691
- evidence_id: metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: Pinned METPO terms 1000059
  accessed_at: '2026-12-26T12:40:11Z'
  support: supports
  summary: The physiological parent describes an organismal phenotype. An enzyme function
    alone does not establish an equivalent class.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: chebi
  kind: authority
  reference: CHEBI 254
  locator: Pinned CHEBI terms 15841, 15377, 16670
  accessed_at: '2026-12-26T12:40:11Z'
  support: supports
  summary: A polypeptide is a peptide with ten or more residues. The broader peptide
    class describes fragments without imposing that minimum. Water is an input to
    hydrolysis.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: go
  kind: authority
  reference: GO releases/2026-07-26
  locator: Pinned GO terms 0004252, 0006508, 0004295, 0004175, 0008236
  accessed_at: '2026-12-26T12:40:11Z'
  support: supports
  summary: GO:0004295 is obsolete. Its replacement GO:0004252 describes a broader
    serine endopeptidase activity. The cleavage of internal peptide bonds contributes
    to proteolysis.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: What determines the trypsin phenotype?
  outcome: supported
  summary: GO:0004252 covers hydrolysis of internal peptide bonds by a serine endopeptidase.
    The EC entry and P00775 provide the preference for sites after basic residues.
    The trait describes a cell exhibiting the activity. The broader function does
    not establish an exact METPO match.
  target_ids:
  - traitmech:000158
  evidence_ids:
  - go
  - metpo
  - classdef
  - bactprot
- assessment_id: protein
  area: grounding
  topic: Why do the two reported lengths differ?
  outcome: supported
  summary: P00775 identifies sprT, taxon 1911 and the Kim study. The 259-residue precursor
    contains a signal peptide of 32 residues and a propeptide of four. The chain from
    37 through 259 contains the 223 residues reported for the mature enzyme. This
    comparison leaves the mechanism of processing open.
  target_ids:
  - traitmech:000158
  evidence_ids:
  - sgstudy
  - bactprot
- assessment_id: family
  area: grounding
  topic: Can an S1A family match alone identify trypsin activity?
  outcome: supported
  summary: The family includes inactive homologues. The sequence record and gene study
    identify the active example. The species study describes extracellular trypsin
    and reports the activity of gene fragments in S. lividans, a different host.
  target_ids:
  - traitmech:000158
  evidence_ids:
  - proteasefam
  - sgstudy
  - bactprot
- assessment_id: cleavage
  area: graph
  topic: Are arginine and lysine the only sites?
  outcome: supported
  summary: The bacterial entry gives a preference for those sites. In protein digests
    Stosová and colleagues also found products of cleavage after phenylalanine, tyrosine
    and tryptophan. The evidence is for the bacterial enzyme and does not assign an
    accession to the specific preparation.
  target_ids:
  - traitmech:000158
  evidence_ids:
  - digest
  - bactprot
  - classdef
- assessment_id: water
  area: graph
  topic: Which steps have direct bacterial evidence?
  outcome: supported
  summary: The digestion study directly identifies peptides from protein substrates.
    The serine endopeptidase classification and structural comparison support hydrolysis
    and the role of water. The structural paper is indexed for cattle. It supplies
    no SprT-specific structural observation.
  target_ids:
  - traitmech:000158
  evidence_ids:
  - digest
  - hydrolysis
  - go
  - chebi
- assessment_id: panel
  area: scope
  topic: What does the positive assay establish?
  outcome: supported
  summary: The species description reports a positive panel reaction in Flexibacterium
    corallicola. This is separate evidence of the phenotype. It does not establish
    the enzyme identity, family or cleavage sites in that organism.
  target_ids:
  - traitmech:000158
  evidence_ids:
  - panel
findings: []
actions: []
links:
- research/trypsin_activity-causal-sources-2026-12-26.json
- research/trypsin_activity-causal-research-2026-12-26.md
- history/records/trypsin_activity/2026-12-26T124156Z-codex-b67a4c.yaml
limitations:
- The three studies on enzyme identity, digestion and hydrolysis were checked at abstract
  level. An accession for the specific digestion preparation, a native substrate and
  the route of precursor processing remain outside this assessment.
- The structural comparison supports the general role of water. The study does not
  directly establish this step in SprT. The graph gives product classes and carries
  no stoichiometric count of fragments.
- The local catalog returned no matches for these seven identifiers. A prior receipt
  for the panel records pending publication. No external lookup or registration was
  performed.
tags:
- microbiology
- physiology
- trypsin
```
