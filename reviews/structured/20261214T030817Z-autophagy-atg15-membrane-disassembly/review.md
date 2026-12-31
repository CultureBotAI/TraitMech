# Autophagy: Atg15-dependent membrane disassembly in yeast

- Review: 20261214T030817Z-autophagy-atg15-membrane-disassembly
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T01:33:33Z
- Finished UTC: 2026-12-14T03:08:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the representative Atg15 membrane-disassembly branch while separating lipid hydrolysis, membrane access, downstream proteolysis and whole-cell autophagy.

## Scope And Provenance

Whole maintained record read; every node and edge of the new four-node/three-edge graph assessed, with one native protein reference, discussions, histories and products. Fresh source verification covers seven new excerpts and the original 1992 excerpt; four other existing evidence entries remain historical. One qualified YPH499 laboratory example was assessed separately from the Atg15 enzyme experiments.

Selection: One microbial autophagy record; no sampling of the represented mechanism.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2ec9f2954268a7f016910097c2b52a181f8431d0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000638 | data/traits/physiology/autophagy.yaml | maintained | autophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000638 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000638 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000638 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000638 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000638 | Fifteen native objects, actual publication receipts, seven new excerpts and one reverified legacy excerpt verified with representation limits. |
| candidate-science | passed | True | traitmech:000638 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000638 | One reviewed S288c Atg15 reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### A representative late branch within the broader phenotype

identity: supported. Targets: traitmech:000638.

The unchanged definition includes microbial degradation of self and nonself material and broader macro/microautophagy routes. The Atg15 branch exemplifies late vacuolar membrane handling without redefining all autophagy as rapamycin-induced or Atg15-dependent. GO0006914 supplies broad process context, not an exact phenotype synonym. The original 1992 definition source was freshly read; four other legacy evidence sources remain historical.

### Atg15 enables assayed glycerophospholipase activity; edge0

graph: supported. Targets: traitmech:000638.

Deletion/complementation, S332A controls and Figures5/S4 lipid assays support Atg15-linked phospholipid hydrolysis. Immunopurified processed eluates contain multiple species and are not homogeneous recombinant enzyme. The broad GO0004620 identity is source-qualified to phospholipase-B-like turnover under the tested conditions; no registry triglyceride reaction, universal specificity or molar catalytic rate is asserted.

### Hydrolysis contributes to membrane disassembly; edge1

graph: supported. Targets: traitmech:000638.

Figure6B tests protected isolated-body cargo after incubation with active or S332A eluates and subsequent exogenous proteinaseK. Active Atg15-dependent membrane opening allows access for that protease. This connects lipid turnover to membrane disassembly while keeping the added protease and preparation limits explicit. RO0002418 allows the molecular function to occur within membrane breakdown; it does not require a fully separate preceding process. S5 preparation-name and liposome-size limitations remain recorded.

### Late membrane breakdown contributes to the phenotype; edge2

graph: supported. Targets: traitmech:000638.

The isolated-body result is placed in the cellular autophagy context supported by Figure2/S2 controls. The confers edge denotes a contribution within a functioning autophagic system, not sufficient reconstitution of the entire pathway. Cargo proteolysis is not assigned to Atg15; free GFP, Ape1 maturation and loss of protection do not by themselves measure complete cargo recycling. A separately cited 1992 whole-cell study supports the qualified YPH499 laboratory example; it does not prove complete cargo mass balance or every represented Atg15 molecular step.

### Protease-dependent activation is contextual rather than an invented cleavage chain

completeness: supported. Targets: traitmech:000638.

PEP4/PRB1 deletions, processed forms and CPY-targeting controls separate delivery from activation but do not individually reconstitute native cleavage sites or order. Figure6C remains a model. The separate Watanabe abstract uses a Chaetomium fragment and engineered HRV3C cleavage, which are not transferred to S. cerevisiae. The2026 abstract adds simulations and mutational membrane-recognition evidence without establishing an experimentally solved atomic structure. Full follow-up Methods and figures remain uninspected.

### One native Atg15 reference remains distinct from experimental stocks

grounding: supported. Targets: traitmech:000638.

Reviewed P25641 entry180/sequence2, taxon559292 and proteomeUP000002311 identify a520-aa S288c reference. The TableS1/S2 X2180-1B-derived SMY345, SMY491 and SMY492 constructs serve different body/enzyme-control roles. Native position checks do not authenticate complete stock sequences. IPR050805 is accepted for family identity, with unchecked LLM functional text excluded. IPR033819 is a domain and is rejected as whole-Pep4 identity. The focused live protein audit passes.

### All represented primary assays retain their original limits

evidence: supported. Targets: traitmech:000638.

Complete main text/Methods, original Figures1-6/S1-S5 and every stored strain/plasmid table row were inspected. Native alias, membrane-coordinate, preparation-caption and reporter-wording discrepancies are not silently repaired. ZIP/XML spreadsheet inspection is not rendering or recalculation. Excluded primers, raw constructs, source-data files and videos remain explicit. Assay timing and normalization are retained without treating Pho8 normalization as equal enzyme molarity.

### New source verification and exact-source checks

provenance: supported. Targets: traitmech:000638.

Fifteen native objects include two representations of the original 1992 study and a reused species-taxonomy response. Seven new excerpts and one legacy excerpt verify; four other old evidence entries remain historical. Actual publication counts are {'pending': 14, 'shared': 1}; pending is not shared. Guarded curation, both histories, maintained regeneration, scoped products and exact-source full QC passed. This is author self-review with PROPOSED status retained.

### Whole-cell evidence supports a qualified YPH499 example

