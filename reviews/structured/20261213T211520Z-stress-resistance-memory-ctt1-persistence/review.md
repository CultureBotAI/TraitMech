# Acquired stress-resistance memory: conditional Ctt1 persistence

- Review: 20261213T211520Z-stress-resistance-memory-ctt1-persistence
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T20:07:22Z
- Finished UTC: 2026-12-13T21:15:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess Ctt1 production, persistence, catalase function and growth-associated dilution as one conditional mechanism of post-removal peroxide protection.

## Scope And Provenance

Whole record, six nodes and six edges, one reference protein, one qualified laboratory example, definition/evidence, discussions, history and affected products.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 577740920910a1bc38a1c4a5ef9acf45d0b5b690.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000712 | data/traits/physiology/acquired_stress_resistance_memory.yaml | maintained | memory of acquired stress resistance |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000712 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000712 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000712 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000712 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000712 | Fourteen selected native objects, exact local library receipts and ten bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000712 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000712 | One reviewed S288c Ctt1 reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Persistence after removal and a later resistance endpoint

identity: supported. Targets: traitmech:000712.

The unchanged phenotype requires a prior inducing history and retained later protection under matched challenge conditions. Continued response, transcriptional reactivation, rapid reacquisition, a marker or a single survival measurement is insufficient. Guan yeast memory and Govers lineage-associated bacterial protection support different contexts; the latter need not increase population-average survival. No common mechanism or duration is imposed.

### Translation and retained abundance; edges 0–1

graph: supported. Targets: traitmech:000712.

Ctt1 accumulation during induction and persistence after removal support protein production and a retained pool. These links are inferred from constructs, expression and Western trajectories, not direct ribosome-rate or pulse-labeling assays. Transient mRNA, FLAG protein, genomic versus plasmid constructs and absolute native protein abundance remain distinct. Figure 3 has different salt doses and induction durations, with no grey combined-condition protein curve.

### Growth-associated dilution; edge 2

graph: supported. Targets: traitmech:000712.

Long-lived protein and division-associated protection decay support dilution as an explicit interpretation. Thiolutin blocks growth and biosynthesis together, alpha factor does not give perfectly flat curves, and UCC8613 daughter viability is a separate marking assay. None selectively measures Ctt1 partition or degradation. Normalized survival, estimated original-cell fraction and relative protein fold change are different quantities.

### Catalase function and conditional protection; edges 3–5

graph: supported. Targets: traitmech:000712.

Guan identifies Ctt1 chemistry and demonstrates protection after synthetic induction and washout; Berry deletion supports a Ctt1 contribution to initial salt-induced acquired tolerance but not the tested heat/DTT protection. The rapid-detoxification and retained-pool links to memory are composite mechanistic inferences, with direct peroxide flux, selective inheritance and universal sufficiency unmeasured. Empty-vector and deletion/complementation controls described as data not shown are not relabeled plotted experiments. Catalase activity alone is not memory.

### Other stress histories, bacterial mechanisms and genotype resolution

completeness: supported. Targets: traitmech:000712.

Nup42 reactivation/reacquisition is distinct from retained salt-induced protection. Heat/DTT can use different defenses. Bacterial native aggregates, synthetic cI78EP8 systems and chaperone enrichment are not fused into a yeast mechanism; the bacterial paper explicitly leaves chaperone-to-robustness causality unresolved. Operational eight-hour survival, bootstrap estimates and age-bin denominators remain qualified. Berry AGY633 FLAG, AGY612 double mutant, Guan AGY639 deletion intermediate and later constructs are not equated.

### Protein, function, abundance and laboratory lineage identities

grounding: supported. Targets: traitmech:000712.

Specific Ctt1 remains a reviewed label because broader catalase family/core/site annotations are not exact. Reviewed P06115 entry216/sequence3, 562 residues and S288c proteome identify a reference, not historical FLAG/plasmid clones. GO translation and catalase activity identify separate processes/functions, while RO characteristic-regulation predicates relate processes to abundance. Growth dilution is not protein destruction. Active taxonomy559292 includes BY4741 but is broader than the exact stock.

### Native assets, bounded assessment and reproducible validation

provenance: supported. Targets: traitmech:000712.

