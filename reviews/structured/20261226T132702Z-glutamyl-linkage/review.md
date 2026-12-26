# Does gamma-glutamyl transfer explain the Glu-Glu arylamidase test?

- Review: 20261226T132702Z-glutamyl-linkage
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T13:19:15Z
- Finished UTC: 2026-12-26T13:27:02Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The panel distinguishes the two glutamyl tests. Fifty-three isolates have tabulated Glu-Glu scores. The reference structure and the K-12 transfer reaction involve different bonds. The catalyst and cleavage sequence for the historical reporter remain open.

## Scope And Provenance

Compare the reported Glu-Glu reaction with the chemical structure and the evidence for gamma-glutamyl transfer.

Selection: A prior review left the linkage and identity of the catalyst unresolved. The archive also contains two Ggt abstracts and the corresponding protein entry.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 427124d0a6b86d2b900f77d6d2d644c14a12fffd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000173 | data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml | maintained | glutamyl glutamic acid arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000173 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000173 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000173 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000173 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000173 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000173 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000173 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000173 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000173 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000173 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000173 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000173 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000173 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000173 | The structural canonical example audit passed with live resolution disabled. The record retains its existing Amygdalobacter example. |
| discussion and provenance tests | passed | True | traitmech:000173 | All 45 additional tests passed for discussion anchors and data, curation events and offline snippet verification. |
| candidate | passed | True | traitmech:000173 | All nine excerpts matched the archived sources. The guarded round trip, graph, predicate, example, snippet and discussion checks passed. |
| source check | passed | True | traitmech:000173 | Checked eight archived objects. Verified the separate substrates, the displayed columns and the scoring legend. Compared the registered structure with release 254 of ChEBI and checked the K-12 protein references. |
| product comparison | passed | True | traitmech:000173 | Checked the existing example, the excerpts, the group totals and the discussion entries in the rendered page, the unchanged graph coverage, and the retained priority to build the missing graph. |
| qc | passed | True | traitmech:000173 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000173 | The 100 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which activity does this record represent?

identity: supported. Targets: traitmech:000173.

The positive Amygdalobacter and Olleya entries name the Glu-Glu reporter activity. The Hall study distinguishes a positive Leu-Gly response from a negative Glu-Glu response. Results from a different reporter cannot establish this phenotype.

### Do the two historical tests use the same reporter?

scope: supported. Targets: traitmech:000173.

Row 36 gives one gamma-glutamyl residue attached to the reporter. Row 57 names two glutamates. Row 39 shows how this paper marks an alpha linkage for glutamyl histidine. The authors do not provide that information for row 57. The alpha linkage in CHEBI:90727 applies to that reference compound.

### Which conclusions follow from Table 4?

scope: supported. Targets: traitmech:000173.

The penultimate column, 57, contains a negative group of ten, weakly positive groups of six and fourteen, and seven strongly positive groups totaling 23. These ten groups contain 53 isolates. Footnote b allows either sign for omitted tests. It does not tell us which sign to assign to 36.

### Does the evidence for Ggt explain the dipeptide result?

graph: supported. Targets: traitmech:000173.

The K-12 work names glutathione and a gamma-glutamyl nitroanilide as donors and describes a gamma-glutamyl intermediate with glutathione. UniProtKB P18956 cites both studies. Neither abstract describes the Glu-Glu naphthylamide as a substrate or identifies a peptide released from it.

## Findings

### exact-reporter-mechanism-gap: Exact reporter chemistry and causal protein remain unresolved

major / open / confirmed; issue key: glutamyl-glutamate-arylamidase-exact-reporter-mechanism-gap.

The panel reports variable activity on substrate 57 and omits the sign for substrate 36. The registry structure specifies an alpha bond, but the historical paper leaves the linkage between the two glutamates open. Studies of K-12 Ggt on gamma-glutamyl donors cannot establish a catalyst for substrate 57 or distinguish release of the intact dipeptide from successive cleavages.

## Recommended Actions And Acceptance Checks

### resolve-exact-reporter-mechanism

Review direct evidence of turnover of a chemically identified Glu-Glu arylamide by a microbial protein when available.

