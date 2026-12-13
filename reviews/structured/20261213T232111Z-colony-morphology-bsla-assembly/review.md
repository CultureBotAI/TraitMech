# Colony morphology: bounded BslA interfacial assembly

- Review: 20261213T232111Z-colony-morphology-bsla-assembly
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T22:03:19Z
- Finished UTC: 2026-12-13T23:21:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a representative bacterial path from BslA through interfacial assembly to wrinkled colony architecture, with the assembly-to-architecture contribution and unresolved physical mediation explicit.

## Scope And Provenance

Whole maintained record, three nodes and two edges, one protein reference and one condition-qualified bacterial example, definition/evidence, open discussion, history and affected products.

Selection: One whole microbial phenotype record; no graph node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3dfedf04781890da282d4a7d28f181c488b863a0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1007062 | data/traits/other/colony_morphology.yaml | maintained | colony morphology |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1007062 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1007062 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1007062 | Public review inputs match committed blobs. |
| derived-products | passed | True | METPO:1007062 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | METPO:1007062 | Fifteen native objects, exact local library receipts and nine bounded excerpts verified with representation limits. |
| candidate-science | passed | True | METPO:1007062 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | METPO:1007062 | One reviewed BslA reference protein passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### A descriptive phenotype with a qualified bacterial example

identity: supported. Targets: METPO:1007062.

The unchanged METPO phenotype covers macroscopic colony characteristics. Fresh native ASM evidence supports that descriptive boundary. The representative NCIB3610-derived wrinkled architecture is one instantiation, not a universal explanation for all morphology descriptors. Defined medium, temperature, duration and induction are retained; colony, pellicle, water-repellency, sporulation and sliding outcomes remain separate.

### BslA supports interfacial assembly; edge 0

graph: supported. Targets: METPO:1007062.

Native 2013 text reports purified recombinant protein film formation and distinct in-vivo colony localization. The protein-to-process predicate expresses a positive upstream/within contribution, avoiding a narrow molecular-function subunit relation. Original2013 Figure 7 is explicitly a model, not an experimental film image. Revised2023 interfaces support an assembly mechanism, while exact atomic packing remains a model.

### Assembly contributes to architecture; edge 1

graph: supported. Targets: METPO:1007062.

D1 and D2 variants weaken recombinant films, but D1 retains colony architecture and D2 reduces wrinkling; both retain nonwetting surfaces. Engineered YweA D1+ improves film properties and partly rescues architecture, and addition of CxC produces fuller rescue. These complementary perturbations support a qualified contribution across assays, not necessity of every interface, exclusive causation or sufficiency. Native Figures 4/5 and main Methods were inspected; the complete 2023 supplemental table remains unavailable.

### Corrected L77D and genetically separable outcomes constrain the path

evidence: supported. Targets: METPO:1007062.

The 2015 notice establishes that the original L77D stock encoded wild-type protein; corrected Figure 6 and Tables S2/S3 supersede that result. L76K retains nonwetting behavior with deficient architecture. The 2017 double-cysteine/truncation variants retain architecture while losing water repellency; original Figures 1/S2 and embedded SI Methods support those controls. Oxidative/reducing blot processing and separate recombinant conditions prevent claims about undisturbed in-vivo oligomer populations or universal contact-angle-to-shape causation.

### A sequence-matched reference with distinct experimental constructs

grounding: supported. Targets: METPO:1007062.

Reviewed P71014 entry 130/sequence 2 is strain 168, paired with its actual taxon and proteome. Full 181-residue equality with cached native NCIB3610 CDS AQZ91992.1 was recomputed; it does not resequence the assay stocks or engineered constructs. IPR034650 includes YweA/BslB and is broader than exact BslA. Candidate GO assembly/polymerization/biofilm terms are broader than the qualified interfacial step, so reviewed labels remain. The terminal trait uses existing METPO:1007062.

### The represented mechanism remains distinct from a complete morphology theory

completeness: supported. Targets: METPO:1007062.

Three nodes and two connected directed edges capture one evidence-supported contribution. Additional matrix components and physical growth processes remain relevant. Exact in-vivo mediation, direct TasA interaction, a covalent-dimer bilayer and other morphology descriptors stay open in the discussion. Different2013/2017/2023 drop-compression conditions and source residue/needle wording are retained rather than silently harmonized. A completed assessment of this bounded graph is not a claim that every biological mechanism is known.

### Native versions, scoped visual inspection and verified products

provenance: supported. Targets: METPO:1007062.

