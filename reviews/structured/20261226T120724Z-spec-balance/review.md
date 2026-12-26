# How does SpeC account for ornithine decarboxylase activity in K-12?

- Review: 20261226T120724Z-spec-balance
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T11:59:41Z
- Finished UTC: 2026-12-26T12:07:24Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The reviewed SpeC example connects K-12 extract activity to decarboxylation of L-ornithine. The graph accounts for both products and the balancing proton. A separate growth phenotype cannot be attributed to this enzyme alone.

## Scope And Provenance

Check the six edges, the charged reaction, cofactor and protein assignment, and the scope of the extract phenotype.

Selection: The earlier graph used a shared domain for the protein, showed only putrescine and left the substrate unspecified.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d84e6206e50ebbf73686794659d07cff26c45158.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000154 | data/traits/physiology/ornithine_decarboxylase_activity.yaml | maintained | ornithine decarboxylase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000154 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000154 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000154 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000154 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000154 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000154 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000154 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000154 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000154 | The amended protein use was checked against the P21169 archive. The incremental audit found zero findings in 612 uses. |
| ground nodes | passed | True | traitmech:000154 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000154 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000154 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000154 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000154 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000154 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000154 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000154 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000154 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000154 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000154 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000154 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000154 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000154 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000154 | The structural canonical example audit passed with ontology lookups disabled. Live NCBITaxon resolution was skipped. The archived P21169 protein supplies the K-12 identifier. |
| candidate | passed | True | traitmech:000154 | The candidate passed the guarded write and round trip, graph, predicate, snippet and discussion checks. All 17 excerpts matched their archived sources. The single protein example matches the cited K-12 taxon. |
| reaction balance | passed | True | traitmech:000154 | The four ChEBI formulas yield identical atom counts and a charge of +2 on each side. The selected Rhea text and GO equation independently identify the participants. |
| protein snapshots | passed | True | traitmech:000154 | Only the SpeC use changed. The native UniProt resolver read the archived P21169 entry. The remaining inventory rows were unchanged. |
| product comparison | passed | True | traitmech:000154 | The rendered page reproduces all seven nodes and six edges, the protein example and the scope. The record and priority indexes changed only for this trait. The protein coverage report remained unchanged. |
| qc | passed | True | traitmech:000154 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000154 | The 90 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which entity exhibits the phenotype?

identity: supported. Targets: traitmech:000154.

A cell exhibits the phenotype when it produces active enzyme. The GO term names the molecular function. Neither that term nor the presence of putrescine establishes a matching organismal ontology class.

### What connects the sequence to the K-12 example?

grounding: supported. Targets: traitmech:000154.

The genetic study names K-12 and the affected locus. The later abstract identifies the enzyme encoded by E. coli speC and reports 711 residues. The reviewed P21169 entry confirms the length, gene, taxon 83333 and reference proteome. The abstract alone cannot identify a particular reference strain.

### How specific is the family assignment?

grounding: supported. Targets: traitmech:000154.

IPR005308 covers an N-terminal domain and IPR011193 includes several amino acid specificities. NCBIfam NF010092 names ornithine decarboxylase. P21169 carries the NF010092 match annotated as speC. The taxon used in the family display does not identify the example organism.

### Where do the five carbons go?

graph: supported. Targets: traitmech:000154.

Decarboxylation gives a four-carbon diamine and one carbon dioxide. The EC and GO definitions identify the products. The reviewed protein annotation identifies the Rhea master reaction. Its extracted formula lines agree with the four ChEBI terms.

### Does the proton represent transport?

graph: supported. Targets: traitmech:000154.

L-ornithinium carries one charge. The hydron supplies a second charge and the fourteenth hydrogen. The putrescine dication carries both charges. These totals establish chemical balance and give no evidence for membrane transport. Pyridoxal phosphate serves as a cofactor and remains outside the net reaction.

### How far does the activity assay support the final edge?

scope: supported. Targets: traitmech:000154.