evidence: supported. Targets: traitmech:000638.

All eleven original 1992 PDF pages, Figures 1-8 and Tables I-IV were inspected. Figure 7 combines body disappearance after inhibitor removal with refeeding, and Figure 8 compares released radiolabel with prb1 disruption and PMSF controls. These complementary observations support degradation beyond inhibited-body accumulation. They do not yield complete cargo mass balance, a specific released chemical species, a precise rate, natural-isolate prevalence or S288c stock authentication. Medium-name discrepancies, the absence of stated Figure 8 replicate/error-bar information and the indirect endpoint remain explicit. Active species taxonomy supplies identity only.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1083/jcb.202306120; https://pmc-oa-opendata.s3.amazonaws.com/PMC10622257.1/PMC10622257.1.xml?md5=3a709fe70223ad9d8d8702ce182c88fc | supports | Complete native scientific abstract, Introduction, Results s3-s9, Discussion s10-s14, Methods s15-s29, main and supplemental figure captions, supplemental inventory, funding and conflict statement were read. The short teaser is distinguished from the scientific abstract. Reference entries were not independently verified as primary evidence. This canary contains native XML and derived reading text only. Original PDF, figure pixels, TablesS1-S3, source-data PDFs, videos, raw records and review history have not yet been acquired or inspected. |
| source-2 | doi:10.1083/jcb.202306120; https://pmc-oa-opendata.s3.amazonaws.com/PMC10622257.1/PMC10622257.1.pdf?md5=6e2f6b6a0072c3e5efdf63bc264507e6 | supports | Original publisher PDF cover/DOI/license, all six main figures and five supplemental figures visually inspected on pages1,3,5,6,7,9,10,17-21, with captions cross-checked against the complete native main-text reading. No source-data PDFs, videos or review history inspected. |
| source-3 | source:autoph-kagohashi2023:table-s1; https://pmc-oa-opendata.s3.amazonaws.com/PMC10622257.1/JCB_202306120_TableS1.xlsx?md5=e9ebe05e65453971690e1e278203c0b3 | supports | All nonempty cells of the original Table S1 workbook were read with cell addresses, stored values, formulas, sheet visibility and merge metadata retained. Native ZIP integrity and advertisedMD5/localSHA256 verified. No spreadsheet rendering, editing or recalculation. |
| source-4 | source:autoph-kagohashi2023:table-s2; https://pmc-oa-opendata.s3.amazonaws.com/PMC10622257.1/JCB_202306120_TableS2.xlsx?md5=dd054807198a2ea4c9160a4ceaeb83da | supports | All nonempty cells of the original Table S2 workbook were read with cell addresses, stored values, formulas, sheet visibility and merge metadata retained. Native ZIP integrity and advertisedMD5/localSHA256 verified. No spreadsheet rendering, editing or recalculation. |
| source-5 | source:autoph-watanabe2023:pubmed-metadata; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=38118441&amp;retmode=xml | supports | Native PubMed title, publication/article dates, scientific abstract, DOI/PMID identifiers and competing-interest statement inspected. No complete article body, original figures, exact constructs or supplements inspected. |
| source-6 | source:autoph-kawamata2026:pubmed-metadata; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=42490378&amp;retmode=xml | supports | Native PubMed title, publication/article dates, scientific abstract, DOI/PMID identifiers and competing-interest statement inspected. No complete article body, original figures, exact constructs or supplements inspected. |
| source-7 | source:uniprot:atg15-pep4-prb1-reference-proteins-20261214; https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A559292%29+AND+%28reviewed%3Atrue%29+AND+%28gene_exact%3AATG15+OR+gene_exact%3APEP4+OR+gene_exact%3APRB1%29&amp;format=json&amp;size=25 | context_only | One original combined response contains three selected reference entries. Identity, audit/version metadata, sequence checksums and relevant residues, protein existence, functional comments, non-secondary-structure features, GO/InterPro/proteome/PDB links and citation identifiers/titles were inspected. Secondary-structure feature lists and referenced primary articles were not independently verified. |
| source-8 | source:interpro:IPR050805-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050805/ | context_only | Complete native entry metadata inspected: accession, type, name, hierarchy, descriptions and their LLM/check flags, members, cross-references and literature identifiers. Referenced literature and member sequence alignments were not independently inspected. |
| source-9 | source:interpro:IPR033819-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR033819/ | context_only | Complete native entry metadata inspected: accession, type, name, hierarchy, descriptions and their LLM/check flags, members, cross-references and literature identifiers. Referenced literature and member sequence alignments were not independently inspected. |
| source-10 | source:ols:GO0004620-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004620 | context_only | Native OLS term identifier, current nonobsolete status, label, definition, namespace, synonyms, alternative IDs, xrefs and definition citations inspected. Xrefs and cited literature were not followed as primary evidence. |
| source-11 | source:ols:GO0030397-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0030397 | context_only | Native OLS term identifier, current nonobsolete status, label, definition, namespace, synonyms, alternative IDs, xrefs and definition citations inspected. Xrefs and cited literature were not followed as primary evidence. |
| source-12 | source:ols:GO0006914-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006914 | context_only | Native OLS term identifier, current nonobsolete status, label, definition, namespace, synonyms, alternative IDs, xrefs and definition citations inspected. Xrefs and cited literature were not followed as primary evidence. |
| source-13 | doi:10.1083/jcb.119.2.301; https://pmc-oa-opendata.s3.amazonaws.com/PMC2289660.1/PMC2289660.1.pdf?md5=9a0db6f3ef04d9f2396b03784ef6dbc5 | supports | Complete primary article scientific text, Methods, TablesI-IV, all original Figures1-8, acknowledgments and publication dates read; all eleven scanned PDF pages visually inspected. The reference list is not independent primary-source verification. No raw data, stock sequencing or new quantitative image analysis. |
| source-14 | doi:10.1083/jcb.119.2.301; https://pmc-oa-opendata.s3.amazonaws.com/PMC2289660.1/PMC2289660.1.xml?md5=01530fcf370c654c07d277e0519a73e3 | supports | Native JATS title/identifiers/license and scientific abstract read. A nonempty body is present, but complete scientific reading and all figures were performed against the companion original PDF; the whole XML body is not independently verified. The retained definition-source excerpt is verified in the native abstract. |
| source-15 | source:uniprot:taxonomy-4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Complete native taxonomy JSON freshly read: active species4932 identity, names, lineage, strain list and statistics. Supplies species identity only, not phenotype, exact stock authentication or a natural-isolate claim. |

