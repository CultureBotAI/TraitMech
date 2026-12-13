# Alpha-fucosidase: bacterial GH29 hydrolysis and construct scope

- Review: 20261213T042206Z-alpha-fucosidase-gh29-aryl-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T03:19:22Z
- Finished UTC: 2026-12-13T04:22:06Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the representative bacterial GH29 CNP-fucoside hydrolysis graph, exact chemical and protein identities, printed construct, direct assay readout and separate diagnostic cohort. Distinguish complementary net chemistry and covalent-probe experiments from ordinary-turnover observations.

## Scope And Provenance

Complete record, all seven nodes and six edges, protein example, definition, citations, canonical examples, discussions, history and affected products.

Selection: One microbial enzyme-activity record; no whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b02ff7ad33dacd5f0091f7118af90d8b6673cb4b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000152 | data/traits/physiology/alpha_fucosidase_activity.yaml | maintained | alpha-fucosidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000152 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000152 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000152 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000152 | Rendered scientific fields and definition indexes agree; unrelated protein uses, mapping owners and ontology lock are preserved. The exact-match candidate report has no row for this target and is byte-for-byte unchanged. |
| source-integrity | passed | True | traitmech:000152 | Sixteen original sources and fourteen exact evidence occurrences verify locally; publication is pending. |
| candidate-science | passed | True | traitmech:000152 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000152 | Current Q8A3I4 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Organism phenotype and molecular function

identity: supported. Targets: traitmech:000152.

The definition denotes cellular alpha-L-fucosidase production with corresponding aglycones. The representative GH29 assay includes a phenolic aglycone. GO:0004560 is molecular-function grounding, not an equivalent organism phenotype. PROPOSED disposition and phenotype parent remain unchanged.

### Bacterial enzyme and exact assay substrate

graph: supported. Targets: traitmech:000152.

Graph alpha_fucosidase_hydrolysis_sketch edges 0/1 use primary purified BtFuc2970 activity and CNP-fucoside Methods. InterPro denotes a taxon-agnostic GH29 family; BT_2970 is example metadata. Exact CID 11359093 preserves chlorine and alpha-L stereochemistry. Bounded ChEBI searches do not justify substituting pNP fucoside or an unspecified-anomer compound.

### Measured phenolic output and complementary chemistry

graph: supported. Targets: traitmech:000152.

Edges 2–4 represent neutral net hydrolysis. The thesis directly follows phenolic chromophore release at 405 nm; L-fucose output and water input are chemical interpretation. The 5-minute time course is distinct from thermal equilibration at 37 C. Phenolate contributes at assay pH 7.4; neutral CNP-phenol grounding does not assert dominant protonation. No observed sugar ratio, initial anomer or isotope incorporation.

### Current reference and exact printed construct

grounding: supported. Targets: traitmech:000152.

Q8A3I4 is unreviewed entry 145/sequence 1,484 residues, taxon 226186 and UP000001414. The 475-aa printed thesis construct exactly matches a 21-aa vector prefix plus residues 31–484. E. coli BL21(DE3) is the expression host. This validates printed sequence correspondence, not physical sample identity, native secretion or every later crystal construct; automatic specificity and signal predictions remain qualified.

### Independent diagnostic cohort

evidence: supported. Targets: traitmech:000152.

Edge 5 and the Tannerella example use an exact native abstract quote plus separately inspected publisher text. The primary diagnostic cohort has 12 B. forsythus isolates; the An-Ident row combines two activities. Taxonomy links the species name but does not equate all isolates to type material. No GH29 assignment, species-wide activity or demonstrated growth is inferred.

### Retaining chemistry and probe-adduct boundaries

completeness: supported. Targets: traitmech:000152.

Jiang 2015 supplies retaining double-displacement context and bacterial covalent aziridine-probe structures. Those adducts are distinct from ordinary CNP-fucoside turnover; human FUCA1 kinetics and mouse experiments remain separate. No inhibitor potency, natural glycan specificity, universal GH29 property or atomic intermediate is invented. The thesis and abstract-only Wright 2013 have separate evidential roles.

### Withdrawal of unrelated mouse citation

evidence: supported. Targets: traitmech:000152.

Native bibliographic identity verifies that DOI 10.1016/j.bbrc.2022.05.002 concerns mouse NOX2 traumatic brain injury. Its former mechanism attribution is withdrawn and retained only as correction provenance. Earlier curation events remain append-only.

### Guarded mutation and source integrity

provenance: supported. Targets: traitmech:000152.

