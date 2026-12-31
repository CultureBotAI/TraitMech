# Pexophagy: conditional Atg36 cargo-adaptor mechanism in budding yeast

- Review: 20261214T045650Z-pexophagy-atg36-adaptor
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T03:34:29Z
- Finished UTC: 2026-12-14T04:56:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a representative Atg36 cargo-adaptor branch while distinguishing recruitment, motif-sensitive association, regulated phosphorylation and selective peroxisomal reporter processing.

## Scope And Provenance

Whole record and every four-node/three-edge graph element assessed, with one reviewed protein reference, one laboratory example, all eight fresh excerpt occurrences, discussions, history and generated products. Three other legacy citations retain historical abstract-only scope.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d491f38c2306fc69e1e9705502eb5d61f6335390.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000640 | data/traits/physiology/pexophagy.yaml | maintained | pexophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000640 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000640 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000640 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000640 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000640 | Twelve native objects, actual publication receipts and eight bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000640 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000640 | One reviewed S288c Atg36 reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### A macro route within the route-inclusive phenotype

identity: supported. Targets: traitmech:000640.

Fresh primary evidence supports selective peroxisomal degradation in budding yeast. GO:0000425 specifies the represented macro process and does not replace the broader microbial phenotype or exclude micropexophagy. Post-log assays do not require nitrogen starvation universally. Three other historical citations retain their original source scope.

### Atg36 enables cargo-adaptor activity; edge 0

graph: supported. Targets: traitmech:000640.

Pex3-dependent localization, pex3-177 separation-of-function mutants, mixed GST-Pex3/reticulocyte-Atg36 pull-downs and autophagy-protein associations support the cargo-adaptor interpretation. The 2013 Figure 4 distinguishes F33/L36/S31-associated Atg8 interaction from S97-associated Atg11 interaction. Nuclear two-/three-hybrid assays and crude coassociation do not establish purified native membrane affinity, exact stoichiometry or physiological binding chronology. Multiple pex3 substitutions and residual processing do not identify a unique atomic interface.

### Adaptor activity contributes within turnover; edge 1

graph: supported. Targets: traitmech:000640.

The early thiolase-GFP time course shows AIM/S31 delays and stronger S97 impairment with late residual signal. This refines the 2012 prolonged 22 h endpoint. Complete receptor loss and single-site perturbations are not equivalent, and NLS competition does not establish a universally sequential binding order. RO:0002418 captures contribution within an operating pathway without independent sufficiency. Figure 4E ScAtg30 S97A conflicts with the Atg36 caption/prose and is preserved explicitly.

### Controlled reporter degradation supports the phenotype bridge; edge 2

graph: supported. Targets: traitmech:000640.

Pex11/Pex13/PTS1, Atg1/vacuolar-protease perturbations and complementation support selective autophagic degradation. Pex11 partly occupies ER, and pep4/prb1 vacuolar accumulation need not mean failed delivery. Bulk/Cvt/mitochondrial controls have different timings and replication. N-terminal tags and overexpression enhance activity; endogenous abundance alone is insufficient. Original main Figures 1-8 and all 14 supplemental pages were inspected. Reporter processing is not complete organelle mass balance or a universal membrane route.

### A qualified VDY5859 example

evidence: supported. Targets: traitmech:000640.

The full 91-entry panel-to-strain table identifies VDY5859 as BY4741 ATG36-13xMYC::HIS PEX11-GFP::HPH. Figure 1D shows 0/3/24 h processing after nitrogen removal with three independent experiments; the caption-specific 22 h induction differs from general Methods 20 h. The tagged laboratory phenotype is not natural prevalence or authenticated S288c sequence identity. pex8 interactome, W303 fpr1/tor1-1 rapamycin and AID/OsTIR1 N30-series backgrounds qualify separate experiments.

### Reviewed protein identity is separate from activity and process

grounding: supported. Targets: traitmech:000640.

P46983 entry 135/sequence 1 is the reviewed 293-residue S288c reference, taxon 559292 and proteome UP000002311; the focused live audit passes. Native S31/F33/L36/S97 match the source numbering. No InterPro/Pfam cross-reference appears in the complete fetched response, a bounded result that supports a reviewed label-only choice without exhaustive absence claims. GO:0160247 supplies molecular function and GO:0000425 the macro process. Another-paper database mitophagy annotation is not a fresh independent assay.

### Exportomer repression remains qualified context

evidence: supported. Targets: traitmech:000640.

Hrr25 perturbations and Pex1/6 phosphorylation assays support partial repression, with Atg19, Cdc48 and kinase controls. The complete Figure 3 supplement 2 was inspected. Pex6 E832A affects ATPase activity while association persists. Refolded soluble Atg36, engineered recruitment and N30/Pex15N constructs do not establish the physiological ATPase processing mechanism, native folding or damage sensing. Preserve E558Q/E588Q, 293/294, detergent and induction discrepancies. The mutant Cdc48 curve retains delayed ATPase signal. No additional edge assumes a purified Pex3 interface or resolved threading mechanism.

### Verified native sources and exact-source validation

provenance: supported. Targets: traitmech:000640.

