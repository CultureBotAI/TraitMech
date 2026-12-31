# Which part of chymotrypsin-like activity can be assigned to SprA?

- Review: 20261226T130511Z-streptogrisin-activity
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T12:58:11Z
- Finished UTC: 2026-12-26T13:05:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The revised graph links SprA to hydrolysis with a chymotrypsin-like specificity. The measured activity concerns two secreted proteases together. The protein entry and abstract differ on propeptide length. The graph relies on the annotated mature chain.

## Scope And Provenance

Check reaction participants, exact protein identity, the two EC numbers and the limits of joint activity evidence.

Selection: The earlier graph lacked the protein substrate, water and a link to the process of proteolysis.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4e663e558eca36ade1bc6f1c35ca0f99e78adf08.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000159 | data/traits/physiology/alpha_chymotrypsin_activity.yaml | maintained | alpha-chymotrypsin activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000159 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000159 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000159 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000159 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000159 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000159 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000159 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000159 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000159 | The amended protein use was checked against the P00776 archive. The incremental audit found zero findings in 612 uses. |
| ground nodes | passed | True | traitmech:000159 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000159 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000159 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000159 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000159 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000159 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000159 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000159 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000159 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000159 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000159 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000159 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000159 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000159 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000159 | The structural canonical example audit passed with ontology lookups disabled. Live NCBITaxon resolution was skipped. The archived P00776 protein supplies the Streptomyces griseus identifier. The other taxon retains its earlier identification. |
| candidate | passed | True | traitmech:000159 | The candidate passed the guarded write and round trip, graph, predicate, snippet and discussion checks. All 20 excerpts matched their archived sources. The single protein example matches the cited S. griseus taxon. |
| reaction and chain | passed | True | traitmech:000159 | Verified the two functional and three chemical graph terms, the obsolete term and replacement, and the broader parents. The three precursor regions are contiguous and have a combined length of 297 residues. The mature chain has 182 residues. |
| protein snapshots | passed | True | traitmech:000159 | Only the SprA use changed. The native UniProt resolver read the archived P00776 entry. The remaining inventory rows were unchanged. |
| product comparison | passed | True | traitmech:000159 | The rendered page reproduces all seven nodes and six edges, the protein example and the scope. The record and priority indexes changed only for this trait. The protein coverage report remained unchanged. |
| qc | passed | True | traitmech:000159 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000159 | The 101 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Why do two enzyme numbers appear in the record?

identity: supported. Targets: traitmech:000159.

EC 3.4.21.1 describes the comparator. Its reaction diagram marks four preferred sites. EC 3.4.21.80 identifies streptogrisin A and describes a similar preference. The organismal phenotype has broader scope than either individual protein. GO:0004252 supplies the molecular function of the catalytic node.

### What identifies the exemplar?

grounding: supported. Targets: traitmech:000159.

The individual protein record links sprA and taxon 1911 to the gene paper and to the streptogrisin family. The InterPro description and family title use different subfamily designations. This review uses the family identifier without inferring the individual enzyme from that label.

### Which precursor boundaries are supported?

grounding: supported. Targets: traitmech:000159.

P00776 gives 297 residues. Its features imply a 38-residue signal peptide, a 77-residue propeptide and a 182-residue chain. The abstract covers both genes and reports 76 or 78 residues for the propeptide. That discrepancy remains unresolved. The graph uses the annotated mature chain.

### Which observations support the reaction?

graph: supported. Targets: traitmech:000159.

P00776 and the EC entry describe protein hydrolysis and similar specificity to chymotrypsin. The product node represents the expected peptide fragments. The sources do not identify a particular cleavage product. The structural paper on trypsin illustrates the role of water during hydrolysis and cannot establish a SprA-specific structure.

### How much activity came from SprA?

graph: supported. Targets: traitmech:000159.

The 1987 paper connects the gene names to the two secreted proteins. The 2005 study attributes most of the measured extracellular activity to SprA and SprB together. The graph follows one example without assigning the total activity to that example.

### What does the second species add?

scope: supported. Targets: traitmech:000159.