Fifteen native objects include alternate article versions, figures and registry records, not fifteen independent experiments. Thirteen new registrations and two cached reuses retain actual receipts: current publication counts are {'pending': 14, 'shared': 1}. Nine literal excerpts verify, including shortened ASM excerpts. Failed XML/PDF/archive routes and download-page HTML are preserved as access evidence, not scientific content. Guarded curation/history, maintained products, focused live protein validation and exact-source QC passed. This is author self-review with SEEDED status preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.1306390110; https://pmc.ncbi.nlm.nih.gov/articles/PMC3746881/ | supports | Main scientific text through short main Methods and acknowledgments/footnotes, complete captions1–7; first8 references. Remaining references, full SI methods, movies and original figure pixels not yet inspected. |
| source-2 | doi:10.1073/pnas.1516042112; https://pmc.ncbi.nlm.nih.gov/articles/PMC4586836/ | supports | Complete correction notice, corrected Figure6/FigureS5 captions and complete TablesS2/S3 including strain/plasmid/primer inventory. Original figure pixels not yet inspected. |
| source-3 | source:uniprot:P71014-json; https://rest.uniprot.org/uniprotkb/P71014.json | context_only | Native identity, entry/sequence versions, organism, names, genes, complete sequence/features/comments and selected PDB/Proteomes/GO/InterPro cross-references. Reference bibliographies and all other cross-reference records were not individually reassessed. |
| source-4 | source:pnas:1516042112-fig6; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0ead/4586836/42db0dca4b53/pnas.1516042112fig06.jpg | supports | Complete original JPEG visually inspected, with the corresponding native HTML caption. No image quantification or access to underlying measurements is claimed. |
| source-5 | source:pnas:1306390110-fig7; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/448c/3746881/a54932de9873/pnas.1306390110fig07.jpg | supports | Complete original JPEG visually inspected, with the corresponding native HTML caption. No image quantification or access to underlying measurements is claimed. |
| source-6 | doi:10.1073/pnas.2312022120; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7615278/fullTextXML | supports | Native abstract, complete IntroductionS1, all ResultsS3–S9 including captions1–5, complete DiscussionS10 including Outlook and Figure6, all main MethodsS12 and data availabilityS26. Supplemental PDF, original pixels, source simulations/raw measurements and bibliography are not yet assessed. The native author-manuscript license differs from the final published PDF license discovered separately. |
| source-7 | source:asm:colony-morphology-protocol-pdf; https://asm.org/asm/media/protocol-images/colony-morphology-protocol.pdf | supports | All seven native PDF pages read as text, including descriptive theory/procedure, figure captions, conditions and review statement. Rendered pages2–4 visually inspected. Figure1 rightmost labels are clipped in the source rendering; no missing labels are inferred. Original PDF retained. |
| source-8 | doi:10.1073/pnas.1707687114; https://pmc.ncbi.nlm.nih.gov/articles/PMC5544334/ | supports | Native abstract/Significance/Introduction, Results including complete TablesS1/S2 and main/supplemental figure captions, complete Discussion/main Methods and complete embedded SI Methods. Plasmid/primer TablesS3/S4 and reference bibliography were not fully assessed; original figure pixels and raw data remain uninspected at this stage. |
| source-9 | source:pnas:1707687114-fig1; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7956/5544334/49526631d887/pnas.1707687114fig01.jpg | supports | Complete original JPEG visually inspected with native full captions and corresponding main/embedded SI Methods. No new densitometry, contact-angle, CD or TEM analysis is claimed. |
| source-10 | source:pnas:1707687114-sfig2; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7956/5544334/4ca059715710/pnas.1707687114sfig02.jpg | supports | Complete original JPEG visually inspected with native full captions and corresponding main/embedded SI Methods. No new densitometry, contact-angle, CD or TEM analysis is claimed. |
| source-11 | doi:10.1073/pnas.2312022120; https://pmc.ncbi.nlm.nih.gov/articles/PMC7615278/ | supports | Native published-format metadata/license; structural-model paragraphs and full Figure4 caption; mutation and engineering Results with Figure5 caption; complete Discussion/Outlook and all main Methods. Earlier Results/Introduction are assessed separately in the author-manuscript XML. Full supplemental PDF and raw data are unavailable, not reviewed. Requested canonical PMC7615278 HTML contains PMC10636309 asset links; no unrecorded HTTP redirect is asserted. |
| source-12 | source:pnas:2312022120-fig4; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/18e3/10636309/c2771dbbfa01/pnas.2312022120fig04.jpg | supports | All original JPEG panels visually inspected with complete native published caption and corresponding Results/main Methods. Native panel lettering partly overlaps at the upper left; phenotype labels, plots and principal comparisons remain legible. No new quantitative image analysis or raw-data replication. |
| source-13 | source:pnas:2312022120-fig5; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/18e3/10636309/2a56935e3a97/pnas.2312022120fig05.jpg | supports | All original JPEG panels visually inspected with complete native published caption and corresponding Results/main Methods. Native panel lettering partly overlaps at the upper left; phenotype labels, plots and principal comparisons remain legible. No new quantitative image analysis or raw-data replication. |
| source-14 | source:ena:CP020102-embl; https://www.ebi.ac.uk/ena/browser/api/embl/CP020102 | context_only | Freshly reread cached ENA source header and selected yuaB CDS, plus the complete cached IPR034650 response; current P71014 sequence compared. Other genome CDSs were not reassessed. |
| source-15 | source:interpro:IPR034650-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR034650/ | context_only | Freshly reread cached ENA source header and selected yuaB CDS, plus the complete cached IPR034650 response; current P71014 sequence compared. Other genome CDSs were not reassessed. |