Twelve native objects represent three primary studies and four registry responses. Eight fresh excerpt occurrences verify; the 2013 PDF-derived text remains linked to the native PDF and all nine visually inspected pages. Three other legacy citations remain historical. Actual publication counts are {'pending': 12}; pending is not shared. The taxonomy parameter normalization preserves its original canary. Guarded writing, both histories, maintained regeneration, target-scoped products and full exact-source QC pass. Poppler font warnings and inspection limits are retained. This is author self-review with PROPOSED status retained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/emboj.2012.151; https://pmc-oa-opendata.s3.amazonaws.com/PMC3395097.1/PMC3395097.1.xml?md5=30db04d9001f7422e25ff942c9f0f192 | supports | Native identity/license, scientific abstract, complete Introduction, all eight Results subsections, all eight main-figure captions, complete Discussion, all nine Methods subsections, acknowledgments and conflict statement read. Original figure pixels and separate supplemental material remain uninspected. |
| source-2 | doi:10.1038/emboj.2012.151; https://pmc-oa-opendata.s3.amazonaws.com/PMC3395097.1/PMC3395097.1.pdf?md5=2cc95917ed8fdd324ad4e1cd5e3dc61c | supports | Original main PDF pages 1-11 visually inspected, covering all main Figures 1-8. Complete scientific main text and Methods were separately read in native JATS; PDF pages 12-17 were not visually inspected. |
| source-3 | source:pexoph-motley2012supp:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC3395097.1/emboj2012151s1.pdf?md5=7d5bd633dfdf97a77b32f86500c505bb | supports | All 14 original supplemental PDF pages visually inspected, including nine text-bearing pages and five image-only figure pages. All captions, CIP method, Table S1 and Figures S1-S5 read. |
| source-4 | doi:10.1038/embor.2013.40; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1038%2Fembor.2013.40 | supports | Complete nine-page original publisher PDF read and visually inspected, covering all scientific main text, Methods and main Figures 1-4. Separate supplementary Figures S1-S8, Tables S1-S4, supplemental Methods, raw spectra and review-process material were not acquired. |
| source-5 | doi:10.7554/elife.74531; https://pmc-oa-opendata.s3.amazonaws.com/PMC9000956.1/PMC9000956.1.xml?md5=47809fc3d5d39e526fc5284184d4abb7 | supports | Complete native scientific main JATS: Introduction, five Results subsections, all main/supplemental figure captions, complete Discussion and all 12 Methods subsections, identity/license and relevant back matter. Original figure pixels and separate supplemental source files remain uninspected. |
| source-6 | doi:10.7554/elife.74531; https://pmc-oa-opendata.s3.amazonaws.com/PMC9000956.1/PMC9000956.1.pdf?md5=244782bfac3fa7df5d342ec195db91a0 | supports | Original PDF pages 1,3,5,6,7,9 visually inspected, covering identity and all main Figures 1-4 including Figure 3 caption continuation. Complete scientific main text and Methods were separately read in native JATS. Other 12 PDF pages were not visually inspected. |
| source-7 | source:pexoph-yu2022strains:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC9000956.1/elife-74531-supp1.docx?md5=a58319fbb2464abb2ca5b67801fa7dcf | supports | Read-only native OOXML table extraction inspected in full: 92 rows including one header and 91 panel-to-strain entries, plus the two outside-table direct paragraphs. Cell/row boundaries and original symbols retained. No document rendering, editing, recalculation or stock authentication. |
| source-8 | source:pexoph-yu2022fig3supp2:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC9000956.1/elife-74531-fig3-figsupp2.jpg?md5=2d54f68b793c1588411ff2e9013844fa | supports | Complete original JPEG visually inspected, panels A-E, with the full native JATS caption and corresponding purification/kinase Methods. No image editing, raw-image extraction or quantitative reanalysis. |
| source-9 | source:uniprot:P46983-json; https://rest.uniprot.org/uniprotkb/P46983.json | context_only | Native identity, aliases, entry/sequence versions, complete sequence and checksum, comments, features, citation titles/identifiers and full cross-reference list inspected. Linked studies are not independently validated by their presence in this response. |
| source-10 | source:ols:GO0160247-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0160247 | context_only | Complete native OLS term response read: active identity, label, description, namespace, synonyms, definition citations and links; compared with the retained locked GO term. Linked hierarchy endpoints and cited studies are not independently verified by this response. |
| source-11 | source:ols:GO0000425-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0000425 | context_only | Complete native OLS term response read: active identity, label, description, namespace, synonyms, definition citations and links; compared with the retained locked GO term. Linked hierarchy endpoints and cited studies are not independently verified by this response. |
| source-12 | source:uniprot-taxonomy:4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Complete native species response read: active/rank/name/parent/lineage, alternate names, listed strains and statistics. Linked culture collections and exact physical stocks were not authenticated. |

## Limits And Additional Notes