The Amygdalobacter indicium species description lists the positive reaction. The two species can share a phenotype without evidence of a shared enzyme. The graph gives no SprA assignment to the panel isolate.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| abstudy | doi:10.1128/jb.169.8.3778-3784.1987; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=3112129&amp;retmode=xml — Henderson et al., PMID 3112129, abstract. | supports | The genes sprA and sprB encode two extracellular proteins of Streptomyces griseus. Activity of the gene fragments was assayed in Streptomyces lividans. The authors describe a signal of 38 residues and a propeptide of 76 or 78 residues for the pair. |
| sharedactivity | doi:10.1128/jb.187.18.6341-6353.2005; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16159767&amp;retmode=xml — Tomono et al., PMID 16159767, abstract. | supports | Loss of sprA and sprB together removed almost all measured chymotrypsin activity. This supports joint attribution and leaves the separate share of each protease unresolved. |
| strepdef | source:iubmb:ec-3-4-21-80-html; https://iubmb.qmul.ac.uk/enzyme/EC3/4/21/80.html — EC 3.4.21.80, name, reaction, other names and comments. | supports | The streptogrisin A entry identifies the enzyme as Streptomyces griseus protease A. Its protein hydrolysis has a specificity similar to that of chymotrypsin. |
| chymodef | source:iubmb:ec-3-4-21-1-html; https://iubmb.qmul.ac.uk/enzyme/EC3/4/21/1.html — EC 3.4.21.1, name and reaction line with embedded cleavage marks. | supports | The entry marks preferred sites after tyrosine, tryptophan, phenylalanine and leucine. It supplies a comparator for the bacterial protein. |
| prota | source:uniprot:p00776-json; https://rest.uniprot.org/uniprotkb/P00776.json — Reviewed P00776, entry version 128, sequence version 2. Gene, organism, reaction, function, chain features, references and cross-references. | supports | SprA is a serine endopeptidase with preference for large aliphatic or aromatic amino acids. The 297-residue precursor has a signal from 1 to 38, a propeptide from 39 to 115 and a mature chain from 116 to 297. The individual record links PMID 3112129, GO:0004252, GO:0006508 and IPR001316. |
| streptofam | source:interpro:ipr001316-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001316/ — IPR001316, family name and description. | supports | The family includes streptogrisin A. The family name and the subfamily name in the description differ. The graph uses the family identifier and bases the enzyme assignment on the individual protein. |
| panel | doi:10.1099/ijsem.0.006017; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML — Srinivasan et al., section s2, species description. | supports | Amygdalobacter indicium has a positive reaction in the species description. This supports the phenotype and leaves its enzyme unidentified. |
| hydrolysis | doi:10.1073/pnas.0601910103; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16636277&amp;retmode=xml — Radisky et al., PMID 16636277, abstract and subject headings. | supports | The structural study describes water during deacylation in trypsin. It is indexed for cattle. Its role here is to illustrate general serine protease chemistry. |
| metpo | METPO 2026-06-12; Pinned METPO terms 1000059 | supports | The physiological parent describes an organismal phenotype. An enzyme function alone does not establish an equivalent class. |
| chebi | CHEBI 254; Pinned CHEBI terms 15841, 15377, 16670 | supports | A polypeptide is a peptide with ten or more residues. The broader peptide class describes fragments without imposing that minimum. Water is an input to hydrolysis. |
| go | GO releases/2026-07-26; Pinned GO terms 0004252, 0006508, 0004263, 0004175, 0008236 | supports | GO:0004263 is obsolete. Its replacement GO:0004252 describes a broader serine endopeptidase activity. The cleavage of internal peptide bonds contributes to proteolysis. |

## Limits And Additional Notes

- The three PubMed records supplied scientific abstracts. Their full text and figures were outside this review. The panel check used the species description.
- The mature boundaries come from the individual protein entry. The 77-residue propeptide inferred from that entry differs from the alternatives in the two-gene abstract. The available sources do not resolve that difference.
- The enzyme classification supports a similar specificity. The sources do not establish the exact peptide products, a per-site specificity profile for SprA, a SprA structure for the water step or separate contributions of SprA and SprB to total activity.
- The local catalog returned no matches for these eight identifiers. A prior panel receipt records pending publication. No external lookup or registration was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T130511Z-streptogrisin-activity
kind: record
repository: CultureBotAI/TraitMech
title: Which part of chymotrypsin-like activity can be assigned to SprA?
started_at: '2026-12-26T12:58:11Z'
finished_at: '2026-12-26T13:05:11Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the two enzyme entries, recalculated protein
    feature lengths and distinguished the individual protein annotation from the joint
    activity evidence.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The revised graph links SprA to hydrolysis with a chymotrypsin-like specificity.
  The measured activity concerns two secreted proteases together. The protein entry
  and abstract differ on propeptide length. The graph relies on the annotated mature
  chain.
