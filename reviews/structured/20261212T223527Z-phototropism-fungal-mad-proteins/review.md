# Phototropism: native Mad-protein contributions and assay boundaries

- Review: 20261212T223527Z-phototropism-fungal-mad-proteins
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T21:36:16Z
- Finished UTC: 2026-12-12T22:35:27Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess native MadA/MadB/MadC contributions to fungal directional growth, with separately scoped protein-association, yeast-complementation and mycelial-transcription observations. Verify exact primary-deposition mappings while preserving unresolved native growth-control intermediates.

## Scope And Provenance

Complete representative graph, definition/source, canonical example, versioned protein references, evidence, discussion, history and affected generated products.

Selection: One complete physiology record, not sampled edges or a bulk cohort.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b8a37b10f1593b9ae6773ca59001324734d21ba5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000598 | data/traits/physiology/phototropism.yaml | maintained | phototropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000598 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000598 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000598 | Public review inputs match the exact committed regular-file blobs. |
| derived-products | passed | True | traitmech:000598 | Graph/search fields and unchanged definition text agree across record and rendered indexes. Unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000598 | Ten originals and immutable local library records verified; publication pending is not shared. |
| candidate-science | passed | True | traitmech:000598 | Twenty exact evidence occurrences and full graph, predicate, anchor and grounding audits passed. |
| focused-uniprot | passed | True | traitmech:000598 | All five NRRL1555 references passed the maintained live audit. Primary MadA/MadB/MadC translations match the selected references; historical stocks and tagged constructs are not authenticated. |

## Scientific And Domain Assessments

### Directional growth and the natural exemplar

identity: supported. Targets: traitmech:000598.

The broad definition, source citation, parent, identifier and PROPOSED status are retained. Native sporangiophore growth toward lateral white light is a positive realization; negative responses remain in the trait scope. Growth orientation is distinct from locomotion, speed change and energy acquisition. The Shakya Methods extraction independently supports natural NRRL1555 provenance and distinguishes backcrossed A56.

### MadA, MadB and MadC contributions

graph: supported. Targets: traitmech:000598.

Independent MadA alleles, MadB splice-mutant cosegregation and MadC positional mapping/disruptive alleles support contributions to reduced phototropic responsiveness. These observations do not imply complete response loss at all intensities, targeted native gene-replacement rescue or a resolved growth-polarity chain. C21 pde-1, mixed strain backgrounds and nonindependent progeny are retained as assay boundaries.

### Protein association and functional complementation

evidence: supported. Targets: traitmech:000598.

MadA-MadB association is supported by reciprocal yeast reporter assays and recombinant E. coli copurification. MadC-RasA/RasB associations are measured in PJ69-4A, and MadC partly restores colony outgrowth after heat shock in W303 ira1-deficient yeast. These establish assay-bounded interaction and functional compatibility, not native light-dependent assembly, Ras activation, direct GTP hydrolysis or native fungal rescue. Negative heterologous interactions are not native absence claims.

### Mycelial photoinduction and the excluded direct RNA-seq edge

evidence: supported. Targets: traitmech:000598.

The 2009 RT-PCR experiments support MadA/MadB contributions to selected WC-family photoinduction in 48-hour mycelia. Direct promoter occupancy and transcription-mediated rapid bending are not measured. The 2017 single-MadC-mutant RNA-seq comparison stays contextual rather than a direct regulatory edge. Its prose/Figure 4 downregulated-gene count discrepancy is documented without choosing a count; gene-level and GO-enrichment thresholds remain distinct.

### Exact primary translations and five eligible examples

grounding: supported. Targets: traitmech:000598.

All five examples identify native NRRL1555/taxon 763407/proteome UP000077315. Complete primary MadA ABB77846.1, MadB CAQ76858.1 and MadC AQN80671.1 translations exactly match the selected A0A167JAR0, A0A167PTN4 and A0A167JXY3 references. Native DQ229146/madA and DQ229145/wcoA features resolve the reversed 2006 footnote labels. RasA 188551 and RasB 177348 are mapped from primary named loci and the supplement. Current L51 annotations, engineered fusions and historical cultures remain distinct. Broad domains do not exactly identify these full proteins, so reviewed label-only nodes retain paired examples.

### Inspected originals and remaining source limits

completeness: supported. Targets: traitmech:000598.

The complete six-page MadA and MadB PDFs, seven 2017 main-figure pages, native 2017 HTML main text and all ten pages of the selected MadC supplement were inspected. Shakya is a bounded publisher extraction for strain provenance, with corrupted sex glyphs not used as sole evidence. Sanz SI, raw RNA-seq and three spreadsheets remain unavailable or uninspected. Original failed bodies are preserved separately from usable sources. Deposited genomic sequences were retained but not independently retranslated.

