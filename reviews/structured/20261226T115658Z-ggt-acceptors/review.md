# What determines the second product of glutathione cleavage by Ggt?

- Review: 20261226T115658Z-ggt-acceptors
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T11:49:06Z
- Finished UTC: 2026-12-26T11:56:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The same enzyme-bound intermediate precedes both outcomes. Water releases glutamate. An amino acid can receive the group in vitro. The physiological evidence supports hydrolysis, and the diagnostic results in a second organism cannot identify its protein.

## Scope And Provenance

Check the 15 edges, the shared step, both overall equations, protein identity and the two organisms.

Selection: The earlier graph named only one product of hydrolysis and did not show the shared intermediate, the leaving dipeptide or the alternative acceptor.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c2392a296ee0dee02c76857a4aaa0d5b25625cc7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000160 | data/traits/physiology/gamma_glutamyltransferase_activity.yaml | maintained | gamma-glutamyltransferase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000160 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000160 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000160 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000160 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000160 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000160 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000160 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000160 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000160 | The amended protein use was checked against the P18956 archive. The incremental audit found zero findings in 612 uses. |
| ground nodes | passed | True | traitmech:000160 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000160 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000160 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000160 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000160 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000160 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000160 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000160 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000160 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000160 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000160 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000160 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000160 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000160 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000160 | The structural canonical example audit passed with ontology lookups disabled. Live NCBITaxon resolution was skipped. The K-12 taxon was checked against the P18956 archive. The existing species identifier on the panel example was retained without a fresh taxonomy lookup. |
| candidate | passed | True | traitmech:000160 | The candidate passed the guarded write and round trip, graph, predicate, snippet and discussion checks. All 34 excerpts matched their archived sources. The single protein example matches the cited K-12 taxon. |
| reaction balance | passed | True | traitmech:000160 | Six ChEBI forms give the same atomic totals and net charge on both sides of each reaction. The amino acid side chain appears once on both sides of transfer. The obsolete GO transfer term and its replacement guidance were checked against the pinned ontology. |
| protein snapshots | passed | True | traitmech:000160 | Only the Ggt use changed. The native UniProt resolver read the archived P18956 entry. The remaining inventory rows were unchanged. |
| product comparison | passed | True | traitmech:000160 | The rendered page reproduces all 12 nodes and 15 edges, the protein example and the scope. The record and priority indexes changed only for this trait. The protein coverage report remained unchanged. |
| qc | passed | True | traitmech:000160 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000160 | The 92 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What does the name cover?

identity: supported. Targets: traitmech:000160.

The phenotype concerns a cell with activity toward gamma-glutamyl substrates. The reference example follows unmodified glutathione. The assay and hydrolysis names reflect activities of a bifunctional enzyme. An exact organism-level ontology match remains open.

### Which protein and compartment are supported?

grounding: supported. Targets: traitmech:000160.

P18956 identifies the K-12 ggt product, taxon 83333, and the family IPR000101. The structure study identifies the two mature chains arising from the precursor. Independent purification from the periplasm supports the location. The family assignment alone cannot specify the reaction in another organism.

### Which step is common to both reactions?

graph: supported. Targets: traitmech:000160.

Ggt cleaves glutathione to release cysteinylglycine and retain the gamma-glutamyl group. The authors resolved the covalent intermediate and a separate product complex. The nomenclature entry places release of the leaving peptide before the alternative acceptors act. Each overall reaction includes this step once.

### Why is hydrolysis linked to the cellular phenotype?

graph: supported. Targets: traitmech:000160.

The position of water supports hydrolysis of the bound group. The glutamate complex and the curated reaction identify the product. The loss and peptide utilization observations support a role in K-12 cells. The proposed uptake step and subsequent cleavage by other peptidases lie outside the graph. The RHEA:28807 annotation in the protein entry carries a curator inference code.

### What supports an amino acid as acceptor?

evidence: supported. Targets: traitmech:000160.

The purified enzyme study reports glutathione among the donors and an amino acid among the acceptors. The generic RHEA:23904 equation specifies an amino acid acceptor and a peptide donor. Using glutathione identifies the remaining peptide. The graph does not assign a measured rate or an intracellular role to that pairing.

### Why use separate terms for the two reactions?

