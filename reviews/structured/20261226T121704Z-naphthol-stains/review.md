# What do fungal and algal Naphthol AS-BI stains establish?

- Review: 20261226T121704Z-naphthol-stains
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T12:09:47Z
- Finished UTC: 2026-12-26T12:17:04Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The fungal study used the named reporter for staining and another substrate for rates in solution. The algal particles identify retained dye. The molecular identity of the catalyst and its reaction products remain open.

## Scope And Provenance

Check the fungal gel evidence, algal localization and controls, and their relationship to the bacterial panels.

Selection: A local search found a fungal study with an exact substrate match. The earlier assessments covered the bacterial assays and algal evidence separately.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8e06731fe57db385307a56df9e7c0bf2b0fbfa82.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000174 | data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml | maintained | naphthol-AS-BI-phosphohydrolase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000174 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000174 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000174 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000174 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000174 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000174 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000174 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000174 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000174 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000174 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000174 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000174 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000174 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000174 | The structural canonical example audit passed with live resolution disabled. The existing bacterial example was unchanged. No new taxon identifier was assigned. |
| candidate | passed | True | traitmech:000174 | All eight excerpts matched their sources. The new excerpts come from the fungal paper and the algal thesis. The record passed strict round-trip, graph, predicate, snippet and discussion checks. The existing canonical example passed structural checks. |
| source check | passed | True | traitmech:000174 | Verified the archived object hashes and earlier excerpts. Checked the source pages for the substrate, visible products and controls, including the Figure 6 caption linking gel staining to the cytochemical procedure. |
| product comparison | passed | True | traitmech:000174 | Checked the example and source wording in the rendered page, the unchanged graph coverage, and the retained priority to build the missing graph. |
| qc | passed | True | traitmech:000174 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000174 | The 97 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which observations concern the named reporter?

identity: supported. Targets: traitmech:000174.

The bacterial table identifies the phosphate ester directly. Both fungal stains used it, and the algal thesis describes its cleavage before dye formation. An activity measured with another phosphate ester cannot establish a rate for this reporter.

### What do the bacterial studies measure?

evidence: supported. Targets: traitmech:000174.

The publisher table records eleven positive reactions. The species description reports activity in five isolates. The PubMed entry confirms the identity of the first study. The separate representations of that study do not add independent observations. The existing bacterial example is preserved.

### Can rates in solution be assigned to the stained gel bands?

scope: supported. Targets: traitmech:000174.

Nagasaki links the electrophoretic stains to the cytochemical methods. Both use the named phosphate ester. The quantitative assay uses p-nitrophenyl phosphate. The solution measurement cannot establish a rate of Naphthol AS-BI phosphate hydrolysis by a particular band.

### What can be inferred from the band and peak labels?

evidence: supported. Targets: traitmech:000174.

The Results and Figure 5 key agree with the curves, while the last caption sentence reverses the numeral assignment. Figure 6 uses a separate lettering scheme and marks B in the later acid lane with a question mark. The diagram does not connect a numbered peak to a gene or a particular band.

### Does the coiled inclusion establish an exclusive site of catalysis?

evidence: supported. Targets: traitmech:000174.

Swanson reports sparse particulate product, much less material in the fluoride control and no product without substrate. Figures 12 and 13 illustrate only the reaction and fluoride control. The author discusses differential diffusion. The observed deposits therefore give limited information about where the enzyme itself resides.

### Is an enzyme assignment justified?

graph: supported. Targets: traitmech:000174.

The positive cultures, gel bands and dye deposits establish reporter activity. None identifies a sequence-defined enzyme and verifies the products for that enzyme. The study in A. niger 1617 cannot be linked to a different reference strain by the species name alone. The visible stain is a readout of catalysis and does not qualify for the physical mechanism category.

## Findings

### protein-gap: The reporter activity lacks a verified catalyst and product assignment

