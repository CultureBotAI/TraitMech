# Perchlorate respiration: native growth genetics and separate terminal chemistry

- Review: 20261211T133526Z-perchlorate-native-genetics-terminal-chemistry
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T11:42:39Z
- Finished UTC: 2026-12-11T13:35:26Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Native bacterial genetics, purified PcrAB and recombinant Cld chemistry support a bounded mechanism. Source organisms, expression hosts and conditional growth endpoints remain distinct. Native component and ontology checks resolve identity errors while physiological electron transfer, regulation and energy coupling remain open.

## Scope And Provenance

One graph with ten nodes, eleven edges and four protein references; canonical/discussion notes and the qualified Bender evidence note, curation history and affected generated products.

Selection: One existing microbiology metabolism record selected after fumarate respiration. Primary studies, selected native images and current native identity records assessed. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5be8e92d7e4b26d41b1f1f61a02dd027a9edf903.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000197 | data/traits/metabolism/perchlorate_respiration.yaml | maintained | perchlorate respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-graphs | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-graph-protein-taxa | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-predicate-domains | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-snippets | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-uniprot | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| ground-nodes | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| ground-predicates | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-proposals | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| check-biolink-coverage | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| gen-pages | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| gen-priority-dashboard | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| gen-discussions-data | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| validate-history | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| validate-products | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-writers | passed | True | traitmech:000197 | Maintained validation or regeneration passed for the curated record and affected products. |
| qc | passed | True | traitmech:000197 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000197 | Every declared public input hash equals its committed blob. |
| derived-products | passed | True | traitmech:000197 | The search entry and rendered graph fields equal the maintained record; other changed pages contain only a corpus timestamp change. |
| source-identity-canary | passed | True | traitmech:000197 | Schema, graph, predicates, excerpts and protein coverage passed. Sixteen excerpt placements match retained primary evidence; native component metadata, complete sequence checksums and direct experimental-structure citation links were verified. |

## Scientific And Domain Assessments

### Edges0-3: acceptor use and PcrAB terminal chemistry

graph: supported. Targets: traitmech:000197.

Purified native PS PcrAB shows substrate-dependent artificial NADH/PMS oxidation, while native growth and extracellular-ion measurements establish the organismal context. Chlorite is the assigned two-step product, not a newly measured direct mass balance. Other oxyanion activity precludes absolute specificity. PcrC/D are not assigned as structural components of purified PcrAB. Figure7 panels A/B are reversed in the caption; static gating and Figure9 remain models.

### Edges4-7: recombinant Cld input and measured products

graph: supported. Targets: traitmech:000197.

Lee isotope MS and no-enzyme controls support chlorite-derived oxygen. Ion chromatography distinguishes chloride, residual chlorite and starting chlorate impurity. The reported 49% chloride, 51% residual substrate and 41% oxygen yield do not imply complete turnover or perfect balance. Proposed rebound intermediates are not uniquely established. Native main text, three figure images and Scheme1 were assessed; unavailable SI plots were not.

### Edge4 and Cld node: source organism and expression host

graph: supported. Targets: traitmech:000197.

The preceding Streit expression study identifies RCB-derived Cld engineered after the predicted signal cleavage site for E. coli TunerDE3 expression in pET41a/pBSCld. The source organism is not the expression host or native PS genetics context. Reported commercial sequencing does not independently certify a complete construct sequence here. Inferred oligomeric stoichiometry and the broader kinetic study are outside this graph claim.

### Edges8-10: conditional native genetic contributions

graph: supported. Targets: traitmech:000197.

PS clean in-frame pcrA/pcrB/cld deletions and individual complementation support conditional growth contributions, with nitrate growth retained and varying mixed-acceptor growth lags/rates. Four wells are not reclassified as four independent biological cultures. The cld/pcrA double deletion restores only the nitrate phase. No edge turns that rescue into restored perchlorate respiration or treats one protein alone as sufficient. RCB cassette disruption remains separately qualified for polarity and absent complementation.

### Native Pcr components and RCB Cld precursor

grounding: supported. Targets: traitmech:000197.

Reviewed RCB Q47CW6 is a PcrA component, not a complex identifier. Native PS G8QM55/G8QM54 remain unreviewed with PE1, exact entry/sequence versions, verified complete-sequence MD5s and directly cited experimental PDB4YDD/Youngblut2016. The PcrA structural chain lacks the signal segment. Reviewed Q47CX0/Daro_2580 adds a 282-residue RCB Cld precursor directly citing both assessed Cld studies, with native checksum verified and the truncated expression construct distinguished. No absent native geneName or proteome is invented. Current A. oryzae PS naming is distinguished from the papers A. suillum PS naming.

### Chemical identities and separate Cld molecular function

grounding: supported. Targets: traitmech:000197.

Active native perchlorate, chlorite, chloride and dioxygen terms match formulas and charges. GO0050587 grounds a separate molecular function; its displayed equation does not override the experimentally assessed decomposition direction. Chemical ontology identity alone does not establish physiological coupling or pathway flux.

### Rejected broad and obsolete exact identities

grounding: supported. Targets: traitmech:000197.

IPR017840 is a subunit family, not the whole module. GO0034937 is obsolete without replacement and formerly represented only the first reduction step. The bulk GO retirement criterion is ontology context, not biological disproof. GO0019645 includes gradient generation, so measured conditional growth retains a reviewed contextual label. No exhaustive absence of all possible external terms is asserted.

### Twenty-one selected sources and retained generated products

provenance: supported. Targets: traitmech:000197.