grounding: supported. Targets: traitmech:000160.

The current GO hydrolysis term covers the water reaction. The older transfer term is obsolete because the assay does not establish a physiological reaction. RHEA:23904 labels the in vitro chemistry. Each branch preserves the number of atoms and net charge. The generic acceptor represents a side chain without additional charge. The actual L-arginine example cannot be assigned that charge.

### Can the second organism identify the same enzyme?

scope: supported. Targets: traitmech:000160.

The panel results and species description report two positive isolates of H. zhangjianzhongii. They describe one comparison and cannot establish which reaction occurred or identify a protein. The K-12 example carries the molecular evidence.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| properties | doi:10.1128/jb.168.3.1325-1331.1986; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=2877974&amp;retmode=xml — Suzuki et al., PMID 2877974, abstract. | supports | The purified periplasmic enzyme from K-12 catalyzed hydrolysis and transfer. Glutathione was a donor in the transfer comparison. The authors investigated both a dipeptide and an amino acid as acceptors. |
| intermediate | doi:10.1073/pnas.0511020103; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16618936&amp;retmode=xml — Okada et al., PMID 16618936, abstract. | supports | The structures distinguish the enzyme-bound gamma-glutamyl group from a complex with glutamate. The observed position of water is consistent with hydrolysis. |
| loss | doi:10.1128/jb.169.9.3926-3931.1987; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=2887543&amp;retmode=xml — PMID 2887543, abstract. | supports | Two mutants lacked measurable activity. Increased extracellular glutathione alone would not identify the reaction or the transport step. |
| physiology | doi:10.1128/jb.175.18.6038-6040.1993; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=8104180&amp;retmode=xml — PMID 8104180, abstract. | supports | The authors report a requirement for Ggt in utilization of a gamma-glutamyl peptide in K-12 and propose periplasmic hydrolysis followed by uptake. |
| downstream | doi:10.1128/jb.183.4.1489-1490.2001; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=11157967&amp;retmode=xml — PMID 11157967, abstract. | supports | Four peptidases can cleave the remaining cysteinylglycine. This is a separate reaction. |
| panel | doi:10.3389/fgene.2023.1240581; https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1240581/full — Wang et al., publisher HTML, biochemical methods, results and species description. | supports | Two H. zhangjianzhongii isolates were positive in a biochemical panel. The description repeats the observation. Neither passage assigns an accession or resolves the acceptor. |
| family | source:interpro:ipr000101-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000101/ — IPR000101, type and family name. | supports | The protein family matches P18956. The reaction assignments depend on biochemical evidence for this example. |
| ggtref | source:uniprot:p18956-json; https://rest.uniprot.org/uniprotkb/P18956.json — UniProtKB P18956, entry 195, sequence 1, function, catalytic activities and organism. | supports | The reviewed K-12 entry links RHEA:28807 to hydrolysis by curator inference and RHEA:23904 to transfer with a generic peptide donor. The transfer annotation carries experimental evidence. |
| nomenclature | source:iubmb:ec-3-4-19-13-html; https://iubmb.qmul.ac.uk/enzyme/EC3/4/19/13.html — IUBMB EC 3.4.19.13, first reaction and comments. | supports | Cysteinylglycine leaves as the enzyme forms the bound intermediate. Water releases glutamate. The comments distinguish the alternative acceptor. |
| transfer | source:iubmb:ec-2-3-2-2-html; https://iubmb.qmul.ac.uk/enzyme/EC2/3/2/2.html — IUBMB EC 2.3.2.2, equation. | supports | An amino acid accepts the gamma-glutamyl group of a peptide donor. Substitution of glutathione identifies the remaining peptide as cysteinylglycine. |
| metpo | METPO 2026-06-12; Pinned METPO terms 1000059 | supports | The organismal phenotype retains its physiological parent. A specific enzyme function cannot supply an equivalent organism-level class. |
| chebi | CHEBI 254; Pinned CHEBI terms 15377, 29985, 57925, 61694, 77644, 78608 | supports | Hydrolysis yields glutamate and cysteinylglycine. Transfer yields the same dipeptide and a gamma-glutamyl amino acid with the incoming side chain. |
| go | GO releases/2026-07-26; Pinned GO terms 0036374, 0042597, 0003840 | supports | The first two terms identify glutathione hydrolysis and the periplasmic space. The transfer term is obsolete. The ontology distinguishes an assay reaction from a physiological function. |

