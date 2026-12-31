# How does cellulose breakdown support growth?

- Review: 20261227T122241Z-cellulose-use-and-growth
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T12:12:53Z
- Finished UTC: 2026-12-27T12:22:41Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A comparison with soluble cellobiose links Cel48S to microbial use of crystalline cellulose for growth. The original ecological graph now connects all three plant polymers to decomposition. The rate of consumption, biomass production and final extent of solubilization answer different questions.

## Scope And Provenance

Review the relation between extracellular polymer breakdown and microbial nutrition in the saprotrophy record.

Selection: The overview had five disconnected parts. The archived substrate comparison tests the relationship between cellulose consumption and biomass formation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 99fa0639570192b36bd6f16a05d439734cd92b5c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000055 | data/traits/ecology/saprotrophy.yaml | maintained | saprotrophy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000055 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000055 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000055 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000055 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000055 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000055 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000055 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000055 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000055 | The UniProt audit reported no findings for 634 uses. |
| ground nodes | passed | True | traitmech:000055 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000055 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000055 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000055 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000055 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000055 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000055 | The discussion index is unchanged. |
| validate history | passed | True | traitmech:000055 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000055 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000055 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000055 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000055 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000055 | All 393 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000055 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000055 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000055 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000055 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000055 | The validator rejected four incomplete protein examples. Every node in the new graph has a path to the trait. The ecological overview retains all nine original edges and their evidence. |
| source check | passed | True | traitmech:000055 | Twelve excerpts match the archived documents. Table 1 separates the maximum rates of consumption and biomass production on each substrate. The archived UniProt entry cites the structural study. |
| rendered | passed | True | traitmech:000055 | Both graphs, eighteen node occurrences and sixteen edges match the record. The page preserves the protein evidence. Only this trait changed in the priority table. |
| taxonomy | passed | True | traitmech:000055 | All 970 examples resolve. The 89 label warnings on other records are identical to those before the change. The existing example remains Streptomyces coelicolor. |
| qc | passed | True | traitmech:000055 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000055 | All 109 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000055 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000055 | Both versions give the same 20 recommendations for pH and salinity traits. Saprotrophy moved from five components to one. Its score fell from 12 to zero. All other records retain their scores. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which part of saprotrophy does this study address?

identity: supported. Targets: traitmech:000055.

The cells obtain carbon for growth from purified cellulose. This supports the nutritional step of a decomposer lifestyle. The comparison gives no estimate of the amount of carbon released from whole litter in soil.

### How do the two graphs fit together?

graph: supported. Targets: traitmech:000055.

Four new edges connect the five parts of the overview through organic matter decomposition. All nine earlier edges remain intact. The new mechanism follows the contribution of the reducing-end cellobiohydrolase to cellulose breakdown and growth. The original example of Streptomyces coelicolor remains separate.

### What does Cel48S contribute?

evidence: supported. Targets: traitmech:000055.

I checked the column headings and values in Table 1. The maximum rate of cellulose use was 0.4 relative to 1.0 for the parent in the same units. Each strain eventually solubilized almost all of the cellulose. The rate difference is compatible with participation by other enzymes.

### How informative is the soluble substrate comparison?

evidence: supported. Targets: traitmech:000055.

All three maximum biomass production rates on cellobiose round to the same value. The Results report small differences in final biomass on that sugar. The comparison supports an effect of Cel48S on the use of a polymer and leaves the relative contributions of enzyme activity and biomass unresolved.

### Which study identifies the protein?

grounding: supported. Targets: traitmech:000055.

P0C2S5 and the structural study identify the species and protein. Olson et al. equate Cel48S with CelS. Their physiological comparison supplies the growth evidence directly. The two GO terms distinguish a catalytic activity from a process. I found no accession evidence establishing the exact sequence for the experimental strain.

### Can the abstract and Results percentages be pooled?

scope: unknown. Targets: traitmech:000055.