major / open / confirmed; issue key: naphthol-as-bi-exact-microbial-enzyme-gap.

The two staining studies extend the evidence for the exact reporter. The assay profiles and stain distribution cannot connect the reaction to a particular microbial protein or independently identify its two products.

## Recommended Actions And Acceptance Checks

### verify-catalyst

Review direct biochemical and protein evidence for the named phosphate ester if it becomes available.

- Verify a sequence and taxon against an experiment on this substrate. A family name or gel band alone cannot supply that link.
- Verify the reaction products and distinguish them from the coupled dye. No native substrate claim is required for a graph limited to the reporter.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| nagasaki | doi:10.2323/jgam.14.263; https://www.jstage.jst.go.jp/article/jgam1955/14/3/14_3_263/_pdf — Printed pages 264 to 266 and 272 to 274, including Figures 5 and 6. | supports | Both acid and alkaline stains used Naphthol AS-BI phosphate. The gel bands used the cytochemical stains. The solution assay used p-nitrophenyl phosphate. Figure 5 has conflicting labels, and the later acid lane in Figure 6 carries a question mark beside B. The study does not identify the protein sequence behind a band. |
| alga1978 | source:ohiolink:osu175207266101974; https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&amp;disposition=inline — Swanson, printed pages 2, 12, 13, 17, 34 and 35. Figures 12 and 13. | supports | The author describes cleavage followed by dye formation. The fluoride and substrate-free controls support reporter activity. The images show the reaction and fluoride comparison. Retention of the visible product may vary among compartments. |
| ludfiani2024pubmedxml | doi:10.14202/vetworld.2024.143-149; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=38406367&amp;retmode=xml — PubMed 38406367, identifier and abstract. | supports | The PubMed record confirms the study of lactic acid bacteria. The substrate assignment comes from the separate table text. |
| ludfiani2024web | source:vetworld:ludfiani2024-api-zym-derived-text; https://www.veterinaryworld.org/Vol.17/January-2024/16.pdf — Publisher-derived text, Tables 1 and 2. | supports | The reporter has its own row separate from the other phosphatase assays. The results row records eleven positives. These are categorical readings. |
| otsuka2005web | source:pmc:PMC1233995-derived-text; https://pmc.ncbi.nlm.nih.gov/articles/PMC1233995/ — PMC-derived biochemical results. | supports | The species study includes this activity among the positive tests in five isolates. The diagnostic comparison leaves the enzyme sequence unresolved. |

## Limits And Additional Notes

- Band position and dye deposition leave molecular identity and product stoichiometry unresolved. A rate measured on p-nitrophenyl phosphate cannot be transferred to the Naphthol AS-BI phosphate stain.
- The bacterial tables and biochemical passage are retained text extractions. The fungal and algal figures were checked in local renderings of the original PDFs. The algal reaction description on printed page 2 was checked in the text layer.
- The separate fungal strain in the available protein record cannot identify the tested strain. A discovery result alone cannot validate a taxon. The existing bacterial example was preserved.
- The local catalog matched the earlier record for the PMC extraction. The other four identifiers had no local matches. Earlier registration statuses are historical. No external requests or publication were made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T121704Z-naphthol-stains
kind: record
repository: CultureBotAI/TraitMech
title: What do fungal and algal Naphthol AS-BI stains establish?
started_at: '2026-12-26T12:09:47Z'
finished_at: '2026-12-26T12:17:04Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked original figure renderings and text for
    the two staining studies, compared the separate solution assay and rechecked the
    bacterial excerpts.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The fungal study used the named reporter for staining and another substrate
  for rates in solution. The algal particles identify retained dye. The molecular
  identity of the catalyst and its reaction products remain open.