Sixteen original objects and fourteen exact snippets verify. The thesis is registered as a source artifact without inventing a DOI. Guarded writer/history, maintained products, live protein audit and source-commit QC passed. Library publication remains pending. The Wright journal access ladder had no legal OA result and lacked an optional Elsevier key; no TDM request or author message. No independent sign-off or status promotion.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/j.bmc.2013.05.056; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1016%2Fj.bmc.2013.05.056&amp;format=json&amp;resultType=core&amp;pageSize=2 | supports | Complete native metadata/abstract, identifiers, author list, journal/pages, publication type, controlled indexing and full-text links read. No primary full experimental text is contained in this source. |
| source-2 | source:uniprot:Q8A3I4-json; https://rest.uniprot.org/uniprotkb/Q8A3I4.json | context_only | Complete native object and scoped main-text scientific assessment. Active unreviewed TrEMBL Q8A3I4, entry 145/sequence 1,484 aa,55914 Da, taxon 226186 B. thetaiotaomicron VPI-5482, locusBT_2970 and proteomeUP000001414. Protein evidence is protein-level; primary structures and citations provide experimental support despite unreviewed status. The alpha1,6-glycoprotein specificity annotation is ARBA automatic, not a direct substrate experiment. Signal1–29 and chain30–484 are SignalP predictions; site308 is a PIRSR prediction. Neither secretion nor this residue is accepted as experimental evidence. 4J27/4J28 link Wright 2013 and chains35–484;4WSJ/4WSK link Jiang 2015 and modeled ranges35–479/35–480. Paper residue labels Asp229/Glu288 are not remapped to current sequence without explicit alignment. No structure coordinates or full construct alignment are contained in this object. |
| source-3 | doi:10.1016/j.bbrc.2022.05.002; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A35660876+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | context_only | Complete native object and scoped main-text scientific assessment. DOI 10.1016/j.bbrc.2022.05.002, PMID35660876, Wang et al.2022, Biochem Biophys Res Commun617Pt1:1–7, concerns NOX2 inhibition after traumatic brain injury in mice. It does not support alpha-fucosidase structure, catalysis or substrate scope. Withdraw the existing graph citation; retain this metadata only as correction provenance. No unrelated full text is acquired. |
| source-4 | source:ols:GO0004560-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004560 | context_only | Complete native object and scoped main-text scientific assessment. Active GO:0004560 is alpha-L-fucosidase activity, catalysis of alpha-L-fucoside plus water to alcohol and L-fucose, with EC3.2.1.51 and RHEA12288 references. This is molecular-function/net-reaction grounding, not a phenotype-class exact match or evidence that every microbial enzyme acts on every fucosylated substrate. |
| source-5 | source:interpro:IPR000933-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000933/ | context_only | Complete native object and scoped main-text scientific assessment. IPR000933 is a family entry named Glycoside hydrolase, family29, cross-referenced to CAZyGH29 and GO:0004560. It can ground a GH29 family node, not an organism-specific BT_2970 identity. The narrative mixes lysosomal/metazoan functions, a Thermotoga structure and reproductive examples. Its alpha1,6 specificity and hexamer description are not universal bacterial family properties and are not transferred to BtFuc2970. |
| source-6 | doi:10.1039/c4sc03739a; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5654414/fullTextXML | supports | Complete native object and scoped main-text scientific assessment. Jiang et al.2015, DOI 10.1039/c4sc03739a, PMID29142681, PMC5654414, Chemical Science6:2782–2789. GH29 retaining hydrolysis proceeds through a covalent fucosyl-enzyme intermediate. This general mechanism is background interpretation; the new experiments use activity-based probes and inhibitors. Purified B. thetaiotaomicron2970 enzyme and recombinant E. coli lysate are labeled; E. coli is the host, not the donor. Crystals soaked with compounds4/5 demonstrate covalent probe adducts.4WSJ compound 5 is better ordered than4WSK compound 4. Figure7 labels Asp229 nucleophile and Glu288 acid/base; these are the paper labels. No natural turnover intermediate or native substrate specificity is directly measured by the aziridine-adduct experiment. Quantified4-methylumbelliferyl-alpha-L-fucopyranoside IC50 assays use human FUCA1 in COS-7 lysate. They are not bacterial kinetic measurements. Fluorescence detects4-methylumbelliferone after quenching. Human lysosomal pH dependence and in-vivo mouse labeling are not transferred to the microbial phenotype. Full main text including tables/captions, biological Methods and crystallography has been read. Bacterial preparation refers to Wright 2013; explicit VPI-5482 and construct sequence are not in the inspected main text. Supplementary PDF, figure pixels, coordinate files and supplemental crystallographic statistics have not been inspected. Main text contains compound 4/5 naming and concentration discrepancies between synthesis, Results and Methods; no new compound-specific kinetic or binding claim is curated from those labels. |
| source-7 | source:whiterose:11552-pdf; https://etheses.whiterose.ac.uk/id/eprint/11552/1/dww501_PhDthesis.pdf | supports | Original York PhD thesis PDF,225 pages. Selected front matter, printed Methods 49–54 and Appendix 167–168 read; physical pages 65,68,69,184 visually inspected. BtFuc2970 chromogenic hydrolysis and printed construct are assessed; remaining thesis not comprehensively reviewed. Source artifact classification is required because the catalog supports DOI/PMID/PMCID for publication-kind objects and the thesis has none of those verified identifiers. |
| source-8 | source:ncbi:taxon28112-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=28112 | context_only | Complete XML inspected. Taxon28112 is Tannerella forsythia, species rank, with Bacteroides forsythus and Tannerella forsythensis synonyms. Type material includes FDC338/ATCC43037; the species grounding does not independently establish every tested strain identity or enzyme phenotype. |
| source-9 | source:ols:CHEBI18287-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18287 | context_only | Complete term object inspected. Active CHEBI:18287 denotes any form of fucose with L configuration, C6H12O5, charge0. It does not force pyranose, alpha or beta product form. Appropriate for complementary net product chemistry where a specific initial anomer was not assayed. |
| source-10 | source:ols:CHEBI208164-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A208164 | context_only | Complete term object inspected. Active two-star CHEBI:208164 is 2-chloro-4-nitrophenol, C6H4ClNO3, charge0; SMILES and InChI place chlorine ortho and nitro para to the phenolic oxygen. No prose definition is provided. It represents the neutral aglycone identity, while the assay above pKa detects its phenolate-containing acid/base equilibrium; neutral grounding does not assert the dominant assay protonation state. |
| source-11 | source:ols:cnpfucoside-search-json; https://www.ebi.ac.uk/ols4/api/search?q=2-chloro-4-nitrophenyl-alpha-L-fucopyranoside&amp;ontology=chebi&amp;rows=50 | context_only | Native search for2-chloro-4-nitrophenyl-alpha-L-fucopyranoside in ChEBI returned numFound0. This single spelling query is not exhaustive and does not prove an exact ontology term is globally absent. Broader synonym search is planned before a label-only decision. |
| source-12 | source:ols:fucopyranoside-search-json; https://www.ebi.ac.uk/ols4/api/search?q=fucopyranoside&amp;ontology=chebi&amp;rows=100 | context_only | All42 returned IDs/labels reviewed; all matching chloro/nitro entries read with their synonyms and definitions. CHEBI:90253 and 90255 are unsubstituted4-nitrophenyl alpha- and beta-L-fucosides, lacking the required chlorine. No exact CNP-fucoside term was found in this complete query result or the exact-name query. This is a bounded search result, not an exhaustive global ontology-absence claim. |
| source-13 | source:pubchem:11359093-json; https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/11359093/JSON | context_only | Native CID 11359093 identity, charge, atom/bond connectivity, five defined tetrahedral stereocenters and all computed properties were inspected. Preferred name(2S,3S,4R,5S,6S)-2-(2-chloro-4-nitrophenoxy)-6-methyloxane-3,4,5-triol, formulaC12H14ClNO7, InChIKeyQURSGHQPKUXLAD-MOBXTKCLSA-N and isomeric SMILES support the alpha-L substrate. Do not substitute CID 44612059, whose web lead leaves the anomer undefined. The registry identifies a chemical structure, not assay purity, catalytic specificity or observed products. |
| source-14 | source:web:tanner1985-pdf-extraction; https://journals.asm.org/doi/pdf/10.1128/jcm.22.3.333-335.1985 | supports | All254 lines of the three-page publisher PDF extraction were read. B. forsythus strains in Table 1 comprise periodontal-pocket42,293,334,338,148,436,2008,R145 and periapicalBV16,BV19,DL12,DL38. The paper reports positive alpha-fucosidase enzyme-panel reactions, not verified carbohydrate growth. Heavy McFarland5 inocula, sterile-water controls, at least duplicate tests and 4 h at 37 C in air apply. Greek glyphs and table layout are damaged; no pixel-based reconstruction or per-strain response fraction is inferred. The An-Ident row combines alpha-fucosidase and N-acetylglucosaminidase. No GH29 family, BtFuc2970 or strain-type assignment follows from this phenotype. |
| source-15 | doi:10.1128/jcm.22.3.333-335.1985; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjcm.22.3.333-335.1985&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Native citation metadata and abstract were read. DOI 10.1128/jcm.22.3.333-335.1985, PMID3930558, PMC268404, Tanner et al.1985 J Clin Microbiol22(3):333–335. The native abstract explicitly includes ASCII alpha-fucosidase in the positive-reaction list for B. forsythus. That exact ASCII wording is independently available and need not be reconstructed from corrupted PDF Greek glyphs. The suggestion that the species may be saccharolytic is tentative, not a growth result. |
| source-16 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native identity, definition, formulaH2O, charge0, SMILES and InChI identify CHEBI:15377 water. Source retrieval time remains unknown. Hydrolytic water input is reaction interpretation, not direct isotope or water-stoichiometry measurement. Unrelated compound-origin literature was not used as alpha-fucosidase evidence. |