The abstract uses cell yield and the Results use final pellet biomass. The paper gives no reconciliation of their percentage changes. The graph confines the quantitative conclusion to the change in rate and the extent of cellulose use.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/ecology/saprotrophy.yaml; Plant litter overview and mechanism for cellulose use | supports | The overview connects extracellular enzymes and three plant polymers to decomposition. The second graph asks whether a specific extracellular enzyme contributes to growth on one of those polymers. |
| prior | reviews/structured/20261217T061238Z-cellulolysis-chains-and-cellulosomes/review.yaml; Related record for cellulolysis, catalytic domain and hydrolysis | context_only | The cellulolysis review distinguishes hydrolysis rate from the final extent of solubilization. The comparison here also examines nutrition. The reference entry was checked separately for which paper it cites. |
| cellulose | DOI:10.1073/pnas.1003584107; Olson et al., Table 1, Figure 2 caption and Results | supports | The maximum rate of cellulose consumption fell by 60% in cells lacking Cel48S. The maximum biomass production rate also fell. All three strains eventually solubilized more than 97% of the cellulose. The authors inferred biomass from nitrogen in the pellet. |
| control | DOI:10.1073/pnas.1003584107; Results, comparison with cellobiose and Discussion of differences between whole cells and isolated complexes | supports | Growth rates were similar on cellobiose. Activity of the isolated complex was lower without Cel48S. The authors could not separate the effects of complex activity and the amount of biomass on the rate of cellulose use by cells. |
| yield | DOI:10.1073/pnas.1003584107; Olson et al., abstract, final cell yield | context_only | The abstract reports 40% less cell yield. The Results give 50% for the reduction in final pellet biomass. This abstract and the article report the same study. |
| native | UniProtKB:P0C2S5; UniProtKB P0C2S5, version 82, sequence 1, taxon, references and sequence caution | supports | The reviewed species entry identifies CelS. It cites the catalytic domain study and attributes the N-terminal sequence to PDB 1L1Y. Its reference list does not include PMID 20837514. |
| domain | DOI:10.1016/s0022-2836(02)00497-7; Abstract, cellulosome and catalytic domain | supports | The authors describe CelS of Clostridium thermocellum and examine its catalytic domain with substrate and product. The species entry retains that name as a synonym. |
| community | research/saprotrophy-cellulose-research-2026-12-27.md; Synthesis of Lynd et al., purified substrates, extracellular enzymes and fungal use of plant cell walls | supports | Cellulose degradation can take place outside the cell. The study note distinguishes purified cellulose from intact plant material and identifies cellulose, hemicellulose and lignin. |
| inventory | research/saprotrophy-cellulose-sources-2026-12-27.json; Table 1 values, enzyme families, plant material and source locations | supports | The source inventory links each of twelve excerpts to one archived object. It records the four maximum rates for each strain and the scope of the Miscanthus comparison. |

## Limits And Additional Notes

- The comparison uses a purified nonliving polymer. It leaves the fate of individual carbon atoms and the extent of mineralization in litter open.
- Pellet nitrogen serves as a proxy for biomass. Duplication of measurements does not establish the number of independent cultures. The published abstract and Results give different percentages for cell yield and final pellet biomass.
- The protein example identifies CelS at species level. The entry does not verify the exact strain sequence in the physiological comparison.
- The review used the HTML table, text and captions. The figure images, supplements and underlying data were outside this check.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T122241Z-cellulose-use-and-growth
kind: record
repository: CultureBotAI/TraitMech
title: How does cellulose breakdown support growth?
started_at: '2026-12-27T12:12:53Z'
finished_at: '2026-12-27T12:22:41Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared both graphs with the original rate table
    and text, species and protein records, the structural study abstract and the ecological
    literature.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: A comparison with soluble cellobiose links Cel48S to microbial use of crystalline
  cellulose for growth. The original ecological graph now connects all three plant
  polymers to decomposition. The rate of consumption, biomass production and final
  extent of solubilization answer different questions.
scope:
  description: Review the relation between extracellular polymer breakdown and microbial
    nutrition in the saprotrophy record.
  selection: The overview had five disconnected parts. The archived substrate comparison
    tests the relationship between cellulose consumption and biomass formation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000055
  exclusions:
  - target: Field carbon balance, other strains and complete revalidation of historical
      evidence
    reason: The main comparison uses one purified polymer. The existing natural example
      and nine historical edges retain their previous evidence.