scope:
  description: Check the fungal gel evidence, algal localization and controls, and
    their relationship to the bacterial panels.
  selection: A local search found a fungal study with an exact substrate match. The
    earlier assessments covered the bacterial assays and algal evidence separately.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000174
  exclusions:
  - target: New canonical taxa
    reason: The studied strain and algal nomenclature require independent taxonomic
      confirmation.
  - target: Accession assignment
    reason: The retained sources do not identify the protein responsible for a particular
      stained band.
source:
  git_revision: 8e06731fe57db385307a56df9e7c0bf2b0fbfa82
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
    sha256: c94d43df915697d165b16f3467972a63c5a921215ce49aee5ca19382f25eb07d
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
    sha256: 943cf9857b0baea62b48bc528fc9586493e5e816485207429c59f17d18dc9599
    role: context
  - path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    sha256: ed45cd428ff033052fdefe41a620539c12f21f43aa7c95c9fa090f34404daac6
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
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-09-12T150952Z-codex-886c4b.yaml
    sha256: d9b9797cb2aacea297456dcd2defed81053b67ae5ab49cb04de678b86431c956
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-13T152510Z-codex-ed008b.yaml
    sha256: 740160bd0da82f41262872af21f6ca92935c408b0acddde62c28cfe22d061916
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-26T121119Z-codex-177159.yaml
    sha256: 30de6e1c9f0a554431dead17fe9172973d1f7288fc8847c32f7f1b64bf821b10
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
    sha256: 55db307257d6d76e36a97188584086ed8b9d329736f64ebf570f9d250ec503c4
    role: context
  - path: pages/category/ecology.html
    sha256: 2f8140a64662e776b089633e48bc5479bb19a254374232e7865a91e28b63cbfc
    role: context
  - path: pages/category/environment.html
    sha256: b61328dcecd6bb8aa87a701460a0587a0644ebe58dc6621374e9405b9c7f0650
    role: context
  - path: pages/category/genomics.html
    sha256: 7210ce83668a085b6fa258fffeeaae2fcc29cbe4dd8eac1f365fb78bdea57b4b
    role: context
  - path: pages/category/metabolism.html
    sha256: 3e924f43f36fa38f65839242fc0bcd91092aeb060c45f423b4bf0664ad663ec9
    role: context
  - path: pages/category/morphology.html
    sha256: 80e00d3b8ea9f28653904eadb9cd5d0d27dba3ba19ff9af90fb9fc8a00d44876
    role: context
  - path: pages/category/observation.html
    sha256: f1913583d1ed970403f283c041d370451c3c7b5801ad7bfa06217f6c3948460f
    role: context
  - path: pages/category/other.html
    sha256: 75046d87807831769b326523ef05fe04a273fb1d8c0d5b1fbaa4f6aabeb2acff
    role: context
  - path: pages/category/physiology.html
    sha256: 1dc08d66d0d87768c28a8049f1d6cc77b156fd6941e29db7733d1474d3a6a5ef
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 2560b6c0541bd3b385289e6459ec0c93e719831771a97455d35c9b359d011854
    role: context
  - path: pages/category/upper.html
    sha256: 9bfa3b4088342199b950a1e2fec14781d6784ed10285fe19e31d484a4e7a587f
    role: context
  - path: pages/data/traits.json
    sha256: b7984e880cb38861b0fa7b3aa9b6b377c84dc5d16b6b88dfbbee663f8fa24df4
    role: context
  - path: pages/graph.html
    sha256: 4faf5bf6f1ca04b87adc4f6e24de4f41f5c1012f7625f170b2a1826b9a805fd5
    role: context
  - path: pages/index.html
    sha256: 682072e4533b3a6715917a30ff4b22a4cd0ff280f06e036f765365305fbe92f1
    role: context
  - path: pages/map.html
    sha256: 34ddab988f3738948faaf5876888763fdae61ab3eb71e5bdadaf421ff32d78df
    role: context
  - path: pages/sequence-map.html
    sha256: 3badcec87f5153522055c38d219ed5cc5ce407906482edecee665fe6bff58eb0
    role: context
  - path: pages/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.html
    sha256: f5b623d2606ab8047ba51f43c2be61408670b39112029fb0c3a3997c543b97fb
    role: context
  - path: pages/umap.html
    sha256: d12919bec5bab6082a34f0575a4ac07ce3c03c792b75153c9bf3206bfa63adc2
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
    sha256: 26daa130f302b48d03af17b38d195c41633fa194f260c29fc5398b5e17786ed4
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: fa891d788a8cdc8defd426c623eceb3b4dd1f6a5b547a079adba76254545bbd7
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-causal-research-2026-12-13.md
    sha256: 5289070de834fdeb98bb01ef08501d79d9bc3b0901bbee75228fb2a7376eb132
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-causal-sources-2026-12-13.json
    sha256: f913e68c20a37df9970bdadc2295ad7e1b69c6442f4745607a453678183be5d9
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-mechanism-followup-2026-12-18.json
    sha256: 58e4e30b33a3f0d445e5890cf34bb61c4ce4f271e3a998dd931240117ee29cf0
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-mechanism-followup-2026-12-18.md
    sha256: 66a61c2344663717245936144c8a5c5c0775895bb7da14767fe27b4d9a247011
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-reporter-research-2026-12-26.md
    sha256: f07397f3d6e5e648cd187af5b36abf869a5625932cd51434165e0ff6f66fe44e
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-reporter-sources-2026-12-26.json
    sha256: 396584c3b8281986aca5e9a0b988a2de0067f7dc536d0ed1957cdb6e7c7173db
    role: context
  - path: reviews/structured/20261213T154757Z-naphthol-as-bi-microbial-enzyme-gap/review.md
    sha256: 104840cd716b132c0845d0568bdb69c3dfcfe48d085657dc8b82cdaa7308bd51
    role: context
  - path: reviews/structured/20261213T154757Z-naphthol-as-bi-microbial-enzyme-gap/review.yaml
    sha256: ebcd6065df48f1b573a507b585e870c1517f110db046431c8bb6c9bb6e9209ea
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_naphthol_as_bi_phosphohydrolase_activity_trait.py
    sha256: 6fb5427921f09c6774187ac7dd2c1dd6114efb3711515ef829dc0f4091584296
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
  path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  target_id: traitmech:000174
  label: naphthol-AS-BI-phosphohydrolase activity
  ownership_note: Check whether a naphthol AS-BI phosphatase stain assigns a particular
    enzyme to an observed band.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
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
  - traitmech:000174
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
  - traitmech:000174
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
  - traitmech:000174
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
  - traitmech:000174
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000174
  command: just validate-strict data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing bacterial example was unchanged. No new taxon identifier was assigned.
  target_ids:
  - traitmech:000174
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All eight excerpts matched their sources. The new excerpts come from the
    fungal paper and the algal thesis. The record passed strict round-trip, graph,
    predicate, snippet and discussion checks. The existing canonical example passed
    structural checks.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python .temp/causal-20261210/naphthol-stains-m5-v1666/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified the archived object hashes and earlier excerpts. Checked the source
    pages for the substrate, visible products and controls, including the Figure 6
    caption linking gel staining to the cytochemical procedure.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python .temp/causal-20261210/naphthol-stains-m5-v1666/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the example and source wording in the rendered page, the unchanged
    graph coverage, and the retained priority to build the missing graph.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python .temp/causal-20261210/naphthol-stains-m5-v1666/verify_products.py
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
  - traitmech:000174
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 97 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python .temp/causal-20261210/naphthol-stains-m5-v1666/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: nagasaki
  kind: primary_source
  reference: doi:10.2323/jgam.14.263
  locator: https://www.jstage.jst.go.jp/article/jgam1955/14/3/14_3_263/_pdf — Printed
    pages 264 to 266 and 272 to 274, including Figures 5 and 6.
  accessed_at: '2026-12-26T12:09:48Z'
  support: supports
  summary: Both acid and alkaline stains used Naphthol AS-BI phosphate. The gel bands
    used the cytochemical stains. The solution assay used p-nitrophenyl phosphate.
    Figure 5 has conflicting labels, and the later acid lane in Figure 6 carries a
    question mark beside B. The study does not identify the protein sequence behind
    a band.
  snapshot_sha256: 7fbc928d220043c7656aaee09be95512f295a2c33bf437c61c92534cca529e2f