## Limits And Additional Notes

- Author self-review, without independent or human scientific sign-off. No paid research or status promotion.
- The primary source for the detailed bacterial assay is Wright 2015, a York PhD thesis, separately cited from the abstract-only Wright 2013 journal article. Selected front matter, printed Methods 49–54 and Appendix 167–168 were read; physical PDF pages 65,68,69,184 were rendered and visually inspected. This is not a full 225-page thesis review or raw-data reanalysis.
- The 475-residue printed construct exactly equals21 vector-derived residues followed by current Q8A3I4 residues 31–484. Native Q8A3I4 is unreviewed entry 145/sequence 1,484 residues, protein evidence level 1, BT_2970, taxon 226186, proteomeUP000001414. Printed sequence correspondence does not authenticate physical samples or every later crystal construct. Signal cleavage/localization and alpha-1,6 specificity annotations retain prediction/automatic-annotation limits.
- Purified truncated His-tagged BtFuc2970 was produced in E. coli BL21(DE3); the host is separate from B. thetaiotaomicron donor/reference identity. CNP-fucoside assays used a 5-minute absorbance time course after thermal equilibration at 37 C,50 mM HEPES,100 mM NaCl,pH 7.4 and 50 nM enzyme. The measurement duration is not an equilibration duration. No universal optimum, growth threshold or quantitative kinetic parameter is encoded.
- The assay directly follows released phenolic chromophore at 405 nm. Complementary L-fucose release and water consumption are net hydrolysis interpretation. Neutral CNP-phenol grounding does not claim it dominates at pH 7.4; phenolate contributes to the readout above its reported pKa. No measured sugar yield, isotope incorporation, initial product anomer or product-ratio claim is made.
- CID 11359093 provides the exact chlorinated alpha-L substrate with five defined stereocenters. Two bounded ChEBI searches returned no exact candidate: the exact-name query had 0 hits and the broader fucopyranoside query 42 entries. These are not exhaustive ontology absence claims. Chlorine-free CHEBI90253/90255 and unspecified-anomer CID 44612059 are not exact substitutes. PubChem is a database grounding, not independent assay evidence.
- Jiang 2015 native main XML, Methods, Table 1 and captions were read; original figures, supporting PDF and atomic coordinates were not independently analyzed. GH29 double displacement is mechanistic context; bacterial aziridine probes form covalent adducts, with the compound 5 complex better ordered. Human FUCA1 kinetic assays and mouse experiments are separate. No ordinary-substrate intermediate, inhibitor efficacy or synthesis-condition claim is transferred.
- Tanner 1985 native abstract supplies the exact ASCII alpha-fucosidase quotation. Publisher PDF text supplies the 12-isolate B. forsythus cohort and diagnostic protocol; Greek glyphs/table geometry remain unverified in original pixels. The An-Ident row combines alpha-fucosidase and N-acetylglucosaminidase. Native taxonomy links the species name to Tannerella forsythia; it does not equate all strains with type material. No GH29 protein assignment, species-wide activity or demonstrated saccharolytic growth follows.
- DOI 10.1016/j.bbrc.2022.05.002 resolves to an unrelated mouse NOX2 traumatic-brain-injury study. Native metadata is retained only for citation correction, not mechanism evidence. Wright 2013 full-text access through the LBNL ladder returned no legal OA result and reported an optional Elsevier key missing; no TDM request or author message was sent.
- Sixteen original source objects and local library records verify; fourteen evidence occurrences match case-sensitively after documented text normalization. Library publication remains pending, not shared. The thesis uses source-artifact identity because no supported publication identifier was verified; no DOI was fabricated. Empty catalog lists and failed gets do not establish remote absence. Previously recorded CBORG budget failures were not retried.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T042206Z-alpha-fucosidase-gh29-aryl-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Alpha-fucosidase: bacterial GH29 hydrolysis and construct scope'
started_at: '2026-12-13T03:19:22Z'
finished_at: '2026-12-13T04:22:06Z'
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
summary: Assess the representative bacterial GH29 CNP-fucoside hydrolysis graph, exact
  chemical and protein identities, printed construct, direct assay readout and separate
  diagnostic cohort. Distinguish complementary net chemistry and covalent-probe experiments
  from ordinary-turnover observations.
