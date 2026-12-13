# Carbon-source memory: conditional lac-protein persistence

- Review: 20261213T203251Z-carbon-source-memory-lac-protein-persistence
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T19:36:27Z
- Finished UTC: 2026-12-13T20:32:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess production, growth dilution and residual lac-protein abundance as one conditional mechanism of history-dependent lactose growth recovery.

## Scope And Provenance

Whole record, seven nodes and eight edges, two reference proteins, one qualified engineered laboratory example, definition/evidence, discussions, history and affected products.

Selection: One whole microbial phenotype record; no graph-node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 644f91fe8a7a4a43395aec100462ad6fc9a89445.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000706 | data/traits/physiology/carbon_source_memory.yaml | maintained | carbon-source memory |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000706 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000706 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000706 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000706 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000706 | Ten selected original objects, exact local library receipts and thirteen bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000706 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000706 | Two reviewed K12 reference proteins passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### History dependence and distinct response endpoints

identity: supported. Targets: traitmech:000706.

The unchanged class requires persistence after prior carbon conditions and comparison under matched current conditions. Lambert supports growth-memory and distinguishes continuing induction after stimulus removal; Cerulus separates population lag, induction and cell resumption; Zacharioudakis supports GAL reactivation at abstract tier. A single transition, current medium, marker or protein presence is insufficient. No universal memory lifetime, benefit or molecular mechanism is imposed.

### Protein production and pool dynamics; edges 0–3

graph: supported. Targets: traitmech:000706.

Translation-to-LacZ/LacY output and production-to-pool increase are inferred from defined constructs, induction context and reporter dynamics, not direct pulse labeling or ribosome-rate assays. LacY-Venus decays near the generation timescale during long glucose intervals and persists under shorter cycles, supporting dilution as an interpretation. Reporter maturation, continuing induction, earlier-paper degradation rates and absent native LacZ quantification limit precision. RO characteristic-regulation predicates relate processes to abundance without asserting protein destruction.

### Overexpression and growth recovery; edges 4–5

graph: supported. Targets: traitmech:000706.

Separate Ptet lacZ and lacY perturbations shorten initial lag plus recovery to different extents; lacA is a separate comparator. This supports protein contributions and bypass of the initial induction delay, not selective protein inheritance, universal necessity or sole sufficiency. MG1655-derived inserts in the F3 growth context and separately described Venus experiments are not merged into one exact genotype. Growth is chamber-average elongation with manual lag boundaries and regression estimates.

### Conditional memory inference and laboratory example; edges 6–7

evidence: supported. Targets: traitmech:000706.

Figure 2 compares initial and repeated lactose transitions after intervening glucose; Figure 3 combines protein overexpression and reporter persistence. Together these support conditional retained-protein memory, with direct partition, selective degradation and absolute threshold unmeasured. Growth recovery confers the phenotype only in the matched history comparison. F3 is an engineered W3110 laboratory example at 37 C in modified M9; active K12 taxonomy is broader than the exact stock or reporter clone.

### Other mechanisms and inference limits

completeness: supported. Targets: traitmech:000706.

Cerulus cross-sugar history and respiratory perturbations oppose an obligatory sugar-specific protein explanation. Antimycin A, cox6 loss and HAP4 overexpression are distinct interventions; reporter timing is correlation and some analyses select resuming microcolonies or omit zero-glucose points. Nonresumption is not death. Zacharioudakis induction memory is not a growth-rate measurement. Lambert residual-inducer and stringent-response interpretations lack direct allolactose or ppGpp measurements; displayed equations and predicted hydrolysis gains were not independently rerun or treated as measured competitive fitness.

### Family, specific protein, process and abundance semantics

grounding: supported. Targets: traitmech:000706.

Native IPR023933 grounds a LacZ-family protein; broader LacY/RafB annotations do not exactly identify specific LacY. Reviewed K12 P00722 and P02920 retain native versions and retrieval dates without exact historical construct equivalence. GO translation identifies production, whereas growth dilution is not protein catabolism and recovery is not identical to generic cell growth. Locked RO process-to-characteristic definitions support abundance change. Family/taxon membership does not demonstrate the memory phenotype.

### Native objects, limited inspection and reproducible checks

provenance: supported. Targets: traitmech:000706.