- evidence_id: alga1978
  kind: primary_source
  reference: source:ohiolink:osu175207266101974
  locator: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&disposition=inline
    — Swanson, printed pages 2, 12, 13, 17, 34 and 35. Figures 12 and 13.
  accessed_at: '2026-12-26T12:09:48Z'
  support: supports
  summary: The author describes cleavage followed by dye formation. The fluoride and
    substrate-free controls support reporter activity. The images show the reaction
    and fluoride comparison. Retention of the visible product may vary among compartments.
  snapshot_sha256: aa30b8f9d2994b14b1bdec5b40b149f9a3049f8740812f6975d6a327b6747bc7
- evidence_id: ludfiani2024pubmedxml
  kind: primary_source
  reference: doi:10.14202/vetworld.2024.143-149
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38406367&retmode=xml
    — PubMed 38406367, identifier and abstract.
  accessed_at: '2026-12-26T12:09:48Z'
  support: supports
  summary: The PubMed record confirms the study of lactic acid bacteria. The substrate
    assignment comes from the separate table text.
  snapshot_sha256: 24baa6c5b1490a288eb66295083fa5ebd483ed3eb2a4c1f22174451f13922826
- evidence_id: ludfiani2024web
  kind: primary_source
  reference: source:vetworld:ludfiani2024-api-zym-derived-text
  locator: https://www.veterinaryworld.org/Vol.17/January-2024/16.pdf — Publisher-derived
    text, Tables 1 and 2.
  accessed_at: '2026-12-26T12:09:48Z'
  support: supports
  summary: The reporter has its own row separate from the other phosphatase assays.
    The results row records eleven positives. These are categorical readings.
  snapshot_sha256: 8688a6239fa800e78afc7783bd06e7ce57280220a5a11f4cbc4ad7425aa9a506