## Limits And Additional Notes

- Five K-12 papers were checked at abstract level. The other organism was checked in the publisher full text. The atomic coordinates and original kinetic data were outside this review.
- The generic transfer product and its charge refer to a side chain without an additional charge. They do not specify an arginine product or an observed rate for a particular pair.
- GO:0003840 is obsolete. The graph describes transfer in vitro. The reported activity in H. zhangjianzhongii cannot assign the K-12 protein or discriminate the reaction branches. The species identifier was retained without independent live resolution.
- The offline catalog returned no matches for the archived inputs. Current registration remains unverified. No external requests were made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T115658Z-ggt-acceptors
kind: record
repository: CultureBotAI/TraitMech
title: What determines the second product of glutathione cleavage by Ggt?
started_at: '2026-12-26T11:49:06Z'
finished_at: '2026-12-26T11:56:58Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the archived abstracts, biochemical panel,
    enzyme equations and protein annotations and independently recomputed the balances
    from ChEBI formulas.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The same enzyme-bound intermediate precedes both outcomes. Water releases
  glutamate. An amino acid can receive the group in vitro. The physiological evidence
  supports hydrolysis, and the diagnostic results in a second organism cannot identify
  its protein.
scope:
  description: Check the 15 edges, the shared step, both overall equations, protein
    identity and the two organisms.
  selection: The earlier graph named only one product of hydrolysis and did not show
    the shared intermediate, the leaving dipeptide or the alternative acceptor.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000160
  exclusions:
  - target: Quantitative cellular transfer
    reason: The purified enzyme data do not establish transfer rates in cells.
  - target: Molecular assignment in the diagnostic species
    reason: The activity panel does not identify the enzyme sequence or distinguish
      the acceptor.