- One representative Atg36-associated budding-yeast branch is covered. The microbial phenotype remains selective peroxisomal degradation without imposing a universal membrane route. GO:0000425 is the narrower macro process, not an exact trait synonym; GO:0000426 and GO:0030242 preserve the micro-process boundary. Definition, definition source, parent, identifier and PROPOSED status are unchanged.
- The complete 2012 scientific main JATS, all Methods and all eight main-figure captions were read. Original main PDF pages 1-11 were visually inspected, covering all main figures; pages 12-17 were not visually inspected. All 14 original supplemental PDF pages were inspected, including image-only pages 10-14 with Figures S1-S5, Table S1 and the CIP method. Nine text-bearing supplemental pages are not its page count. The separate review-process file, raw measurements and exact stock sequences remain uninspected. Earlier text-only canaries retain their stage-specific limits; later native asset assessments extend them explicitly.
- Atg36 loss preserves peroxisomal import, oleate growth and segregation while impairing reporter turnover. Pex11 has an ER-associated fraction, and Pex13/PTS1 plus Atg1 and vacuolar-protease controls qualify degradation. pep4/prb1 vacuolar accumulation is not automatically failed cargo delivery. Post-log turnover in several carbon sources precludes universal nitrogen-starvation dependence. Cvt, mitochondrial and Pho8 controls have distinct timing; three biological replicates explicitly apply to Pho8, not every panel.
- N-terminal tagging and 50-100-fold overexpression enhance Atg36 activity, while increased native abundance alone is insufficient. GST-Pex3 from E. coli and reticulocyte-translated Atg36 form a mixed reconstitution rather than a two-purified-partner affinity assay. Split-GFP and crude coimmunoprecipitation use autophagy-deficient hosts. pex3-177 carries three substitutions, retains residual processing and has expression/localization qualifications; it does not establish a unique atomic interface. Complete pex3 deletion produces nonautophagic Pex11 loss.
- The 2012 eight candidate AIM tests use a prolonged 22 h endpoint. The Y191/L194-sensitive region was not established as a canonical AIM; Y191L retains activity. CIP migration shifts do not identify a kinase. Engineered mitochondrial Pex3 redirection is transplantation evidence, not newly verified native Atg36 mitophagy. Preserve the Figure 8 22 h versus 6+12 h and N-terminal versus C-terminal tag wording, Figure 4 C13 label, Methods storage-temperature sign, and supplemental S3 panel-E caption gap. Table S1 lists multiple BY4741/BY4742 backgrounds without assigning every WT panel to one exact stock.
- The complete nine-page 2013 original Wiley PDF was read visually and as extracted text, including all main Figures 1-4 and Methods. The licensed source retains its original copyright; no open license is inferred. Supplemental Figures S1-S8, Tables S1-S4, extra Methods and original spectra were not acquired. Most experiments concern Pichia pastoris Atg30; the S. cerevisiae Atg36 claims are restricted to Figure 4C-F and corresponding text.
- The 2013 Atg36 F33/L36/S31 perturbations impair Atg8 nuclear reporter association and delay early thiolase-GFP processing; S97 affects Atg11 association and more strongly impairs processing, with residual late signal. These results refine the 2012 late endpoint. AH109 two-hybrid, HF7c three-hybrid, Atg8 BD residues 1-115 and NLS competition are engineered assays, not purified native affinity or physiological binding chronology. Randomly sequential binding is the authors model. Preserve Figure 4E ScAtg30 S97A versus Atg36 caption/prose. Pichia induction details do not automatically establish exact S. cerevisiae conditions.
- The complete 2022 scientific main JATS, Methods and all main/supplement captions were read. Original PDF pages 1,3,5,6,7,9 were visually inspected, covering all four main figures and the continued Figure 3 caption. Other PDF pages were not visually inspected. Poppler reported Invalid Font Weight warnings during extraction and rendering; visible selected pages remained readable, and rendering warnings are retained. The original Figure 3 supplement 2 image panels A-E were inspected. Other supplemental figure pixels, raw image/ZIP and proteomic spreadsheet data, reporting form and peer-review material remain uninspected.
- The original 2022 Supplementary File 1 was read through native OOXML extraction, preserving all 92 table rows: one header and 91 panel-to-strain entries, not 91 distinct strains. Two outside-table direct paragraphs were also read. No document rendering, editing, recalculation or stock authentication is claimed. Pex3 interactome stocks VDY2682/2683 additionally carry pex8 deletion. Rapamycin FRB/FKBP recruitment uses W303 fpr1 deletion/tor1-1 backgrounds. N30/rescue stocks have PEX1-V5-AID and OsTIR1 additions absent from the listed WT comparator; matched engineered comparisons remain distinct.
- The qualified VDY5859 example is BY4741 ATG36-13xMYC::HIS PEX11-GFP::HPH. Figure 1D shows 0/3/24 h processing after nitrogen removal following caption-specific 22 h oleate induction, with three independent experiments and standard error. General Methods state 20 h, which is retained as a discrepancy. BY4741 is MATa ura3 deletion0 his3 deletion1 leu2 deletion0 met15 deletion0. This is a tagged laboratory reporter phenotype, not complete organelle mass balance, natural prevalence or verified sequence identity with S288c.
- The 2022 Hrr25 AID/kinase-inhibitor perturbations and purified phosphorylation assays support exportomer repression, with approximately 70 percent rather than complete inhibition. Atg19 and Cdc48 comparisons qualify selectivity. Pex3 coassociation is not a directly demonstrated purified interface. Atg36 is denatured and stepwise refolded during purification; native folding is not proved. Pex6 Walker-B E832A affects ATPase activity with retained association. Atg36 N1-30 is necessary but not sufficient for the tested Pex1 interaction, and engineered Pex15N rescue differs from normal recruitment.
- Preserve Cdc48 Results E558Q versus Methods/caption E588Q, Atg36 293 versus 294 residue endpoint, 20 versus 22 h induction, and digitonin versus NP40 wording. Supplemental mutant Cdc48 retains delayed ATPase signal, so it is not universally zero. ATPase processing, competition/threading, physiological damage sensing and starvation regulation remain unresolved. Pex3 functional purification failed. These limits justify regulatory context without additional asserted molecular edges.
- Reviewed P46983 entry 135/sequence 1 is a 293-residue S288c reference, taxon 559292 and proteome UP000002311, with S31/F33/L36/S97 confirmed. The complete fetched cross-reference list contains no InterPro/Pfam identity; this bounded observation is not an exhaustive claim that no exact family term exists. Retain reviewed label-only whole-protein identity. GO:0160247 supplies cargo-adaptor activity separately from the macro process. Species taxonomy 4932 provides nomenclature, not exact-stock authentication. The reference database mitophagy annotation cites another unacquired study and is not a freshly verified native mechanism here.
- Twelve native objects comprise eight representations of three primary studies and four protein/ontology/taxonomy responses. Representations are not independent studies. Eight fresh excerpt occurrences total 16 words from 2012, six from 2013 and three from 2022. The 2013 literal evidence is verified in derived PDF text against the retained native PDF and its visually inspected pages. Definition-source evidence is refreshed; three other legacy citations retain historical abstract-only scope without fresh reacquisition.
- The taxonomy metadata preflight initially rejected an integer parameter; the allowed public id is normalized to a string for registration while retaining the source canary. Actual receipts distinguish shared from durable local imports whose publication remains pending. Empty catalog lists and failed get calls do not establish remote absence. Original bytes, advertised checksums and source rights are preserved.
- Bounded web discovery and retained CBORG Tavily/Valency/Context7 budget failures do not establish exhaustive literature or correction-notice clearance. No paid research, author contact, independent scientific sign-off, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T045650Z-pexophagy-atg36-adaptor
kind: record
repository: culturebotai/TraitMech
title: 'Pexophagy: conditional Atg36 cargo-adaptor mechanism in budding yeast'
started_at: '2026-12-14T03:34:29Z'
finished_at: '2026-12-14T04:56:50Z'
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
summary: Assess a representative Atg36 cargo-adaptor branch while distinguishing recruitment,
  motif-sensitive association, regulated phosphorylation and selective peroxisomal
  reporter processing.