## Limits And Additional Notes

- One representative late membrane-disassembly branch is covered. Autophagosome formation, cargo selection, microautophagy, host defense and complete cargo hydrolysis/recycling remain outside the graph. The existing broad microbial definition, definition source, identifier, parent and PROPOSED status remain unchanged.
- Four earlier evidence entries retain their historical text and were not freshly source-verified. The original 1992 definition-source snippet was reverified against native JATS and its context reread in the complete original PDF. Seven newly added literal excerpts were verified, including five excerpts totaling 25 words from the main 2023 study. This is not fresh all-source verification for the whole record.
- The complete Kagohashi2023 main scientific text and Methods, all main and supplemental captions, original Figures1-6 and S1-S5, and all44 strain rows and26 plasmid entries in native TablesS1/S2 were inspected. TableS3 primers, source-data PDFs, videos, peer-review history and raw construct sequences were not inspected. The spreadsheets were read as original ZIP/XML structures with stored cells and formulas retained; artifact rendering/recalculation was unavailable and is not claimed.
- Experiments use X2180-1B-derived stocks cultured at30C and0.2micromolar rapamycin. Vacuoles use1h induction, isolated bodies6h, cellular imaging3h and Ape1 maturation2h. Atg15 enzyme eluates derive from SMY491 with internal3xFLAG after168, with SMY492 S332A control; SMY345 supplies isolated reporter-containing bodies. These are engineered preparations, not natural phenotype exemplars or authenticated full stock sequences.
- Atg15/S332A perturbations, phospholipid assays and isolated-body protease protection support the encoded branch. Active eluates expose cargo to subsequently added exogenous proteinaseK; Atg15 itself is not assigned proteolysis. Free GFP or Ape1 maturation does not establish complete cargo destruction or quantitative recycling. Immunopurified processed eluates contain multiple bands and are below Ponceau quantification, not a homogeneous recombinant catalytic component.
- Pep4/Prb1 dependence, delivery controls and processed forms support activation context but do not individually reconstitute native direct cleavage sites or order. Figure6C is a model. CPY-targeted Atg15 luminal-domain constructs separate vacuolar delivery from activation without establishing each proposed step.
- Glycerophospholipase activity is grounded broadly atGO0004620 and source-qualified to the tested phospholipase-B-like reactions. Lipid-assay pH6.9 and failure to detect TG/cholesteryl-ester turnover do not establish universal exclusive specificity. Pho8 normalization is not equal Atg15 molarity. Molecular-function-to-processRO0002418 permits hydrolysis within membrane disassembly; the phenotype edge is a scoped contribution in an operating autophagic system, not whole-pathway sufficiency.
- Original source inconsistencies remain explicit: paperAUT5/CVT1 versus registryAUT5/CVT17; paper transmembrane13-35 versus registry15-35; S5 panel/Methods processed-Atg15 preparation versus caption vacuolar lysate. GST-GFP orientation follows native figures/table without silently reversing one prose wording. GFPhy suffix is not assigned an unverified allele. S5 liposome-size results are not treated as a formal curvature-selectivity test.
- Native P25641 entry180/sequence2 is a reviewed520-aa S288c reference with taxon559292 and proteomeUP000002311; it does not authenticate X2180-1B constructs. D168/S332/R59/W466 are compatible reference positions. Current triacylglycerol registry annotation is not substituted for primary phospholipid evidence. IPR050805 supplies family identity only; its unchecked LLM description supplies no mechanism evidence. IPR033819 is a domain and is rejected as whole-Pep4 identity. Pep4/Prb1 native references are contextual and are not added as unsupported graph nodes.
- Watanabe2023 and Kawamata2026 were inspected through original DOI-matched scientific abstracts only. Chaetomium CtAtg15(73-475), HRV3C engineering and S159/V160 are not native S. cerevisiae processing sites. The2026 simulations and mutational tests update structural context without asserting an experimentally solved atomic structure. Their complete Methods, figures and exact constructs remain uninspected.
- Fifteen original objects comprise four representations/supplements of the main 2023 study, two abstract-only primary studies, one combined three-protein response, five identity/ontology responses, two representations of the original 1992 study and one reused native species-taxonomy response. Duplicate representations are not independent studies. Actual publication receipts are retained; pending objects are durable locally and are not reported shared.
- Cloud lookup failures and empty prefixes do not establish embargoes or global source absence. Retained CBORG budget failures are not successful current searches. No exhaustive correction/retraction clearance, paid research, independent scientific review, PR or merge is claimed.
- The complete original Takeshige 1992 PDF, all eleven scanned pages, Figures 1-8 and Tables I-IV were inspected. Native JATS identity, license, abstract and the selected excerpt were independently checked; its entire body was not independently reread. Reference-list sources were not independently retrieved.
- YPH499 is a listed auxotrophic PRB1-intact laboratory strain, not a natural isolate. Figure 7 combines PMSF removal and rich-medium refeeding: SG with 1 mM PMSF for 4 h, then fresh YEPD for 4 h. Body disappearance exceeds the reported limited cell division. Surrounding Results instead name SD(-N). Figure 8 compares released radiolabel with STY99 prb1::TRP1 and PMSF controls, but the Methods use S(-N) whereas Results use SG/SG(-N). These complementary results support a qualified degradative phenotype, without complete cargo mass balance, chemical speciation of released label, a precise rate or independent stock authentication.
- The 1992 paper does not supply a direct Atg15 activation chain. Inhibited or protease-deficient body accumulation, latent enzyme delivery and loss of acidification do not alone establish completed degradation. Figure 5 prints STY499 while other strain labels differ. Figure 3 inset scale is 100 nm in the original, despite an OCR 100 um rendering. The original radiolabel concentration is retained as printed, without correction or protocol reuse. Figure 8 lacks a stated panel replicate count and error bars.
- The reused active NCBI species identity NCBITaxon:4932 supports naming S. cerevisiae. It establishes neither the phenotype nor exact identity between YPH499, X2180-1B-derived experimental stocks and the S288c protein reference.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T030817Z-autophagy-atg15-membrane-disassembly
kind: record
repository: culturebotai/TraitMech
title: 'Autophagy: Atg15-dependent membrane disassembly in yeast'
started_at: '2026-12-14T01:33:33Z'
finished_at: '2026-12-14T03:08:17Z'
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
summary: Assess the representative Atg15 membrane-disassembly branch while separating
  lipid hydrolysis, membrane access, downstream proteolysis and whole-cell autophagy.