Fourteen native originals represent three primary studies, their selected figures/supplements and two registries; asset multiplicity is not replication. Original selected plots and strain table were inspected, with source-specific discrepancies and conservative standalone-asset rights retained. Ten excerpts, exact object/receipt hashes, guarded mutation, append-only history, maintained regeneration, live Ctt1 audit and exact-source QC passed. Library pending is not shared. This is author self-review with no status promotion.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1534/genetics.112.143016; https://oup.silverchair-cdn.com/article-minimal/5935173 | supports | Complete main scientific prose and seven figure legends; no fresh original pixels, supplementary material, raw data or comprehensive notice audit at this canary stage. |
| source-2 | source:oup:genetics-112-143016-figure-1; https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/genetics/192/2/10.1534_genetics.112.143016/8/495fig1.jpeg?Expires=2147483647&amp;Signature=O~el~uQ1VFXY-mboE0Ivk~7~7jmytnBUrEC2pept38GVXfR90Mp7JBnmqLAl-PPbVyLfmwSGjVOEjnGVCJZPfbNcwdhkYEyVqILBzSt71WoSm~B-nf3QXeT7yITIlqzfbdUbduEO~M9BJcttaG9opGXj3SDzF2iSLXBv6y8LXDrHFqXKdyK6fyIgEiYnB8RSFDqlZ7f1GkjVXCtvu70N8Dhgtvl4TvSydbqvsW4a2jUKi4FT5rd828KS403fsEuDQvUpmnAIexDHN-puuh8oaQaJwtjargN8VlqP7C8E9FuMgluhtwffNs-FRaWqnFDYc040~A6fhaLfZOQj8-NRLg__&amp;Key-Pair-Id=APKAIE5G5CRDK6RD3PGA | supports | Original figure pixels and matching main caption inspected. |
| source-3 | source:oup:genetics-112-143016-figure-2; https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/genetics/192/2/10.1534_genetics.112.143016/8/495fig2.jpeg?Expires=2147483647&amp;Signature=l0kV3wah4yeuSsD737qlQSqAyog8Blf8zgvzz3EYEDe6BlfZEXB8-xOCXmWuR3GyJUKofcvcIk3r4em7zkIZVvPMc1-7KaT57bUjooeI3pDpO14IkmCHB2EAdFgCXMl4acixFNPlnIGopKEFd6NwIi~0fCiwTRUquILHPqXgB3w4BShQkjRrmMYrEWqpOW8DwbDrMNi7mCLeMfSFR-NuipomlmuNd2juv7RSonr1FNN2Jp6lCqL0ahwxItFrQ85Xb3r9immLdx5B7mCD8ss6UpYsht~wQmau8JuvC2aA5Cgh5gf7mfBkGXJHNzkUYhpuJLwXOq99batU6g1btUAqKQ__&amp;Key-Pair-Id=APKAIE5G5CRDK6RD3PGA | supports | Original figure pixels and matching main caption inspected. |
| source-4 | source:oup:genetics-112-143016-figure-3; https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/genetics/192/2/10.1534_genetics.112.143016/8/495fig3.jpeg?Expires=2147483647&amp;Signature=KiI3pQW-MVZJrsh1AiOgoY~RgKcn3Z3XPcDxPGJqJeWkKikZcqHiBl7YLqpZPVwsawy-ObbqfTiUuxRnKklKhd6CYAdva-6NcBnWf-yDHqdz4oKpx-MyHdcNaF8BahhFe3BE0eL3pjxcEX0Pyf8XKF4GazV3lT9lPonzTNtKLAwTLfgKc3CL04DH0MZpcBgDKJ9A0bg6KjbK9BznjzsrUvofqLfABof-EJux3AGdmW0mzTEv63tjgqYfKkzb1v1WlZROfj9bNOMlxWlKOrbrT54vNbGj-G9cnfVTWxt4wH7n6qdZ5qrjsDaNki0Mhhp6hkKoP1fTU2490QhjD03dpw__&amp;Key-Pair-Id=APKAIE5G5CRDK6RD3PGA | supports | Original figure pixels and matching main caption inspected. |
| source-5 | source:oup:genetics-112-143016-supporting-information-pdf; https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/genetics/192/2/10.1534_genetics.112.143016/8/genetics.112.143016-1.pdf?Expires=2147483647&amp;Signature=dMMtdgmbtyrYgxayaUvloK0Ti-DS32XSBUecbAO7iCZTgND~vd5-Ts2C~aAXj-PXRrwJCzkV2UNLA09Tedij5Z7kfX6i~H7FnPQYAsM-WcUao4b8bcdIQpgAB4Z-wDnD0-D~G0WWtYKEYdFvuJ2kv8G2UckLFCuyiXoYuJXT2KePv9xM98qJ1jsfmO4Dum34cgu7FIXA~HJaUeDjLOReGuvpOS13TqPImaQOVJpKe-d9JQ6bugLoY-a8IzCwM9ZHrpnGQWNpStPW8ODY8fyirDamyOUotE2mirOp0M-bTDJIhbLJwYZ2IAkQM6wcYcWMQv2LCN4LdTtJ0EkTgKGUJQ__&amp;Key-Pair-Id=APKAIE5G5CRDK6RD3PGA | supports | All five original PDF pages, Figures S1-S5, pixels and full captions inspected. |
| source-6 | doi:10.1371/journal.pgen.1002353; https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1002353&amp;type=manuscript | supports | Scientific abstract and Author Summary separately; Results Methods summary and alternative defenses; full Discussion; Methods strains, selection, validation, Western and qPCR; S2/S3 captions and strain-table caption. Other screening Results/statistics and original figure/supplement pixels not assessed at this canary stage. |
| source-7 | doi:10.1371/journal.pgen.1002353.s002; https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1002353.s002&amp;type=supplementary | supports | Complete selected native figure/table pixels and matching primary XML caption; no independent raw-data reanalysis. |
| source-8 | doi:10.1371/journal.pgen.1002353.s003; https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1002353.s003&amp;type=supplementary | supports | Complete selected native figure/table pixels and matching primary XML caption; no independent raw-data reanalysis. |
| source-9 | doi:10.1371/journal.pgen.1002353.s007; https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1002353.s007&amp;type=supplementary | supports | Complete selected native figure/table pixels and matching primary XML caption; no independent raw-data reanalysis. |
| source-10 | doi:10.1371/journal.pbio.2003853; https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.2003853&amp;type=manuscript | supports | Scientific abstract and Author Summary separately; Results reporter artefact/validation, native aggregate inheritance, native heat resistance, protein quality-control branch and full Discussion; Methods culture, TLFM, image analysis, permutation, sublethal and microcolony heat, ongoing-production population assay, viability/resuscitation and bootstrap; full Figure 4 and S6 captions. Other sections and original pixels remain separately bounded. |
| source-11 | source:plos:10.1371-journal.pbio.2003853.g004; https://journals.plos.org/plosbiology/article/figure/image?size=large&amp;id=10.1371/journal.pbio.2003853.g004 | supports | Complete selected native figure/table pixels and matching primary XML caption; no independent raw-data reanalysis. |
| source-12 | source:plos:10.1371-journal.pbio.2003853.s006; https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.2003853.s006&amp;type=supplementary | supports | Complete selected native figure/table pixels and matching primary XML caption; no independent raw-data reanalysis. |
| source-13 | source:uniprot:P06115-json; https://rest.uniprot.org/uniprotkb/P06115.json | context_only | Native accession, reviewed status, sequence/entry versions, gene, length, taxon, proteome, function/reaction/cofactor/location and relevant ontology cross-references. |
| source-14 | source:uniprot:taxonomy-559292-json; https://rest.uniprot.org/taxonomy/559292 | context_only | Native active/rank/name/parent/lineage and enumerated strain synonyms, including BY4741, BY4742 and BY4743. |

