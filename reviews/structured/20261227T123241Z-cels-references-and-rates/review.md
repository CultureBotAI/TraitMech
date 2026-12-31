# What does CelS contribute to cellulose use?

- Review: 20261227T123241Z-cels-references-and-rates
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T12:24:03Z
- Finished UTC: 2026-12-27T12:32:41Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The archived UniProt record cites the structure study. Olson and colleagues supply the physiological comparison directly. Cells lacking Cel48S consumed crystalline cellulose more slowly. All three strains eventually solubilized more than 97% of it.

## Scope And Provenance

Review the protein evidence for CelS and two edges in the cellulolysis graph.

Selection: A cross-check of the same enzyme during the saprotrophy review exposed an incorrect citation attribution in the earlier protein example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6f187cfaf3aa384f954a0467f3293cc78e04e78d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000111 | data/traits/metabolism/cellulolysis.yaml | maintained | cellulolysis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000111 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000111 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000111 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000111 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000111 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000111 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000111 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000111 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000111 | The UniProt audit reported no findings for 634 uses. |
| ground nodes | passed | True | traitmech:000111 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000111 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000111 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000111 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000111 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000111 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000111 | The discussion index is unchanged. |
| validate history | passed | True | traitmech:000111 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000111 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000111 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000111 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000111 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000111 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000111 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000111 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000111 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000111 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000111 | The validator rejected four incomplete protein examples. The graph remains connected. Only the three specified evidence lists differ from the original graph. |
| source check | passed | True | traitmech:000111 | Six excerpts match the archived documents. Table 1 separates the maximum rates of consumption and biomass production on each substrate. The archived UniProt entry cites the structural study. |
| rendered | passed | True | traitmech:000111 | The thirteen nodes and seventeen edges match the record, including the protein evidence. The priority table is unchanged. |
| taxonomy | passed | True | traitmech:000111 | All 970 examples resolve. The 89 label warnings on other records are identical to those before the change. The existing example remains Acetivibrio thermocellus. |
| qc | passed | True | traitmech:000111 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000111 | All 109 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000111 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000111 | Both versions give the same 20 recommendations for pH and salinity traits. All scores and recommendations are unchanged. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Do the studies describe the same enzyme?

identity: supported. Targets: traitmech:000111.

Olson and colleagues identify Cel48S as CelS. Both studies use the earlier name of the species. The UniProt entry lists that name as a synonym of Acetivibrio thermocellus. The catalytic domain study and the entry agree on the name CelS.

### Which publication does the entry cite?

grounding: supported. Targets: traitmech:000111.

I checked the DOI and PubMed identifier for each of the four publications. Only the structural study of these two appears in the archived entry. The corrected record uses the physiological paper directly. The reducing-end activity and the species in the graph match the archived entry.

### What changed in the graph?

graph: supported. Targets: traitmech:000111.

The physiological comparison supports a contribution to cellulose breakdown. It leaves room for other enzymes to act. The two edges and the CelS example now state which observation supports each claim. I compared the remaining graph content with the earlier version and found it unchanged.

### What decreased by 60%?

evidence: supported. Targets: traitmech:000111.

The two relevant values are in the maximum substrate consumption column of Table 1. Comparing 0.4 to the parent value of 1.0 gives a 60% reduction in the maximum rate in culture. The final extent still exceeded 97% in each strain.

### What does the glucose measurement represent?

evidence: supported. Targets: traitmech:000111.

The authors converted cellodextrins to glucose for measurement. A soluble glucose equivalent can therefore include an oligomer released by the complex. The purified complex and intact cells have different readouts.

### Can the species example establish the exact experimental sequence?

scope: unknown. Targets: traitmech:000111.