Ten original objects represent three research articles, one correction notice and four registry sources, with multiple Lambert representations kept distinct from replication. Main Lambert figures/equations and supplementary Methods were read; Cerulus was bounded to stated sections and figures; Zacharioudakis remains abstract-only. The Lambert notice corrects author-name typesetting. Native bytes, conservative rights and pending publication receipts are preserved. Thirteen excerpts, guarded mutation, history, regeneration, live reference-protein checks and exact-source QC passed. This is author self-review without status promotion.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pgen.1004556; https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1004556&amp;type=manuscript | supports | Complete main prose, six figure legends and six supplementary captions. No fresh original pixels, parameter-table cells, image-encoded equations, Text S1, raw data or model rerun at this canary stage. |
| source-2 | doi:10.1371/journal.pgen.1004556; https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1004556&amp;type=printable | supports | All ten native PDF pages, six original figures, Table 1, complete prose and displayed equations inspected; no raw-data download, separate S1-S3 figure pixels, movies or independent equation/model validation. |
| source-3 | doi:10.1371/journal.pgen.1004556.s004; https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1004556.s004&amp;type=supplementary | supports | All six native Text S1 pages, including strain construction, culture, imaging, media transitions, lag estimation, fluorescence, growth measurements and reference list. No raw data or separate supplementary figure files. |
| source-4 | doi:10.1371/journal.pgen.1004793; https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1004793&amp;type=manuscript | supports | Complete native publisher correction XML, metadata, republication notice, two supplement captions and linked article identity. |
| source-5 | doi:10.7554/elife.39234; https://swainlab.bio.ed.ac.uk/papers/elife18.pdf | supports | Scientific abstract; relevant Results on pages 3,5,7,16,18; Discussion pages18-20; strain, culture, lag, oxygen, imaging and correlation Methods pages21-25; original pixels pages1,4,6,17,22,24. Full33-page representation retained and rendered; other figures, supplements, omics analyses and raw data not comprehensively reassessed. |
| source-6 | doi:10.1016/j.cub.2007.10.044; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:17997309%20AND%20SRC:MED&amp;format=json&amp;resultType=core | supports | Complete author abstract, title/DOI/PMID, publication dates and typed Comment in relation. No fresh main Methods, figures, exact strain constructions or supplements. |
| source-7 | source:uniprot:P00722-json; https://rest.uniprot.org/uniprotkb/P00722.json | context_only | Reviewed K12 lacZ, b0344/JW0335, 1024 residues, entry231/sequence2, protein-level evidence and reference proteome UP000000625 verified. Native family IPR023933 and catalytic/subunit/induction annotations inspected. This is a reference example, not proof of exact identity to the MG1655-derived Ptet insert or W3110 F3 genomic sequence. No native LacZ concentration or selective inheritance assay is supplied by the registry; its embedded references are not newly inspected papers. |
| source-8 | source:uniprot:P02920-json; https://rest.uniprot.org/uniprotkb/P02920.json | context_only | Reviewed K12 lacY, 417 residues, entry208/sequence1 and UP000000625 verified. Function, proton-coupled transport orientation, membrane location and native GO/InterPro annotations reread. IPR000576 includes RafB and is broader than specific LacY, so retain a reviewed label. This reference is not the exact historical Venus fusion or Ptet insert; reporter and wild-type sequence are distinct. |
| source-9 | source:interpro:IPR023933-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023933/ | context_only | Complete native family entry reread: IPR023933 is Glycoside hydrolase, family 2, beta-galactosidase, type family, with HAMAP MF_01687 lacZ signature; native P00722 membership independently verified. It can ground a LacZ-family beta-galactosidase node, not every beta-galactosidase activity or a universal memory phenotype. Embedded bibliography is not freshly inspected primary evidence. |
| source-10 | source:uniprot:taxonomy-83333-json; https://rest.uniprot.org/taxonomy/83333.json | context_only | Complete active K12 strain-level taxon 83333 JSON reread; species parent 562 and W3110/MG1655 derivative listings verified. This authority is broader than engineered F3 W3110 delta-fliC delta-fimA delta-flu or any reporter/plasmid stock; taxon membership alone does not demonstrate memory or natural-isolate provenance. |

## Limits And Additional Notes