### All represented edges with unresolved native intermediates

completeness: supported. Targets: traitmech:000598.

All 12 represented relationships were assessed. Native directional growth, mycelial photoinduction and heterologous assays are separate contexts. No direct native light-to-Ras activation, MADA flavin occupancy, promoter binding, calcium/vesicle/cytoskeletal route or transcription-to-bending mediation is invented. The graph is a supported representative mechanism with explicit gaps, not a complete or universal fungal signaling pathway.

### Guarded write, retained originals and maintained products

provenance: supported. Targets: traitmech:000598.

Ten selected source objects and immutable library records plus 20 exact evidence occurrences are retained. The guarded event and append-only history accompany maintained regeneration, focused native protein checks, product verification and full source-commit QC. Empty catalog results and get failures do not prove remote absence; publication pending is not shared. Prior CBORG budget and Elsevier failures were respected without retries or policy changes. No paid research, delegation, independent sign-off or status promotion is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | DOI:10.1038/srep44790; https://www.nature.com/articles/srep44790 | supports | Native publisher HTML identity, abstract, complete Introduction, Results, Discussion and Methods, seven main figure captions, data accession and supplementary links inspected. Figures were not yet inspected as pixels, nor supplementary bodies, raw RNA-seq or cited papers. Bibliography was not comprehensively assessed. Native text and independent web extraction were compared for the selected genetic and heterologous-assay passages. |
| source-2 | DOI:10.1038/srep44790; https://www.nature.com/articles/srep44790.pdf | supports | Native12-page publisher PDF identity verified by signature and pdfinfo. Original PDF pages2-8 were rendered and visually inspected, covering Figures1-7 and their surrounding Results/Discussion. Full main text and Methods were separately inspected in native publisher HTML. PDF pages1/9-12 were not newly viewed as pixels; supplementary bodies, raw datasets and cited papers remain outside this inspection. The failed PATH rendering attempt preserved its successful text output; the existing local Poppler binary completed only the missing images. |
| source-3 | source:uniprot:phycomyces-phototropism-protein-search; https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3A%22Phycomyces+blakesleeanus%22%29+AND+%28madA+OR+madB+OR+madC+OR+%22white+collar%22+OR+%22GTPase+activating%22%29&amp;format=json&amp;size=100 | context_only | First100 native UniProt search results retained; pagination not exhausted. Six exact madA/madB/madC-named leads inspected for identity, versions, taxon, sequence/checksum, citation and proteome metadata. Other query hits were not scientifically assessed. No complete mapping-absence claim, live focused single-entry audit or experimental-stock authentication is made. |
| source-4 | DOI:10.1073/pnas.0900879106; https://idus.us.es/server/api/core/bitstreams/c3ed1c65-c326-46e0-9ba7-6463b2f4e6a6/content | supports | All six original institutional PDF pages were visually inspected, including all main text, Methods, four main figures and captions, accession statement and bibliography. Text extraction was retained for exact quotation checks. Cited papers, supplementary text/tables/figures and raw data were not acquired through this file. Bibliography provides leads, not independent confirmation. |
| source-5 | DOI:10.1073/pnas.0600633103; https://idus.us.es/bitstreams/ac948719-e5ab-4177-9146-e04c0ad98201/download | supports | All six original institutional PDF pages were visually inspected, including all main text, Methods, four main figures and captions, accession statement and bibliography. Text extraction was retained for exact quotation checks. Cited papers, supplementary text/tables/figures and raw data were not acquired through this file. Bibliography provides leads, not independent confirmation. |
| source-6 | DOI:10.1038/srep44790; https://static-content.springer.com/esm/art%3A10.1038%2Fsrep44790/MediaObjects/41598_2017_BFsrep44790_MOESM58_ESM.pdf | supports | All ten native supplement PDF pages were visually inspected: title, FigureS1 transcript bars, FigureS2 alignment/caption, TableS1 strains, TableS2 GO enrichment, TableS3 primer-purpose inventory and references. Alignment columns and primer sequences were not independently remapped or revalidated. The three separate XLS datasets and raw GEO data were not acquired or reanalyzed. |
| source-7 | source:uniprot:phycomyces-madc-ras-loci-search; https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A763407%29+AND+%28gene%3APHYBLDRAFT_200804+OR+gene%3APHYBLDRAFT_188551+OR+gene%3APHYBLDRAFT_177348%29&amp;format=json&amp;size=100 | context_only | All three results of the exact NRRL1555 locus query inspected for taxon, locus, proteome, complete sequence/checksum, versions and sequence-deposition references. The primary paper names these loci; registry predictions are not direct assays or authentication of historical stocks. No claim of exhaustive organism-wide protein coverage. |
| source-8 | DOI:10.1128/EC.00203-13; https://journals.asm.org/doi/pdf/10.1128/ec.00203-13 | supports | Publisher PDF text extraction inspected for identity and Materials and Methods, especially Strains and growth conditions (lines55-64), with contextual Methods through line100. Native publisher PDF retrieval returned403; XML returned500. No original PDF, figure pixels, supplement or independent strain authentication acquired. Extraction contains corrupted sex-symbol glyphs, so those symbols are not used as sole evidence. |
| source-9 | PMID:16537433; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=DQ229145%2CDQ229146&amp;rettype=gb&amp;retmode=text | context_only | Both original GenBank flat files inspected for accession/version, organism, strain, primary publication and gene/CDS features. Complete deposited CDS translations compared programmatically with the native UniProt query. Genomic nucleotides were retained but not independently retranslated; exact constructs and historical stocks are not authenticated. |
| source-10 | source:insdc:phycomyces-madb-madc-depositions; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=FM178799%2CKY522796&amp;rettype=gb&amp;retmode=text | context_only | Both native GenBank flat files inspected for accession/version, NRRL1555 strain, primary publication, gene and CDS features. Complete deposited translations match the selected native UniProt references. Retained nucleotides were not independently retranslated; tagged constructs and historical cultures were not authenticated. |