The species and enzyme names agree. The entry has an N-terminal sequence caution. These sources leave the full sequence in the particular strain unverified. They also leave the relative contributions of biomass and cellulosome activity to the culture rate unresolved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/metabolism/cellulolysis.yaml; CelS example and the two graph edges concerning cellulose breakdown | supports | The record now cites the structure and physiological studies separately. Six excerpts support three evidence lists. The species example and all graph relationships remain unchanged. |
| prior | reviews/structured/20261217T061238Z-cellulolysis-chains-and-cellulosomes/review.yaml; Earlier interpretation of the contribution of CelS | context_only | The earlier review distinguishes a rate effect from an absolute requirement. The earlier record also attributed a citation of the physiological study to the UniProt entry. |
| cellulose | DOI:10.1073/pnas.1003584107; Table 1, Avicel column and Results after the table | supports | The maximum rates for wild type, parent and cells lacking Cel48S are 0.9, 1.0 and 0.4 g/L/h respectively. All three strains eventually solubilized more than 97% of the initial cellulose. |
| complex | DOI:10.1073/pnas.1003584107; Results on purified cellulosomes and Discussion of differences between whole cells and isolated complexes | supports | The authors measured soluble glucose equivalents after further hydrolysis of cellodextrins. They leave the relative effects of altered activity and reduced biomass on the rate in culture open. |
| names | DOI:10.1073/pnas.1003584107; Olson et al., second sentence of the abstract | supports | The authors give CelS as another name for Cel48S. This abstract belongs to the same study as the full article. |
| native | UniProtKB:P0C2S5; UniProtKB P0C2S5, version 82, sequence 1, names, references and sequence caution | supports | The reviewed entry cites PMID 12096911 and attributes the N-terminal sequence to PDB 1L1Y. The four listed publications omit PMID 20837514 and its DOI. |
| domain | DOI:10.1016/S0022-2836(02)00497-7; Abstract, cellulosome and catalytic domain | supports | The authors describe structures of the catalytic domain of CelS in complexes with cellohexaose and cellobiose. They use the historical species name Clostridium thermocellum. |
| comparison | reviews/structured/20261227T122241Z-cellulose-use-and-growth/review.yaml; Saprotrophy review, cellulose consumption and biomass | context_only | The related graph uses the same protein and physiological comparison. It separates the hydrolysis measurement from growth on cellulose. |
| inventory | research/cellulolysis-cels-sources-2026-12-27.json; Reference identifiers, rate table and excerpt locations | supports | The inventory links each of six excerpts to an archived source. It records the two representations of the same physiological paper and lists the identifiers from the four citations in the archived protein entry. |

## Limits And Additional Notes

- The entry identifies the protein and species. Its sequence is not verified for the particular strain used by Olson et al.
- The comparison cannot apportion the effect on the culture between changes in enzyme activity and biomass.
- The structural evidence here comes from the abstract. The physiological comparison uses the text and table. This review excludes the figure images, supplements and raw data.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T123241Z-cels-references-and-rates
kind: record
repository: CultureBotAI/TraitMech
title: What does CelS contribute to cellulose use?
started_at: '2026-12-27T12:24:03Z'
finished_at: '2026-12-27T12:32:41Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the publication identifiers, archived protein
    entry, catalytic domain abstract, rate table and article text against the revised
    record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The archived UniProt record cites the structure study. Olson and colleagues
  supply the physiological comparison directly. Cells lacking Cel48S consumed crystalline
  cellulose more slowly. All three strains eventually solubilized more than 97% of
  it.
scope:
  description: Review the protein evidence for CelS and two edges in the cellulolysis
    graph.
  selection: A cross-check of the same enzyme during the saprotrophy review exposed
    an incorrect citation attribution in the earlier protein example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000111
  exclusions:
  - target: Other enzyme families, regulatory examples and independent verification
      of the entire graph
    reason: The change concerns one protein example and two edge evidence lists. Other
      assertions retain their earlier evidence.
