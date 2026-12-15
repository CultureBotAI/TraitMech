# Exocytosis: yeast Sec3 and SNARE assembly, fusion and cargo release

- Review: 20261215T203959Z-exocytosis-sec3-snare
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-15T11:36:10Z
- Finished UTC: 2026-12-15T20:39:59Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a representative yeast secretion route while separating initial SNARE assembly, membrane merger and completed extracellular cargo release.

## Scope And Provenance

Whole record, six nodes and five edges, one qualified Sso2 reference, one laboratory phenotype example, all three root excerpts, discussions, history and affected products.

Selection: One complete microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 44dc07d9d42f4ff4436ee65fe76af0ac3d4b9505.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000637 | data/traits/physiology/exocytosis.yaml | maintained | exocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000637 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000637 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000637 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000637 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000637 | Seventeen native captures, exact local library receipts and eleven bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000637 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000637 | One sequence-qualified reviewed Sso2 reference passed the live audit with explicit historical construct limits. |
| Bounded live abstract comparison | passed | True | traitmech:000637 | Actual abstract-only verdicts: {'VERIFIED': 4, 'NOT_IN_ABSTRACT': 7}. All eleven excerpts independently match retained native representations. |

## Scientific And Domain Assessments

### Microbial secretion phenotype and fusion-only counterexample

identity: supported. Targets: traitmech:000637.

The unchanged definition requires release from an intracellular compartment through a membrane-fusion pore. Satir and Lew primary abstracts retain regulated-ciliate and constitutive-yeast scope. Klauke tnd1 supplies fusion without discharge, not a positive phenotype example. Current native excerpts are reverified without expanding historical full-paper inspection. GO:0006906 identifies membrane merger; inspected GO:0099500 already incorporates release and was not used to collapse the two graph steps.

### Sec3 and Sso2 contributions; nodes 0–2, edges 0–1

graph: supported. Targets: traitmech:000637.

Yue initial-association assays support Sec3 promotion of Sso2-Sec9 assembly and Sso2 participation as its syntaxin component. Sec9 displaces Sec3 in the tested reaction. Separate constructs, preincubation order and free-Sso1/bound-Sso2 comparisons prevent a stable ternary-complex or time-resolved same-protein opening claim. No direct late v-SNARE activation or isolated Sec3 sufficiency is asserted.

### Assembly upstream of membrane merger; node 3, edge 2

graph: supported. Targets: traitmech:000637.

Preassembly comparisons, HL2 bypass and inhibitory Snc2 cytoplasmic domain support an early-assembly contribution to subsequent SNARE fusion. NBD lipid mixing is complemented by SRB content-mixing and leakage controls. The edge to cellular fusion is an explicit synthesis across experiments, not a tracked cellular trajectory. Liposomes are not plasma membranes; source concentration and construct-bound discrepancies remain unresolved, and in-vitro bypass is not a cellular rescue.

### Fusion contribution and phenotype realization; nodes 4–5, edges 3–4

graph: supported. Targets: traitmech:000637.

Separate cellular Sec3-interface and Sso2-NPY perturbations alter Bgl2 or invertase secretion. External cell-wall-retained cargo counts as release beyond the plasma membrane. Combined with reconstitution, this supports a qualified fusion contribution while the retained ciliate counterexample rejects fusion sufficiency. Cargo release through this route realizes the phenotype, without implying total emptying, complete loss in mutants, free-medium dispersion or universal calcium dependence.

### NPY perturbation, assay separation and strain confounding

evidence: supported. Targets: traitmech:000637.

Peer main figures, native text, author response and both complete strain tables support separate binding and secretion effects. M5/M7 include flanking E8; two motif structures do not show simultaneous occupancy of one pocket. The M7 cellular lineage differs in mating type and construction from WT/M5/M6, so exclusive Sec3 mediation and otherwise-identical background are not established. M7 liposome fusion, reverse Sec3-pocket mutants and interpretable WT/M7 localization were not performed. ITC uncertainty, temperature, replicate, normalization and strain-label discrepancies remain explicit. Raw OOXML symbols plus rendered tables correct the initial alpha-extraction defect; supplemental figure pixels remain unread.

### Syntaxin-family identity and the sequence-qualified Sso2 example

grounding: supported. Targets: traitmech:000637.

Native InterPro IPR045242 is a whole syntaxin-family term, with the graph restricted to its Sso2 representative. All 295 displayed residues in the Yue supplement match reviewed P39926, entry 198/sequence 2, including current E222. This supports a sequence reference, not every stock genotype or construct. Full proteins, cytosolic constructs and ordered crystal subsets remain distinct. Sec3 P33332 interface compatibility and partial-domain mappings do not justify an exact whole-protein family or authenticated experimental example; its specific role stays reviewed label-only.

### Qualified laboratory phenotype example

evidence: supported. Targets: traitmech:000637.

The Yue SEC3-positive replacement control in a sec3-deletion laboratory background has external secretion readouts and source-supported strain/plasmid context. Active NCBI species identity is separately verified. The record does not call this a natural isolate, authenticate it as S288c or equate the protein reference with its complete genotype. Expression hosts and the fusion-only Paramecium mutant are excluded as positive exemplars.

### Native originals, bounded review and guarded mutation

provenance: supported. Targets: traitmech:000637.