- Check the linkage between residues, the reporter and the observed cleavage products in the same study.
- Verify the tested protein and its sequence reference before assigning a causal edge. Keep activity on other substrates distinct.
- Retain strain and assay context, including weak scores and the uncertain sign of omitted columns.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| table | doi:10.1007/BF00429320; https://link.springer.com/content/pdf/10.1007/BF00429320.pdf — Table 2, page 166, row 57. Read with rows 36 and 39 and Table 4, page 168. | supports | Table 2 names a single gamma-glutamyl reporter in row 36, an explicitly alpha-linked Glu-His reporter in row 39 and the Glu-Glu reporter in row 57. Table 4 reports results for 57. It omits 36 and its footnote does not give the sign of the uniform response. |
| reporter | source:chebi:CHEBI90727-html; https://www.ebi.ac.uk/chebi/CHEBI:90727 — Entry title and structure, cross-checked with ChEBI release 254. | supports | The registry structure has two free side-chain carboxyls. Its alpha peptide bond and terminal 2-naphthylamide are distinct. The name cannot identify the historical material. |
| properties | doi:10.1128/jb.168.3.1325-1331.1986; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=2877974&amp;retmode=xml — PMID 2877974, abstract, donors for transpeptidation. | supports | The two donors named for the transfer reaction are glutathione and gamma-glutamyl-p-nitroanilide. The latter contains one glutamyl residue. |
| intermediate | doi:10.1073/pnas.0511020103; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16618936&amp;retmode=xml — PMID 16618936, abstract, enzyme intermediate. | supports | The structure describes an intermediate formed with glutathione. It supplies no direct evidence of turnover of the dipeptide reporter. |
| ggtref | source:uniprot:p18956-json; https://rest.uniprot.org/uniprotkb/P18956.json — UniProtKB P18956, function, catalytic activity and references. | supports | The reviewed K-12 entry identifies a gamma-glutamyl bond in glutathione and distinguishes hydrolysis from transfer. Its references include both primary studies. |
| panel | doi:10.1099/ijsem.0.006017; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML — Table 3, API Rapid 32A, exact row. | supports | The four Amygdalobacter isolates score positive. The F. sanguinis comparator scores negative. The named phenotype is distinct from an enzyme assignment. |
| olleya | doi:10.1099/ijs.0.63642-0; https://archimer.ifremer.fr/doc/00000/457/149.pdf — Page 1560, positive results in the species description. | supports | The species description places the named activity among positive results. The entry identifies no catalyst. |
| hall | doi:10.1128/jcm.40.9.3427-3431.2002; https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf — Page 3428, list of negative reactions. | supports | The same report lists leucylglycine among positive results and glutamylglutamic acid arylamidase among negative results. The assays cannot be treated as interchangeable. |

## Limits And Additional Notes

- The group totals come from the Table 4 symbols and group sizes. They describe the 53 tabulated isolates. They do not resolve the differing study totals.
- The registry provides a reference structure. The historical panel name and later diagnostic results do not authenticate a specific lot or a conserved formulation.
- The two Ggt papers were checked at abstract level. The UniProt entry is a database annotation. These sources concern other substrates. They cannot establish either activity or inactivity on this reporter.
- The primary checks concerned the specified pages, rows, entries and abstracts. New catalog queries returned no local matches. Earlier receipts record five objects as pending and three with registration unverified. No retrieval or registration was attempted.
- A supplementary search of 1,908 local archive members found no matching text for the reporter names and identifiers checked. Four PDF text layers remained unresolved and no OCR was performed. This search cannot exclude evidence elsewhere.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T132702Z-glutamyl-linkage
kind: record
repository: CultureBotAI/TraitMech
title: Does gamma-glutamyl transfer explain the Glu-Glu arylamidase test?
started_at: '2026-12-26T13:19:15Z'
finished_at: '2026-12-26T13:27:02Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the archived table images, reconstructed
    the scores, compared two versions of the registry structure and checked the substrates
    named in the two primary abstracts and protein entry.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The panel distinguishes the two glutamyl tests. Fifty-three isolates have
  tabulated Glu-Glu scores. The reference structure and the K-12 transfer reaction
  involve different bonds. The catalyst and cleavage sequence for the historical reporter
  remain open.
scope:
  description: Compare the reported Glu-Glu reaction with the chemical structure and
    the evidence for gamma-glutamyl transfer.
  selection: A prior review left the linkage and identity of the catalyst unresolved.
    The archive also contains two Ggt abstracts and the corresponding protein entry.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000173
  exclusions:
  - target: Identity of the historical reagent
    reason: Neither the registry entry nor the row name authenticates the material
      used in the panel.
  - target: Transfer of a protein assignment across assays
    reason: The reviewed Ggt experiments name different substrates.