source:
  git_revision: 99fa0639570192b36bd6f16a05d439734cd92b5c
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
    sha256: 6a3a93ad6ed05dd8d5ba0880459314c4a81f4d1e702f7e143470dbb6e4410606
    role: context
  - path: data/traits/ecology/saprotrophy.yaml
    sha256: 4425f6310fe9b08f4035ebdac82c1af9649e7d84f10961cc3ed552d02dbb242f
    role: target
  - path: data/traits/metabolism/biopolymer_degradation.yaml
    sha256: cf6a534c2eb6b47bdca1566054c5f2da57cf80fbcdab05282bb814e876227a9f
    role: context
  - path: data/traits/metabolism/cellulolysis.yaml
    sha256: 55c30b7b633fae1b67a24e8045c60ee44c2c963bcd8b8e49d230b1306236a671
    role: context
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
  - path: history/records/saprotrophy/2026-09-04T070000Z-codex-1d076e.yaml
    sha256: 848098e8b221461b7da318ff386e53713c9c2dfcb3304b7813c147db8067299b
    role: context
  - path: history/records/saprotrophy/2026-12-27T121542Z-codex-69df6d.yaml
    sha256: 6251eb7d2b0da1051a442da56a9c69f7aeaca1978b675e19c18d61a0f875ee23
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: c70dbc8e0c4a08870faa2ed72309343925fd5361695217555114201b132f64c2
    role: context
  - path: pages/category/ecology.html
    sha256: e8238e2ac7be282d9bc15a1cd2bff24c2c25623c7586aec809ec2f64c93aa61b
    role: context
  - path: pages/category/environment.html
    sha256: 53bb33b90e0793575e2670a0713c677096dcd452c033d8dbb8fb16f99d012ff9
    role: context
  - path: pages/category/genomics.html
    sha256: b8c78efbb9bc9dd797dc0f1a13517d8948910a602ee52a8309703c1f7838dcf8
    role: context
  - path: pages/category/metabolism.html
    sha256: 8dbd6cf32c5d5a965c3a1c11ad81a8d30e974a0f6c66061dad5a722145464625
    role: context
  - path: pages/category/morphology.html
    sha256: 9df3d676007d8abf57939763493d1196e24c88c24264e42a76558835f14f204d
    role: context
  - path: pages/category/observation.html
    sha256: 2448d086ddd475e70c8bc90ac1d0d2f750a1a6e65514b17ea02f6fcdfc7d32e8
    role: context
  - path: pages/category/other.html
    sha256: 4470989189914cde319984ec168225887aee0c0ec0119529d1995f936c9105c1
    role: context
  - path: pages/category/physiology.html
    sha256: 4d3b9456a05af178b36863eba7d5b6b1e38c1153af96d10843c4ad3e3071c213
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 8c2e31bb656dbc9614c4088d2e0f48a490b4cb96b46a83fd137f0d8715f71ebb
    role: context
  - path: pages/category/upper.html
    sha256: 950fe2127b3995e09fb57ddebfd7fdd7ed71b013035594a3de415984c248dcda
    role: context
  - path: pages/data/traits.json
    sha256: 0d583daf1a66ba49382eabdef920816f46db4441d15f396ab815fd34c0049fb8
    role: context
  - path: pages/graph.html
    sha256: cc0ed0af6ae2f8f7725e79f383da9dc641955e1e2d87ba15c2f3d8529f60931d
    role: context
  - path: pages/index.html
    sha256: 7fd5a56bda238d13a2e1ad97d534f780fc2f968593daa1400da0a8a2de3c4d2c
    role: context
  - path: pages/map.html
    sha256: 97f672165db609ac174524db1a575cabf77bf3802c336986d709408fac5037c4
    role: context
  - path: pages/sequence-map.html
    sha256: 0b949e442f7656daddcf4dfd16ac706c432f77e903043a379e7e8ea8c99b8a57
    role: context
  - path: pages/traits/ecology/saprotrophy.html
    sha256: 4390701ddf254b180cb2096077f161739ad22280e82c229f490ef3ea151e48fb
    role: context
  - path: pages/umap.html
    sha256: b7afd40f6e3e697eb49f16ca9f8b540460f61d5a7fe5112b06827c3d3334740e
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
  - path: research/lignin_degradation-causal-sources-2026-12-17.json
    sha256: 27621ea44650685a3acde9ea9ea8cabda9c8166a9c5234452c435a193ca7549a
    role: context
  - path: research/saprotrophy-cellulose-research-2026-12-27.md
    sha256: 73b46cb1358e107f2b0b60ebf4b701733f7d58cd0238ebab941df01d2f2486d7
    role: context
  - path: research/saprotrophy-cellulose-sources-2026-12-27.json
    sha256: daa6dd26e06b26d51cb08799fd4749882f447450e69fc19cf227193c3e60c2f6
    role: context
  - path: research/traits/ecology/saprotrophy-deep-research-falcon.md
    sha256: a6e9c428c1357f23d55a2cec4e916f5b42a09790ff5c3e93c048a400198128fd
    role: context
  - path: reviews/structured/20261217T061238Z-cellulolysis-chains-and-cellulosomes/review.md
    sha256: 88313df64eaeabfb5fe81b4120b25f9d0c869c357eafffa60d11112e7284cba7
    role: context
  - path: reviews/structured/20261217T061238Z-cellulolysis-chains-and-cellulosomes/review.yaml
    sha256: 40db25deaeb8aed66f3646bcc29a1e72cadeb88900e205ec0b953cf5d82649b5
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
  - path: scripts/review_saprotrophy_graph_183.py
    sha256: f6035be5ee0329d94c35fb6b111be3bc6c8ecb518daaa314008c52f60bc656d1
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
  - path: tests/test_review_saprotrophy_graph_183.py
    sha256: 7c7aeca00e6f3bc2fdef015894ee6f63e8d21b834531401abc05f4a2e9dde397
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
  target_id: traitmech:000055
  path: data/traits/ecology/saprotrophy.yaml
  label: saprotrophy
  ownership_note: Check how the plant polymers in the ecological overview relate to
    decomposition. Look for evidence linking cellulose use to nutrition, with a separate
    check of how the authors measured biomass. Preserve the distinction between microbial
    growth on one polymer and ecosystem mineralization.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 634 uses.
  target_ids:
  - traitmech:000055
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index is unchanged.
  target_ids:
  - traitmech:000055
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000055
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
  - traitmech:000055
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
  - traitmech:000055
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000055
  command: just validate data/traits/ecology/saprotrophy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000055
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 393 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000055
  command: uv run --offline pytest -q --tb=short tests/test_review_saprotrophy_graph_183.py
    tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py
    tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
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
  - traitmech:000055
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000055
  command: just validate-strict data/traits/ecology/saprotrophy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000055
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
  - traitmech:000055
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator rejected four incomplete protein examples. Every node in
    the new graph has a path to the trait. The ecological overview retains all nine
    original edges and their evidence.
  target_ids:
  - traitmech:000055
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Twelve excerpts match the archived documents. Table 1 separates the maximum
    rates of consumption and biomass production on each substrate. The archived UniProt
    entry cites the structural study.
  target_ids:
  - traitmech:000055
  command: Compare the two reports of the substrate study, the structure abstract,
    UniProt entry and reviews
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Both graphs, eighteen node occurrences and sixteen edges match the record.
    The page preserves the protein evidence. Only this trait changed in the priority
    table.
  target_ids:
  - traitmech:000055
  command: Compare the HTML and the exported record with the guarded write
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolve. The 89 label warnings on other records are identical
    to those before the change. The existing example remains Streptomyces coelicolor.
  target_ids:
  - traitmech:000055
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000055
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 109 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000055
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
  - traitmech:000055
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Saprotrophy moved from five components to one. Its score fell from 12 to zero.
    All other records retain their scores. The two assertions failed on the same lines
    for both revisions.
  target_ids:
  - traitmech:000055
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/ecology/saprotrophy.yaml
  locator: Plant litter overview and mechanism for cellulose use
  accessed_at: '2026-12-27T12:22:41Z'
  support: supports
  summary: The overview connects extracellular enzymes and three plant polymers to
    decomposition. The second graph asks whether a specific extracellular enzyme contributes
    to growth on one of those polymers.
  snapshot_sha256: 4425f6310fe9b08f4035ebdac82c1af9649e7d84f10961cc3ed552d02dbb242f
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261217T061238Z-cellulolysis-chains-and-cellulosomes/review.yaml
  locator: Related record for cellulolysis, catalytic domain and hydrolysis
  accessed_at: '2026-12-27T12:22:41Z'
  support: context_only
  summary: The cellulolysis review distinguishes hydrolysis rate from the final extent
    of solubilization. The comparison here also examines nutrition. The reference
    entry was checked separately for which paper it cites.
  snapshot_sha256: 40db25deaeb8aed66f3646bcc29a1e72cadeb88900e205ec0b953cf5d82649b5