source:
  git_revision: 6f187cfaf3aa384f954a0467f3293cc78e04e78d
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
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
    sha256: 84923933651526cd5986bbc74108c2d41bedf71db7059d11b48257fafdb38431
    role: context
  - path: app/dashboard/priority.json
    sha256: 6f10cc664b3645adc8092b4f971c07797bcf1c30c1e0bedda9da4dcbb87dd8f1
    role: context
  - path: app/discussions/data.js
    sha256: c446df544af97f6249c966cc16a919891dced9aa9240fe0d041fb452107d568c
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 3d8180a048ecdb4349a4eb3666c3c0f1c77e5cc8c9fb30939c61ae2d9a275a56
    role: context
  - path: data/traits/ecology/saprotrophy.yaml
    sha256: 4425f6310fe9b08f4035ebdac82c1af9649e7d84f10961cc3ed552d02dbb242f
    role: context
  - path: data/traits/metabolism/biopolymer_degradation.yaml
    sha256: cf6a534c2eb6b47bdca1566054c5f2da57cf80fbcdab05282bb814e876227a9f
    role: context
  - path: data/traits/metabolism/cellulolysis.yaml
    sha256: 718743bbd39a9828b8576ea98d9a4d2fa79c80c9a1c3ab18abca08161d43f308
    role: target
  - path: data/traits/metabolism/lignin_degradation.yaml
    sha256: 8841adb198db7bfaa4e9ed2124f9b80649b8212ba65a40fabcd413a74dd9cf68
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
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
  - path: history/records/cellulolysis/2026-12-17T050856Z-codex-8ffae0.yaml
    sha256: 2c9839abd45d15ded674822db645b0c1c7d512ca75be45a6515ad785971c4c97
    role: context
  - path: history/records/cellulolysis/2026-12-27T122612Z-codex-96e8c9.yaml
    sha256: f3a46c18a059f86bd27927ba9a009eca3b0fc6a293c26ea934bc76bdb6e31268
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: c7a966e04cd030edbdea35971a9059a2c4e70ab6f28b6eccb0bc85980eea9264
    role: context
  - path: pages/category/ecology.html
    sha256: 59a4bbd048268aba34a34548078d82a0167377f8d03bc3a800791d1b04611de8
    role: context
  - path: pages/category/environment.html
    sha256: 8d980e283ee6bad4c20ce7c4b1cd6a3c8e0a5d419b5df30ebb9af43bfc5343c5
    role: context
  - path: pages/category/genomics.html
    sha256: 585bf553a02d5d471fb5a3b57a241b2c83bec978118374854abf82f858cb0c64
    role: context
  - path: pages/category/metabolism.html
    sha256: 65f74b74bd43315cb62727069b6df34cf8a46455cb8874165971a99b607f5da0
    role: context
  - path: pages/category/morphology.html
    sha256: 309daa97fd105e18aeeac48b89086a12e99915141fef083dbf60e5a319747c98
    role: context
  - path: pages/category/observation.html
    sha256: da6ffce29eb4d5002dc4e7c84bff7971ddcedd569fab40667f1c0f3b2bd59d0d
    role: context
  - path: pages/category/other.html
    sha256: 23c9c29b5674d78152db2cf23c90db0fca220bb2e9106565205306bc5a1dc090
    role: context
  - path: pages/category/physiology.html
    sha256: 0e0a475ed8aaa73dedf4ec9107e3ac73d52b98ec31bbfe0fa9ab6ce12d7ac0be
    role: context
  - path: pages/category/quantitative_property.html
    sha256: c575eb958e0d5628435b2e94628f77aad53fee403040cbc1bc25c02faf5201d0
    role: context
  - path: pages/category/upper.html
    sha256: e12b84def1be59f38536724fbbf34611b38c342e46b00ca8fc57624af282bc0f
    role: context
  - path: pages/data/traits.json
    sha256: 8e5ccf3ed4203d21f27056cebd97129d7d1d0d6667b16980a8f33763b59e745f
    role: context
  - path: pages/graph.html
    sha256: c7b733d5b55f9b6a6a1f9d923c2f9e610de5161d72796e6b4316958a8cceea7c
    role: context
  - path: pages/index.html
    sha256: 8121453a8a26dd96caafa16725437a2b7e5a6acae29733697b4cdc0f14bef148
    role: context
  - path: pages/map.html
    sha256: ddc63868f1da47591cb5b893c94a70e0b5dca63e5ef0a5bb2825fa48397f5fdb
    role: context
  - path: pages/sequence-map.html
    sha256: 85978a2269cb0b13f790eeeed846521ef1d2447b75acdfbbae50c23e55ea32a4
    role: context
  - path: pages/traits/metabolism/cellulolysis.html
    sha256: af8246087415fe4800a1f527bf44d8aad7e2d8ece5e2468da26c8b79bf758199
    role: context
  - path: pages/umap.html
    sha256: f9db5169cb792ef4d31ba593071f2a71c667499ec6653e64d022a0312d36b31c
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 14284f4678407cb19c5a724c5b8a35144256a6f34de61ea969144708a7b7a773
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a2a380c26ce77c1b76685c717004b7155a3cb6f5ea5aac529f5aff74d2db6053
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c26ec1a07b71356945fcb85a7f8a1dbbbad8929cb93e2a722528ffc48e2671fc
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1ff7e46a99cd17ab3c0d5e18151c2959ac32d376f7c0adfb3e5b882576b63d3c
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 989b974f20bfc8c1c77aa593393029fc8f245cb64162958d332b82ca15589ba6
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 67f6722a7cb629175efa88d81a072f862b9d9eccfd1ceeff9e53619a42edf873
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cdbdac89d25ed7ed92c5c5c4122a60437895d34ef63b0ee56752e8f08d140e0a
    role: context
  - path: research/cellulolysis-causal-research-2026-12-17.md
    sha256: 4e6874d6e37b86303228b05113ebfc52c4a40cd90cad98a0e65e4b7bbc03309d
    role: context
  - path: research/cellulolysis-causal-sources-2026-12-17.json
    sha256: 0369f9810d378cc4ae6b76f529d7562b638a160d632eb9dac1cc64b1c9bd0e0d
    role: context
  - path: research/cellulolysis-cels-research-2026-12-27.md
    sha256: 2ad1b9044846fa4e3622de7694d5cf82a8ddb39eafccf499186a84f7f2803e83
    role: context
  - path: research/cellulolysis-cels-sources-2026-12-27.json
    sha256: 8a32e7946320fe13d4fd7f903105b1f4dc073065697c9eb90c16ce11fad004c2
    role: context
  - path: research/lignin_degradation-causal-sources-2026-12-17.json
    sha256: 27621ea44650685a3acde9ea9ea8cabda9c8166a9c5234452c435a193ca7549a
    role: context
  - path: research/saprotrophy-cellulose-research-2026-12-27.md
    sha256: 73b46cb1358e107f2b0b60ebf4b701733f7d58cd0238ebab941df01d2f2486d7
    role: context
  - path: research/saprotrophy-cellulose-sources-2026-12-27.json
    sha256: daa6dd26e06b26d51cb08799fd4749882f447450e69fc19cf227193c3e60c2f6
    role: context
  - path: reviews/structured/20261217T061238Z-cellulolysis-chains-and-cellulosomes/review.md
    sha256: 88313df64eaeabfb5fe81b4120b25f9d0c869c357eafffa60d11112e7284cba7
    role: context
  - path: reviews/structured/20261217T061238Z-cellulolysis-chains-and-cellulosomes/review.yaml
    sha256: 40db25deaeb8aed66f3646bcc29a1e72cadeb88900e205ec0b953cf5d82649b5
    role: context
  - path: reviews/structured/20261227T122241Z-cellulose-use-and-growth/review.yaml
    sha256: b93862755d836a3b87016011b6e2107493b37016972bd161f0e2e9f846564dde
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_discussions_data.py
    sha256: 92eeb432fa95c7a2983a1e317da24db395735b256165e6a40515602b8985628c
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
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/fulltext_access.py
    sha256: f03026be6bc017fa4b765dc056098dd306b82bbb4719b4b415b1c832c5bec54b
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
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: tests/test_audit_proposals.py
    sha256: fc7fb118a67292f0efd707ec9cdc7bdcf9451789f96fb7caea0be0ac6634e462
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_discussions_deep_links.py
    sha256: 1c472d6f50561f0095d431e2910f92c80711e82c4b1b41c410d3a0b48dba29a6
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
  - path: tests/test_render_trait_pages.py
    sha256: e785b78484951c64f54b00021f200169ca1280b034e18dd687e3f1cac118807a
    role: context
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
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
- kind: maintained
  target_id: traitmech:000111
  path: data/traits/metabolism/cellulolysis.yaml
  label: cellulolysis
  ownership_note: Verify the direct references for the CelS example. Check which study
    the archived UniProt entry cites, how the physiological paper names the enzyme,
    and what the article means by complete cellulose use.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 634 uses.
  target_ids:
  - traitmech:000111
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index is unchanged.
  target_ids:
  - traitmech:000111
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - traitmech:000111
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000111
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000111
  command: just validate data/traits/metabolism/cellulolysis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000111
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000111
  command: uv run --offline pytest -q --tb=short tests/test_discussions_deep_links.py
    tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py
    tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000111
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000111
  command: just validate-strict data/traits/metabolism/cellulolysis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000111
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events, and offline snippet verification.
  target_ids:
  - traitmech:000111
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator rejected four incomplete protein examples. The graph remains
    connected. Only the three specified evidence lists differ from the original graph.
  target_ids:
  - traitmech:000111
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Six excerpts match the archived documents. Table 1 separates the maximum
    rates of consumption and biomass production on each substrate. The archived UniProt
    entry cites the structural study.
  target_ids:
  - traitmech:000111
  command: Compare the full article and its abstract with the structural abstract
    and UniProt entry
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The thirteen nodes and seventeen edges match the record, including the
    protein evidence. The priority table is unchanged.
  target_ids:
  - traitmech:000111
  command: Compare the HTML and the exported record with the guarded write
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolve. The 89 label warnings on other records are identical
    to those before the change. The existing example remains Acetivibrio thermocellus.
  target_ids:
  - traitmech:000111
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000111
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 109 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000111
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. The two failed assertions expect zero recommendations
    to combine records and a message to that effect. Both fail on the preceding revision
    as well.
  target_ids:
  - traitmech:000111
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All scores and recommendations are unchanged. The two assertions failed on the
    same lines for both revisions.
  target_ids:
  - traitmech:000111
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/metabolism/cellulolysis.yaml
  locator: CelS example and the two graph edges concerning cellulose breakdown
  accessed_at: '2026-12-27T12:32:41Z'
  support: supports
  summary: The record now cites the structure and physiological studies separately.
    Six excerpts support three evidence lists. The species example and all graph relationships
    remain unchanged.
  snapshot_sha256: 718743bbd39a9828b8576ea98d9a4d2fa79c80c9a1c3ab18abca08161d43f308
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261217T061238Z-cellulolysis-chains-and-cellulosomes/review.yaml
  locator: Earlier interpretation of the contribution of CelS
  accessed_at: '2026-12-27T12:32:41Z'
  support: context_only
  summary: The earlier review distinguishes a rate effect from an absolute requirement.
    The earlier record also attributed a citation of the physiological study to the
    UniProt entry.
  snapshot_sha256: 40db25deaeb8aed66f3646bcc29a1e72cadeb88900e205ec0b953cf5d82649b5
