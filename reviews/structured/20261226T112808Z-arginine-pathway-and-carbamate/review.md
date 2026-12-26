# Which reaction produces ATP during arginine breakdown?

- Review: 20261226T112808Z-arginine-pathway-and-carbamate
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T11:18:50Z
- Finished UTC: 2026-12-26T11:28:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three distinct enzyme families account for deimination, carbamoyl transfer and ATP formation. The final transfer yields carbamate. Its spontaneous breakdown accounts for the remaining inorganic products. The measured amino acid profiles have a different evidential scope from the calculated ATP yield.

## Scope And Provenance

Check the trait, all 27 edges, three species-level protein examples, the scope of the CTC 494 measurements and reaction balance.

Selection: The earlier graph grouped three proteins under the first family and used an identifier for decarboxylation and an obsolete pathway term.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base eea5644cd8068a068375b0fb900ee6c61d647214.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000164 | data/traits/physiology/arginine_dihydrolase_activity.yaml | maintained | arginine dihydrolase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000164 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000164 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000164 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000164 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000164 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000164 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000164 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000164 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000164 | The three amended examples were checked against the archived protein entries. The incremental audit found zero findings in 612 uses. |
| ground nodes | passed | True | traitmech:000164 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000164 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000164 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000164 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000164 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000164 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000164 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000164 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000164 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000164 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000164 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000164 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000164 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000164 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000164 | The structural canonical example audit passed with ontology lookups disabled. The three archived protein entries confirm the canonical taxon label and identifier at species level. |
| candidate | passed | True | traitmech:000164 | All 45 excerpts match their local sources. The candidate passed round-trip validation, graph, predicate, snippet and discussion checks. The three reference proteins each match the cited example species. |
| reaction balance | passed | True | traitmech:000164 | The 12 chemical forms in ChEBI balance for atoms and charge in each of four reactions. Cancelling the intermediates reproduces the net equation. The four assigned GO terms were checked alongside the obsolete term and the incorrect decarboxylase term. |
| protein snapshots | passed | True | traitmech:000164 | Only the three rows for this record changed. The native UniProt resolver used one archived JSON response per accession. The remaining inventory rows stayed unchanged. |
| product comparison | passed | True | traitmech:000164 | The page reproduces all 22 nodes, 27 edges and three protein examples. The record and priority indexes changed only for this trait. The graph coverage row counts three grounded protein nodes. |
| qc | passed | True | traitmech:000164 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000164 | The 92 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Does the name describe one enzyme or a pathway?

identity: supported. Targets: traitmech:000164.

EC 3.5.3.6 includes arginine dihydrolase as a name for the deiminase. The phenotype requires ATP production. The graph places the catalytic activity at the first step and reserves the trait for the complete route. The question of a corresponding organism-level ontology term remains open.

### Which proteins carry out the three activities?

grounding: supported. Targets: traitmech:000164.

The previous node grouped all three accessions in the deiminase family. The gene assignments, reviewed protein names and InterPro families distinguish ArcA, ArcB and ArcC. All three reviewed records cite the same sequence paper and identify the species Latilactobacillus sakei, NCBITaxon 1599.

### How does citrulline connect the first two reactions?

graph: supported. Targets: traitmech:000164.

ArcA yields citrulline and ammonium. The pathway description fixes the direction of ArcB toward ornithine and carbamoyl phosphate. This is the reverse of the written UniProt equation. In the ionic convention one hydron and hydrogenphosphate accompany citrulline.

### What does ArcC make directly?

graph: supported. Targets: traitmech:000164.

The nomenclature entry divides the overall reaction into a phosphate transfer and a spontaneous step. Reading reaction 1a in the direction of ATP formation yields ATP and carbamate. Reaction 1b then accounts for the inorganic carbon and ammonia. Only the kinase step has an enabling protein.

### How do the individual reactions compare with the net equation?

evidence: supported. Targets: traitmech:000164.