source:
  git_revision: c2392a296ee0dee02c76857a4aaa0d5b25625cc7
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
    sha256: 45c2f7b397ee0763cf5703db013de7f7e7559269cbc73734d76c79e341943e2b
    role: context
  - path: app/dashboard/priority.json
    sha256: a21405c3f0b9c561f1c3d96069bacc4cdc68a49fcb2cfd844e2b3380ff31770b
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
    sha256: 0dfb8b7c78d1dafad215c64913632cac2e4eaed32c6fada54181cfc691f239f3
    role: context
  - path: data/traits/physiology/gamma_glutamyltransferase_activity.yaml
    sha256: 30dab510d2b069e4c03d8434d8b18c91537bd3a5fc4f2cd0a140feaa2484b8a2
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
  - path: history/records/gamma_glutamyltransferase_activity/2026-09-12T065049Z-codex-09097e.yaml
    sha256: 71dd5cb3c74d898e5a932cf6c93bf4fb9ba684f780694cf5137cde76b60291c1
    role: context
  - path: history/records/gamma_glutamyltransferase_activity/2026-12-26T115130Z-codex-a15899.yaml
    sha256: f94da107348a5fecb7b07ac3618f47ca0974cf83c2fb6a9d2a1996a5605ba0bf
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
    sha256: fb04c7206895802849ba0212bd132acb5278b6b0e0d349983d8ddbc288eecf1a
    role: context
  - path: pages/category/ecology.html
    sha256: 4b0038d07770bcf76648b88213ce6062dc35504220e8f2f7ae86b5e02b91e919
    role: context
  - path: pages/category/environment.html
    sha256: 6d8c7b9c0b0b0185bb2409d9a07262e34e42075bd691ba2da5cacad49264ac14
    role: context
  - path: pages/category/genomics.html
    sha256: d9d57759ed12e5b349d5044313acdcc9368d794cf006f9e6952dc43a16cd7bec
    role: context
  - path: pages/category/metabolism.html
    sha256: 954a6f7957c79a6cc30524b462f2417860179907da3273779d5dd96d64e66fc7
    role: context
  - path: pages/category/morphology.html
    sha256: 869b7ae5e65e107b0517d3055d3a8513a0b5810994a86de1a460bdc5d03dd93a
    role: context
  - path: pages/category/observation.html
    sha256: b95df053d1ec0baa4095ca9777394190e1ee17fbf6b2018793675f353f49aee9
    role: context
  - path: pages/category/other.html
    sha256: bcc8886c8d9a8a15773978ba63edd9847a2a563e6f58ce369db513ab0a36d5bc
    role: context
  - path: pages/category/physiology.html
    sha256: 8c405c1e77150bd24fe8ad7daa527cab62b2176c15e622bb0f42c633edac63f6
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 62e4c1fbedbd486fdb2041ef5d1ea0ef5c6f2c7f31a19f828341001d9699e223
    role: context
  - path: pages/category/upper.html
    sha256: ce1b9c7ee272fe00d3888ce8be0a0ee33327e0942b7017a415de44d7194dde61
    role: context
  - path: pages/data/traits.json
    sha256: b38bdaee28c5bc5255cf7103d49b21e435b81d352f0834d4c814f0219daf1ce1
    role: context
  - path: pages/graph.html
    sha256: f04aeea45772ae5e18e526273bf7c215cc1d2d073966d6dd6c167c930358bea3
    role: context
  - path: pages/index.html
    sha256: e7d4fa25acade38e332dceb37ac65b2b5c38a4090b83f261102af7c7fb58dc41
    role: context
  - path: pages/map.html
    sha256: da69be3c4bf6c2c6cd1fcbe06d2781b0573ed16b82ebb5fd78e1def4b0fb8869
    role: context
  - path: pages/sequence-map.html
    sha256: 788c5d883f96796ad78afbe9eee4b54f7b0eceac489026ec8dc3131973e6aec1
    role: context
  - path: pages/traits/physiology/gamma_glutamyltransferase_activity.html
    sha256: fef0c1f304cd70f84b1f7a14bad5440e7f63b15e2cd03f42c3543252adfc1642
    role: context
  - path: pages/umap.html
    sha256: 79614f62c4cfe7cbf36d0f48373130a5bd337ad47b79ef84bb74fb20438d861f
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9ac73c2816be465c2cc216a37e98b3e2c0f41e27c7e3c1d776ab385cb16d5e4a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3e51d95948b5e5258125bc9774bfafa77f03d01d055f206f4864041d2a4875c2
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e827959b57901229e1ecc4da0b25f25fb9daa109074b22d5d044214c821668a5
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a9d95ebb129d4a0201d9dbe48edaade82302a13c6a9bb97ebbf409b48e5911fc
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 6ac835bae50feafeac0d49ab721caa2ba5baccbec8bb25b2aaf4e59feb544dde
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: bca7c5039b65ee4f3f3b35c045c952da34947db8e2844ffa4b00e0a5c71f79ea
    role: context
  - path: research/gamma_glutamyltransferase_activity-causal-research-2026-12-26.md
    sha256: de436932bd45b7a52bc9ded40568a0aa5f79496459897e1b2cb0f12028f355bb
    role: context
  - path: research/gamma_glutamyltransferase_activity-causal-sources-2026-12-26.json
    sha256: 4c0c942ccf420d427685a1633f4c639648982ca968da6e2886c88a8be2f22da8
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_gamma_glutamyltransferase_activity_trait.py
    sha256: 27df355eb5708922d02de03327caa12cbf5fd6d6d43a72cc5c1aab41bc341f91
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
  path: data/traits/physiology/gamma_glutamyltransferase_activity.yaml
  target_id: traitmech:000160
  label: gamma-glutamyltransferase activity
  ownership_note: Check the structural evidence for the intermediate in K-12 Ggt,
    identify which products depend on the acceptor and separate in vitro chemistry
    from physiological function.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The amended protein use was checked against the P18956 archive. The incremental
    audit found zero findings in 612 uses.
  target_ids:
  - traitmech:000160
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000160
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
  - traitmech:000160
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
  - traitmech:000160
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
  - traitmech:000160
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
  - traitmech:000160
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
  - traitmech:000160
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000160
  command: just validate-strict data/traits/physiology/gamma_glutamyltransferase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    Live NCBITaxon resolution was skipped. The K-12 taxon was checked against the
    P18956 archive. The existing species identifier on the panel example was retained
    without a fresh taxonomy lookup.
  target_ids:
  - traitmech:000160
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the guarded write and round trip, graph, predicate,
    snippet and discussion checks. All 34 excerpts matched their archived sources.
    The single protein example matches the cited K-12 taxon.
  target_ids:
  - traitmech:000160
  command: .venv/bin/python .temp/causal-20261210/ggt-acceptors-m5-v1664/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: reaction-balance
  name: reaction balance
  status: passed
  required: true
  summary: Six ChEBI forms give the same atomic totals and net charge on both sides
    of each reaction. The amino acid side chain appears once on both sides of transfer.
    The obsolete GO transfer term and its replacement guidance were checked against
    the pinned ontology.
  target_ids:
  - traitmech:000160
  command: .venv/bin/python .temp/causal-20261210/ggt-acceptors-m5-v1664/terms.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-snapshots
  name: protein snapshots
  status: passed
  required: true
  summary: Only the Ggt use changed. The native UniProt resolver read the archived
    P18956 entry. The remaining inventory rows were unchanged.
  target_ids:
  - traitmech:000160
  command: .venv/bin/python .temp/causal-20261210/ggt-acceptors-m5-v1664/local_protein.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page reproduces all 12 nodes and 15 edges, the protein example
    and the scope. The record and priority indexes changed only for this trait. The
    protein coverage report remained unchanged.
  target_ids:
  - traitmech:000160
  command: .venv/bin/python .temp/causal-20261210/ggt-acceptors-m5-v1664/verify_products.py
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
  - traitmech:000160
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 92 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000160
  command: .venv/bin/python .temp/causal-20261210/ggt-acceptors-m5-v1664/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: properties
  kind: primary_source
  reference: doi:10.1128/jb.168.3.1325-1331.1986
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2877974&retmode=xml
    — Suzuki et al., PMID 2877974, abstract.
  accessed_at: '2026-12-26T11:51:55Z'
  support: supports
  summary: The purified periplasmic enzyme from K-12 catalyzed hydrolysis and transfer.
    Glutathione was a donor in the transfer comparison. The authors investigated both
    a dipeptide and an amino acid as acceptors.
  snapshot_sha256: 2a13825dd3dcbdf0e17e46f86243a73ecfda74c3edacfc350b61bf44263a9663