## Limits And Additional Notes

- Author self-review, without independent or human scientific sign-off, paid research, delegation, PR, merge or mapping-status promotion.
- The unchanged broad definition permits growth toward or away from light. The representative Phycomyces positive response does not establish a universal direction, wavelength, fungal pathway or identity with locomotion, growth-rate change or light-driven energy acquisition.
- Native mutant genetics support MadA, MadB and MadC contributions. They are not targeted gene-replacement rescues, and backgrounds and independent meiotic events are distinguished. Native MADA flavin occupancy, direct promoter binding and the link to asymmetric growth are unresolved.
- MadA-MadB association was measured in yeast reporters and recombinant E. coli copurification; MadC-RasA/RasB association was measured in PJ69-4A yeast. These do not demonstrate native light-dependent assembly, Ras activation state or purified GTP-hydrolysis kinetics. MadC partially restores colony outgrowth after heat shock in W303 ira1-deficient yeast, which is not native phototropism rescue.
- The 2009 mycelial RT-PCR experiment measures selected WC-family photoinduction. It is not a bending readout or proof that transcription mediates rapid growth reorientation. The 2017 single-MadC-mutant transcriptome comparison is retained as context rather than a direct regulatory edge. Its prose and Figure 4 downregulated-gene counts differ; no disputed count is propagated.
- All six pages of each 2006 and 2009 institutional primary PDF were visually inspected. The 2017 original publisher main PDF figures on pages 2–8 and the complete native HTML text were inspected; all ten pages of its selected supplement were visually inspected. The Sanz 2009 supplement remains unavailable. Raw RNA-seq and three 2017 spreadsheets were not acquired or analyzed. Supplementary alignment columns and primer sequences were not independently remapped.
- Shakya 2014 natural-isolate provenance was rechecked through the preserved publisher PDF extraction, especially Methods lines 55–64. No original PDF or figure pixels were acquired for that paper. Corrupted sex-symbol glyphs were not interpreted as sole evidence. It supports the natural NRRL1555 exemplar, not an independent phototropism experiment.
- Native DQ229145.1 labels wcoA and DQ229146.1 labels madA, opposite the 2006 paper footnote. The complete ABB77846.1 MadA translation matches A0A167JAR0 and Q2F7Q5. Primary FM178799.1/CAQ76858.1 MadB matches A0A167PTN4 and B5M9P7; KY522796.1/AQN80671.1 MadC matches A0A167JXY3 and A0A1U9IW06. Retained genomic nucleotide sequences were not independently retranslated. Current L51 annotations, historical strains and tagged constructs remain distinct from these sequence equalities.
- Five selected unreviewed protein examples have native NRRL1555 taxon 763407/proteome UP000077315 identity. MadA/MadB/MadC are supported by exact primary-deposition translations; RasA and RasB are mapped by the primary named loci and supplementary cloning table. The initial broad registry search stopped at 100 results; only six leads were assessed. The exact locus query returned three inspected entries. Neither query establishes exhaustive proteome or structure coverage.
- Broad PAS/GATA/Ras/RasGAP domain identifiers are not substituted for exact whole-protein identity. Reviewed label-only dispositions and paired examples preserve that distinction. Native metadata and the focused audit establish accession state, taxonomy, versions and proteome, not experimental culture authentication.
- Native XML retrievals returned HTTP 500 with 150-byte bodies retained; both ENA attempts timed out without a body. The publisher strain-provenance PDF returned 403 with 5,244 bytes retained; the Sanz supplement returned HTTP 200 containing an 1,817-byte browser challenge rather than a PDF. No challenge was executed. The final shared-library get results were reviewed; empty list results and generic failures do not prove remote absence. No library timeout, policy or pinned implementation was changed.
- 10 selected source objects and immutable local library records verified; 10 publication receipts remain pending. Pending is not shared. Prior CBORG Tavily/Valency/Context7 budget failures and Elsevier 429 were not retried.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T223527Z-phototropism-fungal-mad-proteins
kind: record
repository: culturebotai/TraitMech
title: 'Phototropism: native Mad-protein contributions and assay boundaries'
started_at: '2026-12-12T21:36:16Z'
finished_at: '2026-12-12T22:35:27Z'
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
summary: Assess native MadA/MadB/MadC contributions to fungal directional growth,
  with separately scoped protein-association, yeast-complementation and mycelial-transcription
  observations. Verify exact primary-deposition mappings while preserving unresolved
  native growth-control intermediates.
