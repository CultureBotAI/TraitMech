# Transcriptional reactivation memory: conditional INO1 mechanism

- Review: 20261213T214342Z-transcriptional-memory-ino1-chromatin-poising
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T20:30:53Z
- Finished UTC: 2026-12-13T21:43:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess conditional INO1 chromatin-state establishment and maintenance, poised polymerase recruitment and later enhanced transcript activation.

## Scope And Provenance

Whole record, nine nodes and eight edges, five reference proteins, one qualified engineered laboratory example, definition/evidence, discussions, history and affected products.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 85c1f5993dba08986cedc153f49c95c0f3430b00.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000713 | data/traits/physiology/enhanced_transcriptional_reactivation_memory.yaml | maintained | enhanced transcriptional reactivation memory |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000713 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000713 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000713 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000713 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000713 | Eight selected native objects, exact local library receipts and fifteen bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000713 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000713 | Five reviewed S288c reference proteins passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Enhanced later activation after intervening repression

identity: supported. Targets: traitmech:000713.

The unchanged phenotype distinguishes later enhanced activation from continued expression, mark persistence, gene localization, acquired resistance and competitive fitness. Figure1D directly supports enhanced INO1/ACT1 accumulation under engineered Opi1 Anchor Away; ordinary starvation does not show the same obvious wild-type advantage. Guan contributes a distinct induced-gene subset within a mixed induction/repression dataset. No universal duration, route or species phenotype is imposed.

### Nup100/Sfl1/Set1 contributions; edges0-2

graph: supported. Targets: traitmech:000713.

Deletion and conditional Sfl1 depletion support establishment dependencies, while Set1 deletion and catalytic identity connect the methylation machinery to the state and response. These are qualified genetic/composite contributions rather than direct binding or isolated catalytic proof in the same preparation. Figure2A reuses the Figure1D wild-type series. Sfl1 depletion timing separates initial establishment from later mark persistence.

### Temporal establishment and Set3-dependent maintenance; edges3-4

graph: supported. Targets: traitmech:000713.

Prior establishment permits later maintenance as a temporal mechanistic inference, with other requirements retained. Set3-AID depletion removes H3K4me2; division-associated retention exceeds predicted dilution but is not direct histone-copying observation. Set3 is a reader within SET3C, not assigned methyltransferase catalysis. Co-IP supports association, not direct writer recruitment or complete complex stoichiometry. Persistence of the mark after Sfl1 loss does not establish persistence of full memory.

### Maintained state, Ssn3 and poised occupancy; edges5-7

graph: supported. Targets: traitmech:000713.

Ssn3 Y236G inhibition removes memory-associated RNAPII occupancy; inhibitor washout permits return only with the Set3-maintained state. Continued auxin and kinase pleiotropy remain explicit. Selective slowing of reactivation supports a composite contribution of poising, with distinct starvation and Anchor-Away schemes retained. ChIP occupancy is not complete PIC assembly, and RT-qPCR abundance is not direct initiation. Mark-only sufficiency and an exact kinase substrate are not inferred.

### Engineered example, inconsistent source locators and separate stress response

completeness: supported. Targets: traitmech:000713.

The full native table supports ADY40 Figure1D but does not authenticate an exact S288c/W303 lineage. Figure5 mapping, duplicated JMY049, Spt15 tag notation, DBY1428 and other panel discrepancies remain unresolved. Guan nup42 loss removes primed response, whereas nup100 naive/primed kinetics are both fast; those data do not support a universal Nup100 mechanism. Hms2, Leo1 and H2A.Z remain additional requirements outside the selected representative path.

### Specific proteins, qualified processes and taxonomic boundaries

grounding: supported. Targets: traitmech:000713.

Five native reviewed S288c entries retain genes, taxon559292, proteome, entry/sequence versions and retrieval date, independently checked live. They are references rather than exact ADY40/AID/Anchor-Away/Y236G sequences. Species4932 qualifies the phenotype example. Obsolete GO0044648 is rejected; molecular-function GO0140946 and assembly/initiation GO0051123 do not exactly identify the history-qualified processes. Reviewed labels and exact RO predicates preserve semantics without claiming a complete narrower-family search.

### Original representations, bounded assessment and verified products

provenance: supported. Targets: traitmech:000713.