Extracts had little residual activity. This links the locus to enzyme activity without establishing a complete loss. The growth comparison involved double mutants. Growth dependence cannot be assigned to this one locus from that comparison.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| catstudy | doi:10.1128/jb.124.2.791-799.1975; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=1102531&amp;retmode=xml — Cunningham-Rundles and Maas, PMID 1102531, abstract. | supports | The K-12 study associates a large loss of extract activity with the speC locus. The polyamine dependence involved double mutants, so the graph stops at enzyme activity. |
| biosynthetic | doi:10.1016/0378-1119(94)90648-3; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7828866&amp;retmode=xml — Boyle and colleagues, PMID 7828866, abstract. | supports | The authors assign the biosynthetic ornithine decarboxylase to speC and report a predicted protein of 711 residues. The abstract names E. coli without specifying K-12. |
| classdef | source:iubmb:ec-4-1-1-17-html; https://iubmb.qmul.ac.uk/enzyme/EC4/1/1/17.html — EC 4.1.1.17, reaction and comments. | supports | The accepted name and reaction identify the substrate and both products. The comments identify pyridoxal phosphate as a cofactor. The EC wording does not specify the ionic forms. |
| speentry | source:uniprot:p21169-json; https://rest.uniprot.org/uniprotkb/P21169.json — P21169, version 177. Protein name, gene, organism, cofactor, catalytic activity and database matches. | supports | The reviewed K-12 protein matches the gene name, length and NCBIfam family. Its annotation links the four chemical species to RHEA:22964. The GO activity annotation cites a direct assay. That citation was not independently assessed. |
| spefamily | source:ncbi:NF010092-family-html; https://www.ncbi.nlm.nih.gov/Structure/cdd/NF010092 — NCBI conserved domain display for NF010092, title and source. | supports | The display identifies the family as ornithine decarboxylase. The taxon on this display is different from that of the protein example. The K-12 match comes from the P21169 cross-reference to NF010092, which names speC. |
| odcfam | source:interpro:ipr005308-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005308/ — InterPro IPR005308, entry type and name. | supports | This N-terminal domain occurs in decarboxylases with different substrates. The earlier graph used it for the whole enzyme. |
| odcgroup | source:interpro:ipr011193-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011193/ — InterPro IPR011193, entry type and name. | supports | This family includes ornithine, lysine and arginine decarboxylases. Its scope is broader than the SpeC example. |
| rhea22964web | source:rhea:22964-derived-text; https://www.rhea-db.org/rhea/22964 — Rhea master reaction, selected lines 6, 17, 20 and 22 through 25 from the archived text extraction. | supports | The displayed formulas and charges match the pinned ChEBI terms. The master reaction identifies the participants. The EC and protein annotations supply their biochemical direction. |
| metpo | METPO 2026-06-12; Pinned METPO terms 1000059 | supports | The physiological parent describes an organismal phenotype. An enzyme function alone does not establish an equivalent class. |
| chebi | CHEBI 254; Pinned CHEBI terms 46911, 15378, 326268, 16526 | supports | The two positive charges on the input side are carried separately by ornithinium and the hydron. The product putrescine carries both charges. |
| go | GO releases/2026-07-26; Pinned GO terms 0004586 | supports | The molecular function uses the proton on the left side and includes both carbon dioxide and putrescine on the right. |

## Limits And Additional Notes

- Both primary publications were checked at abstract level. The enzyme assay supports a marked loss of activity. An exact residual rate, a growth effect due to SpeC alone and a role for every homolog remain outside the evidence.
- The Rhea material is a selected text extraction. The original web page and molecular structures were not reexamined. The chemical balance was recomputed from the local ChEBI release.
- The offline catalog returned no matches for the eight archived inputs. Registration remains unverified. No external requests were made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T120724Z-spec-balance
kind: record
repository: CultureBotAI/TraitMech
title: How does SpeC account for ornithine decarboxylase activity in K-12?
started_at: '2026-12-26T11:59:41Z'
finished_at: '2026-12-26T12:07:24Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the two primary abstracts with independent
    nomenclature, family and protein records and recalculated the chemical balance
    from ChEBI.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The reviewed SpeC example connects K-12 extract activity to decarboxylation
  of L-ornithine. The graph accounts for both products and the balancing proton. A
  separate growth phenotype cannot be attributed to this enzyme alone.