source:
  git_revision: b8a37b10f1593b9ae6773ca59001324734d21ba5
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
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
    sha256: 409fd5a26094a613b26d7b97921b5fe222886e195242c3771ae7671e061e3af0
    role: context
  - path: app/dashboard/priority.json
    sha256: 1ffed4220335fc48e2e7b7cde0cd908acaca48757c4b156c0ae8517d187c7a21
    role: context
  - path: app/discussions/data.js
    sha256: bfaf2dd88087f908c0eb827d6e79f7c8edc0ccb54b0b4c565ad24d917416bd61
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/photokinesis.yaml
    sha256: c75fd43a6b84647ee8d97c07788eefa93e459b61f314f4982d41d8bcbeaf3e41
    role: context
  - path: data/traits/physiology/phototaxis.yaml
    sha256: 84c948f9ac1cb28fe433148d24462b6e44f51b7c864bf96b431cd48271bd1f18
    role: context
  - path: data/traits/physiology/phototropism.yaml
    sha256: ed22f0f8e12c296acadfdaa693a93d689977b09c36d3c098ab3bed0099ade7ee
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
  - path: history/records/phototropism/2026-12-12T221331Z-codex-7c68cc.yaml
    sha256: dce9c56c0ad7c18aae5793dbf4e3a1606600ada2682aa7ec9efd2f11d151c3e1
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: mappings/trait_exact_match_review.tsv
    sha256: 448450df495cc65e8dcbe419ba6d761d0beb0fe01a9ae3130316102290324f2d
    role: context
  - path: pages/browse.html
    sha256: 2dd51138665c5271593725ec9b4a92c73836e49cb5c84162bcdde9c674fd0810
    role: context
  - path: pages/category/physiology.html
    sha256: 6b5994914806fd39c45217bd6a0c893007facca0e90eeb0add2b541dc58bd85b
    role: context
  - path: pages/data/traits.json
    sha256: 8ff9e2e301fa79d9db320d8c022843c41fc2ea2f89bde9f2ace1fcdda482f21b
    role: context
  - path: pages/traits/physiology/phototropism.html
    sha256: 9f87fc54a61bd944f5204dcdb867cea3136e60e9feef33f62de65083ad108ba5
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 00c89008eeb08d5a6c1e2b3e839290285ccf4417bb1c20d8b96940e97ea2df1a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 25d8efb4ebbca707c0b0c9868a9f43ff2cc0e01a212d563307c486a0c96b8bc1
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 8dbc3a2172da6ff0e69425768967e5ef40c07c421f6dd94326790b688a2362c6
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 616001050885cd4d954276c4be51413a7e32ceeccffbd615f59db16d1b22c694
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: db1bae23fdf15e2e7c494ef3455a51a0695af144e83bb5c7a8463059bf7883f9
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 44b6f6c9deda0c0ddea6d6fe5bda06e695e3295a6cb21f0b020d291ca20679f4
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4b216f18b69d58616d0fb9a58dcd9145c079c8585b6b1e4e2a4c6bfe725967eb
    role: context
  - path: research/phototropism-causal-research-2026-12-12.md
    sha256: 677d5a8acf9bb367cd74326b59232d818eb3063ca6ff4fd207e38aa7a794c746
    role: context
  - path: research/phototropism-causal-sources-2026-12-12.json
    sha256: 3b4284e86b96ed30737f7a249336b4097af2283309e615da106ba6ed0c0c770a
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
- target_id: traitmech:000598
  path: data/traits/physiology/phototropism.yaml
  label: phototropism
  kind: maintained
  ownership_note: Authorized guarded curation of one physiology record; broad definition,
    identifier, hierarchy and PROPOSED disposition retained.