scope:
  description: Check reaction participants, exact protein identity, the two EC numbers
    and the limits of joint activity evidence.
  selection: The earlier graph lacked the protein substrate, water and a link to the
    process of proteolysis.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000159
  exclusions:
  - target: Exact precursor processing route
    reason: The gene abstract and feature boundaries leave the propeptide length discrepancy
      unresolved.
  - target: Separate fractions of extracellular activity
    reason: The abstract assigns the activity to the pair.
source:
  git_revision: 4e663e558eca36ade1bc6f1c35ca0f99e78adf08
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
    sha256: 4efc2dfbf783a68fd5c409deecd674604f6a52d10197b7ac0e8fe7ce22331c7b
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
    sha256: 8414f13ddc23fa5c1b7bc5ad5805d5cd64fe6770b95325d58766d66369d76fda
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/physiology/alpha_chymotrypsin_activity.yaml
    sha256: e4dbe77ee5306ab809bd0726bde9237a0ffadaaf7894eaf9d06b940fa612ebd5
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
  - path: history/records/alpha_chymotrypsin_activity/2026-09-12T052940Z-codex-d3099a.yaml
    sha256: 8505054d9920caae81cc118882728cfb721ce58078f69a1512d118cf670ef8ab
    role: context
  - path: history/records/alpha_chymotrypsin_activity/2026-09-12T054824Z-codex-1926cd.yaml
    sha256: 1d559888c21290ec4d0f5a22a8263ddce72c4fde9c1de6e40c2563a5b9379689
    role: context
  - path: history/records/alpha_chymotrypsin_activity/2026-09-12T060152Z-codex-76062f.yaml
    sha256: 065df0eb69b1e5b6db514f77a9d61dd2da240411fd14cf4248e17a533d27c682
    role: context
  - path: history/records/alpha_chymotrypsin_activity/2026-12-26T125918Z-codex-460420.yaml
    sha256: db24ffd60fae303f6803e546f9b10bd072c1338a35eea5205657cea72ff8b25d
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
    sha256: 34f393b57a57eb6d6b12e01fd27caeb374631ca6f18cf42b95d10eb307d8d8e4
    role: context
  - path: pages/category/ecology.html
    sha256: d507c78010fcd2b54876c710bff0a75815a4d3c47aa07b7a5403bb117c7640d7
    role: context
  - path: pages/category/environment.html
    sha256: ee7553eb28326e11c7408fd4075eaa72594354cba2d0890f910990acfed99fc5
    role: context
  - path: pages/category/genomics.html
    sha256: 3e7a0f514588b4fd4931adf9b280e02170c7a11bf957eadc70f4e50592ccdedf
    role: context
  - path: pages/category/metabolism.html
    sha256: 0ab847936f94f1491407c8a1cd42bb9d946ec92604d7cc7fcba6cf1e329152fe
    role: context
  - path: pages/category/morphology.html
    sha256: 94d05063aa3fd0a32fbe8e4c17d3852f479ab48db0cd613e39d65be9de560d9b
    role: context
  - path: pages/category/observation.html
    sha256: 113bcc0c009ba88f59da6c2dbe3b13c6ea1843f12250c0dd9f637bb60d2cfe8c
    role: context
  - path: pages/category/other.html
    sha256: 922800bbf2cf9c3e6ac91b6ee07da8f029aff7c0ffaf6835ddce836973249b18
    role: context
  - path: pages/category/physiology.html
    sha256: 429ced065aae41d8e2b23c4c4af8dd81641849eead8a8df336181f63e5ebe6e0
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 23ddb9a9e998c84d750eb90a4689f0cc88ac8b8469c6c3bd871b481d1f43ce2e
    role: context
  - path: pages/category/upper.html
    sha256: eea4e9d083cacb2ac83e96be997015dd4355b8c8f854557239dd4b0e2626c122
    role: context
  - path: pages/data/traits.json
    sha256: 64b608ebfd5be85f6a3bd3b82f3a9fe4b5801651b9cfeb00946033f592f30fab
    role: context
  - path: pages/graph.html
    sha256: 00ac576257ed232ed5e0a85395c80eebb58a0c56d56beb870201721a61684775
    role: context
  - path: pages/index.html
    sha256: 03b96788a0d628476ed06e89896fa212f4270fd7276bafa8b1c8690d289b5b07
    role: context
  - path: pages/map.html
    sha256: df2a1e7822fc3159476a6e4c3d0ec0a4455de6767a0f54125cfb8c3171699ea9
    role: context
  - path: pages/sequence-map.html
    sha256: 83f47bdaa02c81250a4c26b8b7c408417022ac2deb6e6d7998d5ee7a8315fed9
    role: context
  - path: pages/traits/physiology/alpha_chymotrypsin_activity.html
    sha256: 75bdf4e9fa80261ad1db0af6e0389347cac0b56a1ad36e9b6bca1330fa50db71
    role: context
  - path: pages/umap.html
    sha256: 238476307b406aa34a606e367d04a40675af6716b526faa7c97f88e27c004d08
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 766ab0337f29a43ef5a9d4a43b9d7d56e4b267eef071848fea280ceff2f8d217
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
    sha256: 5ac2561b6d90eea6de5d30114235e66e5853bd6b3939fa583295e8d42815a158
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/alanine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 8553671f8e06ac3f89b40adcaa23c579bd49a2d866a8c4b4495470e8a9a1d3fb
    role: context
  - path: research/alpha_chymotrypsin_activity-causal-research-2026-12-26.md
    sha256: 1b0e4afa91e9fbdf26baa7b91e5a9b8512d6313e6f63f163b9e82640af0042d8
    role: context
  - path: research/alpha_chymotrypsin_activity-causal-sources-2026-12-26.json
    sha256: ded5a3e0560f866a9443f95f84155d697ecd9697bca9188c8c6f827528733856
    role: context
  - path: research/trypsin_activity-causal-sources-2026-12-26.json
    sha256: 2b37e230c7d3ac36ca21cf6a60a0a7b2100221742a7f7e953a2140d24120d639
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_alpha_chymotrypsin_activity_trait.py
    sha256: 8e3888367fe71da4c7604350972dac6214abcf46d8bb291162f70d32a7992bda
    role: context
  - path: scripts/add_enzyme_activity_groundings.py
    sha256: 66d294260af1fda0d56ed43cadfc19e76789719d4558e0c093b10b766a32289f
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
  path: data/traits/physiology/alpha_chymotrypsin_activity.yaml
  target_id: traitmech:000159
  label: alpha-chymotrypsin activity
  ownership_note: Distinguish the cleavage preference of a bacterial protein from
    a positive activity screen and from the identity of chymotrypsin.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The amended protein use was checked against the P00776 archive. The incremental
    audit found zero findings in 612 uses.
  target_ids:
  - traitmech:000159
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000159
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
  - traitmech:000159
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
  - traitmech:000159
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
  - traitmech:000159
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
  - traitmech:000159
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
  - traitmech:000159
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000159
  command: just validate-strict data/traits/physiology/alpha_chymotrypsin_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    Live NCBITaxon resolution was skipped. The archived P00776 protein supplies the
    Streptomyces griseus identifier. The other taxon retains its earlier identification.
  target_ids:
  - traitmech:000159
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the guarded write and round trip, graph, predicate,
    snippet and discussion checks. All 20 excerpts matched their archived sources.
    The single protein example matches the cited S. griseus taxon.
  target_ids:
  - traitmech:000159
  command: .venv/bin/python .temp/causal-20261210/spra-hydrolysis-m5-v1671/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: reaction-and-chain
  name: reaction and chain
  status: passed
  required: true
  summary: Verified the two functional and three chemical graph terms, the obsolete
    term and replacement, and the broader parents. The three precursor regions are
    contiguous and have a combined length of 297 residues. The mature chain has 182
    residues.
  target_ids:
  - traitmech:000159
  command: .venv/bin/python .temp/causal-20261210/spra-hydrolysis-m5-v1671/terms.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-snapshots
  name: protein snapshots
  status: passed
  required: true
  summary: Only the SprA use changed. The native UniProt resolver read the archived
    P00776 entry. The remaining inventory rows were unchanged.
  target_ids:
  - traitmech:000159
  command: .venv/bin/python .temp/causal-20261210/spra-hydrolysis-m5-v1671/local_protein.py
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
  - traitmech:000159
  command: .venv/bin/python .temp/causal-20261210/spra-hydrolysis-m5-v1671/verify_products.py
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
  - traitmech:000159
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 101 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000159
  command: .venv/bin/python .temp/causal-20261210/spra-hydrolysis-m5-v1671/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: abstudy
  kind: primary_source
  reference: doi:10.1128/jb.169.8.3778-3784.1987
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=3112129&retmode=xml
    — Henderson et al., PMID 3112129, abstract.
  accessed_at: '2026-12-26T12:58:11Z'
  support: supports
  summary: The genes sprA and sprB encode two extracellular proteins of Streptomyces
    griseus. Activity of the gene fragments was assayed in Streptomyces lividans.
    The authors describe a signal of 38 residues and a propeptide of 76 or 78 residues
    for the pair.
  snapshot_sha256: 5cd8f45ff0ac0a104c7ed1c28f83fb955184b6858e3bae05ec3c7a52bec9672f