source:
  git_revision: b02ff7ad33dacd5f0091f7118af90d8b6673cb4b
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
    sha256: c5b366d1438a9d03867be926f8dca6142ec12c8f104284d84f03a385fac857f7
    role: context
  - path: app/dashboard/priority.json
    sha256: 484145be5867784d7d01541b23260f142c833d95fce2642b1ee24ce9f18a6f60
    role: context
  - path: app/discussions/data.js
    sha256: 182cf92cecf68777197396aacfc3067b561ce03d0ad6c222768cb32d63b5207f
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/alpha_fucosidase_activity.yaml
    sha256: eddae11ea4697d4cc4c8b880af0a29909f93def31e6f5debb0b695b39c686f1b
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/alpha_fucosidase_activity/2026-12-13T035727Z-codex-047213.yaml
    sha256: 2b4ee874f81e9a8e8ffcc887e2679f87ff2b459847065a245085fb1bb5895e7c
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: d920a3167dcd7cab5dc795f8f2049e264cbcacc24041b9862e5ac072a289397e
    role: context
  - path: pages/category/physiology.html
    sha256: ddf367845caf0a78409b172b8d244418dc2338af892f6effaf4b4faf176e3560
    role: context
  - path: pages/data/traits.json
    sha256: eebb65ff445267f2bf9b00ce079d1ba769fa5b714a41ca7942e956c5aa88c3d8
    role: context
  - path: pages/traits/physiology/alpha_fucosidase_activity.html
    sha256: 429641eb335e26c03191876322d7f9b49c9c8bae12fe1bc60efe2f76f9f0b7e1
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: bbd8714f8e4d448437f9f3d7bf9196207da5bf17f509961f8f636b73bf40eb9b
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 10d443f18d8ec4251ff1a947c09b8c3349b025456c70301b7884803119599a59
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 961a75631acf6660d2cc2a1a2f665978c06012fe521daa0aa2996f43d3809132
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 91aa632e9dd916ad296134baaf1008f4510d027d789f820ff141779373c43a87
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ebb3454f544eb9a6ac650219344ed78c3c7ce4f90086835bdf96d6881895fe23
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 1c5a6c15079c16444d3f3fd139ad9a5650c55683534a0124a4b087514be5d96a
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: be7bb7c2e572beef3ec9840bd46cb4cdc1bd10bdebcf21db13d12514ae7fbffe
    role: context
  - path: research/alpha_fucosidase_activity-causal-research-2026-12-13.md
    sha256: 1f4dc849b03d75c6bfc63450fbd65a190c82a9a99527fbe01411c20d7356b6f4
    role: context
  - path: research/alpha_fucosidase_activity-causal-sources-2026-12-13.json
    sha256: f22b356466bd54ea021be18b64003993c31adb47a9de6b36a39c0441a6d7fa58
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
- target_id: traitmech:000152
  path: data/traits/physiology/alpha_fucosidase_activity.yaml
  label: alpha-fucosidase activity
  kind: maintained
  ownership_note: Guarded curation of one physiology record and required provenance/products;
    identifier, phenotype parent and PROPOSED disposition retained.
scope:
  description: Complete record, all seven nodes and six edges, protein example, definition,
    citations, canonical examples, discussions, history and affected products.
  selection: One microbial enzyme-activity record; no whole-family or corpus completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000152
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected experimental material
    reason: Remaining thesis sections, Wright 2013 full-text Methods, Jiang supporting
      PDF/figure pixels/coordinates, Tanner PDF pixels and raw data were unavailable
      or unassessed.
  - target: Other fucosidase mechanisms and physiological scope
    reason: No universal linkage, family, localization, glycan-utilization or growth
      claim.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000152
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000152
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000152
  command: uv run --offline python .temp/causal-20261210/inspect_afuc_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and definition indexes agree; unrelated protein
    uses, mapping owners and ontology lock are preserved. The exact-match candidate
    report has no row for this target and is byte-for-byte unchanged.
  target_ids:
  - traitmech:000152
  command: uv run --offline python .temp/causal-20261210/verify_afuc_products_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Sixteen original sources and fourteen exact evidence occurrences verify
    locally; publication is pending.
  target_ids:
  - traitmech:000152
  command: uv run --offline python .temp/causal-20261210/verify_afuc_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000152
  command: uv run --offline python .temp/causal-20261210/check_afuc_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current Q8A3I4 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000152
  command: uv run --offline python .temp/causal-20261210/run_afuc_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/j.bmc.2013.05.056
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1016%2Fj.bmc.2013.05.056&format=json&resultType=core&pageSize=2
  accessed_at: '2026-12-13T03:22:26.196665Z'
  support: supports
  summary: Complete native metadata/abstract, identifiers, author list, journal/pages,
    publication type, controlled indexing and full-text links read. No primary full
    experimental text is contained in this source.
  snapshot_sha256: 572acfe1a906bb3ab6eb54ff9f3588a1b87abe799345f10fa764f53092c1abd7