scope:
  description: Complete representative graph, definition/source, canonical example,
    versioned protein references, evidence, discussion, history and affected generated
    products.
  selection: One complete physiology record, not sampled edges or a bulk cohort.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000598
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other phototropism implementations
    reason: The positive Phycomyces realization does not exhaust other fungal routes,
      negative responses or natural lineages.
  - target: Uninspected source material
    reason: Source-specific limits include the unavailable Sanz supplement, raw RNA-seq,
      three 2017 spreadsheets and original Shakya PDF pixels.
  - target: Global mapping owners
    reason: Whole-protein identities remain reviewed label-only with eligible paired
      examples, without altering shared mapping owners or the locked ontology snapshot.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000598
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000598
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match the exact committed regular-file blobs.
  target_ids:
  - traitmech:000598
  command: uv run --offline python .temp/causal-20261210/inspect_ptrop_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Graph/search fields and unchanged definition text agree across record and
    rendered indexes. Unrelated protein uses, mapping owners and ontology lock are
    preserved.
  target_ids:
  - traitmech:000598
  command: uv run --offline python .temp/causal-20261210/verify_ptrop_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Ten originals and immutable local library records verified; publication
    pending is not shared.
  target_ids:
  - traitmech:000598
  command: uv run --offline python .temp/causal-20261210/verify_ptrop_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Twenty exact evidence occurrences and full graph, predicate, anchor and
    grounding audits passed.
  target_ids:
  - traitmech:000598
  command: uv run --offline python .temp/causal-20261210/check_ptrop_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: All five NRRL1555 references passed the maintained live audit. Primary
    MadA/MadB/MadC translations match the selected references; historical stocks and
    tagged constructs are not authenticated.
  target_ids:
  - traitmech:000598
  command: uv run --offline python .temp/causal-20261210/run_ptrop_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: DOI:10.1038/srep44790
  locator: https://www.nature.com/articles/srep44790
  accessed_at: '2026-12-12T22:08:24.873479Z'
  support: supports
  summary: Native publisher HTML identity, abstract, complete Introduction, Results,
    Discussion and Methods, seven main figure captions, data accession and supplementary
    links inspected. Figures were not yet inspected as pixels, nor supplementary bodies,
    raw RNA-seq or cited papers. Bibliography was not comprehensively assessed. Native
    text and independent web extraction were compared for the selected genetic and
    heterologous-assay passages.
  snapshot_sha256: 61ecd02d89e0b2f39681abbd5615b0c0a8d410d7dcc3b5501efd0787c020d883
- evidence_id: source-2
  kind: primary_source
  reference: DOI:10.1038/srep44790
  locator: https://www.nature.com/articles/srep44790.pdf
  accessed_at: '2026-12-12T22:08:24.904366Z'
  support: supports
  summary: Native12-page publisher PDF identity verified by signature and pdfinfo.
    Original PDF pages2-8 were rendered and visually inspected, covering Figures1-7
    and their surrounding Results/Discussion. Full main text and Methods were separately
    inspected in native publisher HTML. PDF pages1/9-12 were not newly viewed as pixels;
    supplementary bodies, raw datasets and cited papers remain outside this inspection.
    The failed PATH rendering attempt preserved its successful text output; the existing
    local Poppler binary completed only the missing images.
  snapshot_sha256: 8d32e083abd0060fb002a7b0f38330510775afaeb008a5fed646c4741af15c90
- evidence_id: source-3
  kind: database
  reference: source:uniprot:phycomyces-phototropism-protein-search
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3A%22Phycomyces+blakesleeanus%22%29+AND+%28madA+OR+madB+OR+madC+OR+%22white+collar%22+OR+%22GTPase+activating%22%29&format=json&size=100
  accessed_at: '2026-12-12T22:08:24.910694Z'
  support: context_only
  summary: First100 native UniProt search results retained; pagination not exhausted.
    Six exact madA/madB/madC-named leads inspected for identity, versions, taxon,
    sequence/checksum, citation and proteome metadata. Other query hits were not scientifically
    assessed. No complete mapping-absence claim, live focused single-entry audit or
    experimental-stock authentication is made.
  snapshot_sha256: edb4419e384886cf3f6f8c9d04f8c164346b8d3c47ac38c3afa3c3b3b706c0b8
- evidence_id: source-4
  kind: primary_source
  reference: DOI:10.1073/pnas.0900879106
  locator: https://idus.us.es/server/api/core/bitstreams/c3ed1c65-c326-46e0-9ba7-6463b2f4e6a6/content
  accessed_at: '2026-12-12T22:08:24.916897Z'
  support: supports
  summary: All six original institutional PDF pages were visually inspected, including
    all main text, Methods, four main figures and captions, accession statement and
    bibliography. Text extraction was retained for exact quotation checks. Cited papers,
    supplementary text/tables/figures and raw data were not acquired through this
    file. Bibliography provides leads, not independent confirmation.
  snapshot_sha256: 06705fa1e700cedb6a4b61e9a0c7f16d420bb51a4fd1d30f5476e4a21d5d796a