Original files, selected image members, library objects/records and exact deferred-publication receipts were verified. Native article data and task-created image bundles remain distinct from processed Bender and GO-tracker text. Failed supplemental bodies are excluded. Melnyk2015 is bounded comparative context, not an added causal perturbation. Guarded history, regenerated products and exact-commit QC are retained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/mbio.00769-13; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3884062/fullTextXML | supports | Native JATS title/DOI/PMID checked; all main text, Methods, Tables1/2 and five main figure images/captions assessed. Native PS in-frame deletions and individual complementation support conditional growth requirements. Four wells per characterized condition are not asserted to be four biological replicates. Mixed-acceptor complementation has variable lag/rates. cld+pcrA double deletion rescues nitrate-phase growth without perchlorate respiration; chlorite toxicity is proposed, not directly measured. Regulatory signaling, chaperone steps and electron partners remain hypotheses. Supplemental plots/tables were inaccessible: PMC responses failed native signatures and the Europe PMC archive attempts timed out or returned503. Their captions and main Results were read; no visual review of supplemental plots is claimed. |
| source-2 | doi:10.1074/jbc.m116.714618; https://pmc.ncbi.nlm.nih.gov/articles/PMC4861485/ | supports | Native PMC HTML title/DOI/PMID checked; all main text/Methods, nine main figures, Table1 image and Table2 HTML assessed. Purified native PS PcrAB artificial-donor kinetics, static structures and native genomic mutants are distinct evidence. Figure7 directly measures extracellular ions and growth but its caption reverses A/B chemical labels; image A is perchlorate and B chlorate. Figure9 is a proposed cycle. No direct physiological donor/ATP coupling, raw diffraction or complete-construct verification. Invalid supplement bodies are excluded; selected native images are retained separately. Journal copyright is not relabeled from a different repository PDF cover. |
| source-3 | doi:10.1186/s12864-015-2011-5; https://bmcgenomics.biomedcentral.com/counter/pdf/10.1186/s12864-015-2011-5 | supports | Native publisher PDF DOI/title and CC-BY4.0 notice verified. Main text/Methods through Conclusions read; Figure4 on page5 visually assessed for variable PRI core/accessory content. Comparative13DPRB genomic-island evidence supplies context rather than new perturbation causality. Other figure images, supplemental accession tables, full bibliography and sequence/genome reanalysis not comprehensively assessed. |
| source-4 | source:ols:CHEBI17996-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17996 | context_only | Active chloride identity Cl(-1) verified. Chemical identity alone does not establish the biological product balance. |
| source-5 | source:interpro:IPR017840-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017840/ | context_only | Native active family is DMSO reductase family typeII molybdopterin subunit. It is a broad alpha-subunit family, not the complete PcrABCD or PcrAB complex; therefore it is rejected as an exact whole-module identity. |
| source-6 | source:uniprot:perchlorate-pcra-reference-json; https://rest.uniprot.org/uniprotkb/search?query=accession%3AQ47CW6&amp;format=json&amp;size=500 | context_only | Native reviewed Q47CW6 PcrA/Daro2584 entry107 sequence1,927aa,taxon159087,PE1 checked. Complete sequence MD5 verified; direct PMID16030201/DOI2005 and genome citation metadata verified. No Proteomes cross-reference is present. The component is not the whole complex, and cassette-disruption polarity limits autonomous subunit interpretation. |
| source-7 | source:web:doi-10.1128-jb.187.15.5090-5096.2005-publisher-extractions; https://journals.asm.org/doi/full/10.1128/jb.187.15.5090-5096.2005 | supports | Main text, Methods, Table1 and seven figure captions assessed. RCB antibiotic-cassette pcrA disruption has a polarity caveat; Figure5 growth uses duplicate incubations. D.agitata regulation and predicted PcrC/D roles remain separate. No figure images or raw data assessed. |
| source-8 | source:pmc:PMC4861485-native-main-supplement-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC4861485/ | supports | All nine main figures and Table1 image assessed, with Table2 in native HTML. Figure7 caption reverses its chemical panel labels; actual A perchlorate, B chlorate. Figure2 is static structure; Figure9 a proposed cycle. No raw image/diffraction reanalysis. Supplement ZIP/DOCX bodies are invalid and excluded. |
| source-9 | doi:10.1073/pnas.0804279105; https://pmc.ncbi.nlm.nih.gov/articles/PMC2572943/ | supports | Native PMC title/DOI/PMID and all main Results/Discussion/Methods plus captions assessed. Chlorite-derived oxygen is supported by isotope MS and no-enzyme controls; IC distinguishes chloride, residual chlorite and initial chlorate impurity. Observed49%chloride and41%oxygen with residual substrate are not a perfect full-turnover balance. PAA stopped-flow and high-chlorite EPR observations do not uniquely establish the proposed rebound mechanism. Main images and SI are registered separately if valid; the expression construct is resolved through the preceding Streit2008 study. |
| source-10 | doi:10.1021/bi800163x; https://pmc.ncbi.nlm.nih.gov/articles/PMC3742725/ | supports | Native title/DOI/PMID and construct-related Experimental Procedures/Results assessed. RCB-derived Cld was engineered after the predicted signal-peptide cleavage site in pET41a/pBSCld and expressed in E.coli TunerDE3. Source organism and expression host are distinct. Reported construct sequencing is not independent full-construct verification. The inferred oligomeric stoichiometry is not promoted to a graph claim. Other kinetic findings, images and supplements are outside this construct-identity use. |
| source-11 | source:ols:CHEBI49706-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A49706 | context_only | Active perchlorate identity ClO4(-1) verified; chemical identity alone does not establish the biological pathway. |
| source-12 | source:ols:CHEBI17441-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17441 | context_only | Active chlorite identity ClO2(-1) verified; extracellular chlorite mass balance is not asserted from Pcr donor-oxidation assays. |
| source-13 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379 | context_only | Active dioxygen identity O2(0) verified; downstream respiratory oxygen consumption and energy coupling require separate evidence. |
| source-14 | source:ols:GO0034937-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0034937 | context_only | Native term is obsolete without replacement and formerly represented a single perchlorate-to-chlorate step. Rejected as an active exact grounding; primary biochemical evidence is assessed separately. |
| source-15 | source:ols:GO0050587-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050587 | context_only | Active chlorite O2-lyase molecular function verified. Native definition writes chloride+O2=chlorite; graph notes explicitly follow the measured chlorite decomposition direction. |
| source-16 | source:uniprot:azospira-ps-pcrab-cld-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3ADsui_0149+OR+gene_exact%3ADsui_0148+OR+gene_exact%3ADsui_0145&amp;format=json&amp;size=500 | context_only | Native G8QM55/G8QM54 PS component records verified with full-sequence MD5s, Dsui_0149/0148 loci, taxon640081, PE1, entry78/64 and sequence1. Both directly link experimental X-ray4YDD to PMID26940877/Youngblut2016. No native geneName or proteome is invented. The initial query returned two proteins and does not establish Cld absence. |
| source-17 | source:uniprot:Q47CX0-json; https://rest.uniprot.org/uniprotkb/search?query=accession%3AQ47CX0&amp;format=json&amp;size=500 | context_only | Reviewed RCB Q47CX0/Daro_2580 precursor,282residues,entry93/sequence1,PE1 and full-sequence MD5 verified. Native entry directly cites PMID18422344 and PMID18840691. No native geneName or proteome is supplied; signal-truncated E.coli preparation is distinguished without claiming complete construct equivalence. |
| source-18 | source:tavily:go-ontology-issue-28108; https://github.com/geneontology/go-ontology/issues/28108 | context_only | Processed CBORG extraction of the GO tracker page includes GO0034937 in a bulk obsoletion based on annotation and cross-reference criteria. This is ontology-curation context, not a new experimental test of PcrAB. The original tool response is retained unchanged; it is not native GitHub JSON or HTML. |
| source-19 | source:pmc:PMC3884062-native-main-supplement-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC3884062/ | supports | All five main figure images assessed against native captions and Results. Figure3 shows transposon phenotypes; Figure4 separates clean pcrA/cld single and double mutants and demonstrates nitrate-phase rescue without perchlorate growth restoration. Figure5 is a model, not direct signaling or electron-transfer proof. Mixed-acceptor concentrations differ between displayed experiments and are not normalized. Native S1-S3 EPS and three table PDF attempts were invalid HTML bodies; their images/tables were not assessed. Main text and supplemental captions support the reported individual complementation, without claiming visual access to its plots. |
| source-20 | source:pmc:PMC2572943-native-main-supplement-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC2572943/ | supports | All three main figure images and Scheme1 assessed against native main text. Isotope-MS products and enzyme-free controls support chlorite-derived dioxygen. Stopped-flow PAA and chlorite EPR experiments are distinct; Scheme1 is a model with an acknowledged concerted alternative. The net product graph does not assert microscopic intermediates, complete turnover or perfect mass balance. Supplemental PDF access status is retained separately. |
| source-21 | source:ols:GO0019645-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019645 | context_only | Reuse of exact registered object; not a new acquisition or publication. The definition concerns anaerobic electron transport and generation of a gradient, not all organismal respiration or a direct energy measurement in the selected experiments. |