Eight native objects represent two studies and selected figure/supplement/registry material, not eight independent experiments. Native main PDF figures and all52strain rows were inspected; rendered DOCX pages remain derivatives. Author/date, panel, time-axis and sequence discrepancies are retained. Fifteen exact excerpts, guarded mutation, per-record event, append-only history, maintained regeneration, focused live protein audit and exact-source QC passed. Actual pending receipts are not shared publication. This is author self-review, preserving PROPOSED status.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.7554/elife.77646; https://molbiosci.northwestern.edu/people/core-faculty/2022-sump-et-al1.pdf | supports | All main prose and Methods on pages1-19; all seven main figures and title/license pixels on pages1,3,6,8,10,11,12,15. Full23-page representation retained and rendered. Online supplements, strain/primer tables, most bibliography pages, raw data and code not freshly assessed at this canary stage. |
| source-2 | source:elife:77646-supp1-v2; https://cdn.elifesciences.org/articles/77646/elife-77646-supp1-v2.docx | supports | Complete 53-row native OOXML table including header, all four freshly rendered pages, source-internal genotype/figure mappings and explicit discrepancies. Original DOCX unchanged; no exact clone sequence authentication. |
| source-3 | doi:10.1534/genetics.112.143016; https://oup.silverchair-cdn.com/article-minimal/5935173 | supports | Reused byte-identical native publisher HTML; Methods, transcriptional Results, Figures4/5 captions and Discussion reread, with original Figures4/5 freshly inspected. Standard BY4741 .7M NaCl sixty minutes, washout and 240-minute recovery precede .5mM H2O2. Methods/figure sample through40minutes versus Results60-minute description. The449genes include induced and repressed responses;1593uses looserFDR. No baseline difference atFDR.05 is not equality. Nup42 loss removes the enhanced response without removing acquired-resistance memory; Nup100 deletion has fast naive and primed TSA2 responses. The paper proposes export or localization mechanisms but does not directly demonstrate histone-mark copying, memory-specific pore binding or a shared INO1 mechanism. Methods use ERV25 and three biological replicates for qPCR. Figures1-3/supporting pages were inspected for the preceding separate resistance record, not newly reanalyzed here. No raw-array reanalysis. |
| source-4 | source:oup:genetics-112-143016-figure-4; https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/genetics/192/2/10.1534_genetics.112.143016/8/495fig4.jpeg?Expires=2147483647&amp;Signature=QLM-IseFsOXRe8QeUx2O8GWpP7Zl2H3xndzalwYZuOj0Cs7xQQp0A~bXBQ0a~~aNAU4p7m5GyaVkm2FpHHbvf8ZaPjsAKy4vU6Vmy5iKgE1pWrPo4tYrnPbMzb7oz9b8S9zJ3yN-JnHqNqLINgTomCCSRwHQDyzSLrNOV~PV3Lasd6H7UKbjvhw9b6ioMv-9nRr6TX-oTXHl8XZCiJqKeggv7QvU6YGI47-tuo1iNPyZFQ7Y0Vp8qcOK~KgfX6LEQlnJMUejVPbOQQfLXTB9UnUBgG~cPhJ9VPcSKJBscNngR3ydrCR4Lr1Asltpq~YeCfeXMiJKBY6eXeKb4NZqHg__&amp;Key-Pair-Id=APKAIE5G5CRDK6RD3PGA | supports | Original Figure4 pixels show separate NaCl induction and later H2O2 response, 449 mixed induced/repressed genes at FDR&lt;0.01, baseline and 10/20/30/40 minute samples. The paired wild-type/nup42 deletion panel uses 10/20 minute responses. Naive magenta and primed blue average curves diverge in wild type and nearly coincide in nup42 deletion. Cluster averages are not individual-cell trajectories or direct initiation rates; the larger 1593-gene set uses FDR&lt;0.05. No significance at baseline does not establish equality. The corresponding caption, Results and Methods were reread; raw arrays were not reanalyzed. |
| source-5 | source:oup:genetics-112-143016-figure-5; https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/genetics/192/2/10.1534_genetics.112.143016/8/495fig5.jpeg?Expires=2147483647&amp;Signature=cVJfoRDmizyl1KRHCxCFDZdhoYne1KFySuiZiTscLJuTKhzMuiptJ4x3~jMck0NSFYUC~AkquU2J5uWJE6yKYEomkqCR1tNnCaJZXs9pBkd1yLcX2sWHF7fc9efNwPWiB9lQbJGqZfVUQj61LrNtKGlgxqJbZgohFnPaQPVTGJtTZWmqRfV0yY6~RwCo3X8OMqXFDZO0B1JqFuYFqm~UQH-vfxqOTcx~JKHHSMCpWMiMGXgytAuG2~eBgu2EpgLpFwHbobp5qU3hdI79mtZukN~AGntikhL0PlB1FjnU0KzeVybzb5XDqWNRGZybXQ4aq9DOzILH~rNR7PasdVVW2w__&amp;Key-Pair-Id=APKAIE5G5CRDK6RD3PGA | supports | Original Figure5 pixels show TSA2 qPCR mean log2 change at 0/10/20/30 minutes. Wild type and nup59 deletion retain faster primed responses; nup42 deletion loses that advantage, whereas both naive and primed nup100 deletion responses are fast. The gray naive-wild-type comparator does not justify treating nup100 as universally required for stress-response memory. Methods specify ERV25 normalization and three biological replicates; error bars and normalized transcript abundance are not direct nascent-transcription measurements. These data do not establish a specific chromatin or nuclear-pore-tethering mechanism. |
| source-6 | source:uniprot:ino1-memory-five-reference-proteins-20261213; https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A559292%29+AND+%28reviewed%3Atrue%29+AND+%28gene_exact%3ANUP100+OR+gene_exact%3ASFL1+OR+gene_exact%3ASET1+OR+gene_exact%3ASET3+OR+gene_exact%3ASSN3%29&amp;format=json&amp;size=25 | context_only | All five native reviewed S288c entries were inspected for gene/accession identity, recommended names, versions, sequence lengths, proteome, and selected function/subunit/catalytic/similarity annotations. Q02629 NUP100 entry215/sequence1/959aa; P20134 SFL1 208/3/766aa; P36124 SET3 193/1/751aa; P39073 SSN3 217/3/555aa; P38827 SET1 214/1/1080aa. All declare taxon559292 and UP000002311. Set3 is a histone reader, not assigned methyltransferase catalysis from its family name. Set1 catalyzes multiple methylation states; those generic annotations do not establish the memory-specific copying mechanism. Ssn3 reference sequence is not the Y236G analog-sensitive assay allele. Selected embedded primary references were not newly read. This response establishes reference identity, not exact ADY40/BLSY constructs or species-wide memory. |
| source-7 | source:uniprot:taxonomy-4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Complete cached active species JSON reread: Saccharomyces cerevisiae, taxon4932, parent4930, lineage, alternate names, strain listings and registry statistics. CRY1 and W303 listings do not authenticate an ADY40 lineage. Use the species taxon for a carefully qualified engineered ADY40 example; no natural isolate or species-wide phenotype follows. The kind-filtered catalog returned this exact cached record and original; no duplicate download or publication is claimed. |
| source-8 | source:uniprot:taxonomy-559292-json; https://rest.uniprot.org/taxonomy/559292 | context_only | Complete cached active strain JSON reread: S288c taxon559292 has species parent4932 and BY4741/2/3 plus other derivative listings. This supports the five reference-protein taxon declarations, not exact equivalence of those sequences to ADY40 or tagged/analog-sensitive/AID laboratory constructs. Reference strains and the phenotype experiment remain separately qualified. |