- Seven nodes and eight edges represent one conditional bacterial growth-memory branch. Production, dilution, residual abundance and growth recovery are distinct. Protein overexpression supports contributions to recovery; retained-protein memory is a composite inference from history comparisons, bypass perturbations and reporter dynamics, not a selective inheritance or degradation experiment.
- Lambert main XML, all ten PDF pages, six main figures, Table 1 and displayed equations were inspected. All six Text S1 pages were read. Separate supplementary figure/movie assets, raw data and independent model reruns were not assessed. A finite twelve-hour glucose point is not an infinite-time control, and reporter baseline does not prove zero native protein.
- F3 is engineered W3110 delta-fliC delta-fimA delta-flu with constitutive GFP marker. Ptet lacZ/lacY/lacA inserts are MG1655-derived; the functional LacY-Venus reporter is separately described. These materials are not unified into one exact genotype or modern accession. Cultures use 37 C modified M9 and 0.4% carbon sources with preconditioning. Chamber exchange is finite, and growth averages five chambers in one field rather than five independent cultures. Manual lag boundaries and regression uncertainty differ from a direct single-cell growth distribution.
- LacZ and LacY overexpression shorten initial recovery to different extents; the lacA comparator does not exclude all LacA roles in every context. LacY-Venus decay near the generation timescale supports growth dilution. Low degradation rates partly derive from earlier papers not freshly inspected; native LacZ abundance, mother-to-daughter partition and a universal molecule-count threshold are not directly measured.
- Continued induction after lactose removal is response memory and may contribute to the retained pool. The reporter phase delay includes production and maturation. IPTG/ONPF comparisons implicate residual induction kinetics without directly measuring allolactose, LacI occupancy or mRNA turnover. ppGpp barriers are a model interpretation, not direct measurements. Figure 6c solid/dashed legend resolves an apparent prose ambiguity; predicted extra hydrolysis is not measured competitive fitness. Table 1 unit text is preserved without silent correction.
- Cerulus supports alternatives to obligatory sugar-specific protein perdurance. Main Figures 1, 2 and 6, selected Results, Discussion and culture/lag/imaging/oxygen/heterokaryon Methods were inspected. Figure 6A excludes zero-glucose steady-state points; Figure 6D includes only resuming microcolonies. Respiratory-reporter timing is correlation; antimycin A, cox6 loss and HAP4 overexpression are separate interventions in stated backgrounds. Attenuated history dependence is not exact zero at every point. ATP and other downstream explanations remain hypotheses.
- Cerulus population lag and single-cell growth resumption differ; nonresumption within twenty-four hours is not death. Engineered AN63 is not a natural isolate, and primary origins of separately named natural strains were not traced. Native Methods specify 150 microlitre precultures despite erroneous text extraction. Other main figures, the complete genome-wide screen, supplemental curves and raw data were not comprehensively rechecked. Earlier supplementary-figure inspections remain historical.
- Zacharioudakis was inspected as a complete source-qualified MED author abstract only. Faster GAL reactivation in progeny is an induction endpoint, not a measured growth benefit. Gal1/Gal3 and heterokaryon interpretations retain this tier; exact strains, figures and full methods were not inspected. A linked Comment in is not a correction or independent replication. The Lambert correction concerns second-author spelling and typesetting; no exhaustive new correction/retraction search is claimed.
- P00722 entry231/sequence2 and P02920 entry208/sequence1 are reviewed K12 references in UP000000625, not exact historical inserts or reporter sequences. IPR023933 is a LacZ-family entry; IPR000576 is broader than specific LacY. Translation is exact GO identity, whereas growth dilution is not protein catabolism and a recovery endpoint is not identical to generic cell growth. RO:0019001/0019002 appropriately relate processes to abundance characteristics. No exhaustive absence of more specific ontology terms is claimed.
- Ten selected objects comprise six publication representations and four registry sources: three research articles and one correction notice, with Lambert XML/PDF/supplement not independent replication. Two research articles have inspected main text; Zacharioudakis remains abstract-only. All ten original objects and actual library receipts are verified; publication pending is not shared. XML timeouts, challenged pages and a kind-mismatched catalog result are acquisition limitations, not proof of remote absence. Rights are preserved conservatively, including unknown supplementary-file rights and unverified Cerulus license version.
- Thirteen excerpt occurrences are verified, with at most twenty-five quoted words from each publication in the record. This is author self-review with guarded mutation and append-only history, not independent scientific sign-off. Definition/source, phenotype hierarchy, prior history and PROPOSED status remain unchanged. Natural-isolate provenance, other mechanisms, complete biochemical/energy accounting and the wider corpus goal remain unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T203251Z-carbon-source-memory-lac-protein-persistence
kind: record
repository: culturebotai/TraitMech
title: 'Carbon-source memory: conditional lac-protein persistence'
started_at: '2026-12-13T19:36:27Z'
finished_at: '2026-12-13T20:32:51Z'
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
summary: Assess production, growth dilution and residual lac-protein abundance as
  one conditional mechanism of history-dependent lactose growth recovery.