source:
  git_revision: d491f38c2306fc69e1e9705502eb5d61f6335390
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
    sha256: 00cafec6eb2c8d4046f2de296688d8329f85f763cdad165c9d1c1dc8a5ec1728
    role: context
  - path: app/dashboard/priority.json
    sha256: 419a8bb47509bf0cf7cda24601258a8b8571b1b10cb638deeff71240a72b4911
    role: context
  - path: app/discussions/data.js
    sha256: 8d80fffc26d86d62a2bf3d485515e88ff5c0bd05ae686223657c49efd6d9cdda
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/pexophagy.yaml
    sha256: 04a256da3c889ee159880773ddf89bdc73b02a2fb957af43f85435127e8293d8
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
  - path: history/records/pexophagy/2026-12-14T043224Z-codex-e8cfbd.yaml
    sha256: c061d42f0837992037ec401209a48f4bca3b55f56577b7f371c8a63dced3dc0c
    role: context
  - path: pages/browse.html
    sha256: 4ef05c6bfa29274eabab7b3d51bd00566e6bab2079c3b4eae3bab947c7e2d1e3
    role: context
  - path: pages/category/physiology.html
    sha256: 471811c514eadf12e23b9dffab17608076c1d3fd7ac34de3839df09fa8b95e21
    role: context
  - path: pages/data/traits.json
    sha256: e6987e06f799c68845d7892afc714419423612394e9c8821361a3deeb5c3ea08
    role: context
  - path: pages/traits/physiology/pexophagy.html
    sha256: 3e01914975e671d3fe6b5fd7c98c224d65e2d89497fed274a9bc12e51645423a
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 4b54b4847f62de221d424da37282d84d15d422327b22bac61aa0e2c33b2ce70a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: aaeaf2b9d0fd5f5b90b293219f715fba3cdb79147d832cd300b29355fc7f52eb
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 691706721de4876d5890e611a7342c5b28b6b4644a117b14cd9aed6171c0bb57
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 5472133088955d924c8ca58c37c8e1881285ed36d3fb1f2bdfb7d29fdb266c2e
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 174b553053ff6f7f8535793d767a045c10e5f75e83530dbc7b4e68c8c51c54d0
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 1cff331dc27cb6fd710fabfff4c1e8c859b27bdd6d4b4230f86488ebb1ef0de3
    role: context
  - path: research/pexophagy-causal-research-2026-12-14.md
    sha256: 931a04de9d14d0cc1a950843b68f74812e9a06c3fcc138d5dd7b15f15243094a
    role: context
  - path: research/pexophagy-causal-sources-2026-12-14.json
    sha256: 6efbbbfb7c2531821122219648ec8ec808cf351805f1e007336a5d06b1aca170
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
  - path: scripts/fulltext_access.py
    sha256: f03026be6bc017fa4b765dc056098dd306b82bbb4719b4b415b1c832c5bec54b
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
- target_id: traitmech:000640
  path: data/traits/physiology/pexophagy.yaml
  label: pexophagy
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record and every four-node/three-edge graph element assessed,
    with one reviewed protein reference, one laboratory example, all eight fresh excerpt
    occurrences, discussions, history and generated products. Three other legacy citations
    retain historical abstract-only scope.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000640
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Legacy source reacquisition
    reason: Three citations other than the refreshed definition source remain unchanged
      without fresh acquisition.
  - target: Uninspected primary material
    reason: 2013 supplementary figures, Tables S1-S4 and extra Methods; unselected
      2022 supplemental pixels, raw images/ZIP and proteomic spreadsheets; review-process
      files and exact stock sequences.
  - target: Unrepresented mechanisms
    reason: Micropexophagy and historical Pichia Atg30 branches, native mitophagy
      and mammalian pathways, a universal receptor inventory, complete cargo mass
      balance and unresolved ATPase/damage-sensing edges.
  - target: Comprehensive surveillance
    reason: Bounded discovery and retained CBORG budget failures do not establish
      exhaustive literature or notice clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000640
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000640
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000640
  command: uv run --offline python .temp/causal-20261210/inspect_pexoph_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000640
  command: uv run --offline python .temp/causal-20261210/verify_pexoph_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twelve native objects, actual publication receipts and eight bounded excerpts
    verified with representation limits.
  target_ids:
  - traitmech:000640
  command: uv run --offline python .temp/causal-20261210/verify_pexoph_sources.py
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
  - traitmech:000640
  command: uv run --offline python .temp/causal-20261210/check_pexoph_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed S288c Atg36 reference passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000640
  command: uv run --offline python .temp/causal-20261210/run_pexoph_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/emboj.2012.151
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3395097.1/PMC3395097.1.xml?md5=30db04d9001f7422e25ff942c9f0f192
  accessed_at: '2026-12-14T04:09:43.197979Z'
  support: supports
  summary: Native identity/license, scientific abstract, complete Introduction, all
    eight Results subsections, all eight main-figure captions, complete Discussion,
    all nine Methods subsections, acknowledgments and conflict statement read. Original
    figure pixels and separate supplemental material remain uninspected.
  snapshot_sha256: 6b4724fda364e2737674545e03bd53c6a1a3c783ba9b9359f138e221e1accc30
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/emboj.2012.151
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3395097.1/PMC3395097.1.pdf?md5=2cc95917ed8fdd324ad4e1cd5e3dc61c
  accessed_at: '2026-12-14T04:09:43.212908Z'
  support: supports
  summary: Original main PDF pages 1-11 visually inspected, covering all main Figures
    1-8. Complete scientific main text and Methods were separately read in native
    JATS; PDF pages 12-17 were not visually inspected.
  snapshot_sha256: 66994f9383c0fd73a054db1c0c49a8a83af976dbade12fa58ac419404f6b349e