- evidence_id: sharedactivity
  kind: primary_source
  reference: doi:10.1128/jb.187.18.6341-6353.2005
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16159767&retmode=xml
    — Tomono et al., PMID 16159767, abstract.
  accessed_at: '2026-12-26T12:58:11Z'
  support: supports
  summary: Loss of sprA and sprB together removed almost all measured chymotrypsin
    activity. This supports joint attribution and leaves the separate share of each
    protease unresolved.
  snapshot_sha256: c7d9a7b72185e98da167c9faa87c313c12fc52cac7828aa1ac87e3e47f2892c3
- evidence_id: strepdef
  kind: authority
  reference: source:iubmb:ec-3-4-21-80-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC3/4/21/80.html — EC 3.4.21.80, name,
    reaction, other names and comments.
  accessed_at: '2026-12-26T12:58:11Z'
  support: supports
  summary: The streptogrisin A entry identifies the enzyme as Streptomyces griseus
    protease A. Its protein hydrolysis has a specificity similar to that of chymotrypsin.
  snapshot_sha256: 393c5175d4f8cace8ad43d19f5ed76fd674d915c54c2e73103eb7297873c642f
- evidence_id: chymodef
  kind: authority
  reference: source:iubmb:ec-3-4-21-1-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC3/4/21/1.html — EC 3.4.21.1, name and
    reaction line with embedded cleavage marks.
  accessed_at: '2026-12-26T12:58:11Z'
  support: supports
  summary: The entry marks preferred sites after tyrosine, tryptophan, phenylalanine
    and leucine. It supplies a comparator for the bacterial protein.
  snapshot_sha256: 4cfbc4fa8ac91ba5a59ce8225f7a55d4932dda45c788430670990e8d12d47794