## Limits And Additional Notes

- One nine-node/eight-edge graph represents conditional yeast INO1 memory. Nup100, Sfl1, Set1, Set3 and Ssn3 are separate protein entities; establishment and maintenance of the chromatin state, poised polymerase recruitment and enhanced later activation are separate processes/endpoints. The graph combines experiments rather than asserting a single strain or direct molecular proof of every intermediate.
- Sump author-hosted native PDF: all main prose/Methods pages1-19, title/license and all seven main figure pixels were inspected. The full23-page PDF was preserved/rendered, but most bibliography pages, online figure supplements, raw data and archived competition code were not comprehensively reanalyzed. Earlier publisher/XML/supplement inspections remain historical. The publisher endpoint presented a client challenge, one XML request timed out and an obsolete publisher host failed DNS; none was bypassed.
- Figure1D uses engineered Opi1 Anchor Away in continued inositol, following overnight starvation and three-hour repression, versus continuously repressed controls. It establishes enhanced INO1/ACT1 mRNA accumulation in that context. Ordinary-starvation Figure1B does not show an obvious wild-type reactivation advantage, and Figure4B uses starvation rather than the Figure1D scheme. RT-qPCR abundance is not a direct initiation-rate measurement and does not separate RNA synthesis from degradation. Wild-type series in Figures2A/3C reuse Figure1D, not independent replication.
- Figure2 and Figure6 support dependencies of memory-associated H3K4me2 on nuclear-pore/TF/methylation machinery. Sfl1 depletion before establishment prevents the mark; after establishment, the mark can persist while localization, H2A.Z and RNAPII are lost. Thus mark maintenance is not equivalent to maintenance of the entire phenotype. The establishment-to-maintenance link is a temporally ordered inference with other necessary components.
- Set3-AID depletion removes the mark and prevents RNAPII return after Ssn3-inhibitor washout; auxin continues in that comparison. This supports a Set3-maintained chromatin-state dependency rather than purified-mark sufficiency or direct reader-writer copying. Ssn3 Y236G/NaPP1 perturbation supports kinase contribution to poised occupancy and reactivation, without identifying an exact substrate or excluding all pleiotropy. ChIP enrichment is not a direct molecule count or complete-complex assembly assay.
- Figure6 division-associated mark retention and predicted dilution curves support active maintenance/inheritance but do not directly measure old/new nucleosome copying. Set3-COMPASS co-IP supports association, not direct binding, absolute stoichiometry or exclusion of Spp1 from every complex. Direct Nup100-COMPASS co-IP was not observed. Hms2, Leo1, H2A.Z and additional machinery remain relevant outside the selected path; no complete universal pathway is claimed.
- Complete native Supplementary file1 has52strain rows plus header, all read in OOXML and viewed in four freshly rendered pages. Original bytes match the prior historical checksum. The first render aborted; a separate successful isolated-profile render is preserved. Rendered PDF/PNGs are derivatives and do not replace the native DOCX. Source licenses for standalone supplements and figures remain unknown.
- ADY40 is mapped to Figure1D and carries OPI1-GFP-FRB, tor1-1, fpr1 deletion and RPL13A-2xFKBP12. Species taxon4932 is used deliberately: no exact S288c/W303 lineage or historical construct sequence is independently authenticated. Reference proteins use S288c taxon559292 and UP000002311. Exact taxon equality between phenotype example and reference proteins is not fabricated.
- The strain table contains unresolved Figure5 panel/construct assignments, duplicated JMY049 rows with slf1/sfl1 spelling, DBY1428 CHO1 reporter/locator contradictions, incomplete Spt15 tag notation and Figure7 locators inconsistent with the main model. Main text mispoints several Figure4/6 panels, Figure2D has an inconsistent time-axis label, and the printed MRS sequence length differs from the stated eleven bases. None is silently repaired or converted into an exact genotype/sequence claim.
- The native PDF lists Seo Hyun Kim and prints May17, while discovery metadata includes another author-name rendering and a May24 version date. These are representation-specific observations without a verified explanation. Bounded DOI-keyed correction/retraction searches did not establish a linked notice, but do not prove notice absence or exhaustive surveillance.
- Guan native HTML was reused with fresh relevant Methods/Results/Discussion review and original Figures4/5 pixel inspection. .7MNaCl pretreatment, sixty minutes, washout and240-minute recovery precede .5mMH2O2. The449-gene set includes induction and repression atFDR&lt;.01;1593uses FDR&lt;.05. No baseline significance is not equality. Methods/figure end at40minutes versus Results60-minute description. TSA2 qPCR uses ERV25 and three biological replicates. Nup42 loss removes primed transcriptional response without removing acquired-resistance memory; Nup100 loss yields fast naive and primed responses. Export/localization are proposed mechanisms, not evidence of the INO1 chromatin path.
- All five native reviewed reference entries were checked: Q02629 NUP100 entry215/sequence1, P20134 SFL1 208/3, P38827 SET1 214/1, P36124 SET3 193/1, P39073 SSN3 217/3. Set3 is a histone reader, not assigned catalysis from a family name; Set1 has broader methylation-state activity than this memory-specific process. Embedded database references are not freshly inspected primary papers. The Ssn3 reference is not the analog-sensitive assay allele.
- Locked ontology GO0044648 is obsolete and is not reused. GO0140946 is a molecular function, not the locus/history-qualified establishment process; GO0051123 includes assembly/initiation beyond the distinct poised state. Reviewed labels retain these boundaries; RO0004032 and RO0002304 encode qualified positive causal contributions, and METPO confers relates the process to the trait. No exhaustive narrower-term absence is asserted.
- Eight native objects represent two primary studies, selected original assets, one five-entry protein response and two taxonomy authorities. Multiple assets are not replication. Fifteen bounded evidence occurrences match retained sources; publication pending is not shared. Exact local originals and distinct record/receipt hashes are verified. Definition/source, conservative parent, prior history and PROPOSED disposition remain unchanged. This is author self-review, without independent sign-off or completion of the broader corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T214342Z-transcriptional-memory-ino1-chromatin-poising
kind: record
repository: culturebotai/TraitMech
title: 'Transcriptional reactivation memory: conditional INO1 mechanism'
started_at: '2026-12-13T20:30:53Z'
finished_at: '2026-12-13T21:43:42Z'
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
summary: Assess conditional INO1 chromatin-state establishment and maintenance, poised
  polymerase recruitment and later enhanced transcript activation.