- evidence_id: source-3
  kind: primary_source
  reference: source:pexoph-motley2012supp:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3395097.1/emboj2012151s1.pdf?md5=7d5bd633dfdf97a77b32f86500c505bb
  accessed_at: '2026-12-14T04:09:43.224832Z'
  support: supports
  summary: All 14 original supplemental PDF pages visually inspected, including nine
    text-bearing pages and five image-only figure pages. All captions, CIP method,
    Table S1 and Figures S1-S5 read.
  snapshot_sha256: 5f6db20f267360c6146d13a3f9b02182d88ee2be325dd8b6cc37db4aa4d71871
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1038/embor.2013.40
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1038%2Fembor.2013.40
  accessed_at: '2026-12-14T04:09:43.234738Z'
  support: supports
  summary: Complete nine-page original publisher PDF read and visually inspected,
    covering all scientific main text, Methods and main Figures 1-4. Separate supplementary
    Figures S1-S8, Tables S1-S4, supplemental Methods, raw spectra and review-process
    material were not acquired.
  snapshot_sha256: 469b1f1b495a1191ed6031fed1f4dd1fd58f344e6deba1637b7a6181b0da7895
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.7554/elife.74531
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9000956.1/PMC9000956.1.xml?md5=47809fc3d5d39e526fc5284184d4abb7
  accessed_at: '2026-12-14T04:09:43.236881Z'
  support: supports
  summary: 'Complete native scientific main JATS: Introduction, five Results subsections,
    all main/supplemental figure captions, complete Discussion and all 12 Methods
    subsections, identity/license and relevant back matter. Original figure pixels
    and separate supplemental source files remain uninspected.'
  snapshot_sha256: e1034833ee04482b7d8792a23109bba453bf4cb33f55e47cc5ca73b73edfebb6
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.7554/elife.74531
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9000956.1/PMC9000956.1.pdf?md5=244782bfac3fa7df5d342ec195db91a0
  accessed_at: '2026-12-14T04:09:43.244402Z'
  support: supports
  summary: Original PDF pages 1,3,5,6,7,9 visually inspected, covering identity and
    all main Figures 1-4 including Figure 3 caption continuation. Complete scientific
    main text and Methods were separately read in native JATS. Other 12 PDF pages
    were not visually inspected.
  snapshot_sha256: 4febd2195eb7451e84f93f3514694fad1a2975611a9a36128049a3b262ae641d
- evidence_id: source-7
  kind: primary_source
  reference: source:pexoph-yu2022strains:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9000956.1/elife-74531-supp1.docx?md5=a58319fbb2464abb2ca5b67801fa7dcf
  accessed_at: '2026-12-14T04:09:43.245763Z'
  support: supports
  summary: 'Read-only native OOXML table extraction inspected in full: 92 rows including
    one header and 91 panel-to-strain entries, plus the two outside-table direct paragraphs.
    Cell/row boundaries and original symbols retained. No document rendering, editing,
    recalculation or stock authentication.'
  snapshot_sha256: 66f523b5a9c77c452ee40fea416ec8f277409a67e294e792ab226c46f4ad9c43