- evidence_id: prota
  kind: database
  reference: source:uniprot:p00776-json
  locator: https://rest.uniprot.org/uniprotkb/P00776.json — Reviewed P00776, entry
    version 128, sequence version 2. Gene, organism, reaction, function, chain features,
    references and cross-references.
  accessed_at: '2026-12-26T12:58:11Z'
  support: supports
  summary: SprA is a serine endopeptidase with preference for large aliphatic or aromatic
    amino acids. The 297-residue precursor has a signal from 1 to 38, a propeptide
    from 39 to 115 and a mature chain from 116 to 297. The individual record links
    PMID 3112129, GO:0004252, GO:0006508 and IPR001316.
  snapshot_sha256: 4a45cc5b10eb14a870f820aea22279c226e8d8666cadd01a874e1c16ce2aecf1
- evidence_id: streptofam
  kind: database
  reference: source:interpro:ipr001316-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001316/ — IPR001316,
    family name and description.
  accessed_at: '2026-12-26T12:58:11Z'
  support: supports
  summary: The family includes streptogrisin A. The family name and the subfamily
    name in the description differ. The graph uses the family identifier and bases
    the enzyme assignment on the individual protein.
  snapshot_sha256: a1b14822dffe10676fdefacee265b5e38ea24a9718858a423a91f481bdd68c76
- evidence_id: panel
  kind: primary_source
  reference: doi:10.1099/ijsem.0.006017
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML
    — Srinivasan et al., section s2, species description.
  accessed_at: '2026-12-26T12:58:11Z'
  support: supports
  summary: Amygdalobacter indicium has a positive reaction in the species description.
    This supports the phenotype and leaves its enzyme unidentified.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: hydrolysis
  kind: primary_source
  reference: doi:10.1073/pnas.0601910103
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16636277&retmode=xml
    — Radisky et al., PMID 16636277, abstract and subject headings.
  accessed_at: '2026-12-26T12:58:11Z'
  support: supports
  summary: The structural study describes water during deacylation in trypsin. It
    is indexed for cattle. Its role here is to illustrate general serine protease
    chemistry.
  snapshot_sha256: 1fccd61e997167882924f8ce473465731d7179749f4d4a4ce21bc93196a4016a