source:
  git_revision: 2ec9f2954268a7f016910097c2b52a181f8431d0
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
    sha256: a018003a2759cfca45182a8a2ab52dc14b7cd810bee91ec8efafe58e19f121d3
    role: context
  - path: app/dashboard/priority.json
    sha256: 36a4fc1d0345a7e740a9a4cd5d92eae1f380b8549ad4bc1b0981c8a5ae991a98
    role: context
  - path: app/discussions/data.js
    sha256: d9e0bc460dbca7ab7af9a84f809a0fe849426630b441f4d846ae845485690d59
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/autophagy.yaml
    sha256: 14df64a3e57454d8b5fb66d8318a36d7bd54cf9f7773fc650a330028f275577d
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
  - path: history/records/autophagy/2026-12-14T024402Z-codex-48dfe4.yaml
    sha256: 7891f4daa52a501256e2a4a74d07ad2aaf74ffa8fa4fd276e5a95ca1b366037e
    role: context
  - path: pages/browse.html
    sha256: e84546f9802b63e8a3934720a214e43ea26f35fac17826d9fa71b4dd20ceed06
    role: context
  - path: pages/category/physiology.html
    sha256: 73df28fc212b6966f7e17dee1791b3c253352d538fc5410ff3472f03d9cea18b
    role: context
  - path: pages/data/traits.json
    sha256: af69691b9886240d48cce1b80b4356e87770fef2663654dd8ed317544db00b5b
    role: context
  - path: pages/traits/physiology/autophagy.html
    sha256: 88d804b89bd063bd403b7189428b45f9cb5eb663fc9e9747d6e0cac85d67cd8b
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: c7aba96f46b99e0a789df3819269a64e4ea13bb25e95899da7496bbcf740b3f7
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0fed56a5828ddeef3b7bc1b71d6562965860919bc22042523cbafbacb8b2b74a
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 8bd1a43bbde9bcc84a5075ee940c6ac56447408d5db14a9c474b6ead03891c50
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1643869f53f9aca00c4d15911cb82949fccc80ee431cb58e815ba1747efcaef1
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: c471dfe594d2c69a205b9bf30b46373e00f059625b06bcccb9d8a7ae4af3eb4f
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 6e9fd60fd1e9f1b82d0f5fb5d8c5a0ce771554de5c198f05188961f83b33d874
    role: context
  - path: research/autophagy-causal-research-2026-12-13.md
    sha256: e9dd66232a489401a5c489d45f30604988c94df3d8491867594b5840df11f300
    role: context
  - path: research/autophagy-causal-sources-2026-12-13.json
    sha256: 7fab32e12d51e157fd5ece0e7b09ec3cda22bc59bd8729cc7315848757c7f95e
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
- target_id: traitmech:000638
  path: data/traits/physiology/autophagy.yaml
  label: autophagy
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole maintained record read; every node and edge of the new four-node/three-edge
    graph assessed, with one native protein reference, discussions, histories and
    products. Fresh source verification covers seven new excerpts and the original
    1992 excerpt; four other existing evidence entries remain historical. One qualified
    YPH499 laboratory example was assessed separately from the Atg15 enzyme experiments.
  selection: One microbial autophagy record; no sampling of the represented mechanism.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000638
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Retained legacy source verification
    reason: Four pre-existing evidence entries remain unchanged without fresh source
      acquisition. The original 1992 source was reacquired and fully read.
  - target: Uninspected primary material
    reason: Kagohashi TableS3, source-data PDFs, videos, peer-review history and raw
      construct sequences; complete Watanabe2023 and Kawamata2026 Methods, figures
      and exact constructs.
  - target: Unrepresented mechanism claims
    reason: Initiation/cargo-selection routes, microautophagy, complete cargo recycling,
      native individual protease-cleavage sites/order and natural-isolate phenotype
      exemplars.
  - target: Exhaustive surveillance
    reason: Bounded web discovery and retained CBORG budget failures do not establish
      exhaustive literature or correction/retraction clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000638
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000638
  command: uv run --offline python .temp/causal-20261210/inspect_autoph_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000638
  command: uv run --offline python .temp/causal-20261210/verify_autoph_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fifteen native objects, actual publication receipts, seven new excerpts
    and one reverified legacy excerpt verified with representation limits.
  target_ids:
  - traitmech:000638
  command: uv run --offline python .temp/causal-20261210/verify_autoph_sources_v2.py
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
  - traitmech:000638
  command: uv run --offline python .temp/causal-20261210/check_autoph_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed S288c Atg15 reference passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000638
  command: uv run --offline python .temp/causal-20261210/run_autoph_protein_check_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1083/jcb.202306120
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10622257.1/PMC10622257.1.xml?md5=3a709fe70223ad9d8d8702ce182c88fc
  accessed_at: '2026-12-14T02:40:05.137945Z'
  support: supports
  summary: Complete native scientific abstract, Introduction, Results s3-s9, Discussion
    s10-s14, Methods s15-s29, main and supplemental figure captions, supplemental
    inventory, funding and conflict statement were read. The short teaser is distinguished
    from the scientific abstract. Reference entries were not independently verified
    as primary evidence. This canary contains native XML and derived reading text
    only. Original PDF, figure pixels, TablesS1-S3, source-data PDFs, videos, raw
    records and review history have not yet been acquired or inspected.
  snapshot_sha256: 671e2176450d8d4cb951d532adbc6cd827a4d621813bec9ce2e7d1bf686637ab
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1083/jcb.202306120
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10622257.1/PMC10622257.1.pdf?md5=6e2f6b6a0072c3e5efdf63bc264507e6
  accessed_at: '2026-12-14T02:40:05.189597Z'
  support: supports
  summary: Original publisher PDF cover/DOI/license, all six main figures and five
    supplemental figures visually inspected on pages1,3,5,6,7,9,10,17-21, with captions
    cross-checked against the complete native main-text reading. No source-data PDFs,
    videos or review history inspected.
  snapshot_sha256: bca082419c36a3465f04844c8120f43bf552f9b674190bf4f05762ef87d8028c