## Limits And Additional Notes

- One representative bacterial mechanism is added: BslA supports interfacial protein assembly, which contributes to the wrinkled architecture of specified NCIB3610-derived colony biofilms. This does not explain all colony morphology descriptors, all biofilm mechanisms or all microbial taxa.
- The assembly-to-architecture relation integrates separate genetic and biophysical experiments. It is a contributory mechanistic inference, not direct measurement of force transmission in living colonies, exclusive causation or sufficiency. Other matrix components remain required.
- Hobley 2013 recombinant film formation and colony immunolocalization support assembly and location, respectively. Figure 7 is a schematic model, not an experimental film image. Main scientific text/captions were read; the complete 2013 supplement and original film-figure pixels were unavailable or uninspected. Modified crystallographic BslA and recombinant truncations differ from full-length reference protein.
- The 2015 correction supersedes the original L77D result because the original stock encoded wild-type BslA. Corrected Figure 6 and Tables S2/S3 support the defective authentic L77D variant. L76K has near-null architecture while remaining nonwetting. No superseded L77D conclusion is used.
- Arnaouteli 2017 cysteine double-mutant and truncation variants retain complex architecture while losing nonwetting behavior. Original Figures 1/S2, complete Tables S1/S2, main text and embedded SI Methods were inspected; plasmid/primer Tables S3/S4 were not fully assessed. CuPhe/DTT processing precedes oligomer blots; these are not an undisturbed spatial oligomer census. Oxygen/redox profiles and dye passage do not trace nutrient flux.
- Arnaouteli 2023 D1 and D2 substitutions both weaken recombinant films, but only D2 substantially changes colony architecture; both remain nonwetting. Engineered YweA D1+ improves film properties and partly rescues architecture, while adding CxC improves rescue. Sporulation is a separate maturation proxy. NRS2299 is complementation, distinct from unmodified NCIB3610.
- The 2023 lattice integrates crystal packing, modeled interfaces, MD and low-resolution TEM. Only two of four proposed interfaces are characterized. Exact atomic packing in vivo, direct TasA binding, bilayer formation and other matrix-partner specificity remain unresolved. Lateral contacts differ from C-terminal disulfide oligomers.
- The 2023 author-manuscript XML carries CC BY4.0; the published-format native HTML carries CC BY-NC-ND4.0. These are separately preserved versions, not assumed byte-identical. Requested PMC7615278 HTML references PMC10636309 assets; no unrecorded HTTP redirect is claimed. Original Figures 4/5 were viewed; the full supplementary PDF/strain Table S2 and raw datasets were not obtained.
- Source discrepancies remain visible:2017 truncation/production residue ranges and a duplicated Table S1 mutant label;2023 printed1.83nm needle diameter and Asn135/Asp135 wording. These are not silently repaired. Recombinant wrinkle-relaxation withdrawal volumes differ:5uL in 2013,7uL in 2017 and10uL in 2023. No quantitative cross-assay equivalence is imposed.
- Reviewed P71014 entry 130/sequence 2 remains strain 168. All 181 residues match preserved NCIB3610 CP020102.1 CDS AQZ91992.1, B4U62_16805. Sequence equality does not authenticate the experimental stocks, engineered substitutions or truncations. The broad YuaB-like InterPro family includes YweA/BslB and is not exact BslA identity. GO candidates are broader than the qualified assembly step. The phenotype uses the existing active METPO identity; no identifier is minted.
- ASM descriptive evidence was freshly checked in the native seven-page PDF, including rendered pages 2–4. Figure 1 rightmost labels are clipped in the source image and were not inferred. Definitions, identifiers, hierarchy and SEEDED status remain unchanged; adding a graph does not imply status promotion.
- Fifteen native objects comprise four publication bodies including alternate versions, a correction notice, selected figure assets, the ASM protocol and registry/genome responses; they are not fifteen independent experiments. Nine excerpt occurrences verify within per-source quotation limits. Actual current library receipt counts are {'pending': 14, 'shared': 1}. Thirteen objects were newly registered and two were verified cached reuses; Only objects with verified shared receipts are reported shared.
- Failed public XML/PDF/archive routes are retained. Nominal2013 and2023 PMC PDF URLs returned download-page HTML and were rejected as scientific content; no challenge was executed. Earlier CBORG Tavily/Valency and Context7 budget failures remain accurately labeled. Notice discovery was bounded, not exhaustive correction/retraction clearance. No paid research or institutional-access success is invented.
- Author self-review and maintained structural checks do not provide independent scientific sign-off. No universal mechanism, field efficacy, biosafety, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T232111Z-colony-morphology-bsla-assembly
kind: record
repository: culturebotai/TraitMech
title: 'Colony morphology: bounded BslA interfacial assembly'
started_at: '2026-12-13T22:03:19Z'
finished_at: '2026-12-13T23:21:11Z'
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
summary: Assess a representative bacterial path from BslA through interfacial assembly
  to wrinkled colony architecture, with the assembly-to-architecture contribution
  and unresolved physical mediation explicit.