- evidence_id: metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: Pinned METPO terms 1000059
  accessed_at: '2026-12-26T12:58:11Z'
  support: supports
  summary: The physiological parent describes an organismal phenotype. An enzyme function
    alone does not establish an equivalent class.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: chebi
  kind: authority
  reference: CHEBI 254
  locator: Pinned CHEBI terms 15841, 15377, 16670
  accessed_at: '2026-12-26T12:58:11Z'
  support: supports
  summary: A polypeptide is a peptide with ten or more residues. The broader peptide
    class describes fragments without imposing that minimum. Water is an input to
    hydrolysis.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: go
  kind: authority
  reference: GO releases/2026-07-26
  locator: Pinned GO terms 0004252, 0006508, 0004263, 0004175, 0008236
  accessed_at: '2026-12-26T12:58:11Z'
  support: supports
  summary: GO:0004263 is obsolete. Its replacement GO:0004252 describes a broader
    serine endopeptidase activity. The cleavage of internal peptide bonds contributes
    to proteolysis.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Why do two enzyme numbers appear in the record?
  outcome: supported
  summary: EC 3.4.21.1 describes the comparator. Its reaction diagram marks four preferred
    sites. EC 3.4.21.80 identifies streptogrisin A and describes a similar preference.
    The organismal phenotype has broader scope than either individual protein. GO:0004252
    supplies the molecular function of the catalytic node.
  target_ids:
  - traitmech:000159
  evidence_ids:
  - chymodef
  - strepdef
  - go
  - metpo
- assessment_id: protein
  area: grounding
  topic: What identifies the exemplar?
  outcome: supported
  summary: The individual protein record links sprA and taxon 1911 to the gene paper
    and to the streptogrisin family. The InterPro description and family title use
    different subfamily designations. This review uses the family identifier without
    inferring the individual enzyme from that label.
  target_ids:
  - traitmech:000159
  evidence_ids:
  - prota
  - abstudy
  - streptofam
- assessment_id: chain
  area: grounding
  topic: Which precursor boundaries are supported?
  outcome: supported
  summary: P00776 gives 297 residues. Its features imply a 38-residue signal peptide,
    a 77-residue propeptide and a 182-residue chain. The abstract covers both genes
    and reports 76 or 78 residues for the propeptide. That discrepancy remains unresolved.
    The graph uses the annotated mature chain.
  target_ids:
  - traitmech:000159
  evidence_ids:
  - prota
  - abstudy
- assessment_id: cleavage
  area: graph
  topic: Which observations support the reaction?
  outcome: supported
  summary: P00776 and the EC entry describe protein hydrolysis and similar specificity
    to chymotrypsin. The product node represents the expected peptide fragments. The
    sources do not identify a particular cleavage product. The structural paper on
    trypsin illustrates the role of water during hydrolysis and cannot establish a
    SprA-specific structure.
  target_ids:
  - traitmech:000159
  evidence_ids:
  - prota
  - strepdef
  - hydrolysis
  - go
  - chebi
- assessment_id: joint
  area: graph
  topic: How much activity came from SprA?
  outcome: supported
  summary: The 1987 paper connects the gene names to the two secreted proteins. The
    2005 study attributes most of the measured extracellular activity to SprA and
    SprB together. The graph follows one example without assigning the total activity
    to that example.
  target_ids:
  - traitmech:000159
  evidence_ids:
  - abstudy
  - sharedactivity
  - prota
- assessment_id: panel
  area: scope
  topic: What does the second species add?
  outcome: supported
  summary: The Amygdalobacter indicium species description lists the positive reaction.
    The two species can share a phenotype without evidence of a shared enzyme. The
    graph gives no SprA assignment to the panel isolate.
  target_ids:
  - traitmech:000159
  evidence_ids:
  - panel
findings: []
actions: []
links:
- research/alpha_chymotrypsin_activity-causal-sources-2026-12-26.json
- research/alpha_chymotrypsin_activity-causal-research-2026-12-26.md
- history/records/alpha_chymotrypsin_activity/2026-12-26T125918Z-codex-460420.yaml
limitations:
- The three PubMed records supplied scientific abstracts. Their full text and figures
  were outside this review. The panel check used the species description.
- The mature boundaries come from the individual protein entry. The 77-residue propeptide
  inferred from that entry differs from the alternatives in the two-gene abstract.
  The available sources do not resolve that difference.
- The enzyme classification supports a similar specificity. The sources do not establish
  the exact peptide products, a per-site specificity profile for SprA, a SprA structure
  for the water step or separate contributions of SprA and SprB to total activity.
- The local catalog returned no matches for these eight identifiers. A prior panel
  receipt records pending publication. No external lookup or registration was performed.
tags:
- microbiology
- physiology
- streptogrisin
```