## Limits And Additional Notes

- The graph distinguishes native PS genetics and PcrAB chemistry from RCB cassette-disruption evidence and RCB-derived recombinant Cld experiments. Organisms and expression hosts are not interchangeable.
- Three Pcr component references and a reviewed RCB Cld precursor retain native taxonomy, status, versions and complete-sequence checksums. Unreviewed PS examples qualify through direct experimental-structure citation links; no absent proteome or native geneName is invented. Complete construct sequences were not independently certified.
- Pcr donor-oxidation assays use artificial electron supply. Chlorite is an assigned product; no new direct chlorite mass balance, physiological electron partner or ATP/ion stoichiometry is claimed. Other oxyanion activity precludes absolute substrate specificity.
- Cld isotope and product evidence supports the net reaction; incomplete turnover and measured yields are explicit. Proposed compound-I rebound chemistry is not uniquely established, and downstream cellular oxygen utilization is outside the measured graph.
- PS clean deletions and individual complementation support conditional growth contributions, not protein sufficiency alone. Four wells are not four independently established biological cultures. Double-mutant nitrate-phase rescue does not restore perchlorate growth.
- All Youngblut main figures and tables, five Melnyk2014 main figures, and three Lee figures plus Scheme1 were assessed. Youngblut Figure7 caption reverses panels A/B. Invalid supplemental downloads were excluded; Melnyk archive attempts timed out or returned503. Main-text complementation and product accounts do not imply visual review of inaccessible SI plots/tables.
- Bender is retained processed publisher text without native figure images. Streit is assessed for construct identity, not a comprehensive reanalysis of all its kinetics/images/SI. Melnyk2015 is comparative context with main text/Methods and Figure4 assessed, not a complete visual/supplementary genome review.
- Native GO0034937 is obsolete, and the selected GO tracker is processed context rather than a biological experiment. Reviewed labels retain unresolved whole-module or protein-family specificity.
- Physiological electron delivery, PcrC generality, PcrD assembly, PcrPSR signals and direct energy coupling remain open. Raw datasets, diffraction/image-integrity reanalysis and full bibliographies are outside scope.
- Exact library receipts are recorded; deferred local ingestion is not verified Drive publication. The Bender record-level note is qualified to its pcrA disruption experiment. Inherited definition, hierarchy, PROPOSED status and other overview evidence are preserved outside comprehensive revalidation. Author assessment is not independent or human scientific approval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T133526Z-perchlorate-native-genetics-terminal-chemistry
kind: record
repository: culturebotai/TraitMech
title: 'Perchlorate respiration: native growth genetics and separate terminal chemistry'
started_at: '2026-12-11T11:42:39Z'
finished_at: '2026-12-11T13:35:26Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review without independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Native bacterial genetics, purified PcrAB and recombinant Cld chemistry support
  a bounded mechanism. Source organisms, expression hosts and conditional growth endpoints
  remain distinct. Native component and ontology checks resolve identity errors while
  physiological electron transfer, regulation and energy coupling remain open.