source:
  git_revision: 3dfedf04781890da282d4a7d28f181c488b863a0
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
    sha256: 0f7718f64f068844597f20d56629ca329d3a46c95aaeb326320263eb8b6c760c
    role: context
  - path: app/dashboard/priority.json
    sha256: 8ad832b2aa5ce60f9a2909670ea7843fad4a0663ec2276196d731e2ea9d19a4d
    role: context
  - path: app/discussions/data.js
    sha256: d9b389331af2c11d0a4b6496be3ae6a3f879acd7f285afc1755ddae4f6d10fb2
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/expansion_driven_sliding_motility.yaml
    sha256: 3b4956f454227f6a19f635fc138f0e8b21163120da1b02205c26c31febd391fd
    role: context
  - path: data/traits/other/colony_morphology.yaml
    sha256: 02a131c2b229cbba250a297e6a41d31c37445b9ec45b8632464be5240f585316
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
  - path: history/records/colony_morphology/2026-12-13T225925Z-codex-dd5a91.yaml
    sha256: 46413e72d1855a839e139b5e940612bfc2d6f24b0c21a3351f71ffd4dfc4f40e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: cf54ab5fddac9b6f3c604cf6d3a87064b39840544727b93de6c75fa6e9984187
    role: context
  - path: pages/category/other.html
    sha256: e87a069390c287352c3e57029087ffdad9b5a91350332f9369d884e9bb5db633
    role: context
  - path: pages/data/traits.json
    sha256: c7acf0014c876b63098546b4cc91c6e4ee6b34d8e8bcfe8d58b456b59085511b
    role: context
  - path: pages/traits/other/colony_morphology.html
    sha256: 77ece3caffc9a914a0afa3473b119f2dc76dec3f78fd4bda915704952fe188a7
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: fcc799b68601ca499adc55731d1042c374672a48f709f6cdce250fb6e92ea0eb
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 2ce0c28951e8ce469b288fa09d512a24aaddc462ef0e2e3bf4f23a443ccfaabe
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 3a7442f434fd5fade3fac33f0f438bf870c0bea52077af82f7404b79b8a07343
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 8cc44428b7ba10dca8305e74bc28bff75a49ba874fa35339c879490010d40744
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: faa883cb40be607963d9a7fe480a11876e6ab150ecd37bcb9c5d30272b0b3952
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f4c015a4e799ac10da52eae49f3abfc3f958808bb3d95de866418d52dcbf11e0
    role: context
  - path: research/colony_morphology-causal-research-2026-12-13.md
    sha256: 5e316556fcbdeb5cca9f131b184e21bcf6037ce937463abcc2fa84991a3b04f0
    role: context
  - path: research/colony_morphology-causal-sources-2026-12-13.json
    sha256: 4979ba766909cb007f1ce89a8cb150d245f1f8a6cbf6dca0dfb86ac72e43b984
    role: context
  - path: research/traits/ecology/biofilm_formation-deep-research-falcon.md
    sha256: 4cb06b719efcf8d2ba0441b6e6b07ad3530feaba66ddd3a8598044b278ff6cce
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
- target_id: METPO:1007062
  path: data/traits/other/colony_morphology.yaml
  label: colony morphology
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole maintained record, three nodes and two edges, one protein reference
    and one condition-qualified bacterial example, definition/evidence, open discussion,
    history and affected products.
  selection: One whole microbial phenotype record; no graph node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1007062
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: Complete2013 and2023 supplementary PDFs, the 2023 strain Table S2, unselected
      original figure pixels, full 2017 plasmid/primer tables and raw datasets were
      unavailable or outside the documented inspection scope.
  - target: Universal morphology mechanism and exact physical mediation
    reason: Other colony descriptors, species-wide phenotypes, exact in-vivo force
      transmission, atomistic packing, direct TasA binding and bilayer formation are
      not established by this representative graph.
  - target: Exhaustive ontology and notice surveillance
    reason: Specific locked ontology candidates and bounded notice discovery were
      inspected without asserting exhaustive absence or complete current correction/retraction
      clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1007062
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - METPO:1007062
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - METPO:1007062
  command: uv run --offline python .temp/causal-20261210/inspect_cmorph_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - METPO:1007062
  command: uv run --offline python .temp/causal-20261210/verify_cmorph_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fifteen native objects, exact local library receipts and nine bounded excerpts
    verified with representation limits.
  target_ids:
  - METPO:1007062
  command: uv run --offline python .temp/causal-20261210/refine_cmorph_candidate.py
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
  - METPO:1007062
  command: uv run --offline python .temp/causal-20261210/check_cmorph_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed BslA reference protein passed the live audit with explicit
    historical construct limits.
  target_ids:
  - METPO:1007062
  command: uv run --offline python .temp/causal-20261210/run_cmorph_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.1306390110
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3746881/
  accessed_at: '2026-12-13T22:44:43.497712Z'
  support: supports
  summary: Main scientific text through short main Methods and acknowledgments/footnotes,
    complete captions1–7; first8 references. Remaining references, full SI methods,
    movies and original figure pixels not yet inspected.
  snapshot_sha256: 4821c3f5d00b078f96461e4cbb8c8b15a140319457b759e1abbd99679e1a4176
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1073/pnas.1516042112
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4586836/
  accessed_at: '2026-12-13T22:44:43.500194Z'
  support: supports
  summary: Complete correction notice, corrected Figure6/FigureS5 captions and complete
    TablesS2/S3 including strain/plasmid/primer inventory. Original figure pixels
    not yet inspected.
  snapshot_sha256: 9ced235b44251921a17bda57974c162fb8c9efbc6f0e26d39226d0f47e45171a