source:
  git_revision: 644f91fe8a7a4a43395aec100462ad6fc9a89445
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
    sha256: ab5d8905dbbde5074a2d424d8bc0637e6e5b4de5e2975f67b024f7cba38841e9
    role: context
  - path: app/dashboard/priority.json
    sha256: 3345b3cd959678873bc78e800943d7d0d79010ebf6805d733dcecdda2ae30ebf
    role: context
  - path: app/discussions/data.js
    sha256: bf6b34369090679e851b7c4236641effb275cb76b14fccd0b1b45fab55ba4ebc
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/physiology/carbon_source_memory.yaml
    sha256: 532bbfba77ea8af5322b237e0a8de7f5c649563b19ae27c989fe533312c98e98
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
  - path: history/records/carbon_source_memory/2026-12-13T200838Z-codex-7e2045.yaml
    sha256: 83ddadf1800cdad11e5b21fa9e972f632ab6b9ab54b2ccd250d7d4030a458a8b
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 8ada2bfb4ef1502cffe100fe9ad71333efa1231b3e7a1fb930073523a13287db
    role: context
  - path: pages/category/metabolism.html
    sha256: 8aeb032821469e5b232b55061e45d1e4f9786a91c8f1b3926e4321dd05336397
    role: context
  - path: pages/data/traits.json
    sha256: 2402ac9c93b093b036ee4cad7011ae4aab881e9fb30256180e5821a1580d0dec
    role: context
  - path: pages/traits/physiology/carbon_source_memory.html
    sha256: d5cb8e35382d630f05230dc06d581365b72134d4466cb819b6592315627a9ec6
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: f16d12478d82ba950b5b62aefa45c5c5a8d65efce4f358662b06bf5780f2d1fc
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f3eeccdc56c9e2d2cc582b5b42b1a15ecedc5cc9f686caf3dd78d56b0d3f1e4b
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 101dc895a359c68903ade0be26220a97d5495a93df5a11dd5adb50bea60ea059
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 21506eed89d31d867aa9104aa5019a279bffb3138ec8d256ec8e42326c8b27ee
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
    sha256: 963dd1583e42ef45445a30f5a9d5b489c33ccd4f9393b50523a37234b1906eec
    role: context
  - path: research/carbon_source_memory-causal-research-2026-12-13.md
    sha256: d82e04a7f5cf1f16f7cbaa8e242a07bc90decc08d222f2b3f90062f35b984475
    role: context
  - path: research/carbon_source_memory-causal-sources-2026-12-13.json
    sha256: c3cac543b13c3460b93c267b9c754bcec267b158bddfe47dda45bb2295557e30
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
- target_id: traitmech:000706
  path: data/traits/physiology/carbon_source_memory.yaml
  label: carbon-source memory
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, seven nodes and eight edges, two reference proteins,
    one qualified engineered laboratory example, definition/evidence, discussions,
    history and affected products.
  selection: One whole microbial phenotype record; no graph-node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000706
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Zacharioudakis remains author-abstract-only. Separate Lambert supplementary
      figure/movie assets, raw data and independent model reruns, unselected Cerulus
      main/supplementary figures and the complete genome-wide screen were not freshly
      assessed. Older detailed inspections remain historical.
  - target: Universal mechanism and complete accounting
    reason: No universal protein-perdurance requirement, direct native-protein inheritance
      or selective degradation experiment, exact threshold, direct allolactose/ppGpp
      measurement, natural-isolate provenance or full biochemical/energy budget is
      asserted.
  - target: Comprehensive ontology and notice surveillance
    reason: The Lambert correction was freshly read. Historical ontology-absence and
      broader notice checks are not presented as current exhaustive searches.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000706
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000706
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000706
  command: uv run --offline python .temp/causal-20261210/inspect_cmemory_final.py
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
  - traitmech:000706
  command: uv run --offline python .temp/causal-20261210/verify_cmemory_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Ten selected original objects, exact local library receipts and thirteen
    bounded excerpts verified with representation limits.
  target_ids:
  - traitmech:000706
  command: uv run --offline python .temp/causal-20261210/verify_cmemory_sources.py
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
  - traitmech:000706
  command: uv run --offline python .temp/causal-20261210/check_cmemory_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Two reviewed K12 reference proteins passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000706
  command: uv run --offline python .temp/causal-20261210/run_cmemory_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1004556
  locator: https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1004556&type=manuscript
  accessed_at: '2026-12-13T20:01:45.809893Z'
  support: supports
  summary: Complete main prose, six figure legends and six supplementary captions.
    No fresh original pixels, parameter-table cells, image-encoded equations, Text
    S1, raw data or model rerun at this canary stage.
  snapshot_sha256: e1fabe2fbd6a0aebf6db46b69cde201825290e5a89ced937da2fbdc9bca3c47c
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1004556
  locator: https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1004556&type=printable
  accessed_at: '2026-12-13T20:01:45.820742Z'
  support: supports
  summary: All ten native PDF pages, six original figures, Table 1, complete prose
    and displayed equations inspected; no raw-data download, separate S1-S3 figure
    pixels, movies or independent equation/model validation.
  snapshot_sha256: 0ab17392dcae8e984057a3d29fb020bff40a86a4fefed9ee398fba37558debb4
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1004556.s004
  locator: https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1004556.s004&type=supplementary
  accessed_at: '2026-12-13T20:01:45.822917Z'
  support: supports
  summary: All six native Text S1 pages, including strain construction, culture, imaging,
    media transitions, lag estimation, fluorescence, growth measurements and reference
    list. No raw data or separate supplementary figure files.
  snapshot_sha256: 8241038191f0fac45d0d4167af91c90d01255ec4df54aee74c8cf9449a4141fe
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1004793
  locator: https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1004793&type=manuscript
  accessed_at: '2026-12-13T20:01:45.824430Z'
  support: supports
  summary: Complete native publisher correction XML, metadata, republication notice,
    two supplement captions and linked article identity.
  snapshot_sha256: 80b41be6d7952f6d4a02ae2c83992ba45892421098807c698aec10a76f0a2ed1
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.7554/elife.39234
  locator: https://swainlab.bio.ed.ac.uk/papers/elife18.pdf
  accessed_at: '2026-12-13T20:01:45.853261Z'
  support: supports
  summary: Scientific abstract; relevant Results on pages 3,5,7,16,18; Discussion
    pages18-20; strain, culture, lag, oxygen, imaging and correlation Methods pages21-25;
    original pixels pages1,4,6,17,22,24. Full33-page representation retained and rendered;
    other figures, supplements, omics analyses and raw data not comprehensively reassessed.
  snapshot_sha256: f57be36814d84b6ee49c4079ece95ad9f5c458fe849d20c0602921ca000e09b1
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1016/j.cub.2007.10.044
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:17997309%20AND%20SRC:MED&format=json&resultType=core
  accessed_at: '2026-12-13T20:01:45.854186Z'
  support: supports
  summary: Complete author abstract, title/DOI/PMID, publication dates and typed Comment
    in relation. No fresh main Methods, figures, exact strain constructions or supplements.
  snapshot_sha256: bad83b802feb0c7321a25a5526b1a6057ac737af7275ed0f9716e0231c9db8ac