Cancelling carbamate recovers the combined kinase equation in the direction of ATP production. Cancelling citrulline and carbamoyl phosphate as well leaves one ornithinium, one ATP, one hydrogencarbonate and two ammonium ions as products. The aggregate charge on each side is minus two. The balance predicts a yield only for a completed reaction.

### What did the strain comparison measure?

scope: supported. Targets: traitmech:000164.

Rimaux and colleagues report citrulline and ornithine in CTC 494. A separate study describes extracellular citrulline and its subsequent uptake. The measured products cannot establish one ATP per arginine supplied to a culture. The protein sequences are species examples. An exact match to the assay strain remains unverified.

### How is the specific route distinguished from other arginine pathways?

grounding: supported. Targets: traitmech:000164.

The first reaction loses ammonia by deimination. The previous decarboxylase identifier described a different reaction. The replacement for the obsolete GO pathway term includes other routes. A distinct node for this route links its three activities to the phenotype and points to the broader process by subclass.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| rimpmc | doi:10.1128/aem.07724-11; https://pmc.ncbi.nlm.nih.gov/articles/PMC3416364/ — Rimaux et al., abstract, introduction and Figure 1 caption, PMID 22544250. | supports | The authors describe the three activities in sequence. Their summary of the final conversion includes the inorganic products that appear after phosphate transfer. |
| products | doi:10.1016/j.fm.2010.11.016; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=21356470&amp;retmode=xml — Rimaux et al., abstract, PMID 21356470. | supports | Strain CTC 494 yielded both citrulline and ornithine during arginine conversion. The abstract supplies no measurement of one ATP per arginine. |
| sequence | doi:10.1128/jb.180.16.4154-4159.1998; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=9696763&amp;retmode=xml — Zúñiga et al., abstract, PMID 9696763. | supports | The authors identify three distinct genes for deiminase, transferase and kinase. All three reviewed entries cite this paper. |
| exchange | doi:10.1016/j.resmic.2012.11.004; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=23178175&amp;retmode=xml — Rimaux et al., abstract, PMID 23178175. | supports | The paper describes release and subsequent uptake of citrulline. This limits what the extracellular product pool can establish about completed reactions. |
| adiec | source:iubmb:ec-3-5-3-6-html; https://iubmb.qmul.ac.uk/enzyme/EC3/5/3/6.html — IUBMB EC 3.5.3.6, names and reaction. | supports | The alternative enzyme name arginine dihydrolase can also refer to the first activity alone. The record describes the pathway. |
| ckec | source:iubmb:ec-2-7-2-2-html; https://iubmb.qmul.ac.uk/enzyme/EC2/7/2/2.html — IUBMB EC 2.7.2.2, overall equation and reactions 1a and 1b. | supports | Reading 1a toward ATP gives carbamate as the second product. Reaction 1b identifies the spontaneous step. The EC notation uses neutral ammonia. |
| arcade | source:uniprot:o53088-json; https://rest.uniprot.org/uniprotkb/O53088.json — UniProtKB O53088, entry 106, sequence 1. | supports | The reviewed species entry associates arcA with EC 3.5.3.6 in Latilactobacillus sakei. Its catalytic activity field gives the equation L-arginine + H2O = L-citrulline + NH4(+). |
| adifam | source:interpro:ipr003876-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003876/ — InterPro IPR003876, family name and short label. | supports | The InterPro name Arginine deiminase agrees with the family cross-reference on O53088. The protein entry and pathway paper establish the role here. |
| arcotc | source:uniprot:o53089-json; https://rest.uniprot.org/uniprotkb/O53089.json — UniProtKB O53089, entry 104, sequence 1. | supports | The reviewed species entry associates arcB with EC 2.1.3.3 in Latilactobacillus sakei. Its catalytic activity field gives the equation carbamoyl phosphate + L-ornithine = L-citrulline + phosphate + H(+). |
| otcfam | source:interpro:ipr024904-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR024904/ — InterPro IPR024904, family name and short label. | supports | The InterPro name Ornithine carbamoyltransferase agrees with the family cross-reference on O53089. The protein entry and pathway paper establish the role here. |
| arcck | source:uniprot:o53090-json; https://rest.uniprot.org/uniprotkb/O53090.json — UniProtKB O53090, entry 108, sequence 1. | supports | The reviewed species entry associates arcC with EC 2.7.2.2 in Latilactobacillus sakei. Its catalytic activity field gives the equation hydrogencarbonate + NH4(+) + ATP = carbamoyl phosphate + ADP + H2O + H(+). |
| ckfam | source:interpro:IPR003964-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003964/ — InterPro IPR003964, family name and short label. | supports | The InterPro name Carbamate kinase agrees with the family cross-reference on O53090. The protein entry and pathway paper establish the role here. |
| metpo | METPO 2026-06-12; Pinned METPO terms 1000059 | supports | The organismal phenotype retains its existing parent. A name for the first enzyme alone would be too narrow. |
| chebi | CHEBI 254; Pinned CHEBI terms 13941, 15377, 15378, 17544, 28938, 30616, 32682, 43474, 456216, 46911, 57743, 58228 | supports | The formula and charge of each selected chemical support the four balanced equations. Carbamate and carbamoyl phosphate are distinct intermediates. |
| go | GO releases/2026-07-26; Pinned GO terms 0008792, 0016990, 0004585, 0008804, 0019546, 0006527 | supports | GO:0008792 describes decarboxylation. GO:0016990 describes deimination. The retired pathway entry directs users to the broader arginine catabolic process. |