source:
  git_revision: 85c1f5993dba08986cedc153f49c95c0f3430b00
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
    sha256: fdaf28522cb5b352de7f12743a9c7d767ce704ee172a6e42526321e0e28949ea
    role: context
  - path: app/dashboard/priority.json
    sha256: f8b2aa3879eb3fe303a94dd68a71ad885f9ca3cc9eb71cd4bca4cb46ca74eb64
    role: context
  - path: app/discussions/data.js
    sha256: 5b06186150957ae5da55c9f7ffe771478b80257ea3cd626c6b85496e01157492
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/physiology/enhanced_transcriptional_reactivation_memory.yaml
    sha256: 3531f871c6bb7441a2d1524f547cfe38f216008ddbea07c5665820dff47b62d5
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
  - path: history/records/enhanced_transcriptional_reactivation_memory/2026-12-13T212051Z-codex-8de0d4.yaml
    sha256: 1a7cc1e72199f793fa95b36acf16926aa4de36aae1034306856e4dbe9b8b75bc
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 6f0e7ca9a1bdb3efa36439042a3f1f959866233063c6e662322344683f153903
    role: context
  - path: pages/category/metabolism.html
    sha256: 195cc69ff219bcb592bce61c5563eaa72ad88ef6ce34a99b546d88b275d282ed
    role: context
  - path: pages/data/traits.json
    sha256: a8a5c53bc33dbc25d89de3825f7458fb35868b1a13fc94dd6319c0cd7524f768
    role: context
  - path: pages/traits/physiology/enhanced_transcriptional_reactivation_memory.html
    sha256: 3db89d709a15c15f7bc820764e7b40a89bfa3b30af83ba8d3abc2a56ada535fc
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b65b33f1fccef21bb02ce128b6da1a9ac0c1add92703224b97449bf63f27cab7
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 5addc82e6e59309a779927dbf26034322c536599d6c9713d829a1ff052e42fe3
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b1e377021914f0a73dbef5582aad1003362009cc1ad91e039fa4e8d6ecb84586
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 7fed908df48edbbf4004d63bdc63ba701f23b1b07d0fd2f20d4193efb3c40548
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
    sha256: 89e32c07186676c31adedcd880031dca990e52251b51cad0d99db1ee24abf6b1
    role: context
  - path: research/enhanced_transcriptional_reactivation_memory-causal-research-2026-12-13.md
    sha256: 3e94e5a8c6935dc0e37d0755f6a397e1df8c3605f200098bb23c3cfc9e6d2c67
    role: context
  - path: research/enhanced_transcriptional_reactivation_memory-causal-sources-2026-12-13.json
    sha256: 3f26bfe71487bac926de581e7a2e6fbc66e7c20978a2e2d9d279957a1f6128d6
    role: context
  - path: research/traits/physiology/enhanced_transcriptional_reactivation_memory-source-verification.json
    sha256: 28414fcfe056fb974273dbf64f53a15c290b937760d5211bfd62e116a145bb0d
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
- target_id: traitmech:000713
  path: data/traits/physiology/enhanced_transcriptional_reactivation_memory.yaml
  label: enhanced transcriptional reactivation memory
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, nine nodes and eight edges, five reference proteins,
    one qualified engineered laboratory example, definition/evidence, discussions,
    history and affected products.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000713
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Source material outside this review bundle
    reason: Most Sump bibliography pages, online figure supplements, raw data and
      competition code were not freshly reanalyzed. Guan raw arrays and broader independent
      replication were not reanalyzed. Historical checks remain identified as historical.
  - target: Universal mechanism and direct inheritance chemistry
    reason: No mark-only sufficiency, direct old/new histone copying, direct Nup100-COMPASS
      binding, exact kinase substrate, authenticated historical construct sequence
      or species-wide phenotype is asserted.
  - target: Exhaustive ontology and publication-notice surveillance
    reason: Locked candidate terms and bounded DOI-keyed discovery were checked without
      claiming universal absence or complete current correction/retraction clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000713
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000713
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000713
  command: uv run --offline python .temp/causal-20261210/inspect_tmemory_final.py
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
  - traitmech:000713
  command: uv run --offline python .temp/causal-20261210/verify_tmemory_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eight selected native objects, exact local library receipts and fifteen
    bounded excerpts verified with representation limits.
  target_ids:
  - traitmech:000713
  command: uv run --offline python .temp/causal-20261210/verify_tmemory_sources.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000713
  command: uv run --offline python .temp/causal-20261210/check_tmemory_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Five reviewed S288c reference proteins passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000713
  command: uv run --offline python .temp/causal-20261210/run_tmemory_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.7554/elife.77646
  locator: https://molbiosci.northwestern.edu/people/core-faculty/2022-sump-et-al1.pdf
  accessed_at: '2026-12-13T20:59:58.305872Z'
  support: supports
  summary: All main prose and Methods on pages1-19; all seven main figures and title/license
    pixels on pages1,3,6,8,10,11,12,15. Full23-page representation retained and rendered.
    Online supplements, strain/primer tables, most bibliography pages, raw data and
    code not freshly assessed at this canary stage.
  snapshot_sha256: dc9028b686f9ee796dea71a9da2dccaeca8637820444e83cc5f392a3bb72064b