- evidence_id: source-3
  kind: primary_source
  reference: source:autoph-kagohashi2023:table-s1
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10622257.1/JCB_202306120_TableS1.xlsx?md5=e9ebe05e65453971690e1e278203c0b3
  accessed_at: '2026-12-14T02:40:05.190789Z'
  support: supports
  summary: All nonempty cells of the original Table S1 workbook were read with cell
    addresses, stored values, formulas, sheet visibility and merge metadata retained.
    Native ZIP integrity and advertisedMD5/localSHA256 verified. No spreadsheet rendering,
    editing or recalculation.
  snapshot_sha256: 9dae5ac243097b0f32379adcb1a2b535551678609b0f92b9bc70eccf3a42dc50
- evidence_id: source-4
  kind: primary_source
  reference: source:autoph-kagohashi2023:table-s2
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10622257.1/JCB_202306120_TableS2.xlsx?md5=dd054807198a2ea4c9160a4ceaeb83da
  accessed_at: '2026-12-14T02:40:05.193190Z'
  support: supports
  summary: All nonempty cells of the original Table S2 workbook were read with cell
    addresses, stored values, formulas, sheet visibility and merge metadata retained.
    Native ZIP integrity and advertisedMD5/localSHA256 verified. No spreadsheet rendering,
    editing or recalculation.
  snapshot_sha256: 2256e13c01276b941119cdf32b6d0de2e4e0c7b7b95ecc702c3727bbe94b63db
- evidence_id: source-5
  kind: primary_source
  reference: source:autoph-watanabe2023:pubmed-metadata
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38118441&retmode=xml
  accessed_at: '2026-12-14T02:40:05.194897Z'
  support: supports
  summary: Native PubMed title, publication/article dates, scientific abstract, DOI/PMID
    identifiers and competing-interest statement inspected. No complete article body,
    original figures, exact constructs or supplements inspected.
  snapshot_sha256: e8a5a1d763304ab16a277bb831677ab60941db66b46fa330c68dfb283c76c64a
- evidence_id: source-6
  kind: primary_source
  reference: source:autoph-kawamata2026:pubmed-metadata
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42490378&retmode=xml
  accessed_at: '2026-12-14T02:40:05.198121Z'
  support: supports
  summary: Native PubMed title, publication/article dates, scientific abstract, DOI/PMID
    identifiers and competing-interest statement inspected. No complete article body,
    original figures, exact constructs or supplements inspected.
  snapshot_sha256: 8c9a0da3fe8ccc26328ca250e5870c2f7ddd3cad7b2cf21d9f3c9c8e5a9d8946