source:
  git_revision: 427124d0a6b86d2b900f77d6d2d644c14a12fffd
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
  - path: app/discussions/data.js
    sha256: 37cc9435973b9b002b1f0f0a7dc608736ec7fedb3759d23f8ac5d96306124e83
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
    sha256: 5ecd2d63b44d35f056e221617121ae9e0a158cb8095695bafc83ca739908f841
    role: context
  - path: data/traits/physiology/gamma_glutamyltransferase_activity.yaml
    sha256: 30dab510d2b069e4c03d8434d8b18c91537bd3a5fc4f2cd0a140feaa2484b8a2
    role: context
  - path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    sha256: 522002134daabe069d573762bd740c4594e626137234e782c3422fa59b0584c7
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
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-09-12T142358Z-codex-3c7c84.yaml
    sha256: fc85bae88b6911eb100b9f7fb20c83c1988d813d635b2f8e7ac89402680cb15b
    role: context
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-13T142901Z-codex-1e46c3.yaml
    sha256: f87691b035bbe9e7c033aeacbab197ac9f698f0ea46ec20bb96a8b3e07371895
    role: context
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-26T132128Z-codex-69e78a.yaml
    sha256: dcc5f614304210678f66d1c81471c3076d89d5c11458ca05491b17f4f6baf45e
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
    sha256: 50d0ab777edcd31621b2f462ca2f5f98074c27656b0af07f1ebea3faf44b5c86
    role: context
  - path: pages/category/ecology.html
    sha256: fce72d734eab4e9980aef850c032dace26ee065615807bd37b947ce73a3f4a95
    role: context
  - path: pages/category/environment.html
    sha256: ced10094dd5247d4c2bc00c95f8fda38db4bd6876a26f961cad3bed38eb9b822
    role: context
  - path: pages/category/genomics.html
    sha256: f1884e9c44981f86a6b5d84a3c0ffea5949d56a56181616e835ef7938f2699e1
    role: context
  - path: pages/category/metabolism.html
    sha256: 4a9c3d621839709195ac056d0d4d1f98d9f00aeb4f98c345289df3170b2efba5
    role: context
  - path: pages/category/morphology.html
    sha256: cc0bd8da064ec17ffdb65a2feb13a994dda4d3b7711834faeb8e5bc3d9ac932a
    role: context
  - path: pages/category/observation.html
    sha256: 27bc9e2b82d3acdd3cd46090a12d953a2f877f7848b3e3d6e91a7cd3df62f9af
    role: context
  - path: pages/category/other.html
    sha256: 8413a9dd4c314c81189cd6428fcaa0bf494d62680e197699f34af835541eee6f
    role: context
  - path: pages/category/physiology.html
    sha256: 4c0e1c96e9a89d1a00881b07d48008845f92994c1b43d82a1fd943008b181c4b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: ae415e68be96906656dd06edbc2fee1eff1b042774022699fb9c21f2aa4856bb
    role: context
  - path: pages/category/upper.html
    sha256: a9046b51c0f0c98a71e549cb16f5b47cf40fd1e3864851e4600eb43ab33f3dba
    role: context
  - path: pages/data/traits.json
    sha256: 9b3828ce5860080c18fca389456c994537fb953a073c24b14be175f729a87e81
    role: context
  - path: pages/graph.html
    sha256: 7309417f6700c4f27fee0a5ea7af895a11c49ef38af6fc6135249f8fd304d6a8
    role: context
  - path: pages/index.html
    sha256: e671dd6b7f0ad8fa26a6f856a810e5c444190231f095cb01dc8295665f94a430
    role: context
  - path: pages/map.html
    sha256: 7d24bc95127c61fca16ab282b493824b7f2b57b6b94470efb1d119a9ed3c9201
    role: context
  - path: pages/sequence-map.html
    sha256: e5c0e0c0c65757a8cda192faee540cd428e3c8d2c39e7528672c8d0aac7fdcde
    role: context
  - path: pages/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.html
    sha256: 373fdc9f697a9a02031add97d3261ac1ef9f2362e42348e49431f690662e1845
    role: context
  - path: pages/umap.html
    sha256: ba1e043a2b5c5f4717dd3468166d7268b75c2ed0520ea30db265b885200f4d15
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
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/gamma_glutamyltransferase_activity-causal-research-2026-12-26.md
    sha256: de436932bd45b7a52bc9ded40568a0aa5f79496459897e1b2cb0f12028f355bb
    role: context
  - path: research/gamma_glutamyltransferase_activity-causal-sources-2026-12-26.json
    sha256: 4c0c942ccf420d427685a1633f4c639648982ca968da6e2886c88a8be2f22da8
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 48f55e2355887609c5e79d1a0be2850fa35fa195058bd4106baa591293ee09b9
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 2ca451dd746a07b6810782c32359b93ef18da60f73ce0601288ba62a7096d932
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-linkage-research-2026-12-26.md
    sha256: 081ac47006373c8e4f9693b2e5731f5bc400749ea9aa6fe818a254817e125cb8
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-linkage-sources-2026-12-26.json
    sha256: 88d7a1a0ab46a538cc731c86e78fcda375705a171e934ccd2de58451bad10f74
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-mechanism-followup-2026-12-19.json
    sha256: 970b802c11df55b886d9373379566d18e9992f4505cd8c7c5ee2a452cc8aebab
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-mechanism-followup-2026-12-19.md
    sha256: 09f1848a7a3aa794120fe909d569e6abf34bf908cae922c240ea18c5be3ececc
    role: context
  - path: reviews/structured/20261213T145016Z-glutamyl-glutamate-arylamidase-mechanism-gap/review.md
    sha256: db757559c643338bd44f4608ff354069188785e2ba064711811e77127ea7473a
    role: context
  - path: reviews/structured/20261213T145016Z-glutamyl-glutamate-arylamidase-mechanism-gap/review.yaml
    sha256: 92b4241e4890121a11736a6c60efeb78d4e3fd96bd6cb2b7815b547c13810a7f
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_glutamyl_glutamic_acid_arylamidase_activity_trait.py
    sha256: df66579cea6763854f1753aeb527ae7745eef2c7e524d50f696d760222dda1b9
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
  - path: scripts/verify_snippets.py
    sha256: 721c1c5f5ef975c0f12c156fe2826dca5c2da109d6813175bb013b0512f94c1a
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
  - path: tests/test_audit_discussion_anchors.py
    sha256: 26a618102ca451ad7cdb3bbe0c52defdecb47e8b184d79f5916361d676bec5c7
    role: context
  - path: tests/test_audit_discussions_data.py
    sha256: e359ae8691dfc6284cc04d2320d6e76df03a35795e085e5914b7fa616dac26d3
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
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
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
  - path: tests/test_verify_snippets.py
    sha256: b63833cef2b056d8d482edb2d918d37cb2149882205f7e799bf704ae326a88c5
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- target_id: traitmech:000173
  path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
  label: glutamyl glutamic acid arylamidase activity
  kind: maintained
  ownership_note: Exact dipeptide reporter phenotype; evidence clarification with
    an unresolved causal mechanism.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the verified inventory. Protein use did not
    change.
  target_ids:
  - traitmech:000173
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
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
  - traitmech:000173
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
  - traitmech:000173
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
  - traitmech:000173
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
  - traitmech:000173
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
  - traitmech:000173
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000173
  command: just validate-strict data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The record retains its existing Amygdalobacter example.
  target_ids:
  - traitmech:000173
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events and offline snippet verification.
  target_ids:
  - traitmech:000173
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All nine excerpts matched the archived sources. The guarded round trip,
    graph, predicate, example, snippet and discussion checks passed.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python .temp/causal-20261210/glutamate-linkage-m5-v1673/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked eight archived objects. Verified the separate substrates, the displayed
    columns and the scoring legend. Compared the registered structure with release
    254 of ChEBI and checked the K-12 protein references.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python .temp/causal-20261210/glutamate-linkage-m5-v1673/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the existing example, the excerpts, the group totals and the discussion
    entries in the rendered page, the unchanged graph coverage, and the retained priority
    to build the missing graph.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python .temp/causal-20261210/glutamate-linkage-m5-v1673/verify_products.py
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
  - traitmech:000173
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 100 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python .temp/causal-20261210/glutamate-linkage-m5-v1673/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: table
  kind: primary_source
  reference: doi:10.1007/BF00429320
  locator: https://link.springer.com/content/pdf/10.1007/BF00429320.pdf — Table 2,
    page 166, row 57. Read with rows 36 and 39 and Table 4, page 168.
  accessed_at: '2026-12-26T13:19:15Z'
  support: supports
  summary: Table 2 names a single gamma-glutamyl reporter in row 36, an explicitly
    alpha-linked Glu-His reporter in row 39 and the Glu-Glu reporter in row 57. Table
    4 reports results for 57. It omits 36 and its footnote does not give the sign
    of the uniform response.
  snapshot_sha256: 086cc515ceea16795621aa685e8d90b42720ad180cb0e97d1ed7d1f9f925caa7