Seventeen native captures cover five primary publications plus discovery and registry context; sixteen were newly acquired and one taxonomy object was reused. Eleven exact excerpts include three reverified root items. Actual source-record publication states {'pending': 17}, live-check outcomes and precise figure/table reading boundaries are retained. Failed downloads are not articles. Two private command-sequencing deviations are documented, with no maintained mutation at those stages. A fresh candidate check precedes the final update through the guarded writer, per-record and append-only history, maintained regeneration and exact-source QC. Two unsuccessful imports of the first source remain preserved; an explicit filesystem-scope retry supplies its actual receipt. Source hashes and metadata are unchanged. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/ncomms14236; https://doi.org/10.1038/ncomms14236 | supports | Native identifiers and permissions, both scientific Abstract representations, complete Introduction, all Results and Discussion, all17Methods subsections, all8main figure captions, Data availability and author-contribution statements read. Original PDF/figure pixels, supplementary figures/tables, raw data and independent PDB/UniProt authority records remain uninspected. |
| source-2 | doi:10.1038/ncomms14236; https://doi.org/10.1038/ncomms14236 | supports | Original12-page PDF rendered and hash preserved; all8main figures and captions on pp3-10 visually inspected; extracted caption/source identity compared with the previously assessed complete main JATS text. Other PDF pages were not separately visually audited. |
| source-3 | source:nature:10.1038/ncomms14236:supplementary-information:pdf; https://static-content.springer.com/esm/art%3A10.1038%2Fncomms14236/MediaObjects/41467_2017_BFncomms14236_MOESM1309_ESM.pdf | supports | Complete14-page original attachment: all11supplementary figures, all captions, crystallographic table,28plasmid rows and7strain rows visually read; selected main/SI procedure and construct discrepancies retained. |
| source-4 | source:nature:10.1038/ncomms14236:landing:html; https://www.nature.com/articles/ncomms14236 | context_only | Exact article title/DOI context, supplementary-information attachment href and article license inspected. This HTML is source-link provenance; no claim that all page text or unrelated linked pages were reviewed. |
| source-5 | source:uniprot:saccharomyces-sec3-query:json; https://rest.uniprot.org/uniprotkb/search | context_only | Complete returned entry identity, organism/strain, sequence, gene/locus, entry and sequence versions, native features/comments, citation list and domain/proteome/PDB mappings; seven primary interface positions checked against the actual sequence. Original study main text and all8main figures independently assessed; SI tables not yet inspected. |
| source-6 | source:uniprot:saccharomyces-sso2-query:json; https://rest.uniprot.org/uniprotkb/search | context_only | Complete returned entry identity, sequence, features/comments and citation metadata; relevant ontology/proteome/PDB mappings; all295residues visually transcribed from primary2017SI Figure5 and compared exactly. |
| source-7 | pmid:4629881; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | supports | Native article title, PMID/DOI identity, first-author identity, publication types and complete scientific Abstract read; exact maintained excerpt verified case-sensitively after whitespace normalization. No full-paper reacquisition or fresh figure/strain authentication. |
| source-8 | pmid:1744905; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | supports | Native article title, PMID/DOI identity, first-author identity, publication types and complete scientific Abstract read; exact maintained excerpt verified case-sensitively after whitespace normalization. No full-paper reacquisition or fresh figure/strain authentication. |
| source-9 | pmid:9681197; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | supports | Native article title, PMID/DOI identity, first-author identity, publication types and complete scientific Abstract read; exact maintained excerpt verified case-sensitively after whitespace normalization. No full-paper reacquisition or fresh figure/strain authentication. |
| source-10 | doi:10.7554/elife.82041; https://doi.org/10.7554/elife.82041 | supports | Complete native scientific main text and captions, Table1, Methods, supplement metadata and peer-review/author-response subarticles. No new pixel, raw-data or supplemental strain-table inspection yet. |
| source-11 | doi:10.7554/elife.82041; https://doi.org/10.7554/elife.82041 | supports | All9main figures, article identity and continuation captions; native complete main text previously assessed; supplement figures are caption-only. |
| source-12 | source:elife:82041-supp1-v2; https://cdn.elifesciences.org/articles/82041/elife-82041-supp1-v2.docx | supports | Complete native OOXML table and one rendered page; symbol omission in reading derivative corrected by raw w:sym inspection and rendered alpha glyphs; original bytes unchanged. |
| source-13 | source:elife:82041-supp2-v2; https://cdn.elifesciences.org/articles/82041/elife-82041-supp2-v2.docx | supports | Complete native OOXML table and one rendered page; symbol omission in reading derivative corrected by raw w:sym inspection and rendered alpha glyphs; original bytes unchanged. |
| source-14 | source:interpro:IPR045242:json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR045242/ | context_only | Complete native identity, type/aspect, definition and available hierarchy/cross-reference metadata; process and phenotype scope assessed explicitly. |
| source-15 | source:quickgo:GO0099500:json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0099500 | context_only | Complete native identity, type/aspect, definition and available hierarchy/cross-reference metadata; process and phenotype scope assessed explicitly. |
| source-16 | source:quickgo:GO0006906:json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0006906 | context_only | Complete native identity, type/aspect, definition and available hierarchy/cross-reference metadata; process and phenotype scope assessed explicitly. |
| source-17 | source:uniprot:taxonomy-4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Complete native JSON read: species identity, active flag, lineage, alternate names, strain list and statistics. No phenotype or stock authentication is inferred from name membership. |

## Limits And Additional Notes