- evidence_id: source-5
  kind: primary_source
  reference: DOI:10.1073/pnas.0600633103
  locator: https://idus.us.es/bitstreams/ac948719-e5ab-4177-9146-e04c0ad98201/download
  accessed_at: '2026-12-12T22:08:24.924050Z'
  support: supports
  summary: All six original institutional PDF pages were visually inspected, including
    all main text, Methods, four main figures and captions, accession statement and
    bibliography. Text extraction was retained for exact quotation checks. Cited papers,
    supplementary text/tables/figures and raw data were not acquired through this
    file. Bibliography provides leads, not independent confirmation.
  snapshot_sha256: 403a13f3ed6cdec8a42865dbfa3b7b68ac9f0dab73a61352885a9cbb406f3e0b
- evidence_id: source-6
  kind: primary_source
  reference: DOI:10.1038/srep44790
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fsrep44790/MediaObjects/41598_2017_BFsrep44790_MOESM58_ESM.pdf
  accessed_at: '2026-12-12T22:08:24.944737Z'
  support: supports
  summary: 'All ten native supplement PDF pages were visually inspected: title, FigureS1
    transcript bars, FigureS2 alignment/caption, TableS1 strains, TableS2 GO enrichment,
    TableS3 primer-purpose inventory and references. Alignment columns and primer
    sequences were not independently remapped or revalidated. The three separate XLS
    datasets and raw GEO data were not acquired or reanalyzed.'
  snapshot_sha256: 6e0779f488201cbd1ac6b3c0b1638d57ac02e70b682589d350a30916719d5182
- evidence_id: source-7
  kind: database
  reference: source:uniprot:phycomyces-madc-ras-loci-search
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A763407%29+AND+%28gene%3APHYBLDRAFT_200804+OR+gene%3APHYBLDRAFT_188551+OR+gene%3APHYBLDRAFT_177348%29&format=json&size=100
  accessed_at: '2026-12-12T22:08:24.945857Z'
  support: context_only
  summary: All three results of the exact NRRL1555 locus query inspected for taxon,
    locus, proteome, complete sequence/checksum, versions and sequence-deposition
    references. The primary paper names these loci; registry predictions are not direct
    assays or authentication of historical stocks. No claim of exhaustive organism-wide
    protein coverage.
  snapshot_sha256: 6a15915d063d6a229a0d00bd47ee19c4f77ece4c9899bf2f269137e2425154c1
- evidence_id: source-8
  kind: primary_source
  reference: DOI:10.1128/EC.00203-13
  locator: https://journals.asm.org/doi/pdf/10.1128/ec.00203-13
  accessed_at: '2026-12-12T22:08:24.946913Z'
  support: supports
  summary: Publisher PDF text extraction inspected for identity and Materials and
    Methods, especially Strains and growth conditions (lines55-64), with contextual
    Methods through line100. Native publisher PDF retrieval returned403; XML returned500.
    No original PDF, figure pixels, supplement or independent strain authentication
    acquired. Extraction contains corrupted sex-symbol glyphs, so those symbols are
    not used as sole evidence.
  snapshot_sha256: 9ad4550bbd89c08605f0833088ed29c4e168244489538f146f7b7443e97fbeb7
- evidence_id: source-9
  kind: database
  reference: PMID:16537433
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=DQ229145%2CDQ229146&rettype=gb&retmode=text
  accessed_at: '2026-12-12T22:08:24.947827Z'
  support: context_only
  summary: Both original GenBank flat files inspected for accession/version, organism,
    strain, primary publication and gene/CDS features. Complete deposited CDS translations
    compared programmatically with the native UniProt query. Genomic nucleotides were
    retained but not independently retranslated; exact constructs and historical stocks
    are not authenticated.
  snapshot_sha256: 15a9f225cbe3d23497ed38bf68348592b1df271bb7e00bb940be56975913ec44
- evidence_id: source-10
  kind: database
  reference: source:insdc:phycomyces-madb-madc-depositions
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=FM178799%2CKY522796&rettype=gb&retmode=text
  accessed_at: '2026-12-12T22:08:24.948805Z'
  support: context_only
  summary: Both native GenBank flat files inspected for accession/version, NRRL1555
    strain, primary publication, gene and CDS features. Complete deposited translations
    match the selected native UniProt references. Retained nucleotides were not independently
    retranslated; tagged constructs and historical cultures were not authenticated.
  snapshot_sha256: 1d380466ee6da38aa958143b72b870c54a01740b37fd64860f353dee38909561