## Limits And Additional Notes

- One full-text article and three scientific abstracts were checked alongside eight enzyme, protein or protein family entries. No independent analysis of figure pixels or raw measurements was made.
- The three reviewed accessions refer to the species. They do not establish sequence identity in CTC 494. The old discussion records the earlier species-level decision. Its request for an exact strain match remains unverified.
- The ATP count follows from chemistry for a completed conversion. Extracellular citrulline or ornithine alone cannot establish ATP yield. Proton bookkeeping does not measure pH.
- The local catalog returned no matches. One previously stored receipt records pending publication of the carbamate kinase family entry. Registration of the other eleven objects is unverified. No external checks were made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T112808Z-arginine-pathway-and-carbamate
kind: record
repository: CultureBotAI/TraitMech
title: Which reaction produces ATP during arginine breakdown?
started_at: '2026-12-26T11:18:50Z'
finished_at: '2026-12-26T11:28:08Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the protein assignments and article evidence
    with the enzyme equations and independently checked the atoms and charge using
    archived chemical formulas.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Three distinct enzyme families account for deimination, carbamoyl transfer
  and ATP formation. The final transfer yields carbamate. Its spontaneous breakdown
  accounts for the remaining inorganic products. The measured amino acid profiles
  have a different evidential scope from the calculated ATP yield.
scope:
  description: Check the trait, all 27 edges, three species-level protein examples,
    the scope of the CTC 494 measurements and reaction balance.
  selection: The earlier graph grouped three proteins under the first family and used
    an identifier for decarboxylation and an obsolete pathway term.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000164
  exclusions:
  - target: Strain-level protein sequence matching
    reason: The three reviewed entries identify the species. The collection strain
      in the product measurements cannot be assigned those exact sequences from this
      evidence.
  - target: Measured ATP yield
    reason: The graph calculates the stoichiometry of a completed pathway. The article
      evidence used for the canonical strain reports amino acid products.