- evidence_id: source-7
  kind: database
  reference: source:uniprot:atg15-pep4-prb1-reference-proteins-20261214
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A559292%29+AND+%28reviewed%3Atrue%29+AND+%28gene_exact%3AATG15+OR+gene_exact%3APEP4+OR+gene_exact%3APRB1%29&format=json&size=25
  accessed_at: '2026-12-14T02:40:05.201937Z'
  support: context_only
  summary: One original combined response contains three selected reference entries.
    Identity, audit/version metadata, sequence checksums and relevant residues, protein
    existence, functional comments, non-secondary-structure features, GO/InterPro/proteome/PDB
    links and citation identifiers/titles were inspected. Secondary-structure feature
    lists and referenced primary articles were not independently verified.
  snapshot_sha256: 18a9bd76f4416103488dd7293438e8212dad4f7027e013976cee613338ec9d58
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR050805-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050805/
  accessed_at: '2026-12-14T02:40:05.203843Z'
  support: context_only
  summary: 'Complete native entry metadata inspected: accession, type, name, hierarchy,
    descriptions and their LLM/check flags, members, cross-references and literature
    identifiers. Referenced literature and member sequence alignments were not independently
    inspected.'
  snapshot_sha256: 8a806eed0d40abcb8decdd39335c810f35b4c379f3557e04db038e582be8b136
- evidence_id: source-9
  kind: database
  reference: source:interpro:IPR033819-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR033819/
  accessed_at: '2026-12-14T02:40:05.205339Z'
  support: context_only
  summary: 'Complete native entry metadata inspected: accession, type, name, hierarchy,
    descriptions and their LLM/check flags, members, cross-references and literature
    identifiers. Referenced literature and member sequence alignments were not independently
    inspected.'
  snapshot_sha256: 4fd407af8ac033df799704c461560e19c5b1bc3ab021e296d2dec08f1fe5a970
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0004620-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004620
  accessed_at: '2026-12-14T02:40:05.206774Z'
  support: context_only
  summary: Native OLS term identifier, current nonobsolete status, label, definition,
    namespace, synonyms, alternative IDs, xrefs and definition citations inspected.
    Xrefs and cited literature were not followed as primary evidence.
  snapshot_sha256: c1b20777c5028125df91f6a179ec5164cbb03570855f57c0886da2464de725c3
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0030397-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0030397
  accessed_at: '2026-12-14T02:40:05.208190Z'
  support: context_only
  summary: Native OLS term identifier, current nonobsolete status, label, definition,
    namespace, synonyms, alternative IDs, xrefs and definition citations inspected.
    Xrefs and cited literature were not followed as primary evidence.
  snapshot_sha256: 4704105341792bde50b7f2b49cb8fa73e1bfa58e636371e8d67b362b81dc1e07
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0006914-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006914
  accessed_at: '2026-12-14T02:40:05.209791Z'
  support: context_only
  summary: Native OLS term identifier, current nonobsolete status, label, definition,
    namespace, synonyms, alternative IDs, xrefs and definition citations inspected.
    Xrefs and cited literature were not followed as primary evidence.
  snapshot_sha256: ff43959c3fd8a819717df045450057da738155f928a6265767cb91c0ec5a3a1e
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1083/jcb.119.2.301
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2289660.1/PMC2289660.1.pdf?md5=9a0db6f3ef04d9f2396b03784ef6dbc5
  accessed_at: '2026-12-14T02:40:05.263013Z'
  support: supports
  summary: Complete primary article scientific text, Methods, TablesI-IV, all original
    Figures1-8, acknowledgments and publication dates read; all eleven scanned PDF
    pages visually inspected. The reference list is not independent primary-source
    verification. No raw data, stock sequencing or new quantitative image analysis.
  snapshot_sha256: 5e3571d51a4cb0e611d652e354e22a623429fec499d3b7eabb21f63dcb6d3cef
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1083/jcb.119.2.301
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2289660.1/PMC2289660.1.xml?md5=01530fcf370c654c07d277e0519a73e3
  accessed_at: '2026-12-14T02:40:05.265654Z'
  support: supports
  summary: Native JATS title/identifiers/license and scientific abstract read. A nonempty
    body is present, but complete scientific reading and all figures were performed
    against the companion original PDF; the whole XML body is not independently verified.
    The retained definition-source excerpt is verified in the native abstract.
  snapshot_sha256: d9234befa5757085ce8dd6be2333dbe0c6a49f3ae59c87f8904818a0f51ceec2
- evidence_id: source-15
  kind: database
  reference: source:uniprot:taxonomy-4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-14T02:40:05.267146Z'
  support: context_only
  summary: 'Complete native taxonomy JSON freshly read: active species4932 identity,
    names, lineage, strain list and statistics. Supplies species identity only, not
    phenotype, exact stock authentication or a natural-isolate claim.'
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
assessments:
- assessment_id: identity
  area: identity
  topic: A representative late branch within the broader phenotype
  outcome: supported
  summary: The unchanged definition includes microbial degradation of self and nonself
    material and broader macro/microautophagy routes. The Atg15 branch exemplifies
    late vacuolar membrane handling without redefining all autophagy as rapamycin-induced
    or Atg15-dependent. GO0006914 supplies broad process context, not an exact phenotype
    synonym. The original 1992 definition source was freshly read; four other legacy
    evidence sources remain historical.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - source-1
  - source-12
- assessment_id: lipid-hydrolysis
  area: graph
  topic: Atg15 enables assayed glycerophospholipase activity; edge0
  outcome: supported
  summary: Deletion/complementation, S332A controls and Figures5/S4 lipid assays support
    Atg15-linked phospholipid hydrolysis. Immunopurified processed eluates contain
    multiple species and are not homogeneous recombinant enzyme. The broad GO0004620
    identity is source-qualified to phospholipase-B-like turnover under the tested
    conditions; no registry triglyceride reaction, universal specificity or molar
    catalytic rate is asserted.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - source-1
  - source-2
  - source-7
  - source-10