- evidence_id: reporter
  kind: database
  reference: source:chebi:CHEBI90727-html
  locator: https://www.ebi.ac.uk/chebi/CHEBI:90727 — Entry title and structure, cross-checked
    with ChEBI release 254.
  accessed_at: '2026-12-26T13:19:15Z'
  support: supports
  summary: The registry structure has two free side-chain carboxyls. Its alpha peptide
    bond and terminal 2-naphthylamide are distinct. The name cannot identify the historical
    material.
  snapshot_sha256: aa62d89dbc2f25e9eb19d2cabd833265dc5a837bfa60a40ba8860d2bd2e7d56e
- evidence_id: properties
  kind: primary_source
  reference: doi:10.1128/jb.168.3.1325-1331.1986
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2877974&retmode=xml
    — PMID 2877974, abstract, donors for transpeptidation.
  accessed_at: '2026-12-26T13:19:15Z'
  support: supports
  summary: The two donors named for the transfer reaction are glutathione and gamma-glutamyl-p-nitroanilide.
    The latter contains one glutamyl residue.
  snapshot_sha256: 2a13825dd3dcbdf0e17e46f86243a73ecfda74c3edacfc350b61bf44263a9663
- evidence_id: intermediate
  kind: primary_source
  reference: doi:10.1073/pnas.0511020103
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16618936&retmode=xml
    — PMID 16618936, abstract, enzyme intermediate.
  accessed_at: '2026-12-26T13:19:15Z'
  support: supports
  summary: The structure describes an intermediate formed with glutathione. It supplies
    no direct evidence of turnover of the dipeptide reporter.
  snapshot_sha256: cbe9f04e60c83764d31da57c272139c11699e1bee59a6f8c8cbdaa9edc65cf3b