- evidence_id: source-8
  kind: primary_source
  reference: source:pexoph-yu2022fig3supp2:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9000956.1/elife-74531-fig3-figsupp2.jpg?md5=2d54f68b793c1588411ff2e9013844fa
  accessed_at: '2026-12-14T04:09:43.247703Z'
  support: supports
  summary: Complete original JPEG visually inspected, panels A-E, with the full native
    JATS caption and corresponding purification/kinase Methods. No image editing,
    raw-image extraction or quantitative reanalysis.
  snapshot_sha256: ca4799257b343782cc10dd233f38cddb4cf3234cabd172141c57215e28f48afd
- evidence_id: source-9
  kind: database
  reference: source:uniprot:P46983-json
  locator: https://rest.uniprot.org/uniprotkb/P46983.json
  accessed_at: '2026-12-14T04:09:43.248676Z'
  support: context_only
  summary: Native identity, aliases, entry/sequence versions, complete sequence and
    checksum, comments, features, citation titles/identifiers and full cross-reference
    list inspected. Linked studies are not independently validated by their presence
    in this response.
  snapshot_sha256: 219f69314e13f2e10db7e7e6d0e7600b383e567ed4d4e2027ec2572c1b5992e0
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0160247-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0160247
  accessed_at: '2026-12-14T04:09:43.249542Z'
  support: context_only
  summary: 'Complete native OLS term response read: active identity, label, description,
    namespace, synonyms, definition citations and links; compared with the retained
    locked GO term. Linked hierarchy endpoints and cited studies are not independently
    verified by this response.'
  snapshot_sha256: e5c026d2b999a33ef46f1df9e41b5fc0608c0d1a4181bf20659ed493dd0c617c
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0000425-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0000425
  accessed_at: '2026-12-14T04:09:43.250401Z'
  support: context_only
  summary: 'Complete native OLS term response read: active identity, label, description,
    namespace, synonyms, definition citations and links; compared with the retained
    locked GO term. Linked hierarchy endpoints and cited studies are not independently
    verified by this response.'
  snapshot_sha256: 64981218ab58852ef995e9e785b49e560e124711d8b716062e01b289f1a9f9ba
- evidence_id: source-12
  kind: database
  reference: source:uniprot-taxonomy:4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-14T04:09:43.251596Z'
  support: context_only
  summary: 'Complete native species response read: active/rank/name/parent/lineage,
    alternate names, listed strains and statistics. Linked culture collections and
    exact physical stocks were not authenticated.'
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
assessments:
- assessment_id: identity
  area: identity
  topic: A macro route within the route-inclusive phenotype
  outcome: supported
  summary: Fresh primary evidence supports selective peroxisomal degradation in budding
    yeast. GO:0000425 specifies the represented macro process and does not replace
    the broader microbial phenotype or exclude micropexophagy. Post-log assays do
    not require nitrogen starvation universally. Three other historical citations
    retain their original source scope.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - source-1
  - source-11
- assessment_id: adaptor
  area: graph
  topic: Atg36 enables cargo-adaptor activity; edge 0
  outcome: supported
  summary: Pex3-dependent localization, pex3-177 separation-of-function mutants, mixed
    GST-Pex3/reticulocyte-Atg36 pull-downs and autophagy-protein associations support
    the cargo-adaptor interpretation. The 2013 Figure 4 distinguishes F33/L36/S31-associated
    Atg8 interaction from S97-associated Atg11 interaction. Nuclear two-/three-hybrid
    assays and crude coassociation do not establish purified native membrane affinity,
    exact stoichiometry or physiological binding chronology. Multiple pex3 substitutions
    and residual processing do not identify a unique atomic interface.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-10
- assessment_id: process-contribution
  area: graph
  topic: Adaptor activity contributes within turnover; edge 1
  outcome: supported
  summary: The early thiolase-GFP time course shows AIM/S31 delays and stronger S97
    impairment with late residual signal. This refines the 2012 prolonged 22 h endpoint.
    Complete receptor loss and single-site perturbations are not equivalent, and NLS
    competition does not establish a universally sequential binding order. RO:0002418
    captures contribution within an operating pathway without independent sufficiency.
    Figure 4E ScAtg30 S97A conflicts with the Atg36 caption/prose and is preserved
    explicitly.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - source-4
  - source-1
  - source-3
- assessment_id: phenotype
  area: graph
  topic: Controlled reporter degradation supports the phenotype bridge; edge 2
  outcome: supported
  summary: Pex11/Pex13/PTS1, Atg1/vacuolar-protease perturbations and complementation
    support selective autophagic degradation. Pex11 partly occupies ER, and pep4/prb1
    vacuolar accumulation need not mean failed delivery. Bulk/Cvt/mitochondrial controls
    have different timings and replication. N-terminal tags and overexpression enhance
    activity; endogenous abundance alone is insufficient. Original main Figures 1-8
    and all 14 supplemental pages were inspected. Reporter processing is not complete
    organelle mass balance or a universal membrane route.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: laboratory-example
  area: evidence
  topic: A qualified VDY5859 example
  outcome: supported
  summary: The full 91-entry panel-to-strain table identifies VDY5859 as BY4741 ATG36-13xMYC::HIS
    PEX11-GFP::HPH. Figure 1D shows 0/3/24 h processing after nitrogen removal with
    three independent experiments; the caption-specific 22 h induction differs from
    general Methods 20 h. The tagged laboratory phenotype is not natural prevalence
    or authenticated S288c sequence identity. pex8 interactome, W303 fpr1/tor1-1 rapamycin
    and AID/OsTIR1 N30-series backgrounds qualify separate experiments.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-12