- evidence_id: otsuka2005web
  kind: primary_source
  reference: source:pmc:PMC1233995-derived-text
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1233995/ — PMC-derived biochemical
    results.
  accessed_at: '2026-12-26T12:09:48Z'
  support: supports
  summary: The species study includes this activity among the positive tests in five
    isolates. The diagnostic comparison leaves the enzyme sequence unresolved.
  snapshot_sha256: 3356550e9b21305f2a495640e8ae2a85cd382d5e24ab011c67a80164a8f6d0b9
assessments:
- assessment_id: scope
  area: identity
  topic: Which observations concern the named reporter?
  outcome: supported
  summary: The bacterial table identifies the phosphate ester directly. Both fungal
    stains used it, and the algal thesis describes its cleavage before dye formation.
    An activity measured with another phosphate ester cannot establish a rate for
    this reporter.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - ludfiani2024web
  - nagasaki
  - alga1978
- assessment_id: bacteria
  area: evidence
  topic: What do the bacterial studies measure?
  outcome: supported
  summary: The publisher table records eleven positive reactions. The species description
    reports activity in five isolates. The PubMed entry confirms the identity of the
    first study. The separate representations of that study do not add independent
    observations. The existing bacterial example is preserved.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - ludfiani2024pubmedxml
  - ludfiani2024web
  - otsuka2005web
- assessment_id: assays
  area: scope
  topic: Can rates in solution be assigned to the stained gel bands?
  outcome: supported
  summary: Nagasaki links the electrophoretic stains to the cytochemical methods.
    Both use the named phosphate ester. The quantitative assay uses p-nitrophenyl
    phosphate. The solution measurement cannot establish a rate of Naphthol AS-BI
    phosphate hydrolysis by a particular band.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - nagasaki