- evidence_id: source-2
  kind: primary_source
  reference: source:elife:77646-supp1-v2
  locator: https://cdn.elifesciences.org/articles/77646/elife-77646-supp1-v2.docx
  accessed_at: '2026-12-13T20:59:58.307357Z'
  support: supports
  summary: Complete 53-row native OOXML table including header, all four freshly rendered
    pages, source-internal genotype/figure mappings and explicit discrepancies. Original
    DOCX unchanged; no exact clone sequence authentication.
  snapshot_sha256: aca587318bb0a8d582e56346514160180e0fa5a151e4778aff8a3d38c40e5cb4
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1534/genetics.112.143016
  locator: https://oup.silverchair-cdn.com/article-minimal/5935173
  accessed_at: '2026-12-13T20:59:58.310339Z'
  support: supports
  summary: Reused byte-identical native publisher HTML; Methods, transcriptional Results,
    Figures4/5 captions and Discussion reread, with original Figures4/5 freshly inspected.
    Standard BY4741 .7M NaCl sixty minutes, washout and 240-minute recovery precede
    .5mM H2O2. Methods/figure sample through40minutes versus Results60-minute description.
    The449genes include induced and repressed responses;1593uses looserFDR. No baseline
    difference atFDR.05 is not equality. Nup42 loss removes the enhanced response
    without removing acquired-resistance memory; Nup100 deletion has fast naive and
    primed TSA2 responses. The paper proposes export or localization mechanisms but
    does not directly demonstrate histone-mark copying, memory-specific pore binding
    or a shared INO1 mechanism. Methods use ERV25 and three biological replicates
    for qPCR. Figures1-3/supporting pages were inspected for the preceding separate
    resistance record, not newly reanalyzed here. No raw-array reanalysis.
  snapshot_sha256: eb97f86a7134114fa570d5ab66416d91dfb1da2f6b6fc5d98682a9cf685a4241
- evidence_id: source-4
  kind: primary_source
  reference: source:oup:genetics-112-143016-figure-4
  locator: https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/genetics/192/2/10.1534_genetics.112.143016/8/495fig4.jpeg?Expires=2147483647&Signature=QLM-IseFsOXRe8QeUx2O8GWpP7Zl2H3xndzalwYZuOj0Cs7xQQp0A~bXBQ0a~~aNAU4p7m5GyaVkm2FpHHbvf8ZaPjsAKy4vU6Vmy5iKgE1pWrPo4tYrnPbMzb7oz9b8S9zJ3yN-JnHqNqLINgTomCCSRwHQDyzSLrNOV~PV3Lasd6H7UKbjvhw9b6ioMv-9nRr6TX-oTXHl8XZCiJqKeggv7QvU6YGI47-tuo1iNPyZFQ7Y0Vp8qcOK~KgfX6LEQlnJMUejVPbOQQfLXTB9UnUBgG~cPhJ9VPcSKJBscNngR3ydrCR4Lr1Asltpq~YeCfeXMiJKBY6eXeKb4NZqHg__&Key-Pair-Id=APKAIE5G5CRDK6RD3PGA
  accessed_at: '2026-12-13T20:59:58.311953Z'
  support: supports
  summary: Original Figure4 pixels show separate NaCl induction and later H2O2 response,
    449 mixed induced/repressed genes at FDR<0.01, baseline and 10/20/30/40 minute
    samples. The paired wild-type/nup42 deletion panel uses 10/20 minute responses.
    Naive magenta and primed blue average curves diverge in wild type and nearly coincide
    in nup42 deletion. Cluster averages are not individual-cell trajectories or direct
    initiation rates; the larger 1593-gene set uses FDR<0.05. No significance at baseline
    does not establish equality. The corresponding caption, Results and Methods were
    reread; raw arrays were not reanalyzed.
  snapshot_sha256: b88e0a5d88981895490015cae3a6d0581cd7db07eafb791221ebbc6930809f81