- evidence_id: intermediate
  kind: primary_source
  reference: doi:10.1073/pnas.0511020103
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16618936&retmode=xml
    — Okada et al., PMID 16618936, abstract.
  accessed_at: '2026-12-26T11:51:55Z'
  support: supports
  summary: The structures distinguish the enzyme-bound gamma-glutamyl group from a
    complex with glutamate. The observed position of water is consistent with hydrolysis.
  snapshot_sha256: cbe9f04e60c83764d31da57c272139c11699e1bee59a6f8c8cbdaa9edc65cf3b
- evidence_id: loss
  kind: primary_source
  reference: doi:10.1128/jb.169.9.3926-3931.1987
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2887543&retmode=xml
    — PMID 2887543, abstract.
  accessed_at: '2026-12-26T11:51:55Z'
  support: supports
  summary: Two mutants lacked measurable activity. Increased extracellular glutathione
    alone would not identify the reaction or the transport step.
  snapshot_sha256: dceddd0d12fdc92a7fbe32a6872068fabe0a69925d736173a9d124c98b3afedb
- evidence_id: physiology
  kind: primary_source
  reference: doi:10.1128/jb.175.18.6038-6040.1993
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8104180&retmode=xml
    — PMID 8104180, abstract.
  accessed_at: '2026-12-26T11:51:55Z'
  support: supports
  summary: The authors report a requirement for Ggt in utilization of a gamma-glutamyl
    peptide in K-12 and propose periplasmic hydrolysis followed by uptake.
  snapshot_sha256: a8394789a1e4aafe759722d7b4ac1923624879ecb9071b29084c7fee8635f823
- evidence_id: downstream
  kind: primary_source
  reference: doi:10.1128/jb.183.4.1489-1490.2001
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=11157967&retmode=xml
    — PMID 11157967, abstract.
  accessed_at: '2026-12-26T11:51:55Z'
  support: supports
  summary: Four peptidases can cleave the remaining cysteinylglycine. This is a separate
    reaction.
  snapshot_sha256: f8d56d21aa3d0e182d033395594f2ed66d6646c8a5e6cdf7588970d6c3a1391f