- The graph represents a yeast route, not a universal microbial secretion mechanism. Fusion and cargo release remain separate steps. The retained Paramecium tnd1 evidence describes fusion without discharge and cannot be a positive example of completed exocytosis. No universal calcium requirement, full vesicle emptying, free-medium dispersion or permanent collapse is asserted.
- Yue 2017 compares initial Sso2-Sec9 assembly, subsequent SNARE reactions, liposome lipid/content mixing and cellular secretion in distinct experiments. Sec9 displaces Sec3 in the tested reaction. The graph does not assert a stable three-component complex, direct Sec3 activation of the later vesicle SNARE, a tracked single-vesicle cellular pathway or purified Sec3 sufficiency. Free Sso1 versus bound Sso2 structures are a paralog comparison, not time-resolved opening of the same molecule. The HL2 bypass is an in-vitro result, not a cellular rescue.
- All eight Yue main figures and all fourteen supplement pages, including eleven figures and three tables, were inspected. SRB content mixing includes a leakage control but no claim of zero leakage under every condition. Main and supplement concentrations differ. Sec3 constructs, ordered structure regions and full proteins have different bounds. Reported Exo70, Pep12 and Sec3 truncation boundaries, construct labels, GFP/plasmid assignments, residue labels, PDB spelling and temperature descriptions retain source inconsistencies. Negative localization/binding comparisons are not formal equivalence tests.
- The canonical example is a qualified laboratory SEC3-positive replacement control in a sec3-deletion background. Original strain/plasmid tables and secretion readouts support this context; they do not identify an authenticated natural isolate or an exact S288c stock. External Bgl2 can remain trapped in the cell wall. Bacterial expression and reticulocyte translation hosts are not phenotype taxa.
- Current reviewed P39926 is SSO2/YMR183C in S288c, 295 residues, entry 198 and sequence 2 in UP000002311. Every residue was transcribed from Yue supplementary Figure 5 and matches the current reference, including E222 rather than the older sequence conflict. This authenticates a sequence reference, not every historical experimental stock or plasmid. IPR045242 is the whole syntaxin family; the graph specifies its yeast representative without generalizing all syntaxins. Sec3 P33332 has compatible interface residues and partial-domain mappings but lacks an accepted exact experimental example or independently resolved whole-protein family in this assessment.
- All nine Peer 2022 main figures, the complete native main text, decision/author response and both native supplementary tables were inspected. Supplementary figure pixels and raw gel archives were not assessed, and PDB cross-references were not independently acquired structures. M5/M7 change flanking E8 as well as NPY residues. Two NPY motifs occupy the same pocket in separate structural copies; this does not show simultaneous occupancy of one pocket or quantify cooperativity. Printed ITC uncertainties and different peptide concentrations prevent exact comparative affinity claims.
- Peer cellular mutants lack SSO1. The M7 strain is produced by a different crossing route and its table gives MAT alpha, whereas WT/M5/M6 are MAT a; otherwise-identical backgrounds and exclusive Sec3 mediation are not established. Co-IP stocks are HY3447/HY3448 in the table but NY3447/NY3448 in the caption, with other table typos retained. Raw OOXML Symbol-font characters and rendered tables recovered alpha symbols omitted by the initial text extractor. The bacterial table lists expression stocks/plasmids without host genotypes.
- Peer Bgl2, invertase, EM and GFP-Snc1 recycling are distinct assays, temperatures and sampling units. M6 is not uniformly silent, mutant secretion is not completely abolished, and polarized Sec3 is not established as quantitatively equivalent. The malformed significance expression, inconsistent replicate descriptions and invertase normalization wording are not converted into numerical graph parameters. The authors did not perform an M7 liposome-fusion assay, reverse Sec3-pocket mutants or an interpretable WT/M7 Sso2-localization comparison. Fishing-hook recruitment and NPY opening models remain hypotheses.
- GO:0006906 identifies membrane fusion without building extracellular release into the node definition. GO:0099500 was inspected but rejected for that purpose because its definition already includes release. Generic SNARE binding, tethering, the completed complex and exocytosis are not exact replacements for the other specific steps. Registry identities supply context, not primary causal evidence.
- All three unchanged root excerpts were freshly checked in native PubMed XML, with enclosing PMID/DOI identity and actual authors Satir, Lew and Klauke. Two private staging names are misleading and are not publication attribution. Satir and Lew remain abstract-level in the current assessment; Klauke detailed historical page/figure reading remains explicitly historical. The current abstract refresh does not expand those full-paper reading boundaries.
- Seventeen selected native captures comprise sixteen new acquisitions and one reused registered species object. Eleven exact excerpts include three reverified root items and eight new occurrences. Native originals, source hashes and actual receipts are retained privately; public provenance contains short excerpts and assessments. The article PDF, source XML, supplement and discovery page have separate representation scopes. Failed HTML/empty responses are excluded. The 2022 CDN PDF URL was a constructed candidate subsequently validated by native title/authors/DOI, not an observed href. Reused taxonomy preserves its original retrieval date and does not validate phenotype or stock genotype.
- Live UniProt and abstract checks are separate bounded adjuncts. An abstract mismatch for a full-text quotation is inconclusive. Actual receipts distinguish shared records from durable pending publication; failed gets do not establish absence. Historical CBORG budget failures and bounded notice searches do not establish a current service outage, exhaustive correction clearance or independent sign-off. Two private sequencing deviations are retained: one inspection dry run was skipped by a failed chained search, and an initial candidate apply began before its dry run had terminated. Neither stage changed maintained records. The final guarded curation uses a fresh candidate check and separately completed preflight stages. No paid provider, independent agent or human scientific sign-off was used.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T203959Z-exocytosis-sec3-snare
kind: record
repository: culturebotai/TraitMech
title: 'Exocytosis: yeast Sec3 and SNARE assembly, fusion and cargo release'
started_at: '2026-12-15T11:36:10Z'
finished_at: '2026-12-15T20:39:59Z'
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
summary: Assess a representative yeast secretion route while separating initial SNARE
  assembly, membrane merger and completed extracellular cargo release.