- evidence_id: source-2
  kind: database
  reference: source:uniprot:Q8A3I4-json
  locator: https://rest.uniprot.org/uniprotkb/Q8A3I4.json
  accessed_at: '2026-12-13T03:32:00.179154Z'
  support: context_only
  summary: Complete native object and scoped main-text scientific assessment. Active
    unreviewed TrEMBL Q8A3I4, entry 145/sequence 1,484 aa,55914 Da, taxon 226186 B.
    thetaiotaomicron VPI-5482, locusBT_2970 and proteomeUP000001414. Protein evidence
    is protein-level; primary structures and citations provide experimental support
    despite unreviewed status. The alpha1,6-glycoprotein specificity annotation is
    ARBA automatic, not a direct substrate experiment. Signal1–29 and chain30–484
    are SignalP predictions; site308 is a PIRSR prediction. Neither secretion nor
    this residue is accepted as experimental evidence. 4J27/4J28 link Wright 2013
    and chains35–484;4WSJ/4WSK link Jiang 2015 and modeled ranges35–479/35–480. Paper
    residue labels Asp229/Glu288 are not remapped to current sequence without explicit
    alignment. No structure coordinates or full construct alignment are contained
    in this object.
  snapshot_sha256: 076281573a97a305d26e11d6e3aeb68b9a1501b4bd16b2017cfd1b0662d8cf7c
- evidence_id: source-3
  kind: database
  reference: doi:10.1016/j.bbrc.2022.05.002
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A35660876+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T03:32:00.180634Z'
  support: context_only
  summary: Complete native object and scoped main-text scientific assessment. DOI
    10.1016/j.bbrc.2022.05.002, PMID35660876, Wang et al.2022, Biochem Biophys Res
    Commun617Pt1:1–7, concerns NOX2 inhibition after traumatic brain injury in mice.
    It does not support alpha-fucosidase structure, catalysis or substrate scope.
    Withdraw the existing graph citation; retain this metadata only as correction
    provenance. No unrelated full text is acquired.
  snapshot_sha256: e1a8f70d3e621aa672362d285f507d34890fac1691b3ac42ba7a852012314575
- evidence_id: source-4
  kind: database
  reference: source:ols:GO0004560-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004560
  accessed_at: '2026-12-13T03:32:00.181870Z'
  support: context_only
  summary: Complete native object and scoped main-text scientific assessment. Active
    GO:0004560 is alpha-L-fucosidase activity, catalysis of alpha-L-fucoside plus
    water to alcohol and L-fucose, with EC3.2.1.51 and RHEA12288 references. This
    is molecular-function/net-reaction grounding, not a phenotype-class exact match
    or evidence that every microbial enzyme acts on every fucosylated substrate.
  snapshot_sha256: 6d741ceba128f75b2687c457dc848fb5c5219aca363da67d61d9fe2967104501
- evidence_id: source-5
  kind: database
  reference: source:interpro:IPR000933-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000933/
  accessed_at: '2026-12-13T03:32:00.183102Z'
  support: context_only
  summary: Complete native object and scoped main-text scientific assessment. IPR000933
    is a family entry named Glycoside hydrolase, family29, cross-referenced to CAZyGH29
    and GO:0004560. It can ground a GH29 family node, not an organism-specific BT_2970
    identity. The narrative mixes lysosomal/metazoan functions, a Thermotoga structure
    and reproductive examples. Its alpha1,6 specificity and hexamer description are
    not universal bacterial family properties and are not transferred to BtFuc2970.
  snapshot_sha256: 62e93194c6c3a1d8f810fb30cb30d38735abd3942eb46f9ab3d63f55ff816c9a
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1039/c4sc03739a
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5654414/fullTextXML
  accessed_at: '2026-12-13T03:32:00.187914Z'
  support: supports
  summary: Complete native object and scoped main-text scientific assessment. Jiang
    et al.2015, DOI 10.1039/c4sc03739a, PMID29142681, PMC5654414, Chemical Science6:2782–2789.
    GH29 retaining hydrolysis proceeds through a covalent fucosyl-enzyme intermediate.
    This general mechanism is background interpretation; the new experiments use activity-based
    probes and inhibitors. Purified B. thetaiotaomicron2970 enzyme and recombinant
    E. coli lysate are labeled; E. coli is the host, not the donor. Crystals soaked
    with compounds4/5 demonstrate covalent probe adducts.4WSJ compound 5 is better
    ordered than4WSK compound 4. Figure7 labels Asp229 nucleophile and Glu288 acid/base;
    these are the paper labels. No natural turnover intermediate or native substrate
    specificity is directly measured by the aziridine-adduct experiment. Quantified4-methylumbelliferyl-alpha-L-fucopyranoside
    IC50 assays use human FUCA1 in COS-7 lysate. They are not bacterial kinetic measurements.
    Fluorescence detects4-methylumbelliferone after quenching. Human lysosomal pH
    dependence and in-vivo mouse labeling are not transferred to the microbial phenotype.
    Full main text including tables/captions, biological Methods and crystallography
    has been read. Bacterial preparation refers to Wright 2013; explicit VPI-5482
    and construct sequence are not in the inspected main text. Supplementary PDF,
    figure pixels, coordinate files and supplemental crystallographic statistics have
    not been inspected. Main text contains compound 4/5 naming and concentration discrepancies
    between synthesis, Results and Methods; no new compound-specific kinetic or binding
    claim is curated from those labels.
  snapshot_sha256: 7426c24506ee004f6a7875789b51375545eeb39dc2419e8105632b5230c9985d