scope:
  description: Check the six edges, the charged reaction, cofactor and protein assignment,
    and the scope of the extract phenotype.
  selection: The earlier graph used a shared domain for the protein, showed only putrescine
    and left the substrate unspecified.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000154
  exclusions:
  - target: Growth of double mutants
    reason: The growth phenotype involves more than one defect.
  - target: Kinetic comparison
    reason: The archived abstracts do not establish a residual rate for the enzyme.
source:
  git_revision: d84e6206e50ebbf73686794659d07cff26c45158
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
    sha256: 0346a4b2cb1a8e213a580f6bad8545a19504aa47ca5a1ae24448e42aacd3b993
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
    sha256: 486f73bbaeaba7af757ff71374151ce8d7c332a9dda5b25ea88bcf4a5fb53e06
    role: context
  - path: data/traits/physiology/ornithine_decarboxylase_activity.yaml
    sha256: 89cda43179088608b1b8b900b37dc96c68fa1d46636240795c6b26d16acbcc8a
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
  - path: history/records/ornithine_decarboxylase_activity/2026-09-12T023909Z-codex-330137.yaml
    sha256: 6005ef2da0284494e9dbac5407a678f3abc1404b097b7a18ef8192445e5d1a03
    role: context
  - path: history/records/ornithine_decarboxylase_activity/2026-12-26T120126Z-codex-237f37.yaml
    sha256: b2587a25ca2f752bdd5a388f44551898f82dda050d7f2cb2b057ae8a3b7dfb76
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
    sha256: 08bb7031de016fbb900bc615d20e5ee09522a288252d56a00edda398b2f935dc
    role: context
  - path: pages/category/ecology.html
    sha256: 3ef02c2c0aab3112147a48c658fccf9f93a4c1ef44f34f8c269d25d3b78d17c3
    role: context
  - path: pages/category/environment.html
    sha256: e2965f73d665a4c6817f4677a360ae84b960317b87fe9845826bc50d9b5cdb0b
    role: context
  - path: pages/category/genomics.html
    sha256: b4437de6593faa14b592ad594dd211e46401288f42d0d4cea9edb91c1789472c
    role: context
  - path: pages/category/metabolism.html
    sha256: 258bd76f01ec8f1105925c8626d4064c0ceaf002e50385b3a411cbfcca90bec9
    role: context
  - path: pages/category/morphology.html
    sha256: 50b351ad7e2c87079abb824d78d64d40ca6017361879ccb018f698dffddfa681
    role: context
  - path: pages/category/observation.html
    sha256: ec00483cd43d2af08c5f7593e454c2a850edd529540e381c0d1fe4de40c183df
    role: context
  - path: pages/category/other.html
    sha256: fdab54037aff98f9828f5752883df390f783dc39254a3fd45911cd6675a58acb
    role: context
  - path: pages/category/physiology.html
    sha256: 5089986438e5a37a3731185702941efadc84b0090af27eec547411eefc30f377
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 33dce4f20a997329d518f65773f03f4b7fd213a938c2148b49a0dd802f6fa462
    role: context
  - path: pages/category/upper.html
    sha256: 272370cc19289e927957a50166b623f3741bb9a9b285dd70125df9669fd01616
    role: context
  - path: pages/data/traits.json
    sha256: d7c92fd06f67062409b1d51de25d2a0f49b30cbecd5d1a8528cba1a928f0023d
    role: context
  - path: pages/graph.html
    sha256: 563a21364be00fe0d3da3c80d5193e76309f437ca764d9696f9986521d03baaa
    role: context
  - path: pages/index.html
    sha256: 641ecf8dcd7c858f264689f1c7d14dfeeb1f5416482df3f21b069c700c67a4b2
    role: context
  - path: pages/map.html
    sha256: db640480d3b0b3b9f901f9cc160de778124769a3fad1ec19044027347a5706d4
    role: context
  - path: pages/sequence-map.html
    sha256: 477f06e4d1001ebde18b281729904d32e4ccceb4fa13193ae722fe8ddb67d09e
    role: context
  - path: pages/traits/physiology/ornithine_decarboxylase_activity.html
    sha256: c8fb21a94df5ef3944be270c5bea935801f98813c4f6326350efbebb73a908d1
    role: context
  - path: pages/umap.html
    sha256: 06afc67f038570da948b6ab9ff6b730031e0db9f6337725adddc6a11ffcdb05c
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 60ed99b4a5b3324d53bee48902ca429b95505027857e168f60640aa923310f6b
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 122eb29b130de0ad332fa51c50574949d9199e3489776fc74f17ad686c3fff3a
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
    sha256: b7a87e31ea5efea528ecdb07fc869cf16e7e44fe5a56e3cb265fd30accc665c3
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: fa891d788a8cdc8defd426c623eceb3b4dd1f6a5b547a079adba76254545bbd7
    role: context
  - path: research/ornithine_decarboxylase_activity-causal-research-2026-12-26.md
    sha256: a319f7b4c186bee2344bfe425e539487bc9f13698d7bdea34035f5d07767d43a
    role: context
  - path: research/ornithine_decarboxylase_activity-causal-sources-2026-12-26.json
    sha256: fa4e156404455b55402417f7cb5712eea831c2b9f7f0db0b3779423ba99ed370
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_ornithine_decarboxylase_activity_trait.py
    sha256: fa8417bb4a6dfe43fda1fe4f69e7645aefbc0a617d348eabb138620d1c5b4b05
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
  path: data/traits/physiology/ornithine_decarboxylase_activity.yaml
  target_id: traitmech:000154
  label: ornithine decarboxylase activity
  ownership_note: Distinguish ornithine decarboxylase activity from cellular putrescine
    abundance. Verify both reaction products and the scope of the existing constitutive
    enzyme example.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The amended protein use was checked against the P21169 archive. The incremental
    audit found zero findings in 612 uses.
  target_ids:
  - traitmech:000154
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000154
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
  - traitmech:000154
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
  - traitmech:000154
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
  - traitmech:000154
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
  - traitmech:000154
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
  - traitmech:000154
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000154
  command: just validate-strict data/traits/physiology/ornithine_decarboxylase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    Live NCBITaxon resolution was skipped. The archived P21169 protein supplies the
    K-12 identifier.
  target_ids:
  - traitmech:000154
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the guarded write and round trip, graph, predicate,
    snippet and discussion checks. All 17 excerpts matched their archived sources.
    The single protein example matches the cited K-12 taxon.
  target_ids:
  - traitmech:000154
  command: .venv/bin/python .temp/causal-20261210/ornithine-balance-m5-v1665/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: reaction-balance
  name: reaction balance
  status: passed
  required: true
  summary: The four ChEBI formulas yield identical atom counts and a charge of +2
    on each side. The selected Rhea text and GO equation independently identify the
    participants.
  target_ids:
  - traitmech:000154
  command: .venv/bin/python .temp/causal-20261210/ornithine-balance-m5-v1665/terms.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-snapshots
  name: protein snapshots
  status: passed
  required: true
  summary: Only the SpeC use changed. The native UniProt resolver read the archived
    P21169 entry. The remaining inventory rows were unchanged.
  target_ids:
  - traitmech:000154
  command: .venv/bin/python .temp/causal-20261210/ornithine-balance-m5-v1665/local_protein.py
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
  - traitmech:000154
  command: .venv/bin/python .temp/causal-20261210/ornithine-balance-m5-v1665/verify_products.py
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
  - traitmech:000154
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 90 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000154
  command: .venv/bin/python .temp/causal-20261210/ornithine-balance-m5-v1665/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: catstudy
  kind: primary_source
  reference: doi:10.1128/jb.124.2.791-799.1975
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=1102531&retmode=xml
    — Cunningham-Rundles and Maas, PMID 1102531, abstract.
  accessed_at: '2026-12-26T12:01:54Z'
  support: supports
  summary: The K-12 study associates a large loss of extract activity with the speC
    locus. The polyamine dependence involved double mutants, so the graph stops at
    enzyme activity.
  snapshot_sha256: cc32514f75b6665a70c3612641a7f21f7b609df0c3264c447fd71c6fbeab4461