- evidence_id: source-3
  kind: database
  reference: source:uniprot:P71014-json
  locator: https://rest.uniprot.org/uniprotkb/P71014.json
  accessed_at: '2026-12-13T22:44:43.501209Z'
  support: context_only
  summary: Native identity, entry/sequence versions, organism, names, genes, complete
    sequence/features/comments and selected PDB/Proteomes/GO/InterPro cross-references.
    Reference bibliographies and all other cross-reference records were not individually
    reassessed.
  snapshot_sha256: c6ad17dc89cc024c54be615c70bdcf66f69cc6eb70c60e8d7806be68718e42b3
- evidence_id: source-4
  kind: primary_source
  reference: source:pnas:1516042112-fig6
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0ead/4586836/42db0dca4b53/pnas.1516042112fig06.jpg
  accessed_at: '2026-12-13T22:44:43.502893Z'
  support: supports
  summary: Complete original JPEG visually inspected, with the corresponding native
    HTML caption. No image quantification or access to underlying measurements is
    claimed.
  snapshot_sha256: 06085127e6243bb0a0dea5467c08a386f2d5b1d12481b40baf3a4d22ad8e2c42
- evidence_id: source-5
  kind: primary_source
  reference: source:pnas:1306390110-fig7
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/448c/3746881/a54932de9873/pnas.1306390110fig07.jpg
  accessed_at: '2026-12-13T22:44:43.504219Z'
  support: supports
  summary: Complete original JPEG visually inspected, with the corresponding native
    HTML caption. No image quantification or access to underlying measurements is
    claimed.
  snapshot_sha256: cada8c00651981b0e81217021917e6b83a322552f63e90abda62e133af8d8e52
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1073/pnas.2312022120
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7615278/fullTextXML
  accessed_at: '2026-12-13T22:44:43.505796Z'
  support: supports
  summary: Native abstract, complete IntroductionS1, all ResultsS3–S9 including captions1–5,
    complete DiscussionS10 including Outlook and Figure6, all main MethodsS12 and
    data availabilityS26. Supplemental PDF, original pixels, source simulations/raw
    measurements and bibliography are not yet assessed. The native author-manuscript
    license differs from the final published PDF license discovered separately.
  snapshot_sha256: 34be45aff6e57e8905a6d1c3ba053e8ba7b81be6ed2b7d197d56c963e9b01213
- evidence_id: source-7
  kind: primary_source
  reference: source:asm:colony-morphology-protocol-pdf
  locator: https://asm.org/asm/media/protocol-images/colony-morphology-protocol.pdf
  accessed_at: '2026-12-13T22:44:43.507349Z'
  support: supports
  summary: All seven native PDF pages read as text, including descriptive theory/procedure,
    figure captions, conditions and review statement. Rendered pages2–4 visually inspected.
    Figure1 rightmost labels are clipped in the source rendering; no missing labels
    are inferred. Original PDF retained.
  snapshot_sha256: 5b2bd9dbcd446864128534d8e59e13ce8d6f7667b3fdebeac6dc8df17609a0d9
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1073/pnas.1707687114
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5544334/
  accessed_at: '2026-12-13T22:44:43.509723Z'
  support: supports
  summary: Native abstract/Significance/Introduction, Results including complete TablesS1/S2
    and main/supplemental figure captions, complete Discussion/main Methods and complete
    embedded SI Methods. Plasmid/primer TablesS3/S4 and reference bibliography were
    not fully assessed; original figure pixels and raw data remain uninspected at
    this stage.
  snapshot_sha256: 0e6a7efd0e9c5ba7cda81a68411b4c51b74ea7067985926357dfb3e8dfb8d3a0