- evidence_id: source-7
  kind: primary_source
  reference: source:whiterose:11552-pdf
  locator: https://etheses.whiterose.ac.uk/id/eprint/11552/1/dww501_PhDthesis.pdf
  accessed_at: '2026-12-13T03:38:21.158498Z'
  support: supports
  summary: Original York PhD thesis PDF,225 pages. Selected front matter, printed
    Methods 49–54 and Appendix 167–168 read; physical pages 65,68,69,184 visually
    inspected. BtFuc2970 chromogenic hydrolysis and printed construct are assessed;
    remaining thesis not comprehensively reviewed. Source artifact classification
    is required because the catalog supports DOI/PMID/PMCID for publication-kind objects
    and the thesis has none of those verified identifiers.
  snapshot_sha256: aec70c2a64369868a6bc01e2d634f862deb154efb06e637b3dfaf8fb99551c17
- evidence_id: source-8
  kind: database
  reference: source:ncbi:taxon28112-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=28112
  accessed_at: '2026-12-13T03:42:09.676075Z'
  support: context_only
  summary: Complete XML inspected. Taxon28112 is Tannerella forsythia, species rank,
    with Bacteroides forsythus and Tannerella forsythensis synonyms. Type material
    includes FDC338/ATCC43037; the species grounding does not independently establish
    every tested strain identity or enzyme phenotype.
  snapshot_sha256: 931bddfcbfe22a04e42beb6ac6031cf91c1fcbad7afe617d661e0e9435a685ec
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI18287-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18287
  accessed_at: '2026-12-13T03:42:09.678195Z'
  support: context_only
  summary: Complete term object inspected. Active CHEBI:18287 denotes any form of
    fucose with L configuration, C6H12O5, charge0. It does not force pyranose, alpha
    or beta product form. Appropriate for complementary net product chemistry where
    a specific initial anomer was not assayed.
  snapshot_sha256: 8b09c96350d056519950fad211cbde7b9c44449bceb6bd244dd96aa57f324e8c
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI208164-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A208164
  accessed_at: '2026-12-13T03:42:09.679982Z'
  support: context_only
  summary: Complete term object inspected. Active two-star CHEBI:208164 is 2-chloro-4-nitrophenol,
    C6H4ClNO3, charge0; SMILES and InChI place chlorine ortho and nitro para to the
    phenolic oxygen. No prose definition is provided. It represents the neutral aglycone
    identity, while the assay above pKa detects its phenolate-containing acid/base
    equilibrium; neutral grounding does not assert the dominant assay protonation
    state.
  snapshot_sha256: bbc637b8a5d32cc28cc91b3c122464269eedd2c0d14f6248760273963f05e474
- evidence_id: source-11
  kind: search
  reference: source:ols:cnpfucoside-search-json
  locator: https://www.ebi.ac.uk/ols4/api/search?q=2-chloro-4-nitrophenyl-alpha-L-fucopyranoside&ontology=chebi&rows=50
  accessed_at: '2026-12-13T03:42:09.681651Z'
  support: context_only
  summary: Native search for2-chloro-4-nitrophenyl-alpha-L-fucopyranoside in ChEBI
    returned numFound0. This single spelling query is not exhaustive and does not
    prove an exact ontology term is globally absent. Broader synonym search is planned
    before a label-only decision.
  snapshot_sha256: 8d33fdeb26a2d16294a3c5f4a7f444578bb462aa6036d45a15e9bfadfe47fbd2
  search_scope: 'Bounded OLS ChEBI name query recorded in the source URL: exact CNP-fucoside
    query returned0 hits; broader fucopyranoside query returned42 entries. This does
    not establish global absence.'
- evidence_id: source-12
  kind: search
  reference: source:ols:fucopyranoside-search-json
  locator: https://www.ebi.ac.uk/ols4/api/search?q=fucopyranoside&ontology=chebi&rows=100
  accessed_at: '2026-12-13T03:44:57.399954Z'
  support: context_only
  summary: All42 returned IDs/labels reviewed; all matching chloro/nitro entries read
    with their synonyms and definitions. CHEBI:90253 and 90255 are unsubstituted4-nitrophenyl
    alpha- and beta-L-fucosides, lacking the required chlorine. No exact CNP-fucoside
    term was found in this complete query result or the exact-name query. This is
    a bounded search result, not an exhaustive global ontology-absence claim.
  snapshot_sha256: 0e4460a01da6cb00e89a6775bb76427cd92a2cbd96ec49dca28ada36befeaa93
  search_scope: 'Bounded OLS ChEBI name query recorded in the source URL: exact CNP-fucoside
    query returned0 hits; broader fucopyranoside query returned42 entries. This does
    not establish global absence.'
- evidence_id: source-13
  kind: database
  reference: source:pubchem:11359093-json
  locator: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/11359093/JSON
  accessed_at: '2026-12-13T03:44:57.402746Z'
  support: context_only
  summary: Native CID 11359093 identity, charge, atom/bond connectivity, five defined
    tetrahedral stereocenters and all computed properties were inspected. Preferred
    name(2S,3S,4R,5S,6S)-2-(2-chloro-4-nitrophenoxy)-6-methyloxane-3,4,5-triol, formulaC12H14ClNO7,
    InChIKeyQURSGHQPKUXLAD-MOBXTKCLSA-N and isomeric SMILES support the alpha-L substrate.
    Do not substitute CID 44612059, whose web lead leaves the anomer undefined. The
    registry identifies a chemical structure, not assay purity, catalytic specificity
    or observed products.
  snapshot_sha256: 660b055d20b480c41ff52d36a99113797b70d857a822cd7423e8748216ed6a05