- evidence_id: source-7
  kind: database
  reference: source:uniprot:P00722-json
  locator: https://rest.uniprot.org/uniprotkb/P00722.json
  accessed_at: '2026-12-13T20:01:45.856184Z'
  support: context_only
  summary: Reviewed K12 lacZ, b0344/JW0335, 1024 residues, entry231/sequence2, protein-level
    evidence and reference proteome UP000000625 verified. Native family IPR023933
    and catalytic/subunit/induction annotations inspected. This is a reference example,
    not proof of exact identity to the MG1655-derived Ptet insert or W3110 F3 genomic
    sequence. No native LacZ concentration or selective inheritance assay is supplied
    by the registry; its embedded references are not newly inspected papers.
  snapshot_sha256: 70bc737c158d2516da8ccd532a9b1fb3983d84bfbe786e93a35e10399221dda2
- evidence_id: source-8
  kind: database
  reference: source:uniprot:P02920-json
  locator: https://rest.uniprot.org/uniprotkb/P02920.json
  accessed_at: '2026-12-13T20:01:45.857766Z'
  support: context_only
  summary: Reviewed K12 lacY, 417 residues, entry208/sequence1 and UP000000625 verified.
    Function, proton-coupled transport orientation, membrane location and native GO/InterPro
    annotations reread. IPR000576 includes RafB and is broader than specific LacY,
    so retain a reviewed label. This reference is not the exact historical Venus fusion
    or Ptet insert; reporter and wild-type sequence are distinct.
  snapshot_sha256: a18d6c4b56b681373f1b0ef6246562479fd50c38ebf525dd1ca92ccfd9865c0a