- evidence_id: biosynthetic
  kind: primary_source
  reference: doi:10.1016/0378-1119(94)90648-3
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7828866&retmode=xml
    — Boyle and colleagues, PMID 7828866, abstract.
  accessed_at: '2026-12-26T12:01:54Z'
  support: supports
  summary: The authors assign the biosynthetic ornithine decarboxylase to speC and
    report a predicted protein of 711 residues. The abstract names E. coli without
    specifying K-12.
  snapshot_sha256: 1f490f9828233beb2f5ea8324b86371adacb9b7088f90e122f5eafc62c02f418
- evidence_id: classdef
  kind: authority
  reference: source:iubmb:ec-4-1-1-17-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC4/1/1/17.html — EC 4.1.1.17, reaction
    and comments.
  accessed_at: '2026-12-26T12:01:54Z'
  support: supports
  summary: The accepted name and reaction identify the substrate and both products.
    The comments identify pyridoxal phosphate as a cofactor. The EC wording does not
    specify the ionic forms.
  snapshot_sha256: 82187a4e737386034f4f653e45bab40cbc922cf3d21db6f6e0bafb63955a5348
- evidence_id: speentry
  kind: database
  reference: source:uniprot:p21169-json
  locator: https://rest.uniprot.org/uniprotkb/P21169.json — P21169, version 177. Protein
    name, gene, organism, cofactor, catalytic activity and database matches.
  accessed_at: '2026-12-26T12:01:54Z'
  support: supports
  summary: The reviewed K-12 protein matches the gene name, length and NCBIfam family.
    Its annotation links the four chemical species to RHEA:22964. The GO activity
    annotation cites a direct assay. That citation was not independently assessed.
  snapshot_sha256: 3118210df17874be5df4ee1e6ad229c01f8d083a8e76baa42c45b99705d412db