- evidence_id: cellulose
  kind: primary_source
  reference: DOI:10.1073/pnas.1003584107
  locator: Olson et al., Table 1, Figure 2 caption and Results
  accessed_at: '2026-12-27T12:22:41Z'
  support: supports
  summary: The maximum rate of cellulose consumption fell by 60% in cells lacking
    Cel48S. The maximum biomass production rate also fell. All three strains eventually
    solubilized more than 97% of the cellulose. The authors inferred biomass from
    nitrogen in the pellet.
  snapshot_sha256: e6068eee2d63864f7d12e1d443047624daf48f55439a8e5d9c90144aac2ccaef
- evidence_id: control
  kind: primary_source
  reference: DOI:10.1073/pnas.1003584107
  locator: Results, comparison with cellobiose and Discussion of differences between
    whole cells and isolated complexes
  accessed_at: '2026-12-27T12:22:41Z'
  support: supports
  summary: Growth rates were similar on cellobiose. Activity of the isolated complex
    was lower without Cel48S. The authors could not separate the effects of complex
    activity and the amount of biomass on the rate of cellulose use by cells.
  snapshot_sha256: e6068eee2d63864f7d12e1d443047624daf48f55439a8e5d9c90144aac2ccaef
- evidence_id: yield
  kind: primary_source
  reference: DOI:10.1073/pnas.1003584107
  locator: Olson et al., abstract, final cell yield
  accessed_at: '2026-12-27T12:22:41Z'
  support: context_only
  summary: The abstract reports 40% less cell yield. The Results give 50% for the
    reduction in final pellet biomass. This abstract and the article report the same
    study.
  snapshot_sha256: 99d3172ec02c11860279485cf30e7f00761e1d761c247df3cf7085dd154369e0