- assessment_id: membrane-barrier
  area: graph
  topic: Hydrolysis contributes to membrane disassembly; edge1
  outcome: supported
  summary: Figure6B tests protected isolated-body cargo after incubation with active
    or S332A eluates and subsequent exogenous proteinaseK. Active Atg15-dependent
    membrane opening allows access for that protease. This connects lipid turnover
    to membrane disassembly while keeping the added protease and preparation limits
    explicit. RO0002418 allows the molecular function to occur within membrane breakdown;
    it does not require a fully separate preceding process. S5 preparation-name and
    liposome-size limitations remain recorded.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - source-1
  - source-2
  - source-11
- assessment_id: phenotype-bridge
  area: graph
  topic: Late membrane breakdown contributes to the phenotype; edge2
  outcome: supported
  summary: The isolated-body result is placed in the cellular autophagy context supported
    by Figure2/S2 controls. The confers edge denotes a contribution within a functioning
    autophagic system, not sufficient reconstitution of the entire pathway. Cargo
    proteolysis is not assigned to Atg15; free GFP, Ape1 maturation and loss of protection
    do not by themselves measure complete cargo recycling. A separately cited 1992
    whole-cell study supports the qualified YPH499 laboratory example; it does not
    prove complete cargo mass balance or every represented Atg15 molecular step.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
- assessment_id: activation-boundary
  area: completeness
  topic: Protease-dependent activation is contextual rather than an invented cleavage
    chain
  outcome: supported
  summary: PEP4/PRB1 deletions, processed forms and CPY-targeting controls separate
    delivery from activation but do not individually reconstitute native cleavage
    sites or order. Figure6C remains a model. The separate Watanabe abstract uses
    a Chaetomium fragment and engineered HRV3C cleavage, which are not transferred
    to S. cerevisiae. The2026 abstract adds simulations and mutational membrane-recognition
    evidence without establishing an experimentally solved atomic structure. Full
    follow-up Methods and figures remain uninspected.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-6
- assessment_id: references-and-stocks
  area: grounding
  topic: One native Atg15 reference remains distinct from experimental stocks
  outcome: supported
  summary: Reviewed P25641 entry180/sequence2, taxon559292 and proteomeUP000002311
    identify a520-aa S288c reference. The TableS1/S2 X2180-1B-derived SMY345, SMY491
    and SMY492 constructs serve different body/enzyme-control roles. Native position
    checks do not authenticate complete stock sequences. IPR050805 is accepted for
    family identity, with unchecked LLM functional text excluded. IPR033819 is a domain
    and is rejected as whole-Pep4 identity. The focused live protein audit passes.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - source-7
  - source-8
  - source-9
  - source-3
  - source-4
- assessment_id: source-fidelity
  area: evidence
  topic: All represented primary assays retain their original limits
  outcome: supported
  summary: Complete main text/Methods, original Figures1-6/S1-S5 and every stored
    strain/plasmid table row were inspected. Native alias, membrane-coordinate, preparation-caption
    and reporter-wording discrepancies are not silently repaired. ZIP/XML spreadsheet
    inspection is not rendering or recalculation. Excluded primers, raw constructs,
    source-data files and videos remain explicit. Assay timing and normalization are
    retained without treating Pho8 normalization as equal enzyme molarity.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
- assessment_id: provenance
  area: provenance
  topic: New source verification and exact-source checks
  outcome: supported
  summary: 'Fifteen native objects include two representations of the original 1992
    study and a reused species-taxonomy response. Seven new excerpts and one legacy
    excerpt verify; four other old evidence entries remain historical. Actual publication
    counts are {''pending'': 14, ''shared'': 1}; pending is not shared. Guarded curation,
    both histories, maintained regeneration, scoped products and exact-source full
    QC passed. This is author self-review with PROPOSED status retained.'
  target_ids:
  - traitmech:000638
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
- assessment_id: laboratory-example
  area: evidence
  topic: Whole-cell evidence supports a qualified YPH499 example
  outcome: supported
  summary: All eleven original 1992 PDF pages, Figures 1-8 and Tables I-IV were inspected.
    Figure 7 combines body disappearance after inhibitor removal with refeeding, and
    Figure 8 compares released radiolabel with prb1 disruption and PMSF controls.
    These complementary observations support degradation beyond inhibited-body accumulation.
    They do not yield complete cargo mass balance, a specific released chemical species,
    a precise rate, natural-isolate prevalence or S288c stock authentication. Medium-name
    discrepancies, the absence of stated Figure 8 replicate/error-bar information
    and the indirect endpoint remain explicit. Active species taxonomy supplies identity
    only.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - source-13
  - source-14
  - source-15
findings: []
actions: []
links:
- research/autophagy-causal-sources-2026-12-13.json
- research/autophagy-causal-research-2026-12-13.md
- history/records/autophagy/2026-12-14T024402Z-codex-48dfe4.yaml
limitations:
- One representative late membrane-disassembly branch is covered. Autophagosome formation,
  cargo selection, microautophagy, host defense and complete cargo hydrolysis/recycling
  remain outside the graph. The existing broad microbial definition, definition source,
  identifier, parent and PROPOSED status remain unchanged.
- Four earlier evidence entries retain their historical text and were not freshly
  source-verified. The original 1992 definition-source snippet was reverified against
  native JATS and its context reread in the complete original PDF. Seven newly added
  literal excerpts were verified, including five excerpts totaling 25 words from the
  main 2023 study. This is not fresh all-source verification for the whole record.
- The complete Kagohashi2023 main scientific text and Methods, all main and supplemental
  captions, original Figures1-6 and S1-S5, and all44 strain rows and26 plasmid entries
  in native TablesS1/S2 were inspected. TableS3 primers, source-data PDFs, videos,
  peer-review history and raw construct sequences were not inspected. The spreadsheets
  were read as original ZIP/XML structures with stored cells and formulas retained;
  artifact rendering/recalculation was unavailable and is not claimed.