source:
  git_revision: 44dc07d9d42f4ff4436ee65fe76af0ac3d4b9505
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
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
  - path: app/dashboard/priority.html
    sha256: bf6c16eadde195d35cfbbb51f8efda261c9fa898ccdd67427464f11ab5478183
    role: context
  - path: app/dashboard/priority.json
    sha256: 5aa5fda3775ea7e474000fdabb0254916d6902a099080a7b3482d87104dbcbd4
    role: context
  - path: app/discussions/data.js
    sha256: 1f0a46e561eadbd3974708a1cfa411dbd1b667157cbf05cea533c9ffef9b7228
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
    role: target
  - path: data/traits/physiology/trichocyst_discharge.yaml
    sha256: 28fa02e24da45affcf679d8e538978a2aec2c7cc02d31e8ac07bd551e85735ad
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/records/exocytosis/2026-12-15T195729Z-codex-e05332.yaml
    sha256: 1c106f71de11f23b656a33e67e31d501eac0f62a92f5cba2e38110aca7eb29ce
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 011edca631b224dd930f9649f380d59b0e2b71b1029c4cb43e0d4d14b18abbb7
    role: context
  - path: pages/category/physiology.html
    sha256: 6ef2209c3b85130d9c292bae62842a659bc517c4f991210eab6600004d7b254b
    role: context
  - path: pages/data/traits.json
    sha256: 36014d73200ac180838519f0136c53d256f249d6ef2bcc24e161592cfba6478a
    role: context
  - path: pages/traits/physiology/exocytosis.html
    sha256: 3e7367df57776dd3d023524935f4feb4c180c4857bedbcefd2b0dc4fdfc4b8d9
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 0d6761862130b8563e1c8626afebd7804af1ca281a54531e4fcf8ab524eb536a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 47a176496200dcc463e947f11659045101b6ffcc19c16c263edce4aa8355e3b2
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 6620bd24b54d03adf72e5ac970c1f4d67f35bbdb116258c219751d4d5db76cc7
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: d4981c86403f63c6ca7f194edcaf0987a9650cbfba30677ba8ec914c4e048469
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 38d38a08da02ca218ca6818c8f2ba00737a5d3ffd28cf9ab87df77be291464b3
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: ab07cc201b703a258ae400a4857719c413d6d0076e22bacec8afbeabf4181ed7
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
    role: context
  - path: research/er_phagy-causal-sources-2026-12-14.json
    sha256: 1a9a5d81b13f0ca0babebc6dc7732dd3e5fba72173e6f184ac5c837074f52776
    role: context
  - path: research/exocytosis-causal-research-2026-12-15.md
    sha256: 319ab675aa9c07cd0831b7bbacac12d6896aabfd33bc3d938bf53083bd4de6fb
    role: context
  - path: research/exocytosis-causal-sources-2026-12-15.json
    sha256: 0ce1f821c34c1fd88c652cfb528ef282e2afd06f70962263791e617d5161341e
    role: context
  - path: research/extracellular_membrane_vesicle_production-causal-sources-2026-12-13.json
    sha256: cae703f5fc60716c52b7dfdf97944f1a2e463ea382d2306611ac8783138aeebb
    role: context
  - path: research/macropinocytosis-causal-sources-2026-12-14.json
    sha256: 2373f4518ae9392876e1ff2eb8dd186283de2c6471176871cd1b9aaf2cacce64
    role: context
  - path: research/periplasmic_bacterial_predation-causal-sources-2026-12-14.json
    sha256: d848dbf291413795036cf1fc361bcaf10bf36d985fbeeb7df8a136f75df1743b
    role: context
  - path: research/pinocytosis-causal-sources-2026-12-14.json
    sha256: 7e73564174919e21a9da1c57b03a44e9b1e5760cdddc63e257c4a08f4d5b8669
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
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000637
  path: data/traits/physiology/exocytosis.yaml
  label: exocytosis
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, six nodes and five edges, one qualified Sso2 reference,
    one laboratory phenotype example, all three root excerpts, discussions, history
    and affected products.
  selection: One complete microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000637
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Peer supplemental figure pixels and raw gel archives were not assessed.
      Satir and Lew are native abstracts in the current assessment; detailed Klauke
      PDF reading remains historical. PDB cross-references are not independently acquired
      structures.
  - target: Unestablished biological scope
    reason: No universal microbial or calcium mechanism, fusion sufficiency, exact
      identity of every experimental stock, exclusive Sec3 mediation, measured mutant
      liposome defect or directly tracked single-vesicle pathway is asserted.
  - target: Independent review and exhaustive surveillance
    reason: Author self-review; retained historical CBORG budget failures and bounded
      notice searches do not establish independent sign-off or exhaustive correction/retraction
      clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000637
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000637
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000637
  command: uv run --offline python .temp/causal-20261210/inspect_exocy_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000637
  command: uv run --offline python .temp/causal-20261210/verify_exocy_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Seventeen native captures, exact local library receipts and eleven bounded
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000637
  command: uv run --offline python .temp/causal-20261210/verify_exocy_sources_v3.py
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
  - traitmech:000637
  command: uv run --offline python .temp/causal-20261210/check_exocy_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One sequence-qualified reviewed Sso2 reference passed the live audit with
    explicit historical construct limits.
  target_ids:
  - traitmech:000637
  command: uv run --offline python .temp/causal-20261210/run_exocy_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: Bounded live abstract comparison
  status: passed
  required: true
  summary: 'Actual abstract-only verdicts: {''VERIFIED'': 4, ''NOT_IN_ABSTRACT'':
    7}. All eleven excerpts independently match retained native representations.'
  target_ids:
  - traitmech:000637
  command: just verify-snippets --record .temp/causal-20261210/exocy-record-draft.yaml
    --out .temp/causal-20261210/exocy-live-snippets.tsv --delay 3
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/ncomms14236
  locator: https://doi.org/10.1038/ncomms14236
  accessed_at: '2026-12-15T19:56:00.986793Z'
  support: supports
  summary: Native identifiers and permissions, both scientific Abstract representations,
    complete Introduction, all Results and Discussion, all17Methods subsections, all8main
    figure captions, Data availability and author-contribution statements read. Original
    PDF/figure pixels, supplementary figures/tables, raw data and independent PDB/UniProt
    authority records remain uninspected.
  snapshot_sha256: 7aa49c089d2b9f0651c9f052de5a7bf43449d117af9a9042d5b0d1642ed82a7c
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/ncomms14236
  locator: https://doi.org/10.1038/ncomms14236
  accessed_at: '2026-12-15T19:56:01.014519Z'
  support: supports
  summary: Original12-page PDF rendered and hash preserved; all8main figures and captions
    on pp3-10 visually inspected; extracted caption/source identity compared with
    the previously assessed complete main JATS text. Other PDF pages were not separately
    visually audited.
  snapshot_sha256: f6d35e9bd45b67297cc88271eae67d9d6e6991973f3fc1b8e06c1cd185d8f64c