- assessment_id: grounding
  area: grounding
  topic: Reviewed protein identity is separate from activity and process
  outcome: supported
  summary: P46983 entry 135/sequence 1 is the reviewed 293-residue S288c reference,
    taxon 559292 and proteome UP000002311; the focused live audit passes. Native S31/F33/L36/S97
    match the source numbering. No InterPro/Pfam cross-reference appears in the complete
    fetched response, a bounded result that supports a reviewed label-only choice
    without exhaustive absence claims. GO:0160247 supplies molecular function and
    GO:0000425 the macro process. Another-paper database mitophagy annotation is not
    a fresh independent assay.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - source-9
  - source-10
  - source-11
- assessment_id: regulatory-boundaries
  area: evidence
  topic: Exportomer repression remains qualified context
  outcome: supported
  summary: Hrr25 perturbations and Pex1/6 phosphorylation assays support partial repression,
    with Atg19, Cdc48 and kinase controls. The complete Figure 3 supplement 2 was
    inspected. Pex6 E832A affects ATPase activity while association persists. Refolded
    soluble Atg36, engineered recruitment and N30/Pex15N constructs do not establish
    the physiological ATPase processing mechanism, native folding or damage sensing.
    Preserve E558Q/E588Q, 293/294, detergent and induction discrepancies. The mutant
    Cdc48 curve retains delayed ATPase signal. No additional edge assumes a purified
    Pex3 interface or resolved threading mechanism.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-8
- assessment_id: provenance
  area: provenance
  topic: Verified native sources and exact-source validation
  outcome: supported
  summary: 'Twelve native objects represent three primary studies and four registry
    responses. Eight fresh excerpt occurrences verify; the 2013 PDF-derived text remains
    linked to the native PDF and all nine visually inspected pages. Three other legacy
    citations remain historical. Actual publication counts are {''pending'': 12};
    pending is not shared. The taxonomy parameter normalization preserves its original
    canary. Guarded writing, both histories, maintained regeneration, target-scoped
    products and full exact-source QC pass. Poppler font warnings and inspection limits
    are retained. This is author self-review with PROPOSED status retained.'
  target_ids:
  - traitmech:000640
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
findings: []
actions: []
links:
- research/pexophagy-causal-sources-2026-12-14.json
- research/pexophagy-causal-research-2026-12-14.md
- history/records/pexophagy/2026-12-14T043224Z-codex-e8cfbd.yaml
limitations:
- One representative Atg36-associated budding-yeast branch is covered. The microbial
  phenotype remains selective peroxisomal degradation without imposing a universal
  membrane route. GO:0000425 is the narrower macro process, not an exact trait synonym;
  GO:0000426 and GO:0030242 preserve the micro-process boundary. Definition, definition
  source, parent, identifier and PROPOSED status are unchanged.
- The complete 2012 scientific main JATS, all Methods and all eight main-figure captions
  were read. Original main PDF pages 1-11 were visually inspected, covering all main
  figures; pages 12-17 were not visually inspected. All 14 original supplemental PDF
  pages were inspected, including image-only pages 10-14 with Figures S1-S5, Table
  S1 and the CIP method. Nine text-bearing supplemental pages are not its page count.
  The separate review-process file, raw measurements and exact stock sequences remain
  uninspected. Earlier text-only canaries retain their stage-specific limits; later
  native asset assessments extend them explicitly.
- Atg36 loss preserves peroxisomal import, oleate growth and segregation while impairing
  reporter turnover. Pex11 has an ER-associated fraction, and Pex13/PTS1 plus Atg1
  and vacuolar-protease controls qualify degradation. pep4/prb1 vacuolar accumulation
  is not automatically failed cargo delivery. Post-log turnover in several carbon
  sources precludes universal nitrogen-starvation dependence. Cvt, mitochondrial and
  Pho8 controls have distinct timing; three biological replicates explicitly apply
  to Pho8, not every panel.
- N-terminal tagging and 50-100-fold overexpression enhance Atg36 activity, while
  increased native abundance alone is insufficient. GST-Pex3 from E. coli and reticulocyte-translated
  Atg36 form a mixed reconstitution rather than a two-purified-partner affinity assay.
  Split-GFP and crude coimmunoprecipitation use autophagy-deficient hosts. pex3-177
  carries three substitutions, retains residual processing and has expression/localization
  qualifications; it does not establish a unique atomic interface. Complete pex3 deletion
  produces nonautophagic Pex11 loss.
- The 2012 eight candidate AIM tests use a prolonged 22 h endpoint. The Y191/L194-sensitive
  region was not established as a canonical AIM; Y191L retains activity. CIP migration
  shifts do not identify a kinase. Engineered mitochondrial Pex3 redirection is transplantation
  evidence, not newly verified native Atg36 mitophagy. Preserve the Figure 8 22 h
  versus 6+12 h and N-terminal versus C-terminal tag wording, Figure 4 C13 label,
  Methods storage-temperature sign, and supplemental S3 panel-E caption gap. Table
  S1 lists multiple BY4741/BY4742 backgrounds without assigning every WT panel to
  one exact stock.