## Limits And Additional Notes

- Six nodes and six edges represent one conditional yeast mechanism. Translation, specific Ctt1 protein, catalase activity, retained abundance and growth-associated dilution are distinct. Production-to-pool and dilution/persistence-to-memory links are mechanistic inferences from combined experiments, not selective inheritance/degradation or absolute-copy-number interventions.
- Complete Guan main publisher prose and seven legends, original Figures 1-3 and all five combined supporting-information pages S1-S5 were inspected. Main PDF retrieval returned HTTP 403, without bypass. Original main Figures 4-7 pixels, raw data and a comprehensive current notice audit were not assessed. DOI-keyed web discovery did not establish a linked notice; this is not proof that no notice exists.
- BY4741 standard 0.7 M NaCl for sixty minutes followed by washout/stress-free growth differs from genomic FLAG-Ctt1 at 0.15 M NaCl in Figure 3 and plasmid GAL1-driven FLAG induction with one micromolar estradiol for three hours. The combined treatment uses 0.7 M NaCl during the last hour. Only red/blue protein curves are plotted in Figure 3B. UCC8613 daughter-specific Cre/ADE2 marking is another strain, with imperfect marking and distinct 1 mM peroxide plating readout.
- The normalized multi-dose survival score is not the fraction of memory-bearing cells. CFU and flow assays differ. Abstract four-to-five generations and the specific Figure 1 three-to-four doublings remain qualified; no universal lifetime is imposed. Late Figure 2 protein values approach baseline with error bars, so a precise positive amount beyond six hours or absolute native copy number is not independently inferred from the image.
- Thiolutin inhibits growth as well as biosynthesis. Alpha-factor treatment slows the loss of protection and original-cell dilution, without perfectly flat curves. These and daughter survival support division-associated dilution as an interpretation, not direct Ctt1 partition measurement. Catalase chemistry is established enzyme identity, but rapid peroxide clearance by retained Ctt1 during memory is explicitly an interpretation. Empty-vector and some control findings are data not shown.
- Nup42 affects faster transcriptional reactivation and reacquisition, not the detected basal, initial or retained salt-induced peroxide resistance in S3. Failure to detect a difference does not prove universal equivalence. Guan Figure 6 Results/caption timing and Methods/Results chaperone names differ; these are not silently harmonized. S5 heat-induced memory has different decay and need not use Ctt1.
- Berry has distinct pooled haploid/diploid/DAmP libraries, a ten-generation outgrowth component in barcode fitness, separate flow-viability validation and pretreatment-specific replication. Original S2 shows loss of acquired peroxide tolerance with ctt1 deletion after NaCl but not tested heat/DTT treatments. It measures initial acquisition, not long post-removal persistence. Independent deletion/complementation are mentioned as data not shown. S3 transcript peaks and Western times differ across conditions; abundance does not substitute for functional requirement.
- Berry Table S3 identifies AGY633 as genomic FLAG-Ctt1 and AGY612 as a ctt1 gsh1 double mutant. Guan AGY639 is a deletion construction intermediate before subsequent FLAG integration. These are not silently equated, and the table does not identify every exact S2 stock. Reviewed P06115 entry216/sequence3, 562 residues, S288c UP000002311 is a reference sequence rather than an authenticated historical tagged/plasmid clone.
- Govers native MG1655 IbpA-msfGFP heat-induced aggregates are distinct from synthetic cI78EP8 systems. Native Figure 4 primed/control population means do not differ, whereas PA-bearing descendants have higher survival than PA-free cells. Survival requires resumed growth and division within eight hours; nonresumption is not direct proof of irreversible death. Cell counts, microcolonies, bootstrap resamples and independent cultures are not interchangeable replicates.
- Original Govers S6 age bins total 547 and 495 cells, versus Figure 4 totals 550 and 498; the inspected caption does not explain the three-cell discrepancy. No age-bin effect detected is not universal age independence. Chaperone colocalization/enrichment in synthetic aggregates is a hypothesis for robustness, with deletion-survival confounding and a defective clpP transcriptional reporter. The Discussion explicitly requires further causal work. These observations do not justify a chaperone-specific memory graph here.
- Exact GO translation and catalase activity and locked RO production/function/process-to-characteristic terms are checked. Broader InterPro catalase family/core/site/clade annotations do not exactly identify specific Ctt1; protein catabolism is not growth dilution. Taxonomy559292 includes BY4741 but is broader than any exact assay preparation. No exhaustive ontology-absence search or species-wide memory phenotype is claimed.
- Fourteen native originals comprise three primary research articles, their selected figures/supplements and two registry objects. Multiple representations/assets of one study are not independent replication. All exact local objects and receipts are verified; publication pending is not shared. Standalone asset licenses remain unknown, Berry XML has CC-BY without a specified version, and Govers XML identifies CC-BY 4.0. No raw-data reanalysis or independent scientific sign-off is claimed.
- Ten bounded evidence occurrences are source-matched with at most twenty-five quoted words per publication in the record. Guarded mutation, per-record curation event, append-only history, maintained regeneration and native checks are recorded separately. Definition/source, parent, prior history and PROPOSED disposition remain unchanged. Other mechanisms, natural-strain provenance and the wider corpus goal remain unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T211520Z-stress-resistance-memory-ctt1-persistence
kind: record
repository: culturebotai/TraitMech
title: 'Acquired stress-resistance memory: conditional Ctt1 persistence'
started_at: '2026-12-13T20:07:22Z'
finished_at: '2026-12-13T21:15:20Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Assess Ctt1 production, persistence, catalase function and growth-associated
  dilution as one conditional mechanism of post-removal peroxide protection.