- evidence_id: source-9
  kind: primary_source
  reference: source:pnas:1707687114-fig1
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7956/5544334/49526631d887/pnas.1707687114fig01.jpg
  accessed_at: '2026-12-13T22:44:43.512456Z'
  support: supports
  summary: Complete original JPEG visually inspected with native full captions and
    corresponding main/embedded SI Methods. No new densitometry, contact-angle, CD
    or TEM analysis is claimed.
  snapshot_sha256: e44bfab3bac7cc9bbcce36640ce42383032edb8056eb8e46ab71b7b5a74929d0
- evidence_id: source-10
  kind: primary_source
  reference: source:pnas:1707687114-sfig2
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7956/5544334/4ca059715710/pnas.1707687114sfig02.jpg
  accessed_at: '2026-12-13T22:44:43.515414Z'
  support: supports
  summary: Complete original JPEG visually inspected with native full captions and
    corresponding main/embedded SI Methods. No new densitometry, contact-angle, CD
    or TEM analysis is claimed.
  snapshot_sha256: cd9850f6c4ba744e796170bd697523ace4faf73fa59f4c02be5c16cf6117cef2
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1073/pnas.2312022120
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7615278/
  accessed_at: '2026-12-13T22:44:43.517632Z'
  support: supports
  summary: Native published-format metadata/license; structural-model paragraphs and
    full Figure4 caption; mutation and engineering Results with Figure5 caption; complete
    Discussion/Outlook and all main Methods. Earlier Results/Introduction are assessed
    separately in the author-manuscript XML. Full supplemental PDF and raw data are
    unavailable, not reviewed. Requested canonical PMC7615278 HTML contains PMC10636309
    asset links; no unrecorded HTTP redirect is asserted.
  snapshot_sha256: aebf78382330d4d06c1e002f34b11cb70fcb79792e5d5cd0f1ac9e2fecc88718
- evidence_id: source-12
  kind: primary_source
  reference: source:pnas:2312022120-fig4
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/18e3/10636309/c2771dbbfa01/pnas.2312022120fig04.jpg
  accessed_at: '2026-12-13T22:44:43.519133Z'
  support: supports
  summary: All original JPEG panels visually inspected with complete native published
    caption and corresponding Results/main Methods. Native panel lettering partly
    overlaps at the upper left; phenotype labels, plots and principal comparisons
    remain legible. No new quantitative image analysis or raw-data replication.
  snapshot_sha256: 8eea5c3f40f45a4e7b671d119958a384741f8f0292f0a6d808e82bac0a89d7a1
- evidence_id: source-13
  kind: primary_source
  reference: source:pnas:2312022120-fig5
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/18e3/10636309/2a56935e3a97/pnas.2312022120fig05.jpg
  accessed_at: '2026-12-13T22:44:43.521522Z'
  support: supports
  summary: All original JPEG panels visually inspected with complete native published
    caption and corresponding Results/main Methods. Native panel lettering partly
    overlaps at the upper left; phenotype labels, plots and principal comparisons
    remain legible. No new quantitative image analysis or raw-data replication.
  snapshot_sha256: 2085f2cee2d43e0acc61a48f2f03c1c5fd9b062f789c20a8fd17889de34b9ea5
- evidence_id: source-14
  kind: database
  reference: source:ena:CP020102-embl
  locator: https://www.ebi.ac.uk/ena/browser/api/embl/CP020102
  accessed_at: '2026-12-13T22:44:43.579558Z'
  support: context_only
  summary: Freshly reread cached ENA source header and selected yuaB CDS, plus the
    complete cached IPR034650 response; current P71014 sequence compared. Other genome
    CDSs were not reassessed.
  snapshot_sha256: 384130355b5ca5225de0ba508c6c200822a0f96298ab55934243d7d027808c82
- evidence_id: source-15
  kind: database
  reference: source:interpro:IPR034650-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR034650/
  accessed_at: '2026-12-13T22:44:43.580836Z'
  support: context_only
  summary: Freshly reread cached ENA source header and selected yuaB CDS, plus the
    complete cached IPR034650 response; current P71014 sequence compared. Other genome
    CDSs were not reassessed.
  snapshot_sha256: b97f876b6b93abe2dcf36b5bb53aa22861afba4c2aa1581136d9f4c5991a2453
assessments:
- assessment_id: identity
  area: identity
  topic: A descriptive phenotype with a qualified bacterial example
  outcome: supported
  summary: The unchanged METPO phenotype covers macroscopic colony characteristics.
    Fresh native ASM evidence supports that descriptive boundary. The representative
    NCIB3610-derived wrinkled architecture is one instantiation, not a universal explanation
    for all morphology descriptors. Defined medium, temperature, duration and induction
    are retained; colony, pellicle, water-repellency, sporulation and sliding outcomes
    remain separate.
  target_ids:
  - METPO:1007062
  evidence_ids:
  - source-7
  - source-11
  - source-14