source:
  git_revision: 5be8e92d7e4b26d41b1f1f61a02dd027a9edf903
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
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: b2a5549bc5fd6d3ce1331c26ae5e8da30a57372587a7f1ba62912bde1b2599a8
    role: context
  - path: app/dashboard/priority.json
    sha256: 565a8b1a8c329095d5467d0465a773c27d1b9f798e086f8738ed2e05fc26007a
    role: context
  - path: app/discussions/data.js
    sha256: 4a643529c1fc161e171141aeb4574a6e9797e5f92bd0688e15163f469facc8fd
    role: context
  - path: data/traits/metabolism/perchlorate_respiration.yaml
    sha256: 3f926a9226d06a78573ac1411b7609fbf684b29d5f5e1f067dc425c31b254a73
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/perchlorate_respiration/2026-09-15T005627Z-codex-8916eb.yaml
    sha256: f2ba2c6a252a960759c0b806df3b80e945ae3909267f97425596433490dfca98
    role: context
  - path: history/records/perchlorate_respiration/2026-12-11T131458Z-codex-85ee38.yaml
    sha256: 0f50e7da4419625e50f2fe84c38264e03f58f59fd1039b3847eb1ee40a8a2756
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 16c1f838920f32842a01314a091936062bd31c22d6353b49626739ffd4a21181
    role: context
  - path: pages/traits/metabolism/perchlorate_respiration.html
    sha256: 45388a5278fa486a70c382c07dbda396c7ca1d4bcf1d47f16e58d6fbcfbdbd92
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8584a4d1c0e6668f9f85ea2790548e8efe1671087caf98c7add92d51dab13efb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: c3ca7305c8c87bb3ad77a331ca6cd400e9733a5dbbdffa7e53c0838c33ee36ac
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c0fae3cd0eb8a092150510d0c2a81336e8415f802d1859081b1606654c143cb8
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 565e089618dae421886fed8145ae1e6eb5673beb08afdd7aa0ee3209a56485cb
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 045d9fca3b774e0a0b51b762208cc8e0ec29c4d6d7e4a66c9f48cc74c3830953
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7aebde6fd20c89b0c8915776a33c81b80e738226a9bec96fa56ec865319d9a93
    role: context
  - path: research/perchlorate-causal-research-2026-12-11.md
    sha256: 037bb2dfc5a61570ead1921aa743ccb3765dfd6199227d1dd2167ff1c3a26a0a
    role: context
  - path: research/perchlorate-causal-sources-2026-12-11.json
    sha256: 940d4beae5832eaccd060b00c114ee396a821fef470deb7a92872336c62d1d58
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_perchlorate_respiration_trait.py
    sha256: 0e2cb882b2d363b364318ae1a6ab672cd7522d4b8389809cd544c42c8b2ccb1e
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000197
  path: data/traits/metabolism/perchlorate_respiration.yaml
  label: perchlorate respiration
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: One graph with ten nodes, eleven edges and four protein references;
    canonical/discussion notes and the qualified Bender evidence note, curation history
    and affected generated products.
  selection: One existing microbiology metabolism record selected after fumarate respiration.
    Primary studies, selected native images and current native identity records assessed.
    No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000197
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Inherited definition, hierarchy, PROPOSED status and other record-level
      overview evidence
    reason: Preserved outside comprehensive revalidation.
  - target: Physiological electron donors, downstream oxygen use, ATP/ion coupling,
      PcrPSR signaling and PcrD assembly
    reason: Not directly established by the selected experiments; an OPEN gap remains.
  - target: Inaccessible supplements, Bender native images, comprehensive Streit kinetics/images,
      remaining Melnyk2015 images, raw datasets, complete constructs, image integrity
      and full bibliographies
    reason: Unavailable or outside the bounded assessed evidence scope.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just audit-uniprot --merge-existing --accession G8QM54 --accession G8QM55
    --accession Q47CW6 --accession Q47CX0
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000197
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000197
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input hash equals its committed blob.
  target_ids:
  - traitmech:000197
  command: uv run --offline python .temp/causal-20261210/inspect_perchlorate_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The search entry and rendered graph fields equal the maintained record;
    other changed pages contain only a corpus timestamp change.
  target_ids:
  - traitmech:000197
  command: uv run --offline python .temp/causal-20261210/verify_perchlorate_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-identity-canary
  name: source-identity-canary
  status: passed
  required: true
  summary: Schema, graph, predicates, excerpts and protein coverage passed. Sixteen
    excerpt placements match retained primary evidence; native component metadata,
    complete sequence checksums and direct experimental-structure citation links were
    verified.
  target_ids:
  - traitmech:000197
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_perchlorate_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/mbio.00769-13
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3884062/fullTextXML
  accessed_at: '2026-12-11T11:52:50.085376Z'
  support: supports
  summary: 'Native JATS title/DOI/PMID checked; all main text, Methods, Tables1/2
    and five main figure images/captions assessed. Native PS in-frame deletions and
    individual complementation support conditional growth requirements. Four wells
    per characterized condition are not asserted to be four biological replicates.
    Mixed-acceptor complementation has variable lag/rates. cld+pcrA double deletion
    rescues nitrate-phase growth without perchlorate respiration; chlorite toxicity
    is proposed, not directly measured. Regulatory signaling, chaperone steps and
    electron partners remain hypotheses. Supplemental plots/tables were inaccessible:
    PMC responses failed native signatures and the Europe PMC archive attempts timed
    out or returned503. Their captions and main Results were read; no visual review
    of supplemental plots is claimed.'
  snapshot_sha256: c4e00fa6a9972fee8113111cf50c9731cbb297949e0fe00b7aa76e0bb770d660
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1074/jbc.m116.714618
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4861485/
  accessed_at: '2026-12-11T11:58:09.547242Z'
  support: supports
  summary: Native PMC HTML title/DOI/PMID checked; all main text/Methods, nine main
    figures, Table1 image and Table2 HTML assessed. Purified native PS PcrAB artificial-donor
    kinetics, static structures and native genomic mutants are distinct evidence.
    Figure7 directly measures extracellular ions and growth but its caption reverses
    A/B chemical labels; image A is perchlorate and B chlorate. Figure9 is a proposed
    cycle. No direct physiological donor/ATP coupling, raw diffraction or complete-construct
    verification. Invalid supplement bodies are excluded; selected native images are
    retained separately. Journal copyright is not relabeled from a different repository
    PDF cover.
  snapshot_sha256: b51f6354d973f181127b6d0cb110980de9b3a66a2245cdd2eee30bed3a0e2a40
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1186/s12864-015-2011-5
  locator: https://bmcgenomics.biomedcentral.com/counter/pdf/10.1186/s12864-015-2011-5
  accessed_at: '2026-12-11T11:54:15.774819Z'
  support: supports
  summary: Native publisher PDF DOI/title and CC-BY4.0 notice verified. Main text/Methods
    through Conclusions read; Figure4 on page5 visually assessed for variable PRI
    core/accessory content. Comparative13DPRB genomic-island evidence supplies context
    rather than new perturbation causality. Other figure images, supplemental accession
    tables, full bibliography and sequence/genome reanalysis not comprehensively assessed.
  snapshot_sha256: b04258544ee0b274ebc8cd9304011ca8e32726861d4d34f34e811fe8fcfe6859