source:
  git_revision: eea5644cd8068a068375b0fb900ee6c61d647214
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
    sha256: fe309dcb1fd96f1641dc5d82eb0d73d53f2b27f36e2d78787e9e7ef0e6654198
    role: context
  - path: app/dashboard/priority.json
    sha256: c029fce7fdea0c8e816c51f1b0dccd87cf873d4c81bba033bd3aa90de5960cff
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
    sha256: 04b580d74ae30436a76b52b9f6c9508d769f0318eaabf277fbc9d7cd66d56ec0
    role: context
  - path: data/traits/physiology/arginine_dihydrolase_activity.yaml
    sha256: 7031a7f8e999410d1f7da01edb5747f0f037623a1f73ce6c035ce3a37af4d3ee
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
  - path: history/records/arginine_dihydrolase_activity/2026-09-12T094620Z-codex-240814.yaml
    sha256: 93fbb8bb49eb015a0f346cf4d2d28da575cec197fd653712a602b41b07600c58
    role: context
  - path: history/records/arginine_dihydrolase_activity/2026-12-26T112141Z-codex-fcdad1.yaml
    sha256: 1d62802a7fd1422cea445472cfe1cc0e5f09a239fb62089fe0525032338d5aa4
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
    sha256: 497b0ef85853372923530ca987d38102cf424dbc80c8eb214c7711f28ee075e2
    role: context
  - path: pages/category/ecology.html
    sha256: a893d337d46a22e812b5306c896096d3daff02717d3395825a4577285f101ad2
    role: context
  - path: pages/category/environment.html
    sha256: fe2e0007b2d426b3e70c34a194a0fbd323b0d461fdf433d3d3d14d41541420c6
    role: context
  - path: pages/category/genomics.html
    sha256: 40ac895b243ba1df85355b78a2da50b55a5902713dbd746a6aa0be45429b607d
    role: context
  - path: pages/category/metabolism.html
    sha256: d98549ced4b9f1e67cf5eb6964c99b34a8b2a31f6ae7b56c4ff829d4e35c078a
    role: context
  - path: pages/category/morphology.html
    sha256: 9c0e7894d2af4bc0eb6b99a416556eaaadfb929ef167514f06810d9dd316025b
    role: context
  - path: pages/category/observation.html
    sha256: d1d15e476de4f2bfcdd2af9e1e829d20609c15765ff8823d99588cb3fb601cf2
    role: context
  - path: pages/category/other.html
    sha256: 7d9f71b353b8d19f9dbb67b62cb781792469b04ac19bcd9007849aaaa3bb5d59
    role: context
  - path: pages/category/physiology.html
    sha256: ce781fa980bd8f0d4cf70469b18c3f3891e187a91d393e3295c9fa0f61a1c925
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 93602764781eb1979cca16312932f0a083185e7a15720e285723181dc467789e
    role: context
  - path: pages/category/upper.html
    sha256: 95253599568b56af3c9e70ebcfb4fd9e0b96bfc19b97e7b550703a1cd814117b
    role: context
  - path: pages/data/traits.json
    sha256: a68b34ab71696717a62a4aee27cbfe3f5dcac77540eaced2c4bfa70b1d86484c
    role: context
  - path: pages/graph.html
    sha256: b48c72d810db9295923ffd46e6bcc05c985cca79a6b149d7e58ed7386a256be6
    role: context
  - path: pages/index.html
    sha256: 53d1ff5a74f9d717561bd27ea42e6028f9cadddc14dc4cbfb80451d569abc898
    role: context
  - path: pages/map.html
    sha256: fea7d120715bc67c7470fcca4dbaef3a52d800fff1ef82a21a2ed65a62b73fdc
    role: context
  - path: pages/sequence-map.html
    sha256: 39893e26a98e614469726d7ab40a9eb65474685c84d8531b93fc11a8f340520a
    role: context
  - path: pages/traits/physiology/arginine_dihydrolase_activity.html
    sha256: fbd777388c8ba0125ce70072a2ea4c1f3f1e31d763a85b553e8e5e65ff6ce476
    role: context
  - path: pages/umap.html
    sha256: ebb31289084c31bca2c00186f3dab21b1365a79edd9076c83e8bad10eb196b10
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: f1b90eaab68144feb43dd17472dd4cc21749f197115f3bd5eec8b94d153de935
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: ab9f75ebaea947b27fa915277c9a7583dd28740ac000640dea178bb2401484c2
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 6a013f260193ce6085a344559fd65b6323184ae755e71712eee0e44b1733f8c9
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 4fcd04f44303193827957f9be856e804f51bda8a26ec3f9a13b283faccace437
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: c2944f0a7f5f8cfacb57a2c6daa2f65c9a6149b916b1e3449586beb539eafdd8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: e00bbcbc883bcc9b1980b9d9e5a541011f7fa8682826166efad5e4ef56bff36c
    role: context
  - path: research/arginine_dihydrolase_activity-causal-research-2026-12-26.md
    sha256: 42113fce230a7e0a4cce088453de2d8464a927c2bdb61d0e241ee0a4c2f7d9a8
    role: context
  - path: research/arginine_dihydrolase_activity-causal-sources-2026-12-26.json
    sha256: 25e9a2d09ea52df46e5ea4e33707b3f860440013ed0f38067027172c6a5e6ad1
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_arginine_dihydrolase_activity_trait.py
    sha256: 5fd1d31db891b5231ab2f94092ef9941e5fe36405454d6e157bb40d6a06ad16e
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
  path: data/traits/physiology/arginine_dihydrolase_activity.yaml
  target_id: traitmech:000164
  label: arginine dihydrolase activity
  ownership_note: Trace the ATP-producing pathway separately from the activity of
    the first enzyme. Check the three protein identities and distinguish measured
    intermediates in different food bacterial strains.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The three amended examples were checked against the archived protein entries.
    The incremental audit found zero findings in 612 uses.
  target_ids:
  - traitmech:000164
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000164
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
  - traitmech:000164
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
  - traitmech:000164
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
  - traitmech:000164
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
  - traitmech:000164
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
  - traitmech:000164
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000164
  command: just validate-strict data/traits/physiology/arginine_dihydrolase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    The three archived protein entries confirm the canonical taxon label and identifier
    at species level.
  target_ids:
  - traitmech:000164
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All 45 excerpts match their local sources. The candidate passed round-trip
    validation, graph, predicate, snippet and discussion checks. The three reference
    proteins each match the cited example species.
  target_ids:
  - traitmech:000164
  command: .venv/bin/python .temp/causal-20261210/arginine-pathway-m5-v1661/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: reaction-balance
  name: reaction balance
  status: passed
  required: true
  summary: The 12 chemical forms in ChEBI balance for atoms and charge in each of
    four reactions. Cancelling the intermediates reproduces the net equation. The
    four assigned GO terms were checked alongside the obsolete term and the incorrect
    decarboxylase term.
  target_ids:
  - traitmech:000164
  command: .venv/bin/python .temp/causal-20261210/arginine-pathway-m5-v1661/terms.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-snapshots
  name: protein snapshots
  status: passed
  required: true
  summary: Only the three rows for this record changed. The native UniProt resolver
    used one archived JSON response per accession. The remaining inventory rows stayed
    unchanged.
  target_ids:
  - traitmech:000164
  command: .venv/bin/python .temp/causal-20261210/arginine-pathway-m5-v1661/local_protein.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The page reproduces all 22 nodes, 27 edges and three protein examples.
    The record and priority indexes changed only for this trait. The graph coverage
    row counts three grounded protein nodes.
  target_ids:
  - traitmech:000164
  command: .venv/bin/python .temp/causal-20261210/arginine-pathway-m5-v1661/verify_products.py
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
  - traitmech:000164
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 92 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000164
  command: .venv/bin/python .temp/causal-20261210/arginine-pathway-m5-v1661/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: rimpmc
  kind: primary_source
  reference: doi:10.1128/aem.07724-11
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3416364/ — Rimaux et al., abstract,
    introduction and Figure 1 caption, PMID 22544250.
  accessed_at: '2026-12-26T11:22:05Z'
  support: supports
  summary: The authors describe the three activities in sequence. Their summary of
    the final conversion includes the inorganic products that appear after phosphate
    transfer.
  snapshot_sha256: ccbc5b30974ea84bbe97e35a8e6adbfd3f3df13aeb03d19605434d2504573573