- evidence_id: source-9
  kind: database
  reference: source:interpro:IPR023933-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023933/
  accessed_at: '2026-12-13T20:01:45.858782Z'
  support: context_only
  summary: 'Complete native family entry reread: IPR023933 is Glycoside hydrolase,
    family 2, beta-galactosidase, type family, with HAMAP MF_01687 lacZ signature;
    native P00722 membership independently verified. It can ground a LacZ-family beta-galactosidase
    node, not every beta-galactosidase activity or a universal memory phenotype. Embedded
    bibliography is not freshly inspected primary evidence.'
  snapshot_sha256: 51c62e9178d45824a04d36d502c9d5967309078732024e5627ca193372341c97
- evidence_id: source-10
  kind: database
  reference: source:uniprot:taxonomy-83333-json
  locator: https://rest.uniprot.org/taxonomy/83333.json
  accessed_at: '2026-12-13T20:01:45.859688Z'
  support: context_only
  summary: Complete active K12 strain-level taxon 83333 JSON reread; species parent
    562 and W3110/MG1655 derivative listings verified. This authority is broader than
    engineered F3 W3110 delta-fliC delta-fimA delta-flu or any reporter/plasmid stock;
    taxon membership alone does not demonstrate memory or natural-isolate provenance.
  snapshot_sha256: 83c59ae9694d1874b8a175d7ce7608f77f5688d35adf307a0859dbb20f9e1c17
assessments:
- assessment_id: identity
  area: identity
  topic: History dependence and distinct response endpoints
  outcome: supported
  summary: The unchanged class requires persistence after prior carbon conditions
    and comparison under matched current conditions. Lambert supports growth-memory
    and distinguishes continuing induction after stimulus removal; Cerulus separates
    population lag, induction and cell resumption; Zacharioudakis supports GAL reactivation
    at abstract tier. A single transition, current medium, marker or protein presence
    is insufficient. No universal memory lifetime, benefit or molecular mechanism
    is imposed.
  target_ids:
  - traitmech:000706
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-6
- assessment_id: production-dilution
  area: graph
  topic: Protein production and pool dynamics; edges 0–3
  outcome: supported
  summary: Translation-to-LacZ/LacY output and production-to-pool increase are inferred
    from defined constructs, induction context and reporter dynamics, not direct pulse
    labeling or ribosome-rate assays. LacY-Venus decays near the generation timescale
    during long glucose intervals and persists under shorter cycles, supporting dilution
    as an interpretation. Reporter maturation, continuing induction, earlier-paper
    degradation rates and absent native LacZ quantification limit precision. RO characteristic-regulation
    predicates relate processes to abundance without asserting protein destruction.
  target_ids:
  - traitmech:000706
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-7
  - source-8
- assessment_id: protein-contributions
  area: graph
  topic: Overexpression and growth recovery; edges 4–5
  outcome: supported
  summary: Separate Ptet lacZ and lacY perturbations shorten initial lag plus recovery
    to different extents; lacA is a separate comparator. This supports protein contributions
    and bypass of the initial induction delay, not selective protein inheritance,
    universal necessity or sole sufficiency. MG1655-derived inserts in the F3 growth
    context and separately described Venus experiments are not merged into one exact
    genotype. Growth is chamber-average elongation with manual lag boundaries and
    regression estimates.
  target_ids:
  - traitmech:000706
  evidence_ids:
  - source-2
  - source-3
  - source-7
  - source-8