- evidence_id: spefamily
  kind: database
  reference: source:ncbi:NF010092-family-html
  locator: https://www.ncbi.nlm.nih.gov/Structure/cdd/NF010092 — NCBI conserved domain
    display for NF010092, title and source.
  accessed_at: '2026-12-26T12:01:54Z'
  support: supports
  summary: The display identifies the family as ornithine decarboxylase. The taxon
    on this display is different from that of the protein example. The K-12 match
    comes from the P21169 cross-reference to NF010092, which names speC.
  snapshot_sha256: ed73805cd39225ac8a6473915362a63040474fea8408c6c7e7f39ed3964a83e6
- evidence_id: odcfam
  kind: database
  reference: source:interpro:ipr005308-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005308/ — InterPro
    IPR005308, entry type and name.
  accessed_at: '2026-12-26T12:01:54Z'
  support: supports
  summary: This N-terminal domain occurs in decarboxylases with different substrates.
    The earlier graph used it for the whole enzyme.
  snapshot_sha256: 3af12fb94c30e1f23fcf7b4323d27dbb6bfb8f33506af5dd2308246de5648482
- evidence_id: odcgroup
  kind: database
  reference: source:interpro:ipr011193-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011193/ — InterPro
    IPR011193, entry type and name.
  accessed_at: '2026-12-26T12:01:54Z'
  support: supports
  summary: This family includes ornithine, lysine and arginine decarboxylases. Its
    scope is broader than the SpeC example.
  snapshot_sha256: 5f34e24ebd47b3b84fce3438fa33d563e9689a72b4368748be2ce3890da7eb3b
- evidence_id: rhea22964web
  kind: authority
  reference: source:rhea:22964-derived-text
  locator: https://www.rhea-db.org/rhea/22964 — Rhea master reaction, selected lines
    6, 17, 20 and 22 through 25 from the archived text extraction.
  accessed_at: '2026-12-26T12:01:54Z'
  support: supports
  summary: The displayed formulas and charges match the pinned ChEBI terms. The master
    reaction identifies the participants. The EC and protein annotations supply their
    biochemical direction.
  snapshot_sha256: 416bb1071ea516cb5d0c3c6007a53423484a7ecc55aead391bb1f81004bd1753