- evidence_id: native
  kind: authority
  reference: UniProtKB:P0C2S5
  locator: UniProtKB P0C2S5, version 82, sequence 1, taxon, references and sequence
    caution
  accessed_at: '2026-12-27T12:22:41Z'
  support: supports
  summary: The reviewed species entry identifies CelS. It cites the catalytic domain
    study and attributes the N-terminal sequence to PDB 1L1Y. Its reference list does
    not include PMID 20837514.
  snapshot_sha256: 8ec83a13537bfd6633bd175514896f1d1c58d185c9b938670706ed7047771321
- evidence_id: domain
  kind: primary_source
  reference: DOI:10.1016/s0022-2836(02)00497-7
  locator: Abstract, cellulosome and catalytic domain
  accessed_at: '2026-12-27T12:22:41Z'
  support: supports
  summary: The authors describe CelS of Clostridium thermocellum and examine its catalytic
    domain with substrate and product. The species entry retains that name as a synonym.
  snapshot_sha256: fbc84e2368ab8f82227a0ac2381d6ea12ef59146e8b7d7163d84a4a424c20f6c
- evidence_id: community
  kind: record_content
  reference: research/saprotrophy-cellulose-research-2026-12-27.md
  locator: Synthesis of Lynd et al., purified substrates, extracellular enzymes and
    fungal use of plant cell walls
  accessed_at: '2026-12-27T12:22:41Z'
  support: supports
  summary: Cellulose degradation can take place outside the cell. The study note distinguishes
    purified cellulose from intact plant material and identifies cellulose, hemicellulose
    and lignin.
  snapshot_sha256: 73b46cb1358e107f2b0b60ebf4b701733f7d58cd0238ebab941df01d2f2486d7
- evidence_id: inventory
  kind: record_content
  reference: research/saprotrophy-cellulose-sources-2026-12-27.json
  locator: Table 1 values, enzyme families, plant material and source locations
  accessed_at: '2026-12-27T12:22:41Z'
  support: supports
  summary: The source inventory links each of twelve excerpts to one archived object.
    It records the four maximum rates for each strain and the scope of the Miscanthus
    comparison.
  snapshot_sha256: daa6dd26e06b26d51cb08799fd4749882f447450e69fc19cf227193c3e60c2f6