- evidence_id: source-14
  kind: primary_source
  reference: source:web:tanner1985-pdf-extraction
  locator: https://journals.asm.org/doi/pdf/10.1128/jcm.22.3.333-335.1985
  accessed_at: '2026-12-13T03:40:05.693790Z'
  support: supports
  summary: All254 lines of the three-page publisher PDF extraction were read. B. forsythus
    strains in Table 1 comprise periodontal-pocket42,293,334,338,148,436,2008,R145
    and periapicalBV16,BV19,DL12,DL38. The paper reports positive alpha-fucosidase
    enzyme-panel reactions, not verified carbohydrate growth. Heavy McFarland5 inocula,
    sterile-water controls, at least duplicate tests and 4 h at 37 C in air apply.
    Greek glyphs and table layout are damaged; no pixel-based reconstruction or per-strain
    response fraction is inferred. The An-Ident row combines alpha-fucosidase and
    N-acetylglucosaminidase. No GH29 family, BtFuc2970 or strain-type assignment follows
    from this phenotype.
  snapshot_sha256: 16ad73993656e4f52679762dd09ad066a988e52fad4986f775262ab210e3e96e
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1128/jcm.22.3.333-335.1985
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjcm.22.3.333-335.1985&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T03:40:05.693790Z'
  support: supports
  summary: Native citation metadata and abstract were read. DOI 10.1128/jcm.22.3.333-335.1985,
    PMID3930558, PMC268404, Tanner et al.1985 J Clin Microbiol22(3):333–335. The native
    abstract explicitly includes ASCII alpha-fucosidase in the positive-reaction list
    for B. forsythus. That exact ASCII wording is independently available and need
    not be reconstructed from corrupted PDF Greek glyphs. The suggestion that the
    species may be saccharolytic is tentative, not a growth result.
  snapshot_sha256: f9e81f1ab25be9b77f2188124634d6b63eab1c5a4f7daea2c1315afeb054bd95
- evidence_id: source-16
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T03:40:05.693790Z'
  support: context_only
  summary: Native identity, definition, formulaH2O, charge0, SMILES and InChI identify
    CHEBI:15377 water. Source retrieval time remains unknown. Hydrolytic water input
    is reaction interpretation, not direct isotope or water-stoichiometry measurement.
    Unrelated compound-origin literature was not used as alpha-fucosidase evidence.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
assessments:
- assessment_id: identity
  area: identity
  topic: Organism phenotype and molecular function
  outcome: supported
  summary: The definition denotes cellular alpha-L-fucosidase production with corresponding
    aglycones. The representative GH29 assay includes a phenolic aglycone. GO:0004560
    is molecular-function grounding, not an equivalent organism phenotype. PROPOSED
    disposition and phenotype parent remain unchanged.
  target_ids:
  - traitmech:000152
  evidence_ids:
  - source-4
  - source-6
  - source-7
- assessment_id: protein-substrate
  area: graph
  topic: Bacterial enzyme and exact assay substrate
  outcome: supported
  summary: Graph alpha_fucosidase_hydrolysis_sketch edges 0/1 use primary purified
    BtFuc2970 activity and CNP-fucoside Methods. InterPro denotes a taxon-agnostic
    GH29 family; BT_2970 is example metadata. Exact CID 11359093 preserves chlorine
    and alpha-L stereochemistry. Bounded ChEBI searches do not justify substituting
    pNP fucoside or an unspecified-anomer compound.
  target_ids:
  - traitmech:000152
  evidence_ids:
  - source-7
  - source-2
  - source-5
  - source-13
  - source-11
  - source-12
- assessment_id: water-products
  area: graph
  topic: Measured phenolic output and complementary chemistry
  outcome: supported
  summary: Edges 2–4 represent neutral net hydrolysis. The thesis directly follows
    phenolic chromophore release at 405 nm; L-fucose output and water input are chemical
    interpretation. The 5-minute time course is distinct from thermal equilibration
    at 37 C. Phenolate contributes at assay pH 7.4; neutral CNP-phenol grounding does
    not assert dominant protonation. No observed sugar ratio, initial anomer or isotope
    incorporation.
  target_ids:
  - traitmech:000152
  evidence_ids:
  - source-7
  - source-6
  - source-4
  - source-13
  - source-9
  - source-10
  - source-16
- assessment_id: construct
  area: grounding
  topic: Current reference and exact printed construct
  outcome: supported
  summary: Q8A3I4 is unreviewed entry 145/sequence 1,484 residues, taxon 226186 and
    UP000001414. The 475-aa printed thesis construct exactly matches a 21-aa vector
    prefix plus residues 31–484. E. coli BL21(DE3) is the expression host. This validates
    printed sequence correspondence, not physical sample identity, native secretion
    or every later crystal construct; automatic specificity and signal predictions
    remain qualified.
  target_ids:
  - traitmech:000152
  evidence_ids:
  - source-2
  - source-7
  - source-1
- assessment_id: diagnostic
  area: evidence
  topic: Independent diagnostic cohort
  outcome: supported
  summary: Edge 5 and the Tannerella example use an exact native abstract quote plus
    separately inspected publisher text. The primary diagnostic cohort has 12 B. forsythus
    isolates; the An-Ident row combines two activities. Taxonomy links the species
    name but does not equate all isolates to type material. No GH29 assignment, species-wide
    activity or demonstrated growth is inferred.
  target_ids:
  - traitmech:000152
  evidence_ids:
  - source-15
  - source-14
  - source-8