- evidence_id: source-3
  kind: primary_source
  reference: source:nature:10.1038/ncomms14236:supplementary-information:pdf
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fncomms14236/MediaObjects/41467_2017_BFncomms14236_MOESM1309_ESM.pdf
  accessed_at: '2026-12-15T19:56:01.042795Z'
  support: supports
  summary: 'Complete14-page original attachment: all11supplementary figures, all captions,
    crystallographic table,28plasmid rows and7strain rows visually read; selected
    main/SI procedure and construct discrepancies retained.'
  snapshot_sha256: 3bb4350b88112aa0515e4279dfcd3587bd222b2babd8e55172e1e788ee82e018
- evidence_id: source-4
  kind: database
  reference: source:nature:10.1038/ncomms14236:landing:html
  locator: https://www.nature.com/articles/ncomms14236
  accessed_at: '2026-12-15T19:56:01.053462Z'
  support: context_only
  summary: Exact article title/DOI context, supplementary-information attachment href
    and article license inspected. This HTML is source-link provenance; no claim that
    all page text or unrelated linked pages were reviewed.
  snapshot_sha256: e6de58e39e07884cdbc4369a3587d60043d44702114ba32a6c6764dc5e2bba3f
- evidence_id: source-5
  kind: database
  reference: source:uniprot:saccharomyces-sec3-query:json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-15T19:56:01.055213Z'
  support: context_only
  summary: Complete returned entry identity, organism/strain, sequence, gene/locus,
    entry and sequence versions, native features/comments, citation list and domain/proteome/PDB
    mappings; seven primary interface positions checked against the actual sequence.
    Original study main text and all8main figures independently assessed; SI tables
    not yet inspected.
  snapshot_sha256: 5bf420535f9cc0a4ddebcb715fd15d9ae6dcb44f9dc91f71fd7fefe89cbb62f6
- evidence_id: source-6
  kind: database
  reference: source:uniprot:saccharomyces-sso2-query:json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-15T19:56:01.056808Z'
  support: context_only
  summary: Complete returned entry identity, sequence, features/comments and citation
    metadata; relevant ontology/proteome/PDB mappings; all295residues visually transcribed
    from primary2017SI Figure5 and compared exactly.
  snapshot_sha256: c5d0469f65fdba4e825bb365ee69502561caf003bec08315f1fd2a40c29c691c
- evidence_id: source-7
  kind: primary_source
  reference: pmid:4629881
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-15T19:56:01.059947Z'
  support: supports
  summary: Native article title, PMID/DOI identity, first-author identity, publication
    types and complete scientific Abstract read; exact maintained excerpt verified
    case-sensitively after whitespace normalization. No full-paper reacquisition or
    fresh figure/strain authentication.
  snapshot_sha256: ad1e5b7644e6097406813fe8790dd5aa37c6b9dd4b437a66f5babc29a9a75809
- evidence_id: source-8
  kind: primary_source
  reference: pmid:1744905
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-15T19:56:01.061345Z'
  support: supports
  summary: Native article title, PMID/DOI identity, first-author identity, publication
    types and complete scientific Abstract read; exact maintained excerpt verified
    case-sensitively after whitespace normalization. No full-paper reacquisition or
    fresh figure/strain authentication.
  snapshot_sha256: 0fa0f5a2021832966287d56b07f4d446d00dabf1567aa76e91469947496e4678