- The complete nine-page 2013 original Wiley PDF was read visually and as extracted
  text, including all main Figures 1-4 and Methods. The licensed source retains its
  original copyright; no open license is inferred. Supplemental Figures S1-S8, Tables
  S1-S4, extra Methods and original spectra were not acquired. Most experiments concern
  Pichia pastoris Atg30; the S. cerevisiae Atg36 claims are restricted to Figure 4C-F
  and corresponding text.
- The 2013 Atg36 F33/L36/S31 perturbations impair Atg8 nuclear reporter association
  and delay early thiolase-GFP processing; S97 affects Atg11 association and more
  strongly impairs processing, with residual late signal. These results refine the
  2012 late endpoint. AH109 two-hybrid, HF7c three-hybrid, Atg8 BD residues 1-115
  and NLS competition are engineered assays, not purified native affinity or physiological
  binding chronology. Randomly sequential binding is the authors model. Preserve Figure
  4E ScAtg30 S97A versus Atg36 caption/prose. Pichia induction details do not automatically
  establish exact S. cerevisiae conditions.
- The complete 2022 scientific main JATS, Methods and all main/supplement captions
  were read. Original PDF pages 1,3,5,6,7,9 were visually inspected, covering all
  four main figures and the continued Figure 3 caption. Other PDF pages were not visually
  inspected. Poppler reported Invalid Font Weight warnings during extraction and rendering;
  visible selected pages remained readable, and rendering warnings are retained. The
  original Figure 3 supplement 2 image panels A-E were inspected. Other supplemental
  figure pixels, raw image/ZIP and proteomic spreadsheet data, reporting form and
  peer-review material remain uninspected.
- 'The original 2022 Supplementary File 1 was read through native OOXML extraction,
  preserving all 92 table rows: one header and 91 panel-to-strain entries, not 91
  distinct strains. Two outside-table direct paragraphs were also read. No document
  rendering, editing, recalculation or stock authentication is claimed. Pex3 interactome
  stocks VDY2682/2683 additionally carry pex8 deletion. Rapamycin FRB/FKBP recruitment
  uses W303 fpr1 deletion/tor1-1 backgrounds. N30/rescue stocks have PEX1-V5-AID and
  OsTIR1 additions absent from the listed WT comparator; matched engineered comparisons
  remain distinct.'
- The qualified VDY5859 example is BY4741 ATG36-13xMYC::HIS PEX11-GFP::HPH. Figure
  1D shows 0/3/24 h processing after nitrogen removal following caption-specific 22
  h oleate induction, with three independent experiments and standard error. General
  Methods state 20 h, which is retained as a discrepancy. BY4741 is MATa ura3 deletion0
  his3 deletion1 leu2 deletion0 met15 deletion0. This is a tagged laboratory reporter
  phenotype, not complete organelle mass balance, natural prevalence or verified sequence
  identity with S288c.
- The 2022 Hrr25 AID/kinase-inhibitor perturbations and purified phosphorylation assays
  support exportomer repression, with approximately 70 percent rather than complete
  inhibition. Atg19 and Cdc48 comparisons qualify selectivity. Pex3 coassociation
  is not a directly demonstrated purified interface. Atg36 is denatured and stepwise
  refolded during purification; native folding is not proved. Pex6 Walker-B E832A
  affects ATPase activity with retained association. Atg36 N1-30 is necessary but
  not sufficient for the tested Pex1 interaction, and engineered Pex15N rescue differs
  from normal recruitment.
- Preserve Cdc48 Results E558Q versus Methods/caption E588Q, Atg36 293 versus 294
  residue endpoint, 20 versus 22 h induction, and digitonin versus NP40 wording. Supplemental
  mutant Cdc48 retains delayed ATPase signal, so it is not universally zero. ATPase
  processing, competition/threading, physiological damage sensing and starvation regulation
  remain unresolved. Pex3 functional purification failed. These limits justify regulatory
  context without additional asserted molecular edges.
- Reviewed P46983 entry 135/sequence 1 is a 293-residue S288c reference, taxon 559292
  and proteome UP000002311, with S31/F33/L36/S97 confirmed. The complete fetched cross-reference
  list contains no InterPro/Pfam identity; this bounded observation is not an exhaustive
  claim that no exact family term exists. Retain reviewed label-only whole-protein
  identity. GO:0160247 supplies cargo-adaptor activity separately from the macro process.
  Species taxonomy 4932 provides nomenclature, not exact-stock authentication. The
  reference database mitophagy annotation cites another unacquired study and is not
  a freshly verified native mechanism here.
- Twelve native objects comprise eight representations of three primary studies and
  four protein/ontology/taxonomy responses. Representations are not independent studies.
  Eight fresh excerpt occurrences total 16 words from 2012, six from 2013 and three
  from 2022. The 2013 literal evidence is verified in derived PDF text against the
  retained native PDF and its visually inspected pages. Definition-source evidence
  is refreshed; three other legacy citations retain historical abstract-only scope
  without fresh reacquisition.
- The taxonomy metadata preflight initially rejected an integer parameter; the allowed
  public id is normalized to a string for registration while retaining the source
  canary. Actual receipts distinguish shared from durable local imports whose publication
  remains pending. Empty catalog lists and failed get calls do not establish remote
  absence. Original bytes, advertised checksums and source rights are preserved.
- Bounded web discovery and retained CBORG Tavily/Valency/Context7 budget failures
  do not establish exhaustive literature or correction-notice clearance. No paid research,
  author contact, independent scientific sign-off, PR or merge is claimed.
tags:
- microbiology
- budding-yeast
- pexophagy
- Atg36
- primary-evidence
```