assessments:
- assessment_id: identity
  area: identity
  topic: Which part of saprotrophy does this study address?
  outcome: supported
  summary: The cells obtain carbon for growth from purified cellulose. This supports
    the nutritional step of a decomposer lifestyle. The comparison gives no estimate
    of the amount of carbon released from whole litter in soil.
  target_ids:
  - traitmech:000055
  evidence_ids:
  - record
  - community
  - cellulose
- assessment_id: connections
  area: graph
  topic: How do the two graphs fit together?
  outcome: supported
  summary: Four new edges connect the five parts of the overview through organic matter
    decomposition. All nine earlier edges remain intact. The new mechanism follows
    the contribution of the reducing-end cellobiohydrolase to cellulose breakdown
    and growth. The original example of Streptomyces coelicolor remains separate.
  target_ids:
  - traitmech:000055
  evidence_ids:
  - record
  - community
  - inventory
- assessment_id: rate
  area: evidence
  topic: What does Cel48S contribute?
  outcome: supported
  summary: I checked the column headings and values in Table 1. The maximum rate of
    cellulose use was 0.4 relative to 1.0 for the parent in the same units. Each strain
    eventually solubilized almost all of the cellulose. The rate difference is compatible
    with participation by other enzymes.
  target_ids:
  - traitmech:000055
  evidence_ids:
  - cellulose
  - control
  - prior
- assessment_id: carbon
  area: evidence
  topic: How informative is the soluble substrate comparison?
  outcome: supported
  summary: All three maximum biomass production rates on cellobiose round to the same
    value. The Results report small differences in final biomass on that sugar. The
    comparison supports an effect of Cel48S on the use of a polymer and leaves the
    relative contributions of enzyme activity and biomass unresolved.
  target_ids:
  - traitmech:000055
  evidence_ids:
  - cellulose
  - control
  - inventory
- assessment_id: grounding
  area: grounding
  topic: Which study identifies the protein?
  outcome: supported
  summary: P0C2S5 and the structural study identify the species and protein. Olson
    et al. equate Cel48S with CelS. Their physiological comparison supplies the growth
    evidence directly. The two GO terms distinguish a catalytic activity from a process.
    I found no accession evidence establishing the exact sequence for the experimental
    strain.
  target_ids:
  - traitmech:000055
  evidence_ids:
  - native
  - domain
  - cellulose
  - inventory
- assessment_id: yield
  area: scope
  topic: Can the abstract and Results percentages be pooled?
  outcome: unknown
  summary: The abstract uses cell yield and the Results use final pellet biomass.
    The paper gives no reconciliation of their percentage changes. The graph confines
    the quantitative conclusion to the change in rate and the extent of cellulose
    use.
  target_ids:
  - traitmech:000055
  evidence_ids:
  - cellulose
  - yield
  - inventory
findings: []
actions: []
links:
- research/saprotrophy-cellulose-sources-2026-12-27.json
- research/saprotrophy-cellulose-research-2026-12-27.md
- history/records/saprotrophy/2026-12-27T121542Z-codex-69df6d.yaml
- research/cellulolysis-causal-sources-2026-12-17.json
- research/cellulolysis-causal-research-2026-12-17.md
- data/traits/metabolism/cellulolysis.yaml
- data/traits/metabolism/biopolymer_degradation.yaml
- research/lignin_degradation-causal-sources-2026-12-17.json
- reviews/structured/20261217T061238Z-cellulolysis-chains-and-cellulosomes/review.yaml
limitations:
- The comparison uses a purified nonliving polymer. It leaves the fate of individual
  carbon atoms and the extent of mineralization in litter open.
- Pellet nitrogen serves as a proxy for biomass. Duplication of measurements does
  not establish the number of independent cultures. The published abstract and Results
  give different percentages for cell yield and final pellet biomass.
- The protein example identifies CelS at species level. The entry does not verify
  the exact strain sequence in the physiological comparison.
- The review used the HTML table, text and captions. The figure images, supplements
  and underlying data were outside this check.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- ecology
- saprotrophy
```