source:
  git_revision: 577740920910a1bc38a1c4a5ef9acf45d0b5b690
  state: git_commit
  inputs:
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
    sha256: e216345e248b599ed92343cfa03e8e1b4606537028b31b88dc3ba7ef7bb90498
    role: context
  - path: app/dashboard/priority.json
    sha256: 097d17afce95675ae1e437ef4a12e35fb21e4079d11a9a56421726b27edce11c
    role: context
  - path: app/discussions/data.js
    sha256: 1e42a82d1cee57ddb4a7b9a5ea93dcfe3ffb404238876c06d6b20329cc3ca535
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/physiology/acquired_stress_resistance_memory.yaml
    sha256: 5ac3f991ba1236e02246e9d6971b645a1fc23707b9840fecfa98d81508ba6062
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/acquired_stress_resistance_memory/2026-12-13T205410Z-codex-8e6590.yaml
    sha256: 5eb90f95f5ac1fd1d6583087984493b6ab2f5e6f5da194f3069ad8bad8609a0a
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 6a839d8cb3c72a4353c1ede5395fc152eb27d3ef1110f97d472bc1cb9f9e7000
    role: context
  - path: pages/category/metabolism.html
    sha256: d6a85671c3efc5e17f9965ee316682c25f74083f37b7c0946b6aaf5c1e84bf18
    role: context
  - path: pages/data/traits.json
    sha256: 7537800658b6e2346d38e36d95892e454378cf35927d1115f8e614ac6ac0f608
    role: context
  - path: pages/traits/physiology/acquired_stress_resistance_memory.html
    sha256: 727ad10becf126b667137550368d17f7e019b0429b239fea055a5972001f447b
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 95ceafac38f0de9c09a752ccfb33121097e407ba14226b8ecfbd742c8154067a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d3566ac8058878cef285a5e61875c2957a0c8b0e77c451591582bee02742ec77
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ad5f6618ba6aa2fa7dbd004d16b71c760615c03be5aea48655f2db9ea2c065d3
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 16e06a4a37f73e3f98492ab5a375c2fd04d14e9fa7f0df5f6794ea873091e9ca
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 6250d9d10d7ea500848c5b951bd9e64c5b045871e3575695e10f3433764817f5
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f5dfe4271945fb0626a68d7786eb2a6452ce757cfe7bc70a882c7e2730297ea0
    role: context
  - path: research/acquired_stress_resistance_memory-causal-research-2026-12-13.md
    sha256: 2b6fa4b2ecf127eefdff4a5863c69b134cdf42a31fbe46e853d76e4f854ff4a1
    role: context
  - path: research/acquired_stress_resistance_memory-causal-sources-2026-12-13.json
    sha256: 253db112736cadf063d712d200aa22999e0c4696d4015d1cd3056d5d9a4ba55b
    role: context
  - path: research/traits/physiology/acquired_stress_resistance_memory-source-verification.json
    sha256: f004854a1f707c8ce9260cb196b71b718d11f950928de56a07e72f9546d1a227
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000712
  path: data/traits/physiology/acquired_stress_resistance_memory.yaml
  label: memory of acquired stress resistance
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, six nodes and six edges, one reference protein, one qualified
    laboratory example, definition/evidence, discussions, history and affected products.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000712
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Guan main Figures 4-7 pixels, unselected Berry screening analyses and
      Govers synthetic-system figures/raw data were not comprehensively reanalyzed.
      Older detailed inspections are distinguished from the fresh bounded review.
  - target: Universal mechanism and direct partition/flux
    reason: No selective Ctt1 inheritance/degradation, absolute protein threshold,
      direct in-memory peroxide flux, species-wide phenotype or universal memory lifetime
      is asserted.
  - target: Comprehensive ontology and notice surveillance
    reason: Locked terms and DOI-keyed discovery were checked; no exhaustive current
      ontology-absence or correction/retraction audit is claimed.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000712
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000712
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000712
  command: uv run --offline python .temp/causal-20261210/inspect_smemory_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000712
  command: uv run --offline python .temp/causal-20261210/verify_smemory_products_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fourteen selected native objects, exact local library receipts and ten
    bounded excerpts verified with representation limits.
  target_ids:
  - traitmech:000712
  command: uv run --offline python .temp/causal-20261210/verify_smemory_sources.py
    verify --apply; uv run --offline python .temp/causal-20261210/repair_smemory_excerpt_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000712
  command: uv run --offline python .temp/causal-20261210/check_smemory_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed S288c Ctt1 reference passed the live audit with explicit historical
    construct limits.
  target_ids:
  - traitmech:000712
  command: uv run --offline python .temp/causal-20261210/run_smemory_protein_check_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1534/genetics.112.143016
  locator: https://oup.silverchair-cdn.com/article-minimal/5935173
  accessed_at: '2026-12-13T20:43:56.080797Z'
  support: supports
  summary: Complete main scientific prose and seven figure legends; no fresh original
    pixels, supplementary material, raw data or comprehensive notice audit at this
    canary stage.
  snapshot_sha256: eb97f86a7134114fa570d5ab66416d91dfb1da2f6b6fc5d98682a9cf685a4241