- evidence_id: source-4
  kind: database
  reference: source:ols:CHEBI17996-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17996
  accessed_at: '2026-12-11T11:52:42.768921Z'
  support: context_only
  summary: Active chloride identity Cl(-1) verified. Chemical identity alone does
    not establish the biological product balance.
  snapshot_sha256: d662d779b35f33396f731ab4b830705fdb412c6e95ee3a5efba7e63adeefea70
- evidence_id: source-5
  kind: database
  reference: source:interpro:IPR017840-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017840/
  accessed_at: '2026-12-11T11:52:43.560489Z'
  support: context_only
  summary: Native active family is DMSO reductase family typeII molybdopterin subunit.
    It is a broad alpha-subunit family, not the complete PcrABCD or PcrAB complex;
    therefore it is rejected as an exact whole-module identity.
  snapshot_sha256: cc21bec046d9423d0ee16e8bd2f0949f5472be3098867b650fad9e2224097d3d
- evidence_id: source-6
  kind: database
  reference: source:uniprot:perchlorate-pcra-reference-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=accession%3AQ47CW6&format=json&size=500
  accessed_at: '2026-12-11T11:52:44.343049Z'
  support: context_only
  summary: Native reviewed Q47CW6 PcrA/Daro2584 entry107 sequence1,927aa,taxon159087,PE1
    checked. Complete sequence MD5 verified; direct PMID16030201/DOI2005 and genome
    citation metadata verified. No Proteomes cross-reference is present. The component
    is not the whole complex, and cassette-disruption polarity limits autonomous subunit
    interpretation.
  snapshot_sha256: 23db329e6efaf8a2401be8d9949c06aa268744dd0bcdc59f47ecf6ca88cb91a4