- evidence_id: source-9
  kind: primary_source
  reference: pmid:9681197
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-15T19:56:01.062732Z'
  support: supports
  summary: Native article title, PMID/DOI identity, first-author identity, publication
    types and complete scientific Abstract read; exact maintained excerpt verified
    case-sensitively after whitespace normalization. No full-paper reacquisition or
    fresh figure/strain authentication.
  snapshot_sha256: fa77d2729c1fce0b05dbb40dfa349d32b8c1f5df66a473efeba06137879ebc1a
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.7554/elife.82041
  locator: https://doi.org/10.7554/elife.82041
  accessed_at: '2026-12-15T19:56:01.067491Z'
  support: supports
  summary: Complete native scientific main text and captions, Table1, Methods, supplement
    metadata and peer-review/author-response subarticles. No new pixel, raw-data or
    supplemental strain-table inspection yet.
  snapshot_sha256: a56f5dca315c013719aa96eafda9d1a21d24c5588e3ec4499d863746f80766e5
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.7554/elife.82041
  locator: https://doi.org/10.7554/elife.82041
  accessed_at: '2026-12-15T19:56:01.187995Z'
  support: supports
  summary: All9main figures, article identity and continuation captions; native complete
    main text previously assessed; supplement figures are caption-only.
  snapshot_sha256: b9edffb1ff10b45f2b628a3887fc1a58d115690e976e6499ca9f25f889c22ba0
- evidence_id: source-12
  kind: primary_source
  reference: source:elife:82041-supp1-v2
  locator: https://cdn.elifesciences.org/articles/82041/elife-82041-supp1-v2.docx
  accessed_at: '2026-12-15T19:56:01.189720Z'
  support: supports
  summary: Complete native OOXML table and one rendered page; symbol omission in reading
    derivative corrected by raw w:sym inspection and rendered alpha glyphs; original
    bytes unchanged.
  snapshot_sha256: 466a603999126a94154a1629c023885f679477ca0e05811323338f8cf6abaa20
- evidence_id: source-13
  kind: primary_source
  reference: source:elife:82041-supp2-v2
  locator: https://cdn.elifesciences.org/articles/82041/elife-82041-supp2-v2.docx
  accessed_at: '2026-12-15T19:56:01.191586Z'
  support: supports
  summary: Complete native OOXML table and one rendered page; symbol omission in reading
    derivative corrected by raw w:sym inspection and rendered alpha glyphs; original
    bytes unchanged.
  snapshot_sha256: 966001de00bf73e5265785fa6d4ad7e855074de9dd425e9e08c739dca20967cc
- evidence_id: source-14
  kind: database
  reference: source:interpro:IPR045242:json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR045242/
  accessed_at: '2026-12-15T19:56:01.193145Z'
  support: context_only
  summary: Complete native identity, type/aspect, definition and available hierarchy/cross-reference
    metadata; process and phenotype scope assessed explicitly.
  snapshot_sha256: 8ba491563be1bf17e379f639ac9452b6d4e42a6aac5433c8194b3afce6ce3ce3
- evidence_id: source-15
  kind: database
  reference: source:quickgo:GO0099500:json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0099500
  accessed_at: '2026-12-15T19:56:01.195615Z'
  support: context_only
  summary: Complete native identity, type/aspect, definition and available hierarchy/cross-reference
    metadata; process and phenotype scope assessed explicitly.
  snapshot_sha256: aa8e2604964fa819118711dae76a6f48c25bb580d2c623f84bdaf5e64f9d70a5
- evidence_id: source-16
  kind: database
  reference: source:quickgo:GO0006906:json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0006906
  accessed_at: '2026-12-15T19:56:01.256182Z'
  support: context_only
  summary: Complete native identity, type/aspect, definition and available hierarchy/cross-reference
    metadata; process and phenotype scope assessed explicitly.
  snapshot_sha256: 7127d848ab8efe3af2659aa58dc449865f0d5ee151b77f6c36f37e79c5c5100b
- evidence_id: source-17
  kind: database
  reference: source:uniprot:taxonomy-4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-15T19:56:01.257926Z'
  support: context_only
  summary: 'Complete native JSON read: species identity, active flag, lineage, alternate
    names, strain list and statistics. No phenotype or stock authentication is inferred
    from name membership.'
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
assessments:
- assessment_id: identity
  area: identity
  topic: Microbial secretion phenotype and fusion-only counterexample
  outcome: supported
  summary: The unchanged definition requires release from an intracellular compartment
    through a membrane-fusion pore. Satir and Lew primary abstracts retain regulated-ciliate
    and constitutive-yeast scope. Klauke tnd1 supplies fusion without discharge, not
    a positive phenotype example. Current native excerpts are reverified without expanding
    historical full-paper inspection. GO:0006906 identifies membrane merger; inspected
    GO:0099500 already incorporates release and was not used to collapse the two graph
    steps.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - source-7
  - source-8
  - source-9
  - source-16
  - source-15