- assessment_id: memory-phenotype
  area: evidence
  topic: Conditional memory inference and laboratory example; edges 6–7
  outcome: supported
  summary: Figure 2 compares initial and repeated lactose transitions after intervening
    glucose; Figure 3 combines protein overexpression and reporter persistence. Together
    these support conditional retained-protein memory, with direct partition, selective
    degradation and absolute threshold unmeasured. Growth recovery confers the phenotype
    only in the matched history comparison. F3 is an engineered W3110 laboratory example
    at 37 C in modified M9; active K12 taxonomy is broader than the exact stock or
    reporter clone.
  target_ids:
  - traitmech:000706
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-10
- assessment_id: alternatives
  area: completeness
  topic: Other mechanisms and inference limits
  outcome: supported
  summary: Cerulus cross-sugar history and respiratory perturbations oppose an obligatory
    sugar-specific protein explanation. Antimycin A, cox6 loss and HAP4 overexpression
    are distinct interventions; reporter timing is correlation and some analyses select
    resuming microcolonies or omit zero-glucose points. Nonresumption is not death.
    Zacharioudakis induction memory is not a growth-rate measurement. Lambert residual-inducer
    and stringent-response interpretations lack direct allolactose or ppGpp measurements;
    displayed equations and predicted hydrolysis gains were not independently rerun
    or treated as measured competitive fitness.
  target_ids:
  - traitmech:000706
  evidence_ids:
  - source-5
  - source-6
  - source-2
- assessment_id: grounding
  area: grounding
  topic: Family, specific protein, process and abundance semantics
  outcome: supported
  summary: Native IPR023933 grounds a LacZ-family protein; broader LacY/RafB annotations
    do not exactly identify specific LacY. Reviewed K12 P00722 and P02920 retain native
    versions and retrieval dates without exact historical construct equivalence. GO
    translation identifies production, whereas growth dilution is not protein catabolism
    and recovery is not identical to generic cell growth. Locked RO process-to-characteristic
    definitions support abundance change. Family/taxon membership does not demonstrate
    the memory phenotype.
  target_ids:
  - traitmech:000706
  evidence_ids:
  - source-7
  - source-8
  - source-9
  - source-10
- assessment_id: provenance
  area: provenance
  topic: Native objects, limited inspection and reproducible checks
  outcome: supported
  summary: Ten original objects represent three research articles, one correction
    notice and four registry sources, with multiple Lambert representations kept distinct
    from replication. Main Lambert figures/equations and supplementary Methods were
    read; Cerulus was bounded to stated sections and figures; Zacharioudakis remains
    abstract-only. The Lambert notice corrects author-name typesetting. Native bytes,
    conservative rights and pending publication receipts are preserved. Thirteen excerpts,
    guarded mutation, history, regeneration, live reference-protein checks and exact-source
    QC passed. This is author self-review without status promotion.
  target_ids:
  - traitmech:000706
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
findings: []
actions: []
links:
- research/carbon_source_memory-causal-sources-2026-12-13.json
- research/carbon_source_memory-causal-research-2026-12-13.md
- history/records/carbon_source_memory/2026-12-13T200838Z-codex-7e2045.yaml
limitations:
- Seven nodes and eight edges represent one conditional bacterial growth-memory branch.
  Production, dilution, residual abundance and growth recovery are distinct. Protein
  overexpression supports contributions to recovery; retained-protein memory is a
  composite inference from history comparisons, bypass perturbations and reporter
  dynamics, not a selective inheritance or degradation experiment.
- Lambert main XML, all ten PDF pages, six main figures, Table 1 and displayed equations
  were inspected. All six Text S1 pages were read. Separate supplementary figure/movie
  assets, raw data and independent model reruns were not assessed. A finite twelve-hour
  glucose point is not an infinite-time control, and reporter baseline does not prove
  zero native protein.