- evidence_id: source-7
  kind: primary_source
  reference: source:web:doi-10.1128-jb.187.15.5090-5096.2005-publisher-extractions
  locator: https://journals.asm.org/doi/full/10.1128/jb.187.15.5090-5096.2005
  accessed_at: '2026-12-11T11:52:17.963878Z'
  support: supports
  summary: Main text, Methods, Table1 and seven figure captions assessed. RCB antibiotic-cassette
    pcrA disruption has a polarity caveat; Figure5 growth uses duplicate incubations.
    D.agitata regulation and predicted PcrC/D roles remain separate. No figure images
    or raw data assessed.
  snapshot_sha256: b3c0df9fef5f50ed7d5e60bc7f24b87e29e25738e1360687935a81ff811c3e57
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:PMC4861485-native-main-supplement-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4861485/
  accessed_at: '2026-12-11T12:00:23.019168Z'
  support: supports
  summary: All nine main figures and Table1 image assessed, with Table2 in native
    HTML. Figure7 caption reverses its chemical panel labels; actual A perchlorate,
    B chlorate. Figure2 is static structure; Figure9 a proposed cycle. No raw image/diffraction
    reanalysis. Supplement ZIP/DOCX bodies are invalid and excluded.
  snapshot_sha256: 83180caf7ea6c073808ea561d4817fe796e34defaf4dd7308517293eb3900fa0
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1073/pnas.0804279105
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2572943/
  accessed_at: '2026-12-11T12:15:39.139675Z'
  support: supports
  summary: Native PMC title/DOI/PMID and all main Results/Discussion/Methods plus
    captions assessed. Chlorite-derived oxygen is supported by isotope MS and no-enzyme
    controls; IC distinguishes chloride, residual chlorite and initial chlorate impurity.
    Observed49%chloride and41%oxygen with residual substrate are not a perfect full-turnover
    balance. PAA stopped-flow and high-chlorite EPR observations do not uniquely establish
    the proposed rebound mechanism. Main images and SI are registered separately if
    valid; the expression construct is resolved through the preceding Streit2008 study.
  snapshot_sha256: 933b1fa1436d5371b7dae8c1df40ea21737ea54cf8bc2e34fcec5d899914acc0
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1021/bi800163x
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3742725/
  accessed_at: '2026-12-11T12:48:28.484323Z'
  support: supports
  summary: Native title/DOI/PMID and construct-related Experimental Procedures/Results
    assessed. RCB-derived Cld was engineered after the predicted signal-peptide cleavage
    site in pET41a/pBSCld and expressed in E.coli TunerDE3. Source organism and expression
    host are distinct. Reported construct sequencing is not independent full-construct
    verification. The inferred oligomeric stoichiometry is not promoted to a graph
    claim. Other kinetic findings, images and supplements are outside this construct-identity
    use.
  snapshot_sha256: 9513be768e0ee587017be39eff4b3d65a8642d2a0bf9cf9cd6f14412f45818a2
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI49706-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A49706
  accessed_at: '2026-12-11T12:18:16.682462Z'
  support: context_only
  summary: Active perchlorate identity ClO4(-1) verified; chemical identity alone
    does not establish the biological pathway.
  snapshot_sha256: 4ca546661bd77690d5dfd357151e80cc0d9195b5efbca1f9905931b2fcc031f8
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI17441-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17441
  accessed_at: '2026-12-11T12:18:18.072438Z'
  support: context_only
  summary: Active chlorite identity ClO2(-1) verified; extracellular chlorite mass
    balance is not asserted from Pcr donor-oxidation assays.
  snapshot_sha256: ac5371ec3efb5b80215a0ce7ebd257c5619bbc91d850b47741724ad9ce7e5b63
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379
  accessed_at: '2026-12-11T13:02:13.205165Z'
  support: context_only
  summary: Active dioxygen identity O2(0) verified; downstream respiratory oxygen
    consumption and energy coupling require separate evidence.
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
- evidence_id: source-14
  kind: database
  reference: source:ols:GO0034937-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0034937
  accessed_at: '2026-12-11T12:19:14.016123Z'
  support: context_only
  summary: Native term is obsolete without replacement and formerly represented a
    single perchlorate-to-chlorate step. Rejected as an active exact grounding; primary
    biochemical evidence is assessed separately.
  snapshot_sha256: 6c36acd521b2cac58acd46feb64924fcaaa41b219c5e134ed983b33a570d98d2
- evidence_id: source-15
  kind: database
  reference: source:ols:GO0050587-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050587
  accessed_at: '2026-12-11T12:25:57.059243Z'
  support: context_only
  summary: Active chlorite O2-lyase molecular function verified. Native definition
    writes chloride+O2=chlorite; graph notes explicitly follow the measured chlorite
    decomposition direction.
  snapshot_sha256: 3f7b1d8696177f1a53b203f970db67225f27829158e5129c6f59953c11dfd320
- evidence_id: source-16
  kind: database
  reference: source:uniprot:azospira-ps-pcrab-cld-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3ADsui_0149+OR+gene_exact%3ADsui_0148+OR+gene_exact%3ADsui_0145&format=json&size=500
  accessed_at: '2026-12-11T12:10:27.279740Z'
  support: context_only
  summary: Native G8QM55/G8QM54 PS component records verified with full-sequence MD5s,
    Dsui_0149/0148 loci, taxon640081, PE1, entry78/64 and sequence1. Both directly
    link experimental X-ray4YDD to PMID26940877/Youngblut2016. No native geneName
    or proteome is invented. The initial query returned two proteins and does not
    establish Cld absence.
  snapshot_sha256: 551281a453f49142832d86adff77e92894c914e83bb517f5dd18b084bdc818b0
- evidence_id: source-17
  kind: database
  reference: source:uniprot:Q47CX0-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=accession%3AQ47CX0&format=json&size=500
  accessed_at: '2026-12-11T12:54:56.638919Z'
  support: context_only
  summary: Reviewed RCB Q47CX0/Daro_2580 precursor,282residues,entry93/sequence1,PE1
    and full-sequence MD5 verified. Native entry directly cites PMID18422344 and PMID18840691.
    No native geneName or proteome is supplied; signal-truncated E.coli preparation
    is distinguished without claiming complete construct equivalence.
  snapshot_sha256: 0f15f389986dcae39f7812173bedb1a4b9b1f02208a80780f80d6add7570c502