- evidence_id: metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: Pinned METPO terms 1000059
  accessed_at: '2026-12-26T11:59:42Z'
  support: supports
  summary: The physiological parent describes an organismal phenotype. An enzyme function
    alone does not establish an equivalent class.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: chebi
  kind: authority
  reference: CHEBI 254
  locator: Pinned CHEBI terms 46911, 15378, 326268, 16526
  accessed_at: '2026-12-26T11:59:42Z'
  support: supports
  summary: The two positive charges on the input side are carried separately by ornithinium
    and the hydron. The product putrescine carries both charges.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: go
  kind: authority
  reference: GO releases/2026-07-26
  locator: Pinned GO terms 0004586
  accessed_at: '2026-12-26T11:59:42Z'
  support: supports
  summary: The molecular function uses the proton on the left side and includes both
    carbon dioxide and putrescine on the right.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: record
  area: identity
  topic: Which entity exhibits the phenotype?
  outcome: supported
  summary: A cell exhibits the phenotype when it produces active enzyme. The GO term
    names the molecular function. Neither that term nor the presence of putrescine
    establishes a matching organismal ontology class.
  target_ids:
  - traitmech:000154
  evidence_ids:
  - metpo
  - classdef
  - go
- assessment_id: example
  area: grounding
  topic: What connects the sequence to the K-12 example?
  outcome: supported
  summary: The genetic study names K-12 and the affected locus. The later abstract
    identifies the enzyme encoded by E. coli speC and reports 711 residues. The reviewed
    P21169 entry confirms the length, gene, taxon 83333 and reference proteome. The
    abstract alone cannot identify a particular reference strain.
  target_ids:
  - traitmech:000154
  evidence_ids:
  - catstudy
  - biosynthetic
  - speentry
- assessment_id: family
  area: grounding
  topic: How specific is the family assignment?
  outcome: supported
  summary: IPR005308 covers an N-terminal domain and IPR011193 includes several amino
    acid specificities. NCBIfam NF010092 names ornithine decarboxylase. P21169 carries
    the NF010092 match annotated as speC. The taxon used in the family display does
    not identify the example organism.
  target_ids:
  - traitmech:000154
  evidence_ids:
  - odcfam
  - odcgroup
  - spefamily
  - speentry
- assessment_id: chemistry
  area: graph
  topic: Where do the five carbons go?
  outcome: supported
  summary: Decarboxylation gives a four-carbon diamine and one carbon dioxide. The
    EC and GO definitions identify the products. The reviewed protein annotation identifies
    the Rhea master reaction. Its extracted formula lines agree with the four ChEBI
    terms.
  target_ids:
  - traitmech:000154
  evidence_ids:
  - classdef
  - go
  - speentry
  - rhea22964web
  - chebi
- assessment_id: balance
  area: graph
  topic: Does the proton represent transport?
  outcome: supported
  summary: L-ornithinium carries one charge. The hydron supplies a second charge and
    the fourteenth hydrogen. The putrescine dication carries both charges. These totals
    establish chemical balance and give no evidence for membrane transport. Pyridoxal
    phosphate serves as a cofactor and remains outside the net reaction.
  target_ids:
  - traitmech:000154
  evidence_ids:
  - chebi
  - go
  - rhea22964web
  - classdef
  - speentry
- assessment_id: phenotype
  area: scope
  topic: How far does the activity assay support the final edge?
  outcome: supported
  summary: Extracts had little residual activity. This links the locus to enzyme activity
    without establishing a complete loss. The growth comparison involved double mutants.
    Growth dependence cannot be assigned to this one locus from that comparison.
  target_ids:
  - traitmech:000154
  evidence_ids:
  - catstudy
  - biosynthetic
findings: []
actions: []
links:
- research/ornithine_decarboxylase_activity-causal-sources-2026-12-26.json
- research/ornithine_decarboxylase_activity-causal-research-2026-12-26.md
- history/records/ornithine_decarboxylase_activity/2026-12-26T120126Z-codex-237f37.yaml
limitations:
- Both primary publications were checked at abstract level. The enzyme assay supports
  a marked loss of activity. An exact residual rate, a growth effect due to SpeC alone
  and a role for every homolog remain outside the evidence.
- The Rhea material is a selected text extraction. The original web page and molecular
  structures were not reexamined. The chemical balance was recomputed from the local
  ChEBI release.
- The offline catalog returned no matches for the eight archived inputs. Registration
  remains unverified. No external requests were made.
tags:
- microbiology
- physiology
- ornithine
```