- evidence_id: cellulose
  kind: primary_source
  reference: DOI:10.1073/pnas.1003584107
  locator: Table 1, Avicel column and Results after the table
  accessed_at: '2026-12-27T12:32:41Z'
  support: supports
  summary: The maximum rates for wild type, parent and cells lacking Cel48S are 0.9,
    1.0 and 0.4 g/L/h respectively. All three strains eventually solubilized more
    than 97% of the initial cellulose.
  snapshot_sha256: e6068eee2d63864f7d12e1d443047624daf48f55439a8e5d9c90144aac2ccaef
- evidence_id: complex
  kind: primary_source
  reference: DOI:10.1073/pnas.1003584107
  locator: Results on purified cellulosomes and Discussion of differences between
    whole cells and isolated complexes
  accessed_at: '2026-12-27T12:32:41Z'
  support: supports
  summary: The authors measured soluble glucose equivalents after further hydrolysis
    of cellodextrins. They leave the relative effects of altered activity and reduced
    biomass on the rate in culture open.
  snapshot_sha256: e6068eee2d63864f7d12e1d443047624daf48f55439a8e5d9c90144aac2ccaef
- evidence_id: names
  kind: primary_source
  reference: DOI:10.1073/pnas.1003584107
  locator: Olson et al., second sentence of the abstract
  accessed_at: '2026-12-27T12:32:41Z'
  support: supports
  summary: The authors give CelS as another name for Cel48S. This abstract belongs
    to the same study as the full article.
  snapshot_sha256: 99d3172ec02c11860279485cf30e7f00761e1d761c247df3cf7085dd154369e0