- evidence_id: source-18
  kind: database
  reference: source:tavily:go-ontology-issue-28108
  locator: https://github.com/geneontology/go-ontology/issues/28108
  accessed_at: '2026-12-11T12:23:50.247540Z'
  support: context_only
  summary: Processed CBORG extraction of the GO tracker page includes GO0034937 in
    a bulk obsoletion based on annotation and cross-reference criteria. This is ontology-curation
    context, not a new experimental test of PcrAB. The original tool response is retained
    unchanged; it is not native GitHub JSON or HTML.
  snapshot_sha256: 0ad1b2c7de000e3c44bd9028b3db2be97dd469072e4d6cf7bd41edb5a222b6f9
- evidence_id: source-19
  kind: primary_source
  reference: source:pmc:PMC3884062-native-main-supplement-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3884062/
  accessed_at: '2026-12-11T12:33:34.335191Z'
  support: supports
  summary: All five main figure images assessed against native captions and Results.
    Figure3 shows transposon phenotypes; Figure4 separates clean pcrA/cld single and
    double mutants and demonstrates nitrate-phase rescue without perchlorate growth
    restoration. Figure5 is a model, not direct signaling or electron-transfer proof.
    Mixed-acceptor concentrations differ between displayed experiments and are not
    normalized. Native S1-S3 EPS and three table PDF attempts were invalid HTML bodies;
    their images/tables were not assessed. Main text and supplemental captions support
    the reported individual complementation, without claiming visual access to its
    plots.
  snapshot_sha256: 995549a3eb34c6c4d4ffe66861a4fc7822e9a9814bc745222942330de3303cf6
- evidence_id: source-20
  kind: primary_source
  reference: source:pmc:PMC2572943-native-main-supplement-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2572943/
  accessed_at: '2026-12-11T12:40:38.539295Z'
  support: supports
  summary: All three main figure images and Scheme1 assessed against native main text.
    Isotope-MS products and enzyme-free controls support chlorite-derived dioxygen.
    Stopped-flow PAA and chlorite EPR experiments are distinct; Scheme1 is a model
    with an acknowledged concerted alternative. The net product graph does not assert
    microscopic intermediates, complete turnover or perfect mass balance. Supplemental
    PDF access status is retained separately.
  snapshot_sha256: 14b930328619a27071cbd7f3d359ca78140c5945249f7811de0001e29c5c35cb
- evidence_id: source-21
  kind: database
  reference: source:ols:GO0019645-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019645
  accessed_at: '2026-12-11T10:24:18.226240Z'
  support: context_only
  summary: Reuse of exact registered object; not a new acquisition or publication.
    The definition concerns anaerobic electron transport and generation of a gradient,
    not all organismal respiration or a direct energy measurement in the selected
    experiments.
  snapshot_sha256: 4f7a77c12f60916491bd485d7849be22488dc323f3cc84df7a0a994e3998a569
assessments:
- assessment_id: pcr-chemistry
  area: graph
  topic: 'Edges0-3: acceptor use and PcrAB terminal chemistry'
  outcome: supported
  summary: Purified native PS PcrAB shows substrate-dependent artificial NADH/PMS
    oxidation, while native growth and extracellular-ion measurements establish the
    organismal context. Chlorite is the assigned two-step product, not a newly measured
    direct mass balance. Other oxyanion activity precludes absolute specificity. PcrC/D
    are not assigned as structural components of purified PcrAB. Figure7 panels A/B
    are reversed in the caption; static gating and Figure9 remain models.
  target_ids:
  - traitmech:000197
  evidence_ids:
  - source-2
  - source-8
- assessment_id: cld-chemistry
  area: graph
  topic: 'Edges4-7: recombinant Cld input and measured products'
  outcome: supported
  summary: Lee isotope MS and no-enzyme controls support chlorite-derived oxygen.
    Ion chromatography distinguishes chloride, residual chlorite and starting chlorate
    impurity. The reported 49% chloride, 51% residual substrate and 41% oxygen yield
    do not imply complete turnover or perfect balance. Proposed rebound intermediates
    are not uniquely established. Native main text, three figure images and Scheme1
    were assessed; unavailable SI plots were not.
  target_ids:
  - traitmech:000197
  evidence_ids:
  - source-9
  - source-20
- assessment_id: construct-context
  area: graph
  topic: 'Edge4 and Cld node: source organism and expression host'
  outcome: supported
  summary: The preceding Streit expression study identifies RCB-derived Cld engineered
    after the predicted signal cleavage site for E. coli TunerDE3 expression in pET41a/pBSCld.
    The source organism is not the expression host or native PS genetics context.
    Reported commercial sequencing does not independently certify a complete construct
    sequence here. Inferred oligomeric stoichiometry and the broader kinetic study
    are outside this graph claim.
  target_ids:
  - traitmech:000197
  evidence_ids:
  - source-9
  - source-10
- assessment_id: native-growth
  area: graph
  topic: 'Edges8-10: conditional native genetic contributions'
  outcome: supported
  summary: PS clean in-frame pcrA/pcrB/cld deletions and individual complementation
    support conditional growth contributions, with nitrate growth retained and varying
    mixed-acceptor growth lags/rates. Four wells are not reclassified as four independent
    biological cultures. The cld/pcrA double deletion restores only the nitrate phase.
    No edge turns that rescue into restored perchlorate respiration or treats one
    protein alone as sufficient. RCB cassette disruption remains separately qualified
    for polarity and absent complementation.
  target_ids:
  - traitmech:000197
  evidence_ids:
  - source-1
  - source-19
  - source-7