assessments:
- assessment_id: identity-and-phenotype
  area: identity
  topic: Directional growth and the natural exemplar
  outcome: supported
  summary: The broad definition, source citation, parent, identifier and PROPOSED
    status are retained. Native sporangiophore growth toward lateral white light is
    a positive realization; negative responses remain in the trait scope. Growth orientation
    is distinct from locomotion, speed change and energy acquisition. The Shakya Methods
    extraction independently supports natural NRRL1555 provenance and distinguishes
    backcrossed A56.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - source-5
  - source-4
  - source-8
- assessment_id: native-genetics
  area: graph
  topic: MadA, MadB and MadC contributions
  outcome: supported
  summary: Independent MadA alleles, MadB splice-mutant cosegregation and MadC positional
    mapping/disruptive alleles support contributions to reduced phototropic responsiveness.
    These observations do not imply complete response loss at all intensities, targeted
    native gene-replacement rescue or a resolved growth-polarity chain. C21 pde-1,
    mixed strain backgrounds and nonindependent progeny are retained as assay boundaries.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - source-5
  - source-4
  - source-1
  - source-2
  - source-6
- assessment_id: heterologous-association
  area: evidence
  topic: Protein association and functional complementation
  outcome: supported
  summary: MadA-MadB association is supported by reciprocal yeast reporter assays
    and recombinant E. coli copurification. MadC-RasA/RasB associations are measured
    in PJ69-4A, and MadC partly restores colony outgrowth after heat shock in W303
    ira1-deficient yeast. These establish assay-bounded interaction and functional
    compatibility, not native light-dependent assembly, Ras activation, direct GTP
    hydrolysis or native fungal rescue. Negative heterologous interactions are not
    native absence claims.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - source-4
  - source-1
  - source-2
  - source-6
- assessment_id: transcription-boundaries
  area: evidence
  topic: Mycelial photoinduction and the excluded direct RNA-seq edge
  outcome: supported
  summary: The 2009 RT-PCR experiments support MadA/MadB contributions to selected
    WC-family photoinduction in 48-hour mycelia. Direct promoter occupancy and transcription-mediated
    rapid bending are not measured. The 2017 single-MadC-mutant RNA-seq comparison
    stays contextual rather than a direct regulatory edge. Its prose/Figure 4 downregulated-gene
    count discrepancy is documented without choosing a count; gene-level and GO-enrichment
    thresholds remain distinct.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - source-4
  - source-1
  - source-2
  - source-6
- assessment_id: protein-mapping
  area: grounding
  topic: Exact primary translations and five eligible examples
  outcome: supported
  summary: All five examples identify native NRRL1555/taxon 763407/proteome UP000077315.
    Complete primary MadA ABB77846.1, MadB CAQ76858.1 and MadC AQN80671.1 translations
    exactly match the selected A0A167JAR0, A0A167PTN4 and A0A167JXY3 references. Native
    DQ229146/madA and DQ229145/wcoA features resolve the reversed 2006 footnote labels.
    RasA 188551 and RasB 177348 are mapped from primary named loci and the supplement.
    Current L51 annotations, engineered fusions and historical cultures remain distinct.
    Broad domains do not exactly identify these full proteins, so reviewed label-only
    nodes retain paired examples.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - source-3
  - source-7
  - source-9
  - source-10
  - source-6
- assessment_id: source-access
  area: completeness
  topic: Inspected originals and remaining source limits
  outcome: supported
  summary: The complete six-page MadA and MadB PDFs, seven 2017 main-figure pages,
    native 2017 HTML main text and all ten pages of the selected MadC supplement were
    inspected. Shakya is a bounded publisher extraction for strain provenance, with
    corrupted sex glyphs not used as sole evidence. Sanz SI, raw RNA-seq and three
    spreadsheets remain unavailable or uninspected. Original failed bodies are preserved
    separately from usable sources. Deposited genomic sequences were retained but
    not independently retranslated.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - source-5
  - source-4
  - source-2
  - source-1
  - source-6
  - source-8
  - source-9
  - source-10
- assessment_id: mechanistic-completeness
  area: completeness
  topic: All represented edges with unresolved native intermediates
  outcome: supported
  summary: All 12 represented relationships were assessed. Native directional growth,
    mycelial photoinduction and heterologous assays are separate contexts. No direct
    native light-to-Ras activation, MADA flavin occupancy, promoter binding, calcium/vesicle/cytoskeletal
    route or transcription-to-bending mediation is invented. The graph is a supported
    representative mechanism with explicit gaps, not a complete or universal fungal
    signaling pathway.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - source-5
  - source-4
  - source-1
  - source-2
- assessment_id: provenance-and-validation
  area: provenance
  topic: Guarded write, retained originals and maintained products
  outcome: supported
  summary: Ten selected source objects and immutable library records plus 20 exact
    evidence occurrences are retained. The guarded event and append-only history accompany
    maintained regeneration, focused native protein checks, product verification and
    full source-commit QC. Empty catalog results and get failures do not prove remote
    absence; publication pending is not shared. Prior CBORG budget and Elsevier failures
    were respected without retries or policy changes. No paid research, delegation,
    independent sign-off or status promotion is claimed.
  target_ids:
  - traitmech:000598
  evidence_ids:
  - source-9
  - source-10
  - source-2
  - source-8