- evidence_id: panel
  kind: primary_source
  reference: doi:10.3389/fgene.2023.1240581
  locator: https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1240581/full
    — Wang et al., publisher HTML, biochemical methods, results and species description.
  accessed_at: '2026-12-26T11:51:55Z'
  support: supports
  summary: Two H. zhangjianzhongii isolates were positive in a biochemical panel.
    The description repeats the observation. Neither passage assigns an accession
    or resolves the acceptor.
  snapshot_sha256: 3c8199e98d01b49a9ea70f62c63ad3817c7e5da5ca3eb2d99bce96f70162cd5c
- evidence_id: family
  kind: database
  reference: source:interpro:ipr000101-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000101/ — IPR000101,
    type and family name.
  accessed_at: '2026-12-26T11:51:55Z'
  support: supports
  summary: The protein family matches P18956. The reaction assignments depend on biochemical
    evidence for this example.
  snapshot_sha256: b29ec4fc18d9be73a826d7d13a5607fe6c41ef4920c49bdc7eefd93ca7e31b10
- evidence_id: ggtref
  kind: database
  reference: source:uniprot:p18956-json
  locator: https://rest.uniprot.org/uniprotkb/P18956.json — UniProtKB P18956, entry
    195, sequence 1, function, catalytic activities and organism.
  accessed_at: '2026-12-26T11:51:55Z'
  support: supports
  summary: The reviewed K-12 entry links RHEA:28807 to hydrolysis by curator inference
    and RHEA:23904 to transfer with a generic peptide donor. The transfer annotation
    carries experimental evidence.
  snapshot_sha256: 8da7ababed00b0062c1270ddee6a51dde29652aad50b8e015193d7bfa6c913c8
- evidence_id: nomenclature
  kind: authority
  reference: source:iubmb:ec-3-4-19-13-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC3/4/19/13.html — IUBMB EC 3.4.19.13,
    first reaction and comments.
  accessed_at: '2026-12-26T11:51:55Z'
  support: supports
  summary: Cysteinylglycine leaves as the enzyme forms the bound intermediate. Water
    releases glutamate. The comments distinguish the alternative acceptor.
  snapshot_sha256: f93b2fe0f193ea703055a2cd181f4dbb4b2d67cda4f8ab388c45391abcb92c3b
- evidence_id: transfer
  kind: authority
  reference: source:iubmb:ec-2-3-2-2-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC2/3/2/2.html — IUBMB EC 2.3.2.2, equation.
  accessed_at: '2026-12-26T11:51:55Z'
  support: supports
  summary: An amino acid accepts the gamma-glutamyl group of a peptide donor. Substitution
    of glutathione identifies the remaining peptide as cysteinylglycine.
  snapshot_sha256: 7757cc58b67c25be32708a28da8d358ecc3c093af6e5170b277a1de3c292e2f6
- evidence_id: metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: Pinned METPO terms 1000059
  accessed_at: '2026-12-26T11:49:07Z'
  support: supports
  summary: The organismal phenotype retains its physiological parent. A specific enzyme
    function cannot supply an equivalent organism-level class.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: chebi
  kind: authority
  reference: CHEBI 254
  locator: Pinned CHEBI terms 15377, 29985, 57925, 61694, 77644, 78608
  accessed_at: '2026-12-26T11:49:07Z'
  support: supports
  summary: Hydrolysis yields glutamate and cysteinylglycine. Transfer yields the same
    dipeptide and a gamma-glutamyl amino acid with the incoming side chain.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: go
  kind: authority
  reference: GO releases/2026-07-26
  locator: Pinned GO terms 0036374, 0042597, 0003840
  accessed_at: '2026-12-26T11:49:07Z'
  support: supports
  summary: The first two terms identify glutathione hydrolysis and the periplasmic
    space. The transfer term is obsolete. The ontology distinguishes an assay reaction
    from a physiological function.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: record
  area: identity
  topic: What does the name cover?
  outcome: supported
  summary: The phenotype concerns a cell with activity toward gamma-glutamyl substrates.
    The reference example follows unmodified glutathione. The assay and hydrolysis
    names reflect activities of a bifunctional enzyme. An exact organism-level ontology
    match remains open.
  target_ids:
  - traitmech:000160
  evidence_ids:
  - metpo
  - nomenclature
  - transfer