- assessment_id: component-identity
  area: grounding
  topic: Native Pcr components and RCB Cld precursor
  outcome: supported
  summary: Reviewed RCB Q47CW6 is a PcrA component, not a complex identifier. Native
    PS G8QM55/G8QM54 remain unreviewed with PE1, exact entry/sequence versions, verified
    complete-sequence MD5s and directly cited experimental PDB4YDD/Youngblut2016.
    The PcrA structural chain lacks the signal segment. Reviewed Q47CX0/Daro_2580
    adds a 282-residue RCB Cld precursor directly citing both assessed Cld studies,
    with native checksum verified and the truncated expression construct distinguished.
    No absent native geneName or proteome is invented. Current A. oryzae PS naming
    is distinguished from the papers A. suillum PS naming.
  target_ids:
  - traitmech:000197
  evidence_ids:
  - source-6
  - source-16
  - source-2
  - source-17
  - source-10
- assessment_id: chemical-function-identity
  area: grounding
  topic: Chemical identities and separate Cld molecular function
  outcome: supported
  summary: Active native perchlorate, chlorite, chloride and dioxygen terms match
    formulas and charges. GO0050587 grounds a separate molecular function; its displayed
    equation does not override the experimentally assessed decomposition direction.
    Chemical ontology identity alone does not establish physiological coupling or
    pathway flux.
  target_ids:
  - traitmech:000197
  evidence_ids:
  - source-11
  - source-12
  - source-4
  - source-13
  - source-15
- assessment_id: mapping-boundaries
  area: grounding
  topic: Rejected broad and obsolete exact identities
  outcome: supported
  summary: IPR017840 is a subunit family, not the whole module. GO0034937 is obsolete
    without replacement and formerly represented only the first reduction step. The
    bulk GO retirement criterion is ontology context, not biological disproof. GO0019645
    includes gradient generation, so measured conditional growth retains a reviewed
    contextual label. No exhaustive absence of all possible external terms is asserted.
  target_ids:
  - traitmech:000197
  evidence_ids:
  - source-5
  - source-14
  - source-18
  - source-21
- assessment_id: provenance-products
  area: provenance
  topic: Twenty-one selected sources and retained generated products
  outcome: supported
  summary: Original files, selected image members, library objects/records and exact
    deferred-publication receipts were verified. Native article data and task-created
    image bundles remain distinct from processed Bender and GO-tracker text. Failed
    supplemental bodies are excluded. Melnyk2015 is bounded comparative context, not
    an added causal perturbation. Guarded history, regenerated products and exact-commit
    QC are retained.
  target_ids:
  - traitmech:000197
  evidence_ids:
  - source-7
  - source-1
  - source-2
  - source-9
  - source-10
  - source-3
  - source-8
  - source-19
  - source-20
findings: []
actions: []
links:
- research/perchlorate-causal-research-2026-12-11.md
- research/perchlorate-causal-sources-2026-12-11.json
- history/records/perchlorate_respiration/2026-12-11T131458Z-codex-85ee38.yaml
limitations:
- The graph distinguishes native PS genetics and PcrAB chemistry from RCB cassette-disruption
  evidence and RCB-derived recombinant Cld experiments. Organisms and expression hosts
  are not interchangeable.
- Three Pcr component references and a reviewed RCB Cld precursor retain native taxonomy,
  status, versions and complete-sequence checksums. Unreviewed PS examples qualify
  through direct experimental-structure citation links; no absent proteome or native
  geneName is invented. Complete construct sequences were not independently certified.
- Pcr donor-oxidation assays use artificial electron supply. Chlorite is an assigned
  product; no new direct chlorite mass balance, physiological electron partner or
  ATP/ion stoichiometry is claimed. Other oxyanion activity precludes absolute substrate
  specificity.
- Cld isotope and product evidence supports the net reaction; incomplete turnover
  and measured yields are explicit. Proposed compound-I rebound chemistry is not uniquely
  established, and downstream cellular oxygen utilization is outside the measured
  graph.
- PS clean deletions and individual complementation support conditional growth contributions,
  not protein sufficiency alone. Four wells are not four independently established
  biological cultures. Double-mutant nitrate-phase rescue does not restore perchlorate
  growth.
- All Youngblut main figures and tables, five Melnyk2014 main figures, and three Lee
  figures plus Scheme1 were assessed. Youngblut Figure7 caption reverses panels A/B.
  Invalid supplemental downloads were excluded; Melnyk archive attempts timed out
  or returned503. Main-text complementation and product accounts do not imply visual
  review of inaccessible SI plots/tables.
- Bender is retained processed publisher text without native figure images. Streit
  is assessed for construct identity, not a comprehensive reanalysis of all its kinetics/images/SI.
  Melnyk2015 is comparative context with main text/Methods and Figure4 assessed, not
  a complete visual/supplementary genome review.
- Native GO0034937 is obsolete, and the selected GO tracker is processed context rather
  than a biological experiment. Reviewed labels retain unresolved whole-module or
  protein-family specificity.
- Physiological electron delivery, PcrC generality, PcrD assembly, PcrPSR signals
  and direct energy coupling remain open. Raw datasets, diffraction/image-integrity
  reanalysis and full bibliographies are outside scope.
- Exact library receipts are recorded; deferred local ingestion is not verified Drive
  publication. The Bender record-level note is qualified to its pcrA disruption experiment.
  Inherited definition, hierarchy, PROPOSED status and other overview evidence are
  preserved outside comprehensive revalidation. Author assessment is not independent
  or human scientific approval.
tags:
- microbiology
- perchlorate
- respiration
- native-genetics
- primary-evidence
```