- assessment_id: assembly
  area: graph
  topic: BslA supports interfacial assembly; edge 0
  outcome: supported
  summary: Native 2013 text reports purified recombinant protein film formation and
    distinct in-vivo colony localization. The protein-to-process predicate expresses
    a positive upstream/within contribution, avoiding a narrow molecular-function
    subunit relation. Original2013 Figure 7 is explicitly a model, not an experimental
    film image. Revised2023 interfaces support an assembly mechanism, while exact
    atomic packing remains a model.
  target_ids:
  - METPO:1007062
  evidence_ids:
  - source-1
  - source-5
  - source-6
  - source-11
- assessment_id: architecture
  area: graph
  topic: Assembly contributes to architecture; edge 1
  outcome: supported
  summary: D1 and D2 variants weaken recombinant films, but D1 retains colony architecture
    and D2 reduces wrinkling; both retain nonwetting surfaces. Engineered YweA D1+
    improves film properties and partly rescues architecture, and addition of CxC
    produces fuller rescue. These complementary perturbations support a qualified
    contribution across assays, not necessity of every interface, exclusive causation
    or sufficiency. Native Figures 4/5 and main Methods were inspected; the complete
    2023 supplemental table remains unavailable.
  target_ids:
  - METPO:1007062
  evidence_ids:
  - source-6
  - source-11
  - source-12
  - source-13
- assessment_id: correction-and-controls
  area: evidence
  topic: Corrected L77D and genetically separable outcomes constrain the path
  outcome: supported
  summary: The 2015 notice establishes that the original L77D stock encoded wild-type
    protein; corrected Figure 6 and Tables S2/S3 supersede that result. L76K retains
    nonwetting behavior with deficient architecture. The 2017 double-cysteine/truncation
    variants retain architecture while losing water repellency; original Figures 1/S2
    and embedded SI Methods support those controls. Oxidative/reducing blot processing
    and separate recombinant conditions prevent claims about undisturbed in-vivo oligomer
    populations or universal contact-angle-to-shape causation.
  target_ids:
  - METPO:1007062
  evidence_ids:
  - source-2
  - source-4
  - source-8
  - source-9
  - source-10
- assessment_id: reference-grounding
  area: grounding
  topic: A sequence-matched reference with distinct experimental constructs
  outcome: supported
  summary: Reviewed P71014 entry 130/sequence 2 is strain 168, paired with its actual
    taxon and proteome. Full 181-residue equality with cached native NCIB3610 CDS
    AQZ91992.1 was recomputed; it does not resequence the assay stocks or engineered
    constructs. IPR034650 includes YweA/BslB and is broader than exact BslA. Candidate
    GO assembly/polymerization/biofilm terms are broader than the qualified interfacial
    step, so reviewed labels remain. The terminal trait uses existing METPO:1007062.
  target_ids:
  - METPO:1007062
  evidence_ids:
  - source-3
  - source-14
  - source-15
- assessment_id: scope
  area: completeness
  topic: The represented mechanism remains distinct from a complete morphology theory
  outcome: supported
  summary: Three nodes and two connected directed edges capture one evidence-supported
    contribution. Additional matrix components and physical growth processes remain
    relevant. Exact in-vivo mediation, direct TasA interaction, a covalent-dimer bilayer
    and other morphology descriptors stay open in the discussion. Different2013/2017/2023
    drop-compression conditions and source residue/needle wording are retained rather
    than silently harmonized. A completed assessment of this bounded graph is not
    a claim that every biological mechanism is known.
  target_ids:
  - METPO:1007062
  evidence_ids:
  - source-1
  - source-8
  - source-11
- assessment_id: provenance
  area: provenance
  topic: Native versions, scoped visual inspection and verified products
  outcome: supported
  summary: 'Fifteen native objects include alternate article versions, figures and
    registry records, not fifteen independent experiments. Thirteen new registrations
    and two cached reuses retain actual receipts: current publication counts are {''pending'':
    14, ''shared'': 1}. Nine literal excerpts verify, including shortened ASM excerpts.
    Failed XML/PDF/archive routes and download-page HTML are preserved as access evidence,
    not scientific content. Guarded curation/history, maintained products, focused
    live protein validation and exact-source QC passed. This is author self-review
    with SEEDED status preserved.'
  target_ids:
  - METPO:1007062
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
findings: []
actions: []
links:
- research/colony_morphology-causal-sources-2026-12-13.json
- research/colony_morphology-causal-research-2026-12-13.md
- history/records/colony_morphology/2026-12-13T225925Z-codex-dd5a91.yaml
limitations:
- 'One representative bacterial mechanism is added: BslA supports interfacial protein
  assembly, which contributes to the wrinkled architecture of specified NCIB3610-derived
  colony biofilms. This does not explain all colony morphology descriptors, all biofilm
  mechanisms or all microbial taxa.'