- evidence_id: ggtref
  kind: database
  reference: source:uniprot:p18956-json
  locator: https://rest.uniprot.org/uniprotkb/P18956.json — UniProtKB P18956, function,
    catalytic activity and references.
  accessed_at: '2026-12-26T13:19:15Z'
  support: supports
  summary: The reviewed K-12 entry identifies a gamma-glutamyl bond in glutathione
    and distinguishes hydrolysis from transfer. Its references include both primary
    studies.
  snapshot_sha256: 8da7ababed00b0062c1270ddee6a51dde29652aad50b8e015193d7bfa6c913c8
- evidence_id: panel
  kind: primary_source
  reference: doi:10.1099/ijsem.0.006017
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML
    — Table 3, API Rapid 32A, exact row.
  accessed_at: '2026-12-26T13:19:15Z'
  support: supports
  summary: The four Amygdalobacter isolates score positive. The F. sanguinis comparator
    scores negative. The named phenotype is distinct from an enzyme assignment.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: olleya
  kind: primary_source
  reference: doi:10.1099/ijs.0.63642-0
  locator: https://archimer.ifremer.fr/doc/00000/457/149.pdf — Page 1560, positive
    results in the species description.
  accessed_at: '2026-12-26T13:19:15Z'
  support: supports
  summary: The species description places the named activity among positive results.
    The entry identifies no catalyst.
  snapshot_sha256: b23ca3d4a4215d60cbe389c92dc7b9127c60dd92dee911547109133b5f5b0e17
- evidence_id: hall
  kind: primary_source
  reference: doi:10.1128/jcm.40.9.3427-3431.2002
  locator: https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf
    — Page 3428, list of negative reactions.
  accessed_at: '2026-12-26T13:19:15Z'
  support: supports
  summary: The same report lists leucylglycine among positive results and glutamylglutamic
    acid arylamidase among negative results. The assays cannot be treated as interchangeable.
  snapshot_sha256: d36954c65c0f8f12729d10a87be9517848bffc7df4bbade9d37394724f55b0ec
assessments:
- assessment_id: readout
  area: identity
  topic: Which activity does this record represent?
  outcome: supported
  summary: The positive Amygdalobacter and Olleya entries name the Glu-Glu reporter
    activity. The Hall study distinguishes a positive Leu-Gly response from a negative
    Glu-Glu response. Results from a different reporter cannot establish this phenotype.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - panel
  - olleya
  - hall