- evidence_id: source-2
  kind: primary_source
  reference: source:oup:genetics-112-143016-figure-1
  locator: https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/genetics/192/2/10.1534_genetics.112.143016/8/495fig1.jpeg?Expires=2147483647&Signature=O~el~uQ1VFXY-mboE0Ivk~7~7jmytnBUrEC2pept38GVXfR90Mp7JBnmqLAl-PPbVyLfmwSGjVOEjnGVCJZPfbNcwdhkYEyVqILBzSt71WoSm~B-nf3QXeT7yITIlqzfbdUbduEO~M9BJcttaG9opGXj3SDzF2iSLXBv6y8LXDrHFqXKdyK6fyIgEiYnB8RSFDqlZ7f1GkjVXCtvu70N8Dhgtvl4TvSydbqvsW4a2jUKi4FT5rd828KS403fsEuDQvUpmnAIexDHN-puuh8oaQaJwtjargN8VlqP7C8E9FuMgluhtwffNs-FRaWqnFDYc040~A6fhaLfZOQj8-NRLg__&Key-Pair-Id=APKAIE5G5CRDK6RD3PGA
  accessed_at: '2026-12-13T20:43:56.082845Z'
  support: supports
  summary: Original figure pixels and matching main caption inspected.
  snapshot_sha256: d2f11c2ab1c1137bcdd1d79154eee1db78f208c2ac3895667b1ff61eb92ad201
- evidence_id: source-3
  kind: primary_source
  reference: source:oup:genetics-112-143016-figure-2
  locator: https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/genetics/192/2/10.1534_genetics.112.143016/8/495fig2.jpeg?Expires=2147483647&Signature=l0kV3wah4yeuSsD737qlQSqAyog8Blf8zgvzz3EYEDe6BlfZEXB8-xOCXmWuR3GyJUKofcvcIk3r4em7zkIZVvPMc1-7KaT57bUjooeI3pDpO14IkmCHB2EAdFgCXMl4acixFNPlnIGopKEFd6NwIi~0fCiwTRUquILHPqXgB3w4BShQkjRrmMYrEWqpOW8DwbDrMNi7mCLeMfSFR-NuipomlmuNd2juv7RSonr1FNN2Jp6lCqL0ahwxItFrQ85Xb3r9immLdx5B7mCD8ss6UpYsht~wQmau8JuvC2aA5Cgh5gf7mfBkGXJHNzkUYhpuJLwXOq99batU6g1btUAqKQ__&Key-Pair-Id=APKAIE5G5CRDK6RD3PGA
  accessed_at: '2026-12-13T20:43:56.084800Z'
  support: supports
  summary: Original figure pixels and matching main caption inspected.
  snapshot_sha256: 5cd8cb8a01e48ef4b54546e8b4a1c66deef0e35e0333484747d93dfa99b9125e
- evidence_id: source-4
  kind: primary_source
  reference: source:oup:genetics-112-143016-figure-3
  locator: https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/genetics/192/2/10.1534_genetics.112.143016/8/495fig3.jpeg?Expires=2147483647&Signature=KiI3pQW-MVZJrsh1AiOgoY~RgKcn3Z3XPcDxPGJqJeWkKikZcqHiBl7YLqpZPVwsawy-ObbqfTiUuxRnKklKhd6CYAdva-6NcBnWf-yDHqdz4oKpx-MyHdcNaF8BahhFe3BE0eL3pjxcEX0Pyf8XKF4GazV3lT9lPonzTNtKLAwTLfgKc3CL04DH0MZpcBgDKJ9A0bg6KjbK9BznjzsrUvofqLfABof-EJux3AGdmW0mzTEv63tjgqYfKkzb1v1WlZROfj9bNOMlxWlKOrbrT54vNbGj-G9cnfVTWxt4wH7n6qdZ5qrjsDaNki0Mhhp6hkKoP1fTU2490QhjD03dpw__&Key-Pair-Id=APKAIE5G5CRDK6RD3PGA
  accessed_at: '2026-12-13T20:43:56.087851Z'
  support: supports
  summary: Original figure pixels and matching main caption inspected.
  snapshot_sha256: c6425d0118332ce9779266fd5014316a4bccd25123dd4eb23d387b505a25fb46