- evidence_id: products
  kind: primary_source
  reference: doi:10.1016/j.fm.2010.11.016
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=21356470&retmode=xml
    — Rimaux et al., abstract, PMID 21356470.
  accessed_at: '2026-12-26T11:22:05Z'
  support: supports
  summary: Strain CTC 494 yielded both citrulline and ornithine during arginine conversion.
    The abstract supplies no measurement of one ATP per arginine.
  snapshot_sha256: f9580e048dac76ebc0b7fe419be69ddd9c50af3705fa04f543297a9e20796231
- evidence_id: sequence
  kind: primary_source
  reference: doi:10.1128/jb.180.16.4154-4159.1998
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9696763&retmode=xml
    — Zúñiga et al., abstract, PMID 9696763.
  accessed_at: '2026-12-26T11:22:05Z'
  support: supports
  summary: The authors identify three distinct genes for deiminase, transferase and
    kinase. All three reviewed entries cite this paper.
  snapshot_sha256: 8311ebb2a8cd5ad13156ea06b1b820ce3622e65b676a149ce70005e889259ca5
- evidence_id: exchange
  kind: primary_source
  reference: doi:10.1016/j.resmic.2012.11.004
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=23178175&retmode=xml
    — Rimaux et al., abstract, PMID 23178175.
  accessed_at: '2026-12-26T11:22:05Z'
  support: supports
  summary: The paper describes release and subsequent uptake of citrulline. This limits
    what the extracellular product pool can establish about completed reactions.
  snapshot_sha256: 597271783f53cccd85d9b85cff1476bcf44580e9fc07e3876523f446eada988b