- evidence_id: native
  kind: authority
  reference: UniProtKB:P0C2S5
  locator: UniProtKB P0C2S5, version 82, sequence 1, names, references and sequence
    caution
  accessed_at: '2026-12-27T12:32:41Z'
  support: supports
  summary: The reviewed entry cites PMID 12096911 and attributes the N-terminal sequence
    to PDB 1L1Y. The four listed publications omit PMID 20837514 and its DOI.
  snapshot_sha256: 8ec83a13537bfd6633bd175514896f1d1c58d185c9b938670706ed7047771321
- evidence_id: domain
  kind: primary_source
  reference: DOI:10.1016/S0022-2836(02)00497-7
  locator: Abstract, cellulosome and catalytic domain
  accessed_at: '2026-12-27T12:32:41Z'
  support: supports
  summary: The authors describe structures of the catalytic domain of CelS in complexes
    with cellohexaose and cellobiose. They use the historical species name Clostridium
    thermocellum.
  snapshot_sha256: fbc84e2368ab8f82227a0ac2381d6ea12ef59146e8b7d7163d84a4a424c20f6c
- evidence_id: comparison
  kind: prior_review
  reference: reviews/structured/20261227T122241Z-cellulose-use-and-growth/review.yaml
  locator: Saprotrophy review, cellulose consumption and biomass
  accessed_at: '2026-12-27T12:32:41Z'
  support: context_only
  summary: The related graph uses the same protein and physiological comparison. It
    separates the hydrolysis measurement from growth on cellulose.
  snapshot_sha256: b93862755d836a3b87016011b6e2107493b37016972bd161f0e2e9f846564dde