- evidence_id: source-5
  kind: primary_source
  reference: source:oup:genetics-112-143016-figure-5
  locator: https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/genetics/192/2/10.1534_genetics.112.143016/8/495fig5.jpeg?Expires=2147483647&Signature=cVJfoRDmizyl1KRHCxCFDZdhoYne1KFySuiZiTscLJuTKhzMuiptJ4x3~jMck0NSFYUC~AkquU2J5uWJE6yKYEomkqCR1tNnCaJZXs9pBkd1yLcX2sWHF7fc9efNwPWiB9lQbJGqZfVUQj61LrNtKGlgxqJbZgohFnPaQPVTGJtTZWmqRfV0yY6~RwCo3X8OMqXFDZO0B1JqFuYFqm~UQH-vfxqOTcx~JKHHSMCpWMiMGXgytAuG2~eBgu2EpgLpFwHbobp5qU3hdI79mtZukN~AGntikhL0PlB1FjnU0KzeVybzb5XDqWNRGZybXQ4aq9DOzILH~rNR7PasdVVW2w__&Key-Pair-Id=APKAIE5G5CRDK6RD3PGA
  accessed_at: '2026-12-13T20:59:58.313730Z'
  support: supports
  summary: Original Figure5 pixels show TSA2 qPCR mean log2 change at 0/10/20/30 minutes.
    Wild type and nup59 deletion retain faster primed responses; nup42 deletion loses
    that advantage, whereas both naive and primed nup100 deletion responses are fast.
    The gray naive-wild-type comparator does not justify treating nup100 as universally
    required for stress-response memory. Methods specify ERV25 normalization and three
    biological replicates; error bars and normalized transcript abundance are not
    direct nascent-transcription measurements. These data do not establish a specific
    chromatin or nuclear-pore-tethering mechanism.
  snapshot_sha256: 5f6adb994ffe07f2825a7fb847648961688d0f66905c8a8b4d3f3cb2082d079a
- evidence_id: source-6
  kind: database
  reference: source:uniprot:ino1-memory-five-reference-proteins-20261213
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A559292%29+AND+%28reviewed%3Atrue%29+AND+%28gene_exact%3ANUP100+OR+gene_exact%3ASFL1+OR+gene_exact%3ASET1+OR+gene_exact%3ASET3+OR+gene_exact%3ASSN3%29&format=json&size=25
  accessed_at: '2026-12-13T20:59:58.315578Z'
  support: context_only
  summary: All five native reviewed S288c entries were inspected for gene/accession
    identity, recommended names, versions, sequence lengths, proteome, and selected
    function/subunit/catalytic/similarity annotations. Q02629 NUP100 entry215/sequence1/959aa;
    P20134 SFL1 208/3/766aa; P36124 SET3 193/1/751aa; P39073 SSN3 217/3/555aa; P38827
    SET1 214/1/1080aa. All declare taxon559292 and UP000002311. Set3 is a histone
    reader, not assigned methyltransferase catalysis from its family name. Set1 catalyzes
    multiple methylation states; those generic annotations do not establish the memory-specific
    copying mechanism. Ssn3 reference sequence is not the Y236G analog-sensitive assay
    allele. Selected embedded primary references were not newly read. This response
    establishes reference identity, not exact ADY40/BLSY constructs or species-wide
    memory.
  snapshot_sha256: b26df4262c472a1f08ada6f2e60316301e605b3a87401cb60a740d34f3ad8182
- evidence_id: source-7
  kind: database
  reference: source:uniprot:taxonomy-4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-13T20:59:58.316630Z'
  support: context_only
  summary: 'Complete cached active species JSON reread: Saccharomyces cerevisiae,
    taxon4932, parent4930, lineage, alternate names, strain listings and registry
    statistics. CRY1 and W303 listings do not authenticate an ADY40 lineage. Use the
    species taxon for a carefully qualified engineered ADY40 example; no natural isolate
    or species-wide phenotype follows. The kind-filtered catalog returned this exact
    cached record and original; no duplicate download or publication is claimed.'
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
- evidence_id: source-8
  kind: database
  reference: source:uniprot:taxonomy-559292-json
  locator: https://rest.uniprot.org/taxonomy/559292
  accessed_at: '2026-12-13T20:59:58.317425Z'
  support: context_only
  summary: 'Complete cached active strain JSON reread: S288c taxon559292 has species
    parent4932 and BY4741/2/3 plus other derivative listings. This supports the five
    reference-protein taxon declarations, not exact equivalence of those sequences
    to ADY40 or tagged/analog-sensitive/AID laboratory constructs. Reference strains
    and the phenotype experiment remain separately qualified.'
  snapshot_sha256: 9ebcfe8a317cc0c25c329a3a6a7cc9eaa863bb2dfebe5eaff9a34628c6684810
assessments:
- assessment_id: identity
  area: identity
  topic: Enhanced later activation after intervening repression
  outcome: supported
  summary: The unchanged phenotype distinguishes later enhanced activation from continued
    expression, mark persistence, gene localization, acquired resistance and competitive
    fitness. Figure1D directly supports enhanced INO1/ACT1 accumulation under engineered
    Opi1 Anchor Away; ordinary starvation does not show the same obvious wild-type
    advantage. Guan contributes a distinct induced-gene subset within a mixed induction/repression
    dataset. No universal duration, route or species phenotype is imposed.
  target_ids:
  - traitmech:000713
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-5
- assessment_id: establishment
  area: graph
  topic: Nup100/Sfl1/Set1 contributions; edges0-2
  outcome: supported
  summary: Deletion and conditional Sfl1 depletion support establishment dependencies,
    while Set1 deletion and catalytic identity connect the methylation machinery to
    the state and response. These are qualified genetic/composite contributions rather
    than direct binding or isolated catalytic proof in the same preparation. Figure2A
    reuses the Figure1D wild-type series. Sfl1 depletion timing separates initial
    establishment from later mark persistence.
  target_ids:
  - traitmech:000713
  evidence_ids:
  - source-1
  - source-2
  - source-6