- The assembly-to-architecture relation integrates separate genetic and biophysical
  experiments. It is a contributory mechanistic inference, not direct measurement
  of force transmission in living colonies, exclusive causation or sufficiency. Other
  matrix components remain required.
- Hobley 2013 recombinant film formation and colony immunolocalization support assembly
  and location, respectively. Figure 7 is a schematic model, not an experimental film
  image. Main scientific text/captions were read; the complete 2013 supplement and
  original film-figure pixels were unavailable or uninspected. Modified crystallographic
  BslA and recombinant truncations differ from full-length reference protein.
- The 2015 correction supersedes the original L77D result because the original stock
  encoded wild-type BslA. Corrected Figure 6 and Tables S2/S3 support the defective
  authentic L77D variant. L76K has near-null architecture while remaining nonwetting.
  No superseded L77D conclusion is used.
- Arnaouteli 2017 cysteine double-mutant and truncation variants retain complex architecture
  while losing nonwetting behavior. Original Figures 1/S2, complete Tables S1/S2,
  main text and embedded SI Methods were inspected; plasmid/primer Tables S3/S4 were
  not fully assessed. CuPhe/DTT processing precedes oligomer blots; these are not
  an undisturbed spatial oligomer census. Oxygen/redox profiles and dye passage do
  not trace nutrient flux.
- Arnaouteli 2023 D1 and D2 substitutions both weaken recombinant films, but only
  D2 substantially changes colony architecture; both remain nonwetting. Engineered
  YweA D1+ improves film properties and partly rescues architecture, while adding
  CxC improves rescue. Sporulation is a separate maturation proxy. NRS2299 is complementation,
  distinct from unmodified NCIB3610.
- The 2023 lattice integrates crystal packing, modeled interfaces, MD and low-resolution
  TEM. Only two of four proposed interfaces are characterized. Exact atomic packing
  in vivo, direct TasA binding, bilayer formation and other matrix-partner specificity
  remain unresolved. Lateral contacts differ from C-terminal disulfide oligomers.
- The 2023 author-manuscript XML carries CC BY4.0; the published-format native HTML
  carries CC BY-NC-ND4.0. These are separately preserved versions, not assumed byte-identical.
  Requested PMC7615278 HTML references PMC10636309 assets; no unrecorded HTTP redirect
  is claimed. Original Figures 4/5 were viewed; the full supplementary PDF/strain
  Table S2 and raw datasets were not obtained.
- Source discrepancies remain visible:2017 truncation/production residue ranges and
  a duplicated Table S1 mutant label;2023 printed1.83nm needle diameter and Asn135/Asp135
  wording. These are not silently repaired. Recombinant wrinkle-relaxation withdrawal
  volumes differ:5uL in 2013,7uL in 2017 and10uL in 2023. No quantitative cross-assay
  equivalence is imposed.
- Reviewed P71014 entry 130/sequence 2 remains strain 168. All 181 residues match
  preserved NCIB3610 CP020102.1 CDS AQZ91992.1, B4U62_16805. Sequence equality does
  not authenticate the experimental stocks, engineered substitutions or truncations.
  The broad YuaB-like InterPro family includes YweA/BslB and is not exact BslA identity.
  GO candidates are broader than the qualified assembly step. The phenotype uses the
  existing active METPO identity; no identifier is minted.
- ASM descriptive evidence was freshly checked in the native seven-page PDF, including
  rendered pages 2–4. Figure 1 rightmost labels are clipped in the source image and
  were not inferred. Definitions, identifiers, hierarchy and SEEDED status remain
  unchanged; adding a graph does not imply status promotion.
- 'Fifteen native objects comprise four publication bodies including alternate versions,
  a correction notice, selected figure assets, the ASM protocol and registry/genome
  responses; they are not fifteen independent experiments. Nine excerpt occurrences
  verify within per-source quotation limits. Actual current library receipt counts
  are {''pending'': 14, ''shared'': 1}. Thirteen objects were newly registered and
  two were verified cached reuses; Only objects with verified shared receipts are
  reported shared.'
- Failed public XML/PDF/archive routes are retained. Nominal2013 and2023 PMC PDF URLs
  returned download-page HTML and were rejected as scientific content; no challenge
  was executed. Earlier CBORG Tavily/Valency and Context7 budget failures remain accurately
  labeled. Notice discovery was bounded, not exhaustive correction/retraction clearance.
  No paid research or institutional-access success is invented.
- Author self-review and maintained structural checks do not provide independent scientific
  sign-off. No universal mechanism, field efficacy, biosafety, PR or merge is claimed.
tags:
- microbiology
- colony-morphology
- BslA
- biofilm-matrix
- primary-evidence
```