- assessment_id: protein
  area: grounding
  topic: Which protein and compartment are supported?
  outcome: supported
  summary: P18956 identifies the K-12 ggt product, taxon 83333, and the family IPR000101.
    The structure study identifies the two mature chains arising from the precursor.
    Independent purification from the periplasm supports the location. The family
    assignment alone cannot specify the reaction in another organism.
  target_ids:
  - traitmech:000160
  evidence_ids:
  - properties
  - intermediate
  - ggtref
  - family
  - go
- assessment_id: shared
  area: graph
  topic: Which step is common to both reactions?
  outcome: supported
  summary: Ggt cleaves glutathione to release cysteinylglycine and retain the gamma-glutamyl
    group. The authors resolved the covalent intermediate and a separate product complex.
    The nomenclature entry places release of the leaving peptide before the alternative
    acceptors act. Each overall reaction includes this step once.
  target_ids:
  - traitmech:000160
  evidence_ids:
  - nomenclature
  - intermediate
  - ggtref
- assessment_id: hydrolysis
  area: graph
  topic: Why is hydrolysis linked to the cellular phenotype?
  outcome: supported
  summary: The position of water supports hydrolysis of the bound group. The glutamate
    complex and the curated reaction identify the product. The loss and peptide utilization
    observations support a role in K-12 cells. The proposed uptake step and subsequent
    cleavage by other peptidases lie outside the graph. The RHEA:28807 annotation
    in the protein entry carries a curator inference code.
  target_ids:
  - traitmech:000160
  evidence_ids:
  - intermediate
  - ggtref
  - loss
  - physiology
  - downstream
  - nomenclature
- assessment_id: acceptor
  area: evidence
  topic: What supports an amino acid as acceptor?
  outcome: supported
  summary: The purified enzyme study reports glutathione among the donors and an amino
    acid among the acceptors. The generic RHEA:23904 equation specifies an amino acid
    acceptor and a peptide donor. Using glutathione identifies the remaining peptide.
    The graph does not assign a measured rate or an intracellular role to that pairing.
  target_ids:
  - traitmech:000160
  evidence_ids:
  - properties
  - transfer
  - nomenclature
  - ggtref
- assessment_id: balance
  area: grounding
  topic: Why use separate terms for the two reactions?
  outcome: supported
  summary: The current GO hydrolysis term covers the water reaction. The older transfer
    term is obsolete because the assay does not establish a physiological reaction.
    RHEA:23904 labels the in vitro chemistry. Each branch preserves the number of
    atoms and net charge. The generic acceptor represents a side chain without additional
    charge. The actual L-arginine example cannot be assigned that charge.
  target_ids:
  - traitmech:000160
  evidence_ids:
  - go
  - chebi
  - properties
  - ggtref
  - transfer
- assessment_id: diagnostic
  area: scope
  topic: Can the second organism identify the same enzyme?
  outcome: supported
  summary: The panel results and species description report two positive isolates
    of H. zhangjianzhongii. They describe one comparison and cannot establish which
    reaction occurred or identify a protein. The K-12 example carries the molecular
    evidence.
  target_ids:
  - traitmech:000160
  evidence_ids:
  - panel
  - properties
  - intermediate
findings: []
actions: []
links:
- research/gamma_glutamyltransferase_activity-causal-sources-2026-12-26.json
- research/gamma_glutamyltransferase_activity-causal-research-2026-12-26.md
- history/records/gamma_glutamyltransferase_activity/2026-12-26T115130Z-codex-a15899.yaml
limitations:
- Five K-12 papers were checked at abstract level. The other organism was checked
  in the publisher full text. The atomic coordinates and original kinetic data were
  outside this review.
- The generic transfer product and its charge refer to a side chain without an additional
  charge. They do not specify an arginine product or an observed rate for a particular
  pair.
- GO:0003840 is obsolete. The graph describes transfer in vitro. The reported activity
  in H. zhangjianzhongii cannot assign the K-12 protein or discriminate the reaction
  branches. The species identifier was retained without independent live resolution.
- The offline catalog returned no matches for the archived inputs. Current registration
  remains unverified. No external requests were made.
tags:
- microbiology
- physiology
- glutathione
```