- evidence_id: adiec
  kind: authority
  reference: source:iubmb:ec-3-5-3-6-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC3/5/3/6.html — IUBMB EC 3.5.3.6, names
    and reaction.
  accessed_at: '2026-12-26T11:22:05Z'
  support: supports
  summary: The alternative enzyme name arginine dihydrolase can also refer to the
    first activity alone. The record describes the pathway.
  snapshot_sha256: f831fd3713a03518006a141b4677a35cea0140f6b9bace67d2b18b24c2a9b25c
- evidence_id: ckec
  kind: authority
  reference: source:iubmb:ec-2-7-2-2-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC2/7/2/2.html — IUBMB EC 2.7.2.2, overall
    equation and reactions 1a and 1b.
  accessed_at: '2026-12-26T11:22:05Z'
  support: supports
  summary: Reading 1a toward ATP gives carbamate as the second product. Reaction 1b
    identifies the spontaneous step. The EC notation uses neutral ammonia.
  snapshot_sha256: 85ebc9a776747f01344fca4d84220fd1c1b3234b98335b56c0be767695429122
- evidence_id: arcade
  kind: database
  reference: source:uniprot:o53088-json
  locator: https://rest.uniprot.org/uniprotkb/O53088.json — UniProtKB O53088, entry
    106, sequence 1.
  accessed_at: '2026-12-26T11:22:05Z'
  support: supports
  summary: The reviewed species entry associates arcA with EC 3.5.3.6 in Latilactobacillus
    sakei. Its catalytic activity field gives the equation L-arginine + H2O = L-citrulline
    + NH4(+).
  snapshot_sha256: f8f99e6e30d37aac4b8001489ade3875b0fedca0eeb7993be3538630c31e19f2
- evidence_id: adifam
  kind: database
  reference: source:interpro:ipr003876-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003876/ — InterPro
    IPR003876, family name and short label.
  accessed_at: '2026-12-26T11:19:34Z'
  support: supports
  summary: The InterPro name Arginine deiminase agrees with the family cross-reference
    on O53088. The protein entry and pathway paper establish the role here.
  snapshot_sha256: 562931603da23c78c25d997367c2bd879459b70a1ab1f68eb240f8e320d380b8