- evidence_id: source-5
  kind: primary_source
  reference: source:oup:genetics-112-143016-supporting-information-pdf
  locator: https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/genetics/192/2/10.1534_genetics.112.143016/8/genetics.112.143016-1.pdf?Expires=2147483647&Signature=dMMtdgmbtyrYgxayaUvloK0Ti-DS32XSBUecbAO7iCZTgND~vd5-Ts2C~aAXj-PXRrwJCzkV2UNLA09Tedij5Z7kfX6i~H7FnPQYAsM-WcUao4b8bcdIQpgAB4Z-wDnD0-D~G0WWtYKEYdFvuJ2kv8G2UckLFCuyiXoYuJXT2KePv9xM98qJ1jsfmO4Dum34cgu7FIXA~HJaUeDjLOReGuvpOS13TqPImaQOVJpKe-d9JQ6bugLoY-a8IzCwM9ZHrpnGQWNpStPW8ODY8fyirDamyOUotE2mirOp0M-bTDJIhbLJwYZ2IAkQM6wcYcWMQv2LCN4LdTtJ0EkTgKGUJQ__&Key-Pair-Id=APKAIE5G5CRDK6RD3PGA
  accessed_at: '2026-12-13T20:43:56.092039Z'
  support: supports
  summary: All five original PDF pages, Figures S1-S5, pixels and full captions inspected.
  snapshot_sha256: 418ed93e0c8e76ec2ac02c7e26ff1ee2554f4ca20bbfe5bcd6385d93042076c4
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1002353
  locator: https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1002353&type=manuscript
  accessed_at: '2026-12-13T20:43:56.094779Z'
  support: supports
  summary: Scientific abstract and Author Summary separately; Results Methods summary
    and alternative defenses; full Discussion; Methods strains, selection, validation,
    Western and qPCR; S2/S3 captions and strain-table caption. Other screening Results/statistics
    and original figure/supplement pixels not assessed at this canary stage.
  snapshot_sha256: 38deb1871f8dab73c496709e3b159e1fc6761830aec1f6ecb7b30a8e515d2805
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1002353.s002
  locator: https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1002353.s002&type=supplementary
  accessed_at: '2026-12-13T20:43:56.097361Z'
  support: supports
  summary: Complete selected native figure/table pixels and matching primary XML caption;
    no independent raw-data reanalysis.
  snapshot_sha256: ede07d026a17ec3adcdba1ae7a8d8c80989dbf8eb2ba2a500a491c54552ba79e
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1002353.s003
  locator: https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1002353.s003&type=supplementary
  accessed_at: '2026-12-13T20:43:56.100577Z'
  support: supports
  summary: Complete selected native figure/table pixels and matching primary XML caption;
    no independent raw-data reanalysis.
  snapshot_sha256: 5f7126b49e1b7133bec31f1a01e586d75c8e9ccd47f5cde313f17594f164b5e7
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1002353.s007
  locator: https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1002353.s007&type=supplementary
  accessed_at: '2026-12-13T20:43:56.102771Z'
  support: supports
  summary: Complete selected native figure/table pixels and matching primary XML caption;
    no independent raw-data reanalysis.
  snapshot_sha256: 5736a00a57b2086b9f7cea5ecabede92d6d24a9f5044ad4d11e894863c562203
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1371/journal.pbio.2003853
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.2003853&type=manuscript
  accessed_at: '2026-12-13T20:43:56.105620Z'
  support: supports
  summary: Scientific abstract and Author Summary separately; Results reporter artefact/validation,
    native aggregate inheritance, native heat resistance, protein quality-control
    branch and full Discussion; Methods culture, TLFM, image analysis, permutation,
    sublethal and microcolony heat, ongoing-production population assay, viability/resuscitation
    and bootstrap; full Figure 4 and S6 captions. Other sections and original pixels
    remain separately bounded.
  snapshot_sha256: ef129845228f3f408820d1f2ae552e960866f39a3637ac68a45154d433293251
- evidence_id: source-11
  kind: primary_source
  reference: source:plos:10.1371-journal.pbio.2003853.g004
  locator: https://journals.plos.org/plosbiology/article/figure/image?size=large&id=10.1371/journal.pbio.2003853.g004
  accessed_at: '2026-12-13T20:43:56.121731Z'
  support: supports
  summary: Complete selected native figure/table pixels and matching primary XML caption;
    no independent raw-data reanalysis.
  snapshot_sha256: 0a206091b18814f18c5da46f479d9b10903c252c3f0fbfd91483326ebe81cca4
- evidence_id: source-12
  kind: primary_source
  reference: source:plos:10.1371-journal.pbio.2003853.s006
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.2003853.s006&type=supplementary
  accessed_at: '2026-12-13T20:43:56.124943Z'
  support: supports
  summary: Complete selected native figure/table pixels and matching primary XML caption;
    no independent raw-data reanalysis.
  snapshot_sha256: b5c47574343184c2291159e4bee2b650b897a72723fc5cc4f13e610d5711931d
- evidence_id: source-13
  kind: database
  reference: source:uniprot:P06115-json
  locator: https://rest.uniprot.org/uniprotkb/P06115.json
  accessed_at: '2026-12-13T20:43:56.126543Z'
  support: context_only
  summary: Native accession, reviewed status, sequence/entry versions, gene, length,
    taxon, proteome, function/reaction/cofactor/location and relevant ontology cross-references.
  snapshot_sha256: 910b5e6ba61e22dca0d3d0302bb62d65668d2214d7478891502f5c5d0ff7000c