- assessment_id: early-assembly
  area: graph
  topic: Sec3 and Sso2 contributions; nodes 0–2, edges 0–1
  outcome: supported
  summary: Yue initial-association assays support Sec3 promotion of Sso2-Sec9 assembly
    and Sso2 participation as its syntaxin component. Sec9 displaces Sec3 in the tested
    reaction. Separate constructs, preincubation order and free-Sso1/bound-Sso2 comparisons
    prevent a stable ternary-complex or time-resolved same-protein opening claim.
    No direct late v-SNARE activation or isolated Sec3 sufficiency is asserted.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: fusion
  area: graph
  topic: Assembly upstream of membrane merger; node 3, edge 2
  outcome: supported
  summary: Preassembly comparisons, HL2 bypass and inhibitory Snc2 cytoplasmic domain
    support an early-assembly contribution to subsequent SNARE fusion. NBD lipid mixing
    is complemented by SRB content-mixing and leakage controls. The edge to cellular
    fusion is an explicit synthesis across experiments, not a tracked cellular trajectory.
    Liposomes are not plasma membranes; source concentration and construct-bound discrepancies
    remain unresolved, and in-vitro bypass is not a cellular rescue.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: release
  area: graph
  topic: Fusion contribution and phenotype realization; nodes 4–5, edges 3–4
  outcome: supported
  summary: Separate cellular Sec3-interface and Sso2-NPY perturbations alter Bgl2
    or invertase secretion. External cell-wall-retained cargo counts as release beyond
    the plasma membrane. Combined with reconstitution, this supports a qualified fusion
    contribution while the retained ciliate counterexample rejects fusion sufficiency.
    Cargo release through this route realizes the phenotype, without implying total
    emptying, complete loss in mutants, free-medium dispersion or universal calcium
    dependence.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-10
  - source-11
  - source-9
- assessment_id: followup-limits
  area: evidence
  topic: NPY perturbation, assay separation and strain confounding
  outcome: supported
  summary: Peer main figures, native text, author response and both complete strain
    tables support separate binding and secretion effects. M5/M7 include flanking
    E8; two motif structures do not show simultaneous occupancy of one pocket. The
    M7 cellular lineage differs in mating type and construction from WT/M5/M6, so
    exclusive Sec3 mediation and otherwise-identical background are not established.
    M7 liposome fusion, reverse Sec3-pocket mutants and interpretable WT/M7 localization
    were not performed. ITC uncertainty, temperature, replicate, normalization and
    strain-label discrepancies remain explicit. Raw OOXML symbols plus rendered tables
    correct the initial alpha-extraction defect; supplemental figure pixels remain
    unread.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - source-10
  - source-11
  - source-12
  - source-13
- assessment_id: reference-identity
  area: grounding
  topic: Syntaxin-family identity and the sequence-qualified Sso2 example
  outcome: supported
  summary: Native InterPro IPR045242 is a whole syntaxin-family term, with the graph
    restricted to its Sso2 representative. All 295 displayed residues in the Yue supplement
    match reviewed P39926, entry 198/sequence 2, including current E222. This supports
    a sequence reference, not every stock genotype or construct. Full proteins, cytosolic
    constructs and ordered crystal subsets remain distinct. Sec3 P33332 interface
    compatibility and partial-domain mappings do not justify an exact whole-protein
    family or authenticated experimental example; its specific role stays reviewed
    label-only.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - source-6
  - source-14
  - source-5
  - source-3
  - source-1
  - source-10
- assessment_id: canonical-context
  area: evidence
  topic: Qualified laboratory phenotype example
  outcome: supported
  summary: The Yue SEC3-positive replacement control in a sec3-deletion laboratory
    background has external secretion readouts and source-supported strain/plasmid
    context. Active NCBI species identity is separately verified. The record does
    not call this a natural isolate, authenticate it as S288c or equate the protein
    reference with its complete genotype. Expression hosts and the fusion-only Paramecium
    mutant are excluded as positive exemplars.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - source-2
  - source-3
  - source-17
- assessment_id: provenance
  area: provenance
  topic: Native originals, bounded review and guarded mutation
  outcome: supported
  summary: 'Seventeen native captures cover five primary publications plus discovery
    and registry context; sixteen were newly acquired and one taxonomy object was
    reused. Eleven exact excerpts include three reverified root items. Actual source-record
    publication states {''pending'': 17}, live-check outcomes and precise figure/table
    reading boundaries are retained. Failed downloads are not articles. Two private
    command-sequencing deviations are documented, with no maintained mutation at those
    stages. A fresh candidate check precedes the final update through the guarded
    writer, per-record and append-only history, maintained regeneration and exact-source
    QC. Two unsuccessful imports of the first source remain preserved; an explicit
    filesystem-scope retry supplies its actual receipt. Source hashes and metadata
    are unchanged. This is author self-review.'
  target_ids:
  - traitmech:000637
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
  - source-15
  - source-16
  - source-17
findings: []
actions: []
links:
- research/exocytosis-causal-sources-2026-12-15.json
- research/exocytosis-causal-research-2026-12-15.md
- history/records/exocytosis/2026-12-15T195729Z-codex-e05332.yaml
limitations:
- The graph represents a yeast route, not a universal microbial secretion mechanism.
  Fusion and cargo release remain separate steps. The retained Paramecium tnd1 evidence
  describes fusion without discharge and cannot be a positive example of completed
  exocytosis. No universal calcium requirement, full vesicle emptying, free-medium
  dispersion or permanent collapse is asserted.
- Yue 2017 compares initial Sso2-Sec9 assembly, subsequent SNARE reactions, liposome
  lipid/content mixing and cellular secretion in distinct experiments. Sec9 displaces
  Sec3 in the tested reaction. The graph does not assert a stable three-component
  complex, direct Sec3 activation of the later vesicle SNARE, a tracked single-vesicle
  cellular pathway or purified Sec3 sufficiency. Free Sso1 versus bound Sso2 structures
  are a paralog comparison, not time-resolved opening of the same molecule. The HL2
  bypass is an in-vitro result, not a cellular rescue.