- evidence_id: arcotc
  kind: database
  reference: source:uniprot:o53089-json
  locator: https://rest.uniprot.org/uniprotkb/O53089.json — UniProtKB O53089, entry
    104, sequence 1.
  accessed_at: '2026-12-26T11:22:05Z'
  support: supports
  summary: The reviewed species entry associates arcB with EC 2.1.3.3 in Latilactobacillus
    sakei. Its catalytic activity field gives the equation carbamoyl phosphate + L-ornithine
    = L-citrulline + phosphate + H(+).
  snapshot_sha256: 07f86d0cff8edcfaa2df15b1d0303ecdcf47996cbc82a1cd3cede6a7332af16c
- evidence_id: otcfam
  kind: database
  reference: source:interpro:ipr024904-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR024904/ — InterPro
    IPR024904, family name and short label.
  accessed_at: '2026-12-26T11:19:35Z'
  support: supports
  summary: The InterPro name Ornithine carbamoyltransferase agrees with the family
    cross-reference on O53089. The protein entry and pathway paper establish the role
    here.
  snapshot_sha256: 100d663beb47a3ba4f14200985ae9d1888400e8ec2ffd6de54e6be2b93408542
- evidence_id: arcck
  kind: database
  reference: source:uniprot:o53090-json
  locator: https://rest.uniprot.org/uniprotkb/O53090.json — UniProtKB O53090, entry
    108, sequence 1.
  accessed_at: '2026-12-26T11:22:05Z'
  support: supports
  summary: The reviewed species entry associates arcC with EC 2.7.2.2 in Latilactobacillus
    sakei. Its catalytic activity field gives the equation hydrogencarbonate + NH4(+)
    + ATP = carbamoyl phosphate + ADP + H2O + H(+).
  snapshot_sha256: b7b31fedf4d5541099ab8153a8b0bc894b0bb810b0d6a764b3d0c9ec3e927be0
- evidence_id: ckfam
  kind: database
  reference: source:interpro:IPR003964-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003964/ — InterPro
    IPR003964, family name and short label.
  accessed_at: '2026-12-26T11:19:37Z'
  support: supports
  summary: The InterPro name Carbamate kinase agrees with the family cross-reference
    on O53090. The protein entry and pathway paper establish the role here.
  snapshot_sha256: 94566e1a39708d2add7058f671492183162520f5e45d11f1edacbeb1847a5c4a
- evidence_id: metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: Pinned METPO terms 1000059
  accessed_at: '2026-12-26T11:18:51Z'
  support: supports
  summary: The organismal phenotype retains its existing parent. A name for the first
    enzyme alone would be too narrow.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: chebi
  kind: authority
  reference: CHEBI 254
  locator: Pinned CHEBI terms 13941, 15377, 15378, 17544, 28938, 30616, 32682, 43474,
    456216, 46911, 57743, 58228
  accessed_at: '2026-12-26T11:18:51Z'
  support: supports
  summary: The formula and charge of each selected chemical support the four balanced
    equations. Carbamate and carbamoyl phosphate are distinct intermediates.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: go
  kind: authority
  reference: GO releases/2026-07-26
  locator: Pinned GO terms 0008792, 0016990, 0004585, 0008804, 0019546, 0006527
  accessed_at: '2026-12-26T11:18:51Z'
  support: supports
  summary: GO:0008792 describes decarboxylation. GO:0016990 describes deimination.
    The retired pathway entry directs users to the broader arginine catabolic process.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: phenotype
  area: identity
  topic: Does the name describe one enzyme or a pathway?
  outcome: supported
  summary: EC 3.5.3.6 includes arginine dihydrolase as a name for the deiminase. The
    phenotype requires ATP production. The graph places the catalytic activity at
    the first step and reserves the trait for the complete route. The question of
    a corresponding organism-level ontology term remains open.
  target_ids:
  - traitmech:000164
  evidence_ids:
  - adiec
  - rimpmc
  - metpo