- assessment_id: bands
  area: evidence
  topic: What can be inferred from the band and peak labels?
  outcome: supported
  summary: The Results and Figure 5 key agree with the curves, while the last caption
    sentence reverses the numeral assignment. Figure 6 uses a separate lettering scheme
    and marks B in the later acid lane with a question mark. The diagram does not
    connect a numbered peak to a gene or a particular band.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - nagasaki
- assessment_id: site
  area: evidence
  topic: Does the coiled inclusion establish an exclusive site of catalysis?
  outcome: supported
  summary: Swanson reports sparse particulate product, much less material in the fluoride
    control and no product without substrate. Figures 12 and 13 illustrate only the
    reaction and fluoride control. The author discusses differential diffusion. The
    observed deposits therefore give limited information about where the enzyme itself
    resides.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - alga1978
- assessment_id: mechanism
  area: graph
  topic: Is an enzyme assignment justified?
  outcome: supported
  summary: The positive cultures, gel bands and dye deposits establish reporter activity.
    None identifies a sequence-defined enzyme and verifies the products for that enzyme.
    The study in A. niger 1617 cannot be linked to a different reference strain by
    the species name alone. The visible stain is a readout of catalysis and does not
    qualify for the physical mechanism category.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - nagasaki
  - alga1978
  - ludfiani2024web
  - otsuka2005web
findings:
- finding_id: protein-gap
  issue_key: naphthol-as-bi-exact-microbial-enzyme-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The reporter activity lacks a verified catalyst and product assignment
  description: The two staining studies extend the evidence for the exact reporter.
    The assay profiles and stain distribution cannot connect the reaction to a particular
    microbial protein or independently identify its two products.
  target_ids:
  - traitmech:000174
  field_paths:
  - causal_graphs
  - discussions#naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap
  evidence_ids:
  - nagasaki
  - alga1978
  - ludfiani2024web
  - otsuka2005web
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    role: authoritative trait record
actions:
- action_id: verify-catalyst
  description: Review direct biochemical and protein evidence for the named phosphate
    ester if it becomes available.
  finding_ids:
  - protein-gap
  target_ids:
  - traitmech:000174
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify a sequence and taxon against an experiment on this substrate. A family
    name or gel band alone cannot supply that link.
  - Verify the reaction products and distinguish them from the coupled dye. No native
    substrate claim is required for a graph limited to the reporter.
links:
- research/naphthol_as_bi_phosphohydrolase_activity-reporter-sources-2026-12-26.json
- research/naphthol_as_bi_phosphohydrolase_activity-reporter-research-2026-12-26.md
- history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-26T121119Z-codex-177159.yaml
- reviews/structured/20261213T154757Z-naphthol-as-bi-microbial-enzyme-gap/review.yaml
- research/naphthol_as_bi_phosphohydrolase_activity-causal-sources-2026-12-13.json
- research/naphthol_as_bi_phosphohydrolase_activity-mechanism-followup-2026-12-18.json
limitations:
- Band position and dye deposition leave molecular identity and product stoichiometry
  unresolved. A rate measured on p-nitrophenyl phosphate cannot be transferred to
  the Naphthol AS-BI phosphate stain.
- The bacterial tables and biochemical passage are retained text extractions. The
  fungal and algal figures were checked in local renderings of the original PDFs.
  The algal reaction description on printed page 2 was checked in the text layer.
- The separate fungal strain in the available protein record cannot identify the tested
  strain. A discovery result alone cannot validate a taxon. The existing bacterial
  example was preserved.
- The local catalog matched the earlier record for the PMC extraction. The other four
  identifiers had no local matches. Earlier registration statuses are historical.
  No external requests or publication were made.
tags:
- microbiology
- physiology
- phosphatase
```