- F3 is engineered W3110 delta-fliC delta-fimA delta-flu with constitutive GFP marker.
  Ptet lacZ/lacY/lacA inserts are MG1655-derived; the functional LacY-Venus reporter
  is separately described. These materials are not unified into one exact genotype
  or modern accession. Cultures use 37 C modified M9 and 0.4% carbon sources with
  preconditioning. Chamber exchange is finite, and growth averages five chambers in
  one field rather than five independent cultures. Manual lag boundaries and regression
  uncertainty differ from a direct single-cell growth distribution.
- LacZ and LacY overexpression shorten initial recovery to different extents; the
  lacA comparator does not exclude all LacA roles in every context. LacY-Venus decay
  near the generation timescale supports growth dilution. Low degradation rates partly
  derive from earlier papers not freshly inspected; native LacZ abundance, mother-to-daughter
  partition and a universal molecule-count threshold are not directly measured.
- Continued induction after lactose removal is response memory and may contribute
  to the retained pool. The reporter phase delay includes production and maturation.
  IPTG/ONPF comparisons implicate residual induction kinetics without directly measuring
  allolactose, LacI occupancy or mRNA turnover. ppGpp barriers are a model interpretation,
  not direct measurements. Figure 6c solid/dashed legend resolves an apparent prose
  ambiguity; predicted extra hydrolysis is not measured competitive fitness. Table
  1 unit text is preserved without silent correction.
- Cerulus supports alternatives to obligatory sugar-specific protein perdurance. Main
  Figures 1, 2 and 6, selected Results, Discussion and culture/lag/imaging/oxygen/heterokaryon
  Methods were inspected. Figure 6A excludes zero-glucose steady-state points; Figure
  6D includes only resuming microcolonies. Respiratory-reporter timing is correlation;
  antimycin A, cox6 loss and HAP4 overexpression are separate interventions in stated
  backgrounds. Attenuated history dependence is not exact zero at every point. ATP
  and other downstream explanations remain hypotheses.
- Cerulus population lag and single-cell growth resumption differ; nonresumption within
  twenty-four hours is not death. Engineered AN63 is not a natural isolate, and primary
  origins of separately named natural strains were not traced. Native Methods specify
  150 microlitre precultures despite erroneous text extraction. Other main figures,
  the complete genome-wide screen, supplemental curves and raw data were not comprehensively
  rechecked. Earlier supplementary-figure inspections remain historical.
- Zacharioudakis was inspected as a complete source-qualified MED author abstract
  only. Faster GAL reactivation in progeny is an induction endpoint, not a measured
  growth benefit. Gal1/Gal3 and heterokaryon interpretations retain this tier; exact
  strains, figures and full methods were not inspected. A linked Comment in is not
  a correction or independent replication. The Lambert correction concerns second-author
  spelling and typesetting; no exhaustive new correction/retraction search is claimed.
- P00722 entry231/sequence2 and P02920 entry208/sequence1 are reviewed K12 references
  in UP000000625, not exact historical inserts or reporter sequences. IPR023933 is
  a LacZ-family entry; IPR000576 is broader than specific LacY. Translation is exact
  GO identity, whereas growth dilution is not protein catabolism and a recovery endpoint
  is not identical to generic cell growth. RO:0019001/0019002 appropriately relate
  processes to abundance characteristics. No exhaustive absence of more specific ontology
  terms is claimed.
- 'Ten selected objects comprise six publication representations and four registry
  sources: three research articles and one correction notice, with Lambert XML/PDF/supplement
  not independent replication. Two research articles have inspected main text; Zacharioudakis
  remains abstract-only. All ten original objects and actual library receipts are
  verified; publication pending is not shared. XML timeouts, challenged pages and
  a kind-mismatched catalog result are acquisition limitations, not proof of remote
  absence. Rights are preserved conservatively, including unknown supplementary-file
  rights and unverified Cerulus license version.'
- Thirteen excerpt occurrences are verified, with at most twenty-five quoted words
  from each publication in the record. This is author self-review with guarded mutation
  and append-only history, not independent scientific sign-off. Definition/source,
  phenotype hierarchy, prior history and PROPOSED status remain unchanged. Natural-isolate
  provenance, other mechanisms, complete biochemical/energy accounting and the wider
  corpus goal remain unresolved.
tags:
- microbiology
- carbon-source-memory
- protein-persistence
- primary-evidence
```