- assessment_id: proteins
  area: grounding
  topic: Which proteins carry out the three activities?
  outcome: supported
  summary: The previous node grouped all three accessions in the deiminase family.
    The gene assignments, reviewed protein names and InterPro families distinguish
    ArcA, ArcB and ArcC. All three reviewed records cite the same sequence paper and
    identify the species Latilactobacillus sakei, NCBITaxon 1599.
  target_ids:
  - traitmech:000164
  evidence_ids:
  - sequence
  - arcade
  - arcotc
  - arcck
  - adifam
  - otcfam
  - ckfam
- assessment_id: direction
  area: graph
  topic: How does citrulline connect the first two reactions?
  outcome: supported
  summary: ArcA yields citrulline and ammonium. The pathway description fixes the
    direction of ArcB toward ornithine and carbamoyl phosphate. This is the reverse
    of the written UniProt equation. In the ionic convention one hydron and hydrogenphosphate
    accompany citrulline.
  target_ids:
  - traitmech:000164
  evidence_ids:
  - rimpmc
  - products
  - arcade
  - arcotc
  - chebi
- assessment_id: atp
  area: graph
  topic: What does ArcC make directly?
  outcome: supported
  summary: The nomenclature entry divides the overall reaction into a phosphate transfer
    and a spontaneous step. Reading reaction 1a in the direction of ATP formation
    yields ATP and carbamate. Reaction 1b then accounts for the inorganic carbon and
    ammonia. Only the kinase step has an enabling protein.
  target_ids:
  - traitmech:000164
  evidence_ids:
  - ckec
  - arcck
  - rimpmc
- assessment_id: balance
  area: evidence
  topic: How do the individual reactions compare with the net equation?
  outcome: supported
  summary: Cancelling carbamate recovers the combined kinase equation in the direction
    of ATP production. Cancelling citrulline and carbamoyl phosphate as well leaves
    one ornithinium, one ATP, one hydrogencarbonate and two ammonium ions as products.
    The aggregate charge on each side is minus two. The balance predicts a yield only
    for a completed reaction.
  target_ids:
  - traitmech:000164
  evidence_ids:
  - adiec
  - ckec
  - chebi
  - arcade
  - arcotc
  - arcck
- assessment_id: study
  area: scope
  topic: What did the strain comparison measure?
  outcome: supported
  summary: Rimaux and colleagues report citrulline and ornithine in CTC 494. A separate
    study describes extracellular citrulline and its subsequent uptake. The measured
    products cannot establish one ATP per arginine supplied to a culture. The protein
    sequences are species examples. An exact match to the assay strain remains unverified.
  target_ids:
  - traitmech:000164
  evidence_ids:
  - products
  - exchange
  - rimpmc
  - sequence
- assessment_id: terms
  area: grounding
  topic: How is the specific route distinguished from other arginine pathways?
  outcome: supported
  summary: The first reaction loses ammonia by deimination. The previous decarboxylase
    identifier described a different reaction. The replacement for the obsolete GO
    pathway term includes other routes. A distinct node for this route links its three
    activities to the phenotype and points to the broader process by subclass.
  target_ids:
  - traitmech:000164
  evidence_ids:
  - go
  - adiec
  - rimpmc
findings: []
actions: []
links:
- research/arginine_dihydrolase_activity-causal-sources-2026-12-26.json
- research/arginine_dihydrolase_activity-causal-research-2026-12-26.md
- history/records/arginine_dihydrolase_activity/2026-12-26T112141Z-codex-fcdad1.yaml
limitations:
- One full-text article and three scientific abstracts were checked alongside eight
  enzyme, protein or protein family entries. No independent analysis of figure pixels
  or raw measurements was made.
- The three reviewed accessions refer to the species. They do not establish sequence
  identity in CTC 494. The old discussion records the earlier species-level decision.
  Its request for an exact strain match remains unverified.
- The ATP count follows from chemistry for a completed conversion. Extracellular citrulline
  or ornithine alone cannot establish ATP yield. Proton bookkeeping does not measure
  pH.
- The local catalog returned no matches. One previously stored receipt records pending
  publication of the carbamate kinase family entry. Registration of the other eleven
  objects is unverified. No external checks were made.
tags:
- microbiology
- physiology
- arginine
```