- Experiments use X2180-1B-derived stocks cultured at30C and0.2micromolar rapamycin.
  Vacuoles use1h induction, isolated bodies6h, cellular imaging3h and Ape1 maturation2h.
  Atg15 enzyme eluates derive from SMY491 with internal3xFLAG after168, with SMY492
  S332A control; SMY345 supplies isolated reporter-containing bodies. These are engineered
  preparations, not natural phenotype exemplars or authenticated full stock sequences.
- Atg15/S332A perturbations, phospholipid assays and isolated-body protease protection
  support the encoded branch. Active eluates expose cargo to subsequently added exogenous
  proteinaseK; Atg15 itself is not assigned proteolysis. Free GFP or Ape1 maturation
  does not establish complete cargo destruction or quantitative recycling. Immunopurified
  processed eluates contain multiple bands and are below Ponceau quantification, not
  a homogeneous recombinant catalytic component.
- Pep4/Prb1 dependence, delivery controls and processed forms support activation context
  but do not individually reconstitute native direct cleavage sites or order. Figure6C
  is a model. CPY-targeted Atg15 luminal-domain constructs separate vacuolar delivery
  from activation without establishing each proposed step.
- Glycerophospholipase activity is grounded broadly atGO0004620 and source-qualified
  to the tested phospholipase-B-like reactions. Lipid-assay pH6.9 and failure to detect
  TG/cholesteryl-ester turnover do not establish universal exclusive specificity.
  Pho8 normalization is not equal Atg15 molarity. Molecular-function-to-processRO0002418
  permits hydrolysis within membrane disassembly; the phenotype edge is a scoped contribution
  in an operating autophagic system, not whole-pathway sufficiency.
- 'Original source inconsistencies remain explicit: paperAUT5/CVT1 versus registryAUT5/CVT17;
  paper transmembrane13-35 versus registry15-35; S5 panel/Methods processed-Atg15
  preparation versus caption vacuolar lysate. GST-GFP orientation follows native figures/table
  without silently reversing one prose wording. GFPhy suffix is not assigned an unverified
  allele. S5 liposome-size results are not treated as a formal curvature-selectivity
  test.'
- Native P25641 entry180/sequence2 is a reviewed520-aa S288c reference with taxon559292
  and proteomeUP000002311; it does not authenticate X2180-1B constructs. D168/S332/R59/W466
  are compatible reference positions. Current triacylglycerol registry annotation
  is not substituted for primary phospholipid evidence. IPR050805 supplies family
  identity only; its unchecked LLM description supplies no mechanism evidence. IPR033819
  is a domain and is rejected as whole-Pep4 identity. Pep4/Prb1 native references
  are contextual and are not added as unsupported graph nodes.
- Watanabe2023 and Kawamata2026 were inspected through original DOI-matched scientific
  abstracts only. Chaetomium CtAtg15(73-475), HRV3C engineering and S159/V160 are
  not native S. cerevisiae processing sites. The2026 simulations and mutational tests
  update structural context without asserting an experimentally solved atomic structure.
  Their complete Methods, figures and exact constructs remain uninspected.
- Fifteen original objects comprise four representations/supplements of the main 2023
  study, two abstract-only primary studies, one combined three-protein response, five
  identity/ontology responses, two representations of the original 1992 study and
  one reused native species-taxonomy response. Duplicate representations are not independent
  studies. Actual publication receipts are retained; pending objects are durable locally
  and are not reported shared.
- Cloud lookup failures and empty prefixes do not establish embargoes or global source
  absence. Retained CBORG budget failures are not successful current searches. No
  exhaustive correction/retraction clearance, paid research, independent scientific
  review, PR or merge is claimed.
- The complete original Takeshige 1992 PDF, all eleven scanned pages, Figures 1-8
  and Tables I-IV were inspected. Native JATS identity, license, abstract and the
  selected excerpt were independently checked; its entire body was not independently
  reread. Reference-list sources were not independently retrieved.
- 'YPH499 is a listed auxotrophic PRB1-intact laboratory strain, not a natural isolate.
  Figure 7 combines PMSF removal and rich-medium refeeding: SG with 1 mM PMSF for
  4 h, then fresh YEPD for 4 h. Body disappearance exceeds the reported limited cell
  division. Surrounding Results instead name SD(-N). Figure 8 compares released radiolabel
  with STY99 prb1::TRP1 and PMSF controls, but the Methods use S(-N) whereas Results
  use SG/SG(-N). These complementary results support a qualified degradative phenotype,
  without complete cargo mass balance, chemical speciation of released label, a precise
  rate or independent stock authentication.'
- The 1992 paper does not supply a direct Atg15 activation chain. Inhibited or protease-deficient
  body accumulation, latent enzyme delivery and loss of acidification do not alone
  establish completed degradation. Figure 5 prints STY499 while other strain labels
  differ. Figure 3 inset scale is 100 nm in the original, despite an OCR 100 um rendering.
  The original radiolabel concentration is retained as printed, without correction
  or protocol reuse. Figure 8 lacks a stated panel replicate count and error bars.
- The reused active NCBI species identity NCBITaxon:4932 supports naming S. cerevisiae.
  It establishes neither the phenotype nor exact identity between YPH499, X2180-1B-derived
  experimental stocks and the S288c protein reference.
tags:
- microbiology
- yeast
- autophagy
- Atg15
- primary-evidence
```