- evidence_id: inventory
  kind: record_content
  reference: research/cellulolysis-cels-sources-2026-12-27.json
  locator: Reference identifiers, rate table and excerpt locations
  accessed_at: '2026-12-27T12:32:41Z'
  support: supports
  summary: The inventory links each of six excerpts to an archived source. It records
    the two representations of the same physiological paper and lists the identifiers
    from the four citations in the archived protein entry.
  snapshot_sha256: 8a32e7946320fe13d4fd7f903105b1f4dc073065697c9eb90c16ce11fad004c2
assessments:
- assessment_id: identity
  area: identity
  topic: Do the studies describe the same enzyme?
  outcome: supported
  summary: Olson and colleagues identify Cel48S as CelS. Both studies use the earlier
    name of the species. The UniProt entry lists that name as a synonym of Acetivibrio
    thermocellus. The catalytic domain study and the entry agree on the name CelS.
  target_ids:
  - traitmech:000111
  evidence_ids:
  - names
  - domain
  - native
- assessment_id: grounding
  area: grounding
  topic: Which publication does the entry cite?
  outcome: supported
  summary: I checked the DOI and PubMed identifier for each of the four publications.
    Only the structural study of these two appears in the archived entry. The corrected
    record uses the physiological paper directly. The reducing-end activity and the
    species in the graph match the archived entry.
  target_ids:
  - traitmech:000111
  evidence_ids:
  - record
  - native
  - prior
  - inventory
- assessment_id: connections
  area: graph
  topic: What changed in the graph?
  outcome: supported
  summary: The physiological comparison supports a contribution to cellulose breakdown.
    It leaves room for other enzymes to act. The two edges and the CelS example now
    state which observation supports each claim. I compared the remaining graph content
    with the earlier version and found it unchanged.
  target_ids:
  - traitmech:000111
  evidence_ids:
  - record
  - cellulose
  - comparison
- assessment_id: rate
  area: evidence
  topic: What decreased by 60%?
  outcome: supported
  summary: The two relevant values are in the maximum substrate consumption column
    of Table 1. Comparing 0.4 to the parent value of 1.0 gives a 60% reduction in
    the maximum rate in culture. The final extent still exceeded 97% in each strain.
  target_ids:
  - traitmech:000111
  evidence_ids:
  - cellulose
  - inventory
  - prior
- assessment_id: measure
  area: evidence
  topic: What does the glucose measurement represent?
  outcome: supported
  summary: The authors converted cellodextrins to glucose for measurement. A soluble
    glucose equivalent can therefore include an oligomer released by the complex.
    The purified complex and intact cells have different readouts.
  target_ids:
  - traitmech:000111
  evidence_ids:
  - complex
  - record
- assessment_id: strain
  area: scope
  topic: Can the species example establish the exact experimental sequence?
  outcome: unknown
  summary: The species and enzyme names agree. The entry has an N-terminal sequence
    caution. These sources leave the full sequence in the particular strain unverified.
    They also leave the relative contributions of biomass and cellulosome activity
    to the culture rate unresolved.
  target_ids:
  - traitmech:000111
  evidence_ids:
  - native
  - names
  - complex
findings: []
actions: []
links:
- research/cellulolysis-cels-sources-2026-12-27.json
- research/cellulolysis-cels-research-2026-12-27.md
- history/records/cellulolysis/2026-12-27T122612Z-codex-96e8c9.yaml
- research/cellulolysis-causal-sources-2026-12-17.json
- research/cellulolysis-causal-research-2026-12-17.md
- data/traits/ecology/saprotrophy.yaml
- reviews/structured/20261217T061238Z-cellulolysis-chains-and-cellulosomes/review.yaml
- reviews/structured/20261227T122241Z-cellulose-use-and-growth/review.yaml
limitations:
- The entry identifies the protein and species. Its sequence is not verified for the
  particular strain used by Olson et al.
- The comparison cannot apportion the effect on the culture between changes in enzyme
  activity and biomass.
- The structural evidence here comes from the abstract. The physiological comparison
  uses the text and table. This review excludes the figure images, supplements and
  raw data.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- metabolism
- cellulolysis
```