- assessment_id: identity
  area: scope
  topic: Do the two historical tests use the same reporter?
  outcome: supported
  summary: Row 36 gives one gamma-glutamyl residue attached to the reporter. Row 57
    names two glutamates. Row 39 shows how this paper marks an alpha linkage for glutamyl
    histidine. The authors do not provide that information for row 57. The alpha linkage
    in CHEBI:90727 applies to that reference compound.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - table
  - reporter
- assessment_id: scores
  area: scope
  topic: Which conclusions follow from Table 4?
  outcome: supported
  summary: The penultimate column, 57, contains a negative group of ten, weakly positive
    groups of six and fourteen, and seven strongly positive groups totaling 23. These
    ten groups contain 53 isolates. Footnote b allows either sign for omitted tests.
    It does not tell us which sign to assign to 36.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - table
- assessment_id: substrate
  area: graph
  topic: Does the evidence for Ggt explain the dipeptide result?
  outcome: supported
  summary: The K-12 work names glutathione and a gamma-glutamyl nitroanilide as donors
    and describes a gamma-glutamyl intermediate with glutathione. UniProtKB P18956
    cites both studies. Neither abstract describes the Glu-Glu naphthylamide as a
    substrate or identifies a peptide released from it.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - properties
  - intermediate
  - ggtref
  - reporter
  - table
findings:
- finding_id: exact-reporter-mechanism-gap
  issue_key: glutamyl-glutamate-arylamidase-exact-reporter-mechanism-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Exact reporter chemistry and causal protein remain unresolved
  description: The panel reports variable activity on substrate 57 and omits the sign
    for substrate 36. The registry structure specifies an alpha bond, but the historical
    paper leaves the linkage between the two glutamates open. Studies of K-12 Ggt
    on gamma-glutamyl donors cannot establish a catalyst for substrate 57 or distinguish
    release of the intact dipeptide from successive cleavages.
  target_ids:
  - traitmech:000173
  field_paths:
  - causal_graphs
  - discussions#glutamyl-glutamic-acid-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - table
  - reporter
  - properties
  - intermediate
  - ggtref
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-exact-reporter-mechanism
  description: Review direct evidence of turnover of a chemically identified Glu-Glu
    arylamide by a microbial protein when available.
  finding_ids:
  - exact-reporter-mechanism-gap
  target_ids:
  - traitmech:000173
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Check the linkage between residues, the reporter and the observed cleavage products
    in the same study.
  - Verify the tested protein and its sequence reference before assigning a causal
    edge. Keep activity on other substrates distinct.
  - Retain strain and assay context, including weak scores and the uncertain sign
    of omitted columns.
links:
- research/glutamyl_glutamic_acid_arylamidase_activity-linkage-sources-2026-12-26.json
- research/glutamyl_glutamic_acid_arylamidase_activity-linkage-research-2026-12-26.md
- history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-26T132128Z-codex-69e78a.yaml
- reviews/structured/20261213T145016Z-glutamyl-glutamate-arylamidase-mechanism-gap/review.yaml
- research/glutamyl_glutamic_acid_arylamidase_activity-causal-sources-2026-12-13.json
- research/glutamyl_glutamic_acid_arylamidase_activity-mechanism-followup-2026-12-19.json
- research/gamma_glutamyltransferase_activity-causal-sources-2026-12-26.json
limitations:
- The group totals come from the Table 4 symbols and group sizes. They describe the
  53 tabulated isolates. They do not resolve the differing study totals.
- The registry provides a reference structure. The historical panel name and later
  diagnostic results do not authenticate a specific lot or a conserved formulation.
- The two Ggt papers were checked at abstract level. The UniProt entry is a database
  annotation. These sources concern other substrates. They cannot establish either
  activity or inactivity on this reporter.
- The primary checks concerned the specified pages, rows, entries and abstracts. New
  catalog queries returned no local matches. Earlier receipts record five objects
  as pending and three with registration unverified. No retrieval or registration
  was attempted.
- A supplementary search of 1,908 local archive members found no matching text for
  the reporter names and identifiers checked. Four PDF text layers remained unresolved
  and no OCR was performed. This search cannot exclude evidence elsewhere.
tags:
- microbiology
- physiology
- arylamidase
```