- evidence_id: source-14
  kind: database
  reference: source:uniprot:taxonomy-559292-json
  locator: https://rest.uniprot.org/taxonomy/559292
  accessed_at: '2026-12-13T20:43:56.127674Z'
  support: context_only
  summary: Native active/rank/name/parent/lineage and enumerated strain synonyms,
    including BY4741, BY4742 and BY4743.
  snapshot_sha256: 9ebcfe8a317cc0c25c329a3a6a7cc9eaa863bb2dfebe5eaff9a34628c6684810
assessments:
- assessment_id: identity
  area: identity
  topic: Persistence after removal and a later resistance endpoint
  outcome: supported
  summary: The unchanged phenotype requires a prior inducing history and retained
    later protection under matched challenge conditions. Continued response, transcriptional
    reactivation, rapid reacquisition, a marker or a single survival measurement is
    insufficient. Guan yeast memory and Govers lineage-associated bacterial protection
    support different contexts; the latter need not increase population-average survival.
    No common mechanism or duration is imposed.
  target_ids:
  - traitmech:000712
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-10
  - source-11
- assessment_id: production-pool
  area: graph
  topic: Translation and retained abundance; edges 0–1
  outcome: supported
  summary: Ctt1 accumulation during induction and persistence after removal support
    protein production and a retained pool. These links are inferred from constructs,
    expression and Western trajectories, not direct ribosome-rate or pulse-labeling
    assays. Transient mRNA, FLAG protein, genomic versus plasmid constructs and absolute
    native protein abundance remain distinct. Figure 3 has different salt doses and
    induction durations, with no grey combined-condition protein curve.
  target_ids:
  - traitmech:000712
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-8
  - source-13
- assessment_id: dilution-inheritance
  area: graph
  topic: Growth-associated dilution; edge 2
  outcome: supported
  summary: Long-lived protein and division-associated protection decay support dilution
    as an explicit interpretation. Thiolutin blocks growth and biosynthesis together,
    alpha factor does not give perfectly flat curves, and UCC8613 daughter viability
    is a separate marking assay. None selectively measures Ctt1 partition or degradation.
    Normalized survival, estimated original-cell fraction and relative protein fold
    change are different quantities.
  target_ids:
  - traitmech:000712
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-5
- assessment_id: function-memory
  area: graph
  topic: Catalase function and conditional protection; edges 3–5
  outcome: supported
  summary: Guan identifies Ctt1 chemistry and demonstrates protection after synthetic
    induction and washout; Berry deletion supports a Ctt1 contribution to initial
    salt-induced acquired tolerance but not the tested heat/DTT protection. The rapid-detoxification
    and retained-pool links to memory are composite mechanistic inferences, with direct
    peroxide flux, selective inheritance and universal sufficiency unmeasured. Empty-vector
    and deletion/complementation controls described as data not shown are not relabeled
    plotted experiments. Catalase activity alone is not memory.
  target_ids:
  - traitmech:000712
  evidence_ids:
  - source-1
  - source-4
  - source-5
  - source-6
  - source-7
  - source-13
- assessment_id: alternatives-strains
  area: completeness
  topic: Other stress histories, bacterial mechanisms and genotype resolution
  outcome: supported
  summary: Nup42 reactivation/reacquisition is distinct from retained salt-induced
    protection. Heat/DTT can use different defenses. Bacterial native aggregates,
    synthetic cI78EP8 systems and chaperone enrichment are not fused into a yeast
    mechanism; the bacterial paper explicitly leaves chaperone-to-robustness causality
    unresolved. Operational eight-hour survival, bootstrap estimates and age-bin denominators
    remain qualified. Berry AGY633 FLAG, AGY612 double mutant, Guan AGY639 deletion
    intermediate and later constructs are not equated.
  target_ids:
  - traitmech:000712
  evidence_ids:
  - source-1
  - source-5
  - source-6
  - source-9
  - source-10
  - source-11
  - source-12
- assessment_id: grounding
  area: grounding
  topic: Protein, function, abundance and laboratory lineage identities
  outcome: supported
  summary: Specific Ctt1 remains a reviewed label because broader catalase family/core/site
    annotations are not exact. Reviewed P06115 entry216/sequence3, 562 residues and
    S288c proteome identify a reference, not historical FLAG/plasmid clones. GO translation
    and catalase activity identify separate processes/functions, while RO characteristic-regulation
    predicates relate processes to abundance. Growth dilution is not protein destruction.
    Active taxonomy559292 includes BY4741 but is broader than the exact stock.
  target_ids:
  - traitmech:000712
  evidence_ids:
  - source-13
  - source-14
  - source-9
- assessment_id: provenance
  area: provenance
  topic: Native assets, bounded assessment and reproducible validation
  outcome: supported
  summary: Fourteen native originals represent three primary studies, their selected
    figures/supplements and two registries; asset multiplicity is not replication.
    Original selected plots and strain table were inspected, with source-specific
    discrepancies and conservative standalone-asset rights retained. Ten excerpts,
    exact object/receipt hashes, guarded mutation, append-only history, maintained
    regeneration, live Ctt1 audit and exact-source QC passed. Library pending is not
    shared. This is author self-review with no status promotion.
  target_ids:
  - traitmech:000712
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
findings: []
actions: []
links:
- research/acquired_stress_resistance_memory-causal-sources-2026-12-13.json
- research/acquired_stress_resistance_memory-causal-research-2026-12-13.md
- history/records/acquired_stress_resistance_memory/2026-12-13T205410Z-codex-8e6590.yaml
limitations:
- Six nodes and six edges represent one conditional yeast mechanism. Translation,
  specific Ctt1 protein, catalase activity, retained abundance and growth-associated
  dilution are distinct. Production-to-pool and dilution/persistence-to-memory links
  are mechanistic inferences from combined experiments, not selective inheritance/degradation
  or absolute-copy-number interventions.