- All eight Yue main figures and all fourteen supplement pages, including eleven figures
  and three tables, were inspected. SRB content mixing includes a leakage control
  but no claim of zero leakage under every condition. Main and supplement concentrations
  differ. Sec3 constructs, ordered structure regions and full proteins have different
  bounds. Reported Exo70, Pep12 and Sec3 truncation boundaries, construct labels,
  GFP/plasmid assignments, residue labels, PDB spelling and temperature descriptions
  retain source inconsistencies. Negative localization/binding comparisons are not
  formal equivalence tests.
- The canonical example is a qualified laboratory SEC3-positive replacement control
  in a sec3-deletion background. Original strain/plasmid tables and secretion readouts
  support this context; they do not identify an authenticated natural isolate or an
  exact S288c stock. External Bgl2 can remain trapped in the cell wall. Bacterial
  expression and reticulocyte translation hosts are not phenotype taxa.
- Current reviewed P39926 is SSO2/YMR183C in S288c, 295 residues, entry 198 and sequence
  2 in UP000002311. Every residue was transcribed from Yue supplementary Figure 5
  and matches the current reference, including E222 rather than the older sequence
  conflict. This authenticates a sequence reference, not every historical experimental
  stock or plasmid. IPR045242 is the whole syntaxin family; the graph specifies its
  yeast representative without generalizing all syntaxins. Sec3 P33332 has compatible
  interface residues and partial-domain mappings but lacks an accepted exact experimental
  example or independently resolved whole-protein family in this assessment.
- All nine Peer 2022 main figures, the complete native main text, decision/author
  response and both native supplementary tables were inspected. Supplementary figure
  pixels and raw gel archives were not assessed, and PDB cross-references were not
  independently acquired structures. M5/M7 change flanking E8 as well as NPY residues.
  Two NPY motifs occupy the same pocket in separate structural copies; this does not
  show simultaneous occupancy of one pocket or quantify cooperativity. Printed ITC
  uncertainties and different peptide concentrations prevent exact comparative affinity
  claims.
- Peer cellular mutants lack SSO1. The M7 strain is produced by a different crossing
  route and its table gives MAT alpha, whereas WT/M5/M6 are MAT a; otherwise-identical
  backgrounds and exclusive Sec3 mediation are not established. Co-IP stocks are HY3447/HY3448
  in the table but NY3447/NY3448 in the caption, with other table typos retained.
  Raw OOXML Symbol-font characters and rendered tables recovered alpha symbols omitted
  by the initial text extractor. The bacterial table lists expression stocks/plasmids
  without host genotypes.
- Peer Bgl2, invertase, EM and GFP-Snc1 recycling are distinct assays, temperatures
  and sampling units. M6 is not uniformly silent, mutant secretion is not completely
  abolished, and polarized Sec3 is not established as quantitatively equivalent. The
  malformed significance expression, inconsistent replicate descriptions and invertase
  normalization wording are not converted into numerical graph parameters. The authors
  did not perform an M7 liposome-fusion assay, reverse Sec3-pocket mutants or an interpretable
  WT/M7 Sso2-localization comparison. Fishing-hook recruitment and NPY opening models
  remain hypotheses.
- GO:0006906 identifies membrane fusion without building extracellular release into
  the node definition. GO:0099500 was inspected but rejected for that purpose because
  its definition already includes release. Generic SNARE binding, tethering, the completed
  complex and exocytosis are not exact replacements for the other specific steps.
  Registry identities supply context, not primary causal evidence.
- All three unchanged root excerpts were freshly checked in native PubMed XML, with
  enclosing PMID/DOI identity and actual authors Satir, Lew and Klauke. Two private
  staging names are misleading and are not publication attribution. Satir and Lew
  remain abstract-level in the current assessment; Klauke detailed historical page/figure
  reading remains explicitly historical. The current abstract refresh does not expand
  those full-paper reading boundaries.
- Seventeen selected native captures comprise sixteen new acquisitions and one reused
  registered species object. Eleven exact excerpts include three reverified root items
  and eight new occurrences. Native originals, source hashes and actual receipts are
  retained privately; public provenance contains short excerpts and assessments. The
  article PDF, source XML, supplement and discovery page have separate representation
  scopes. Failed HTML/empty responses are excluded. The 2022 CDN PDF URL was a constructed
  candidate subsequently validated by native title/authors/DOI, not an observed href.
  Reused taxonomy preserves its original retrieval date and does not validate phenotype
  or stock genotype.
- 'Live UniProt and abstract checks are separate bounded adjuncts. An abstract mismatch
  for a full-text quotation is inconclusive. Actual receipts distinguish shared records
  from durable pending publication; failed gets do not establish absence. Historical
  CBORG budget failures and bounded notice searches do not establish a current service
  outage, exhaustive correction clearance or independent sign-off. Two private sequencing
  deviations are retained: one inspection dry run was skipped by a failed chained
  search, and an initial candidate apply began before its dry run had terminated.
  Neither stage changed maintained records. The final guarded curation uses a fresh
  candidate check and separately completed preflight stages. No paid provider, independent
  agent or human scientific sign-off was used.'
tags:
- microbiology
- exocytosis
- yeast-secretion
- primary-evidence
```