- assessment_id: mechanism
  area: completeness
  topic: Retaining chemistry and probe-adduct boundaries
  outcome: supported
  summary: Jiang 2015 supplies retaining double-displacement context and bacterial
    covalent aziridine-probe structures. Those adducts are distinct from ordinary
    CNP-fucoside turnover; human FUCA1 kinetics and mouse experiments remain separate.
    No inhibitor potency, natural glycan specificity, universal GH29 property or atomic
    intermediate is invented. The thesis and abstract-only Wright 2013 have separate
    evidential roles.
  target_ids:
  - traitmech:000152
  evidence_ids:
  - source-6
  - source-7
  - source-1
  - source-5
- assessment_id: citation-correction
  area: evidence
  topic: Withdrawal of unrelated mouse citation
  outcome: supported
  summary: Native bibliographic identity verifies that DOI 10.1016/j.bbrc.2022.05.002
    concerns mouse NOX2 traumatic brain injury. Its former mechanism attribution is
    withdrawn and retained only as correction provenance. Earlier curation events
    remain append-only.
  target_ids:
  - traitmech:000152
  evidence_ids:
  - source-3
- assessment_id: provenance
  area: provenance
  topic: Guarded mutation and source integrity
  outcome: supported
  summary: Sixteen original objects and fourteen exact snippets verify. The thesis
    is registered as a source artifact without inventing a DOI. Guarded writer/history,
    maintained products, live protein audit and source-commit QC passed. Library publication
    remains pending. The Wright journal access ladder had no legal OA result and lacked
    an optional Elsevier key; no TDM request or author message. No independent sign-off
    or status promotion.
  target_ids:
  - traitmech:000152
  evidence_ids:
  - source-7
  - source-1
  - source-2
  - source-6
findings: []
actions: []
links:
- research/alpha_fucosidase_activity-causal-sources-2026-12-13.json
- research/alpha_fucosidase_activity-causal-research-2026-12-13.md
- history/records/alpha_fucosidase_activity/2026-12-13T035727Z-codex-047213.yaml
limitations:
- Author self-review, without independent or human scientific sign-off. No paid research
  or status promotion.
- The primary source for the detailed bacterial assay is Wright 2015, a York PhD thesis,
  separately cited from the abstract-only Wright 2013 journal article. Selected front
  matter, printed Methods 49–54 and Appendix 167–168 were read; physical PDF pages
  65,68,69,184 were rendered and visually inspected. This is not a full 225-page thesis
  review or raw-data reanalysis.
- The 475-residue printed construct exactly equals21 vector-derived residues followed
  by current Q8A3I4 residues 31–484. Native Q8A3I4 is unreviewed entry 145/sequence
  1,484 residues, protein evidence level 1, BT_2970, taxon 226186, proteomeUP000001414.
  Printed sequence correspondence does not authenticate physical samples or every
  later crystal construct. Signal cleavage/localization and alpha-1,6 specificity
  annotations retain prediction/automatic-annotation limits.
- Purified truncated His-tagged BtFuc2970 was produced in E. coli BL21(DE3); the host
  is separate from B. thetaiotaomicron donor/reference identity. CNP-fucoside assays
  used a 5-minute absorbance time course after thermal equilibration at 37 C,50 mM
  HEPES,100 mM NaCl,pH 7.4 and 50 nM enzyme. The measurement duration is not an equilibration
  duration. No universal optimum, growth threshold or quantitative kinetic parameter
  is encoded.
- The assay directly follows released phenolic chromophore at 405 nm. Complementary
  L-fucose release and water consumption are net hydrolysis interpretation. Neutral
  CNP-phenol grounding does not claim it dominates at pH 7.4; phenolate contributes
  to the readout above its reported pKa. No measured sugar yield, isotope incorporation,
  initial product anomer or product-ratio claim is made.
- 'CID 11359093 provides the exact chlorinated alpha-L substrate with five defined
  stereocenters. Two bounded ChEBI searches returned no exact candidate: the exact-name
  query had 0 hits and the broader fucopyranoside query 42 entries. These are not
  exhaustive ontology absence claims. Chlorine-free CHEBI90253/90255 and unspecified-anomer
  CID 44612059 are not exact substitutes. PubChem is a database grounding, not independent
  assay evidence.'
- Jiang 2015 native main XML, Methods, Table 1 and captions were read; original figures,
  supporting PDF and atomic coordinates were not independently analyzed. GH29 double
  displacement is mechanistic context; bacterial aziridine probes form covalent adducts,
  with the compound 5 complex better ordered. Human FUCA1 kinetic assays and mouse
  experiments are separate. No ordinary-substrate intermediate, inhibitor efficacy
  or synthesis-condition claim is transferred.
- Tanner 1985 native abstract supplies the exact ASCII alpha-fucosidase quotation.
  Publisher PDF text supplies the 12-isolate B. forsythus cohort and diagnostic protocol;
  Greek glyphs/table geometry remain unverified in original pixels. The An-Ident row
  combines alpha-fucosidase and N-acetylglucosaminidase. Native taxonomy links the
  species name to Tannerella forsythia; it does not equate all strains with type material.
  No GH29 protein assignment, species-wide activity or demonstrated saccharolytic
  growth follows.
- DOI 10.1016/j.bbrc.2022.05.002 resolves to an unrelated mouse NOX2 traumatic-brain-injury
  study. Native metadata is retained only for citation correction, not mechanism evidence.
  Wright 2013 full-text access through the LBNL ladder returned no legal OA result
  and reported an optional Elsevier key missing; no TDM request or author message
  was sent.
- Sixteen original source objects and local library records verify; fourteen evidence
  occurrences match case-sensitively after documented text normalization. Library
  publication remains pending, not shared. The thesis uses source-artifact identity
  because no supported publication identifier was verified; no DOI was fabricated.
  Empty catalog lists and failed gets do not establish remote absence. Previously
  recorded CBORG budget failures were not retried.
tags:
- microbiology
- alpha-fucosidase
- gh29
- aryl-fucoside-hydrolysis
```