- assessment_id: maintenance
  area: graph
  topic: Temporal establishment and Set3-dependent maintenance; edges3-4
  outcome: supported
  summary: Prior establishment permits later maintenance as a temporal mechanistic
    inference, with other requirements retained. Set3-AID depletion removes H3K4me2;
    division-associated retention exceeds predicted dilution but is not direct histone-copying
    observation. Set3 is a reader within SET3C, not assigned methyltransferase catalysis.
    Co-IP supports association, not direct writer recruitment or complete complex
    stoichiometry. Persistence of the mark after Sfl1 loss does not establish persistence
    of full memory.
  target_ids:
  - traitmech:000713
  evidence_ids:
  - source-1
  - source-2
  - source-6
- assessment_id: polymerase-response
  area: graph
  topic: Maintained state, Ssn3 and poised occupancy; edges5-7
  outcome: supported
  summary: Ssn3 Y236G inhibition removes memory-associated RNAPII occupancy; inhibitor
    washout permits return only with the Set3-maintained state. Continued auxin and
    kinase pleiotropy remain explicit. Selective slowing of reactivation supports
    a composite contribution of poising, with distinct starvation and Anchor-Away
    schemes retained. ChIP occupancy is not complete PIC assembly, and RT-qPCR abundance
    is not direct initiation. Mark-only sufficiency and an exact kinase substrate
    are not inferred.
  target_ids:
  - traitmech:000713
  evidence_ids:
  - source-1
  - source-2
  - source-6
- assessment_id: strain-alternatives
  area: completeness
  topic: Engineered example, inconsistent source locators and separate stress response
  outcome: supported
  summary: The full native table supports ADY40 Figure1D but does not authenticate
    an exact S288c/W303 lineage. Figure5 mapping, duplicated JMY049, Spt15 tag notation,
    DBY1428 and other panel discrepancies remain unresolved. Guan nup42 loss removes
    primed response, whereas nup100 naive/primed kinetics are both fast; those data
    do not support a universal Nup100 mechanism. Hms2, Leo1 and H2A.Z remain additional
    requirements outside the selected representative path.
  target_ids:
  - traitmech:000713
  evidence_ids:
  - source-2
  - source-1
  - source-3
  - source-4
  - source-5
  - source-7
- assessment_id: grounding
  area: grounding
  topic: Specific proteins, qualified processes and taxonomic boundaries
  outcome: supported
  summary: Five native reviewed S288c entries retain genes, taxon559292, proteome,
    entry/sequence versions and retrieval date, independently checked live. They are
    references rather than exact ADY40/AID/Anchor-Away/Y236G sequences. Species4932
    qualifies the phenotype example. Obsolete GO0044648 is rejected; molecular-function
    GO0140946 and assembly/initiation GO0051123 do not exactly identify the history-qualified
    processes. Reviewed labels and exact RO predicates preserve semantics without
    claiming a complete narrower-family search.
  target_ids:
  - traitmech:000713
  evidence_ids:
  - source-6
  - source-7
  - source-8
- assessment_id: provenance
  area: provenance
  topic: Original representations, bounded assessment and verified products
  outcome: supported
  summary: Eight native objects represent two studies and selected figure/supplement/registry
    material, not eight independent experiments. Native main PDF figures and all52strain
    rows were inspected; rendered DOCX pages remain derivatives. Author/date, panel,
    time-axis and sequence discrepancies are retained. Fifteen exact excerpts, guarded
    mutation, per-record event, append-only history, maintained regeneration, focused
    live protein audit and exact-source QC passed. Actual pending receipts are not
    shared publication. This is author self-review, preserving PROPOSED status.
  target_ids:
  - traitmech:000713
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
findings: []
actions: []
links:
- research/enhanced_transcriptional_reactivation_memory-causal-sources-2026-12-13.json
- research/enhanced_transcriptional_reactivation_memory-causal-research-2026-12-13.md
- history/records/enhanced_transcriptional_reactivation_memory/2026-12-13T212051Z-codex-8de0d4.yaml
limitations:
- One nine-node/eight-edge graph represents conditional yeast INO1 memory. Nup100,
  Sfl1, Set1, Set3 and Ssn3 are separate protein entities; establishment and maintenance
  of the chromatin state, poised polymerase recruitment and enhanced later activation
  are separate processes/endpoints. The graph combines experiments rather than asserting
  a single strain or direct molecular proof of every intermediate.
- 'Sump author-hosted native PDF: all main prose/Methods pages1-19, title/license
  and all seven main figure pixels were inspected. The full23-page PDF was preserved/rendered,
  but most bibliography pages, online figure supplements, raw data and archived competition
  code were not comprehensively reanalyzed. Earlier publisher/XML/supplement inspections
  remain historical. The publisher endpoint presented a client challenge, one XML
  request timed out and an obsolete publisher host failed DNS; none was bypassed.'