- Complete Guan main publisher prose and seven legends, original Figures 1-3 and all
  five combined supporting-information pages S1-S5 were inspected. Main PDF retrieval
  returned HTTP 403, without bypass. Original main Figures 4-7 pixels, raw data and
  a comprehensive current notice audit were not assessed. DOI-keyed web discovery
  did not establish a linked notice; this is not proof that no notice exists.
- BY4741 standard 0.7 M NaCl for sixty minutes followed by washout/stress-free growth
  differs from genomic FLAG-Ctt1 at 0.15 M NaCl in Figure 3 and plasmid GAL1-driven
  FLAG induction with one micromolar estradiol for three hours. The combined treatment
  uses 0.7 M NaCl during the last hour. Only red/blue protein curves are plotted in
  Figure 3B. UCC8613 daughter-specific Cre/ADE2 marking is another strain, with imperfect
  marking and distinct 1 mM peroxide plating readout.
- The normalized multi-dose survival score is not the fraction of memory-bearing cells.
  CFU and flow assays differ. Abstract four-to-five generations and the specific Figure
  1 three-to-four doublings remain qualified; no universal lifetime is imposed. Late
  Figure 2 protein values approach baseline with error bars, so a precise positive
  amount beyond six hours or absolute native copy number is not independently inferred
  from the image.
- Thiolutin inhibits growth as well as biosynthesis. Alpha-factor treatment slows
  the loss of protection and original-cell dilution, without perfectly flat curves.
  These and daughter survival support division-associated dilution as an interpretation,
  not direct Ctt1 partition measurement. Catalase chemistry is established enzyme
  identity, but rapid peroxide clearance by retained Ctt1 during memory is explicitly
  an interpretation. Empty-vector and some control findings are data not shown.
- Nup42 affects faster transcriptional reactivation and reacquisition, not the detected
  basal, initial or retained salt-induced peroxide resistance in S3. Failure to detect
  a difference does not prove universal equivalence. Guan Figure 6 Results/caption
  timing and Methods/Results chaperone names differ; these are not silently harmonized.
  S5 heat-induced memory has different decay and need not use Ctt1.
- Berry has distinct pooled haploid/diploid/DAmP libraries, a ten-generation outgrowth
  component in barcode fitness, separate flow-viability validation and pretreatment-specific
  replication. Original S2 shows loss of acquired peroxide tolerance with ctt1 deletion
  after NaCl but not tested heat/DTT treatments. It measures initial acquisition,
  not long post-removal persistence. Independent deletion/complementation are mentioned
  as data not shown. S3 transcript peaks and Western times differ across conditions;
  abundance does not substitute for functional requirement.
- Berry Table S3 identifies AGY633 as genomic FLAG-Ctt1 and AGY612 as a ctt1 gsh1
  double mutant. Guan AGY639 is a deletion construction intermediate before subsequent
  FLAG integration. These are not silently equated, and the table does not identify
  every exact S2 stock. Reviewed P06115 entry216/sequence3, 562 residues, S288c UP000002311
  is a reference sequence rather than an authenticated historical tagged/plasmid clone.
- Govers native MG1655 IbpA-msfGFP heat-induced aggregates are distinct from synthetic
  cI78EP8 systems. Native Figure 4 primed/control population means do not differ,
  whereas PA-bearing descendants have higher survival than PA-free cells. Survival
  requires resumed growth and division within eight hours; nonresumption is not direct
  proof of irreversible death. Cell counts, microcolonies, bootstrap resamples and
  independent cultures are not interchangeable replicates.
- Original Govers S6 age bins total 547 and 495 cells, versus Figure 4 totals 550
  and 498; the inspected caption does not explain the three-cell discrepancy. No age-bin
  effect detected is not universal age independence. Chaperone colocalization/enrichment
  in synthetic aggregates is a hypothesis for robustness, with deletion-survival confounding
  and a defective clpP transcriptional reporter. The Discussion explicitly requires
  further causal work. These observations do not justify a chaperone-specific memory
  graph here.
- Exact GO translation and catalase activity and locked RO production/function/process-to-characteristic
  terms are checked. Broader InterPro catalase family/core/site/clade annotations
  do not exactly identify specific Ctt1; protein catabolism is not growth dilution.
  Taxonomy559292 includes BY4741 but is broader than any exact assay preparation.
  No exhaustive ontology-absence search or species-wide memory phenotype is claimed.
- Fourteen native originals comprise three primary research articles, their selected
  figures/supplements and two registry objects. Multiple representations/assets of
  one study are not independent replication. All exact local objects and receipts
  are verified; publication pending is not shared. Standalone asset licenses remain
  unknown, Berry XML has CC-BY without a specified version, and Govers XML identifies
  CC-BY 4.0. No raw-data reanalysis or independent scientific sign-off is claimed.
- Ten bounded evidence occurrences are source-matched with at most twenty-five quoted
  words per publication in the record. Guarded mutation, per-record curation event,
  append-only history, maintained regeneration and native checks are recorded separately.
  Definition/source, parent, prior history and PROPOSED disposition remain unchanged.
  Other mechanisms, natural-strain provenance and the wider corpus goal remain unresolved.
tags:
- microbiology
- stress-memory
- Ctt1
- primary-evidence
```