findings: []
actions: []
links:
- research/phototropism-causal-research-2026-12-12.md
- research/phototropism-causal-sources-2026-12-12.json
- history/records/phototropism/2026-12-12T221331Z-codex-7c68cc.yaml
limitations:
- Author self-review, without independent or human scientific sign-off, paid research,
  delegation, PR, merge or mapping-status promotion.
- The unchanged broad definition permits growth toward or away from light. The representative
  Phycomyces positive response does not establish a universal direction, wavelength,
  fungal pathway or identity with locomotion, growth-rate change or light-driven energy
  acquisition.
- Native mutant genetics support MadA, MadB and MadC contributions. They are not targeted
  gene-replacement rescues, and backgrounds and independent meiotic events are distinguished.
  Native MADA flavin occupancy, direct promoter binding and the link to asymmetric
  growth are unresolved.
- MadA-MadB association was measured in yeast reporters and recombinant E. coli copurification;
  MadC-RasA/RasB association was measured in PJ69-4A yeast. These do not demonstrate
  native light-dependent assembly, Ras activation state or purified GTP-hydrolysis
  kinetics. MadC partially restores colony outgrowth after heat shock in W303 ira1-deficient
  yeast, which is not native phototropism rescue.
- The 2009 mycelial RT-PCR experiment measures selected WC-family photoinduction.
  It is not a bending readout or proof that transcription mediates rapid growth reorientation.
  The 2017 single-MadC-mutant transcriptome comparison is retained as context rather
  than a direct regulatory edge. Its prose and Figure 4 downregulated-gene counts
  differ; no disputed count is propagated.
- All six pages of each 2006 and 2009 institutional primary PDF were visually inspected.
  The 2017 original publisher main PDF figures on pages 2–8 and the complete native
  HTML text were inspected; all ten pages of its selected supplement were visually
  inspected. The Sanz 2009 supplement remains unavailable. Raw RNA-seq and three 2017
  spreadsheets were not acquired or analyzed. Supplementary alignment columns and
  primer sequences were not independently remapped.
- Shakya 2014 natural-isolate provenance was rechecked through the preserved publisher
  PDF extraction, especially Methods lines 55–64. No original PDF or figure pixels
  were acquired for that paper. Corrupted sex-symbol glyphs were not interpreted as
  sole evidence. It supports the natural NRRL1555 exemplar, not an independent phototropism
  experiment.
- Native DQ229145.1 labels wcoA and DQ229146.1 labels madA, opposite the 2006 paper
  footnote. The complete ABB77846.1 MadA translation matches A0A167JAR0 and Q2F7Q5.
  Primary FM178799.1/CAQ76858.1 MadB matches A0A167PTN4 and B5M9P7; KY522796.1/AQN80671.1
  MadC matches A0A167JXY3 and A0A1U9IW06. Retained genomic nucleotide sequences were
  not independently retranslated. Current L51 annotations, historical strains and
  tagged constructs remain distinct from these sequence equalities.
- Five selected unreviewed protein examples have native NRRL1555 taxon 763407/proteome
  UP000077315 identity. MadA/MadB/MadC are supported by exact primary-deposition translations;
  RasA and RasB are mapped by the primary named loci and supplementary cloning table.
  The initial broad registry search stopped at 100 results; only six leads were assessed.
  The exact locus query returned three inspected entries. Neither query establishes
  exhaustive proteome or structure coverage.
- Broad PAS/GATA/Ras/RasGAP domain identifiers are not substituted for exact whole-protein
  identity. Reviewed label-only dispositions and paired examples preserve that distinction.
  Native metadata and the focused audit establish accession state, taxonomy, versions
  and proteome, not experimental culture authentication.
- Native XML retrievals returned HTTP 500 with 150-byte bodies retained; both ENA
  attempts timed out without a body. The publisher strain-provenance PDF returned
  403 with 5,244 bytes retained; the Sanz supplement returned HTTP 200 containing
  an 1,817-byte browser challenge rather than a PDF. No challenge was executed. The
  final shared-library get results were reviewed; empty list results and generic failures
  do not prove remote absence. No library timeout, policy or pinned implementation
  was changed.
- 10 selected source objects and immutable local library records verified; 10 publication
  receipts remain pending. Pending is not shared. Prior CBORG Tavily/Valency/Context7
  budget failures and Elsevier 429 were not retried.
tags:
- microbiology
- phototropism
- fungi
- mad-proteins
- protein-identity
- assay-scope
```