- Figure1D uses engineered Opi1 Anchor Away in continued inositol, following overnight
  starvation and three-hour repression, versus continuously repressed controls. It
  establishes enhanced INO1/ACT1 mRNA accumulation in that context. Ordinary-starvation
  Figure1B does not show an obvious wild-type reactivation advantage, and Figure4B
  uses starvation rather than the Figure1D scheme. RT-qPCR abundance is not a direct
  initiation-rate measurement and does not separate RNA synthesis from degradation.
  Wild-type series in Figures2A/3C reuse Figure1D, not independent replication.
- Figure2 and Figure6 support dependencies of memory-associated H3K4me2 on nuclear-pore/TF/methylation
  machinery. Sfl1 depletion before establishment prevents the mark; after establishment,
  the mark can persist while localization, H2A.Z and RNAPII are lost. Thus mark maintenance
  is not equivalent to maintenance of the entire phenotype. The establishment-to-maintenance
  link is a temporally ordered inference with other necessary components.
- Set3-AID depletion removes the mark and prevents RNAPII return after Ssn3-inhibitor
  washout; auxin continues in that comparison. This supports a Set3-maintained chromatin-state
  dependency rather than purified-mark sufficiency or direct reader-writer copying.
  Ssn3 Y236G/NaPP1 perturbation supports kinase contribution to poised occupancy and
  reactivation, without identifying an exact substrate or excluding all pleiotropy.
  ChIP enrichment is not a direct molecule count or complete-complex assembly assay.
- Figure6 division-associated mark retention and predicted dilution curves support
  active maintenance/inheritance but do not directly measure old/new nucleosome copying.
  Set3-COMPASS co-IP supports association, not direct binding, absolute stoichiometry
  or exclusion of Spp1 from every complex. Direct Nup100-COMPASS co-IP was not observed.
  Hms2, Leo1, H2A.Z and additional machinery remain relevant outside the selected
  path; no complete universal pathway is claimed.
- Complete native Supplementary file1 has52strain rows plus header, all read in OOXML
  and viewed in four freshly rendered pages. Original bytes match the prior historical
  checksum. The first render aborted; a separate successful isolated-profile render
  is preserved. Rendered PDF/PNGs are derivatives and do not replace the native DOCX.
  Source licenses for standalone supplements and figures remain unknown.
- 'ADY40 is mapped to Figure1D and carries OPI1-GFP-FRB, tor1-1, fpr1 deletion and
  RPL13A-2xFKBP12. Species taxon4932 is used deliberately: no exact S288c/W303 lineage
  or historical construct sequence is independently authenticated. Reference proteins
  use S288c taxon559292 and UP000002311. Exact taxon equality between phenotype example
  and reference proteins is not fabricated.'
- The strain table contains unresolved Figure5 panel/construct assignments, duplicated
  JMY049 rows with slf1/sfl1 spelling, DBY1428 CHO1 reporter/locator contradictions,
  incomplete Spt15 tag notation and Figure7 locators inconsistent with the main model.
  Main text mispoints several Figure4/6 panels, Figure2D has an inconsistent time-axis
  label, and the printed MRS sequence length differs from the stated eleven bases.
  None is silently repaired or converted into an exact genotype/sequence claim.
- The native PDF lists Seo Hyun Kim and prints May17, while discovery metadata includes
  another author-name rendering and a May24 version date. These are representation-specific
  observations without a verified explanation. Bounded DOI-keyed correction/retraction
  searches did not establish a linked notice, but do not prove notice absence or exhaustive
  surveillance.
- Guan native HTML was reused with fresh relevant Methods/Results/Discussion review
  and original Figures4/5 pixel inspection. .7MNaCl pretreatment, sixty minutes, washout
  and240-minute recovery precede .5mMH2O2. The449-gene set includes induction and
  repression atFDR<.01;1593uses FDR<.05. No baseline significance is not equality.
  Methods/figure end at40minutes versus Results60-minute description. TSA2 qPCR uses
  ERV25 and three biological replicates. Nup42 loss removes primed transcriptional
  response without removing acquired-resistance memory; Nup100 loss yields fast naive
  and primed responses. Export/localization are proposed mechanisms, not evidence
  of the INO1 chromatin path.
- 'All five native reviewed reference entries were checked: Q02629 NUP100 entry215/sequence1,
  P20134 SFL1 208/3, P38827 SET1 214/1, P36124 SET3 193/1, P39073 SSN3 217/3. Set3
  is a histone reader, not assigned catalysis from a family name; Set1 has broader
  methylation-state activity than this memory-specific process. Embedded database
  references are not freshly inspected primary papers. The Ssn3 reference is not the
  analog-sensitive assay allele.'
- Locked ontology GO0044648 is obsolete and is not reused. GO0140946 is a molecular
  function, not the locus/history-qualified establishment process; GO0051123 includes
  assembly/initiation beyond the distinct poised state. Reviewed labels retain these
  boundaries; RO0004032 and RO0002304 encode qualified positive causal contributions,
  and METPO confers relates the process to the trait. No exhaustive narrower-term
  absence is asserted.
- Eight native objects represent two primary studies, selected original assets, one
  five-entry protein response and two taxonomy authorities. Multiple assets are not
  replication. Fifteen bounded evidence occurrences match retained sources; publication
  pending is not shared. Exact local originals and distinct record/receipt hashes
  are verified. Definition/source, conservative parent, prior history and PROPOSED
  disposition remain unchanged. This is author self-review, without independent sign-off
  or completion of the broader corpus goal.
tags:
- microbiology
- transcriptional-memory
- INO1
- primary-evidence
```
