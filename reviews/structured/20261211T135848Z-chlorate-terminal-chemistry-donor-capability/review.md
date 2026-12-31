# Chlorate respiration: terminal chemistry and purified donor capability

- Review: 20261211T135848Z-chlorate-terminal-chemistry-donor-capability
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T12:28:22Z
- Finished UTC: 2026-12-11T13:58:48Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Terminal Clr/Cld chemistry and a purified cytochrome donor experiment support the bounded Ideonella mechanism. Native sequence and ontology checks correct two chemical identities and distinguish enzyme entities from activities. Native gene necessity, membrane coupling and energetic yield remain unresolved.

## Scope And Provenance

One graph with ten nodes, nine edges and four reviewed protein references; canonical/discussion notes, the qualified ClrD evidence note, history and affected generated products.

Selection: One existing microbiology respiration sketch selected after perchlorate. Primary Methods, bounded figure content and native protein/ontology records were assessed. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bb5aa08c9ea4b9b7369a415b3bd8aca4198b6ceb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000198 | data/traits/metabolism/chlorate_respiration.yaml | maintained | chlorate respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000198 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000198 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000198 | Every declared public input matches its committed blob. |
| derived-products | passed | True | traitmech:000198 | Rendered scientific fields and search entry equal the curated record; other changed pages are timestamp-only. |
| source-identity-canary | passed | True | traitmech:000198 | Final private canary has no schema, graph, predicate, snippet or grounding findings. Thirteen excerpts and four native protein identities/CDSs were checked. The initial two weak excerpts were corrected and their failed canary retained. |

## Scientific And Domain Assessments

### Edge0: physiological acceptor context

graph: supported. Targets: traitmech:000198.

CCUG30977 culture conditions establish chlorate use in the represented organism. Activity and expression comparisons remain distinct from native deletion/complementation or direct regulatory causality. Uneven replication and the source significance inconsistency are explicit.

### Edges1-3: native reductase and assigned intermediate

graph: supported. Targets: traitmech:000198.

Purification, three polypeptides, cofactors and gene-cluster sequence support ClrABC terminal reductase activity. Artificial-donor oxidation does not establish physiological flux or universal specificity. Nonenzymatic chlorite oxidation of methyl viologen prevents treating that assay as a direct new chlorite product balance. ClrD chaperoning remains proposed.

### Edge4: soluble donor capability in vitro

graph: supported. Targets: traitmech:000198.

Purified native c-Id1 supplies electrons to purified Clr in the chlorate-triggered assay. MS/peptide evidence links the earlier apparent6kDa fraction without a complete gene/accession assignment. Native figure inspection resolved microM units, while the wavelength reporting difference, absent explicit negative-control traces and unspecified independent replication remain limitations. No donor exclusivity, gene necessity or upstream membrane connection follows.

### Edges5-8: chlorite input and product scope

graph: supported. Targets: traitmech:000198.

Native extract chlorite-dependent oxygen evolution supports the Cld reaction branch. Chloride is the assigned coproduct, not a newly measured complete balance. The separate GO function and experimentally assayed decomposition direction are explicit; no downstream oxygen consumption or energetic yield is inferred.

### ClrABC components and Cld precursor/mature identity

grounding: supported. Targets: traitmech:000198.

All four reviewed PE1 entries retain native genes, taxon, versions and verified MD5s without invented proteomes. Complete AJ566363 CDSs match ClrABC entries; the deposit has no strain qualifier. Cld AJ296077 matches Q9F437, with residues39-285 matching printed Figure2A. Native strain spelling and F59/P conflict are retained. Incomplete MS coverage is not complete construct verification, and the proposed native cross-link remains tentative.

### Corrected chemicals and active functions

grounding: supported. Targets: traitmech:000198.

CHEBI17891 is donor and CHEBI17444 is an alternate galactarate identifier. Native chlorate/chlorite identities replace both. OLS and QuickGO independently confirm active GO0047143, superseding the provisional obsolete browser lead. Cld activity, chloride and dioxygen are separately grounded.

### Whole-module, contextual donor and energetic boundaries

grounding: supported. Targets: traitmech:000198.

IPR017840 is a subunit family, not the complete ClrABC module. GO0019645 includes gradient generation and does not exactly identify the bounded terminal branch. A generic donor-protein role is retained with c-Id1 as its characterized example; no neighboring accession is inferred by genomic proximity.

### Eighteen sources, guarded history and exact products

provenance: supported. Targets: traitmech:000198.

Twelve selected imports and six reused objects retain original hashes and exact receipt status. Processed primary-page blocks are distinguished from native Wiley PDFs. The Cld PDF DOI-prefix discrepancy is explicit and publication identity is supported by matching bibliographic metadata. Failed responses are excluded. The maintained writer/history and generated products passed checks at the declared source revision.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1111/j.1574-6968.2011.02321.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1574-6968.2011.02321.x | supports | Native six-page Wiley PDF: all main Methods, Results/Discussion and four figure images assessed. Purified native c-Id1 can donate to purified native Clr in vitro. Visual units correct PDF extraction: donor0.6-4microM,Clr about0.14microM,dithionite28microM,chlorate85mM. No explicit no-Clr/no-chlorate traces or independent replicate counts/error bars in the main paper. Reported MS9434.7Da and tryptic peptides link the earlier apparent6kDa fraction, without a full gene/accession assignment. A552 text versus A551-A558 caption is retained. No measured KM, donor exclusivity, native necessity, upstream quinol connection or ATP/ion yield is inferred. |
| source-2 | doi:10.1111/j.0014-2956.2004.04290.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.0014-2956.2004.04290.x | supports | Native eight-page Wiley PDF: all main Methods, Results/Discussion and Figure2/3 images assessed; remaining figure captions read but images not comprehensively assessed. Native ATCC51718 and E.coli recombinant preparations are distinct. Printed mature sequence in Figure2A matches Q9F437 residues39-285; MS coverage is incomplete and does not certify a full construct. Recombinant sample about70percent pure, extra N-terminal methionine, altered heme signals and stability are explicit. Proposed His/Tyr cross-link is tentative, not a graph step. This is identity/construct context, not a new chlorite mass-balance experiment. PubMed/native UniProt/Wiley request DOI uses0014-2956, PDF prints1432-1033; title/authors/year/volume/pages agree. No separately verified alias registration is claimed. |
| source-3 | source:ols:CHEBI17891-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17891 | context_only | Native active CHEBI17891 is donor, a role. Rejected as the inherited chlorate identity. |
| source-4 | source:ols:CHEBI16537-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16537 | context_only | Native active CHEBI16537 is galactarate(2-),C6H8O8,charge-2; alternate IDs include CHEBI17444. Rejected as the inherited chlorite identity. |
| source-5 | source:ols:CHEBI49709-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A49709 | context_only | Native active chlorate identity ClO3,charge-1 verified. Identity does not itself establish physiological flux. |
| source-6 | source:ols:GO0047143-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047143 | context_only | OLS native GO0047143 is active chlorate reductase molecular function. This contradicts the earlier provisional obsolete browser result. Definition assigns chlorate-to-chlorite reaction; no whole-organism energy-coupling identity is implied. |
| source-7 | source:quickgo:GO-0047143-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0047143 | context_only | Independent native QuickGO response confirms active GO0047143 chlorate reductase activity, molecular_function and unrestricted usage. Earlier browser obsolescence lead is rejected. |
| source-8 | source:uniprot:chlorate-clrabc-cld-reference-json; https://rest.uniprot.org/uniprotkb/search?query=accession%3AP60068+OR+accession%3AP60069+OR+accession%3AP60000+OR+accession%3AQ9F437&amp;format=json&amp;size=500 | context_only | Four reviewed PE1 Ideonella taxon36863 entries verified: P60068/P60069/P60000 ClrABC and Q9F437 Cld. Full sequence MD5s, native gene symbols, entry/sequence versions and direct primary citations checked. No native proteome cross-references. All three Clr CDSs translate identically from AJ566363; Cld matches AJ296077 and the printed mature sequence. Native precursor, mature enzyme and recombinant construct remain distinct; F59/P historical amino-acid conflict retained. No accession is invented for c-Id1. |
| source-9 | source:ncbi:AJ566363-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AJ566363&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native AJ566363.1 directly cites PMID12957948. Complete clrA/B/C CDSs translate with table11/codon_start1 to CAD97447.1/CAD97448.1/CAD97450.1 and exactly match P60068/P60069/P60000. No strain qualifier is present. clrD is a putative chaperone, not an added structural component or direct necessity result. |
| source-10 | source:ncbi:AJ296077-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AJ296077&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native AJ296077.1 complete cld CDS/CAC14884.1 translates identically to285-residue Q9F437. Signal annotation removes38residues, with247-residue mature sequence starting39, matching printed Figure2A in Thorell2004. Native strain literal ATCCC51718 is preserved against paper ATCC51718. Native citation remains unpublished; no PMID is invented. Historical TrEMBL cross-reference does not override current reviewed UniProt status. |
| source-11 | source:web:doi-10.1128-aem.69.9.5585-5592.2003-publisher-extractions; https://pmc.ncbi.nlm.nih.gov/articles/PMC194937/ | supports | Processed primary PMC text: main Methods, Results/Discussion, conclusion and eight figure captions assessed. Purified native enzyme, artificial methyl-viologen assays, cofactor/band characterization and gene-cluster sequence support bounded chemistry and component assignments. Chlorite can oxidize methyl viologen nonenzymatically; chlorite output is assigned rather than newly mass-balanced. ClrD chaperoning and signal-translocation routes remain proposals. No native images, raw data or full bibliography assessed. Native PMC returned a captcha and Europe PMC JATS timed out; those failed bodies are excluded. |
| source-12 | source:web:doi-10.1128-aem.07303-11-publisher-extractions; https://journals.asm.org/doi/10.1128/aem.07303-11 | supports | Processed primary publisher text: full main Methods, Results/Discussion, three tables and two captions assessed; native images not obtained. CCUG30977 extract Cld oxygen-evolution and Clr artificial-donor assays are distinguished from physiological flux or ATP measurements. Aerobic-plus-chlorate Clr has n1, with unequal replication elsewhere; eight qRT-PCR runs are not asserted to be independent cultures. The no-significant-difference sentence nevertheless prints P&lt;0.001. Induction does not establish a direct regulator or a specific posttranscriptional mechanism. Native Europe PMC routes returned403/500; no raw data or comprehensive bibliography assessed. |
| source-13 | source:ols:CHEBI17441-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17441 | context_only | Active chlorite ClO2(-1) replaces the erroneous inherited CHEBI17444 galactarate mapping. |
| source-14 | source:ols:CHEBI17996-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17996 | context_only | Active chloride identity; biological coproduct assignment does not establish a new product balance. |
| source-15 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379 | context_only | Active dioxygen O2 identity; cellular oxygen reduction and energy yield remain outside the measured branch. |
| source-16 | source:ols:GO0050587-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050587 | context_only | Active Cld molecular function; graph follows the assayed chlorite decomposition direction. |
| source-17 | source:ols:GO0019645-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019645 | context_only | The gradient-generating anaerobic respiration process is not an exact grounding for the bounded terminal-enzyme branch. |
| source-18 | source:interpro:IPR017840-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017840/ | context_only | Broad typeII molybdopterin subunit family, rejected as an exact whole-ClrABC identity. |

## Limits And Additional Notes

- The graph separates native purified Clr/c-Id1, native extract activity and native/recombinant Cld identity. It does not assert individual gene necessity or a complete respiratory chain.
- Chlorite and chloride are assigned products; donor oxidation and oxygen evolution are not new complete product balances. Other substrate turnover precludes universal specificity.
- Purified c-Id1 donor capability does not establish native necessity, exclusivity, a complete gene/accession assignment or membrane electron delivery. Main-paper negative-control traces and independent replicate counts are not explicit.
- Activity/expression comparisons have uneven replication and a reported P-value inconsistency. Transcriptional induction does not prove direct regulation or a specific posttranscriptional mechanism.
- All four protein references retain native reviewed status, versions and checksums. Deposited complete CDSs were translated and compared. Mature Cld printed sequence is not complete experimental peptide coverage or construct certification; native strain spelling and F59/P conflict remain explicit.
- Thorell2003 and Hellberg2012 are processed primary-page text without native images. Bäcklund2011 main text and all four figures were assessed. Thorell2004 main text and Figure2/3 images were assessed; other images were not comprehensively reviewed. Raw data, image integrity and complete bibliographies are outside scope.
- The Cld comparison PDF prints a different journal-ISSN DOI prefix from PubMed/UniProt and the Wiley TDM request. Matching publication metadata support identity; a separately verified alias registration is not asserted.
- The proposed Cld covalent cross-link, ClrD assembly, direct regulation, oxygen consumption and ATP/ion coupling remain outside the encoded mechanism. Failed native responses are excluded.
- Library local import and pending receipt status do not certify Drive publication. The inherited ClrD note is qualified while definition, hierarchy, PROPOSED status and other overview evidence remain outside comprehensive revalidation. This is author self-assessment, without independent or human scientific approval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T135848Z-chlorate-terminal-chemistry-donor-capability
kind: record
repository: culturebotai/TraitMech
title: 'Chlorate respiration: terminal chemistry and purified donor capability'
started_at: '2026-12-11T12:28:22Z'
finished_at: '2026-12-11T13:58:48Z'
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
summary: Terminal Clr/Cld chemistry and a purified cytochrome donor experiment support
  the bounded Ideonella mechanism. Native sequence and ontology checks correct two
  chemical identities and distinguish enzyme entities from activities. Native gene
  necessity, membrane coupling and energetic yield remain unresolved.
source:
  git_revision: bb5aa08c9ea4b9b7369a415b3bd8aca4198b6ceb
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
    sha256: cd27cd64f546f96f1e3243c8664ffd2a141d19d712bb145b0d89e49ceea7bf48
    role: context
  - path: app/dashboard/priority.json
    sha256: 850a17f63408657802c726fd73f7968c11f101b3a7b631db52f117b452aac632
    role: context
  - path: app/discussions/data.js
    sha256: 3e597e8f2379d2c7bd9871b839f490b662d343767301b37a614772673ba1150c
    role: context
  - path: data/traits/metabolism/chlorate_respiration.yaml
    sha256: 50a0017b100301a4ecf86c2586f5be5e5b95bdd282bdc79eccf57dea7d77cb45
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
  - path: history/records/chlorate_respiration/2026-09-15T012753Z-codex-4fb8ce.yaml
    sha256: 9d15bf498d9f7d921c04e2cc6aadb8f7c67f995bff683c68fa67c834eb0eae14
    role: context
  - path: history/records/chlorate_respiration/2026-12-11T134136Z-codex-61c9e3.yaml
    sha256: 9b2a97236670e1451fcde71545263a35be6050e162cd02064cc7f84418abacd9
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 8b05207adb2525272f64f8fd592ba10c6620d86efe71fc87d67b1a0ce9fa768c
    role: context
  - path: pages/traits/metabolism/chlorate_respiration.html
    sha256: ded61f5fc67769696211875c6773e54541b65575e8da093dbc65f2b348ec8640
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8584a4d1c0e6668f9f85ea2790548e8efe1671087caf98c7add92d51dab13efb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 4b712f349ca86c5c83557e9326d74715813c2b80bd0cf367fa1ba1955e301c85
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 6c89b4d06a47cca408730f0ce5d5b57acccc0927017046f38364c7071df2e99e
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 90996bfbce92fa343b94d074c2d0b439b348c1fc82df4ce3479f9ad63cf2bf68
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 045d9fca3b774e0a0b51b762208cc8e0ec29c4d6d7e4a66c9f48cc74c3830953
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c8c7edace633e11a71ef873c6eaa60d65eaae7b80a24ef0ba888b1f13953a2ce
    role: context
  - path: research/chlorate-causal-research-2026-12-11.md
    sha256: 3d32453275a417810607391f4d8478d9ca7173676ba8ff4cda7ea71ec83c38e7
    role: context
  - path: research/chlorate-causal-sources-2026-12-11.json
    sha256: e121201a210d3132c32f894471307414bbd4a2b7926c31f8ba0fac1d8e1069f8
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_chlorate_respiration_trait.py
    sha256: 0bfa055dec81d073086ab5bd122ae502912e3704ec00f725c3ea36830073d178
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000198
  path: data/traits/metabolism/chlorate_respiration.yaml
  label: chlorate respiration
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: One graph with ten nodes, nine edges and four reviewed protein references;
    canonical/discussion notes, the qualified ClrD evidence note, history and affected
    generated products.
  selection: One existing microbiology respiration sketch selected after perchlorate.
    Primary Methods, bounded figure content and native protein/ontology records were
    assessed. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000198
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Inherited definition, hierarchy, PROPOSED status and other overview evidence
    reason: Preserved outside comprehensive revalidation.
  - target: Native donor gene/necessity, upstream electron supply, direct energy coupling,
      regulatory signaling and ClrD assembly
    reason: Not established by the selected experiments; an OPEN discussion remains.
  - target: Thorell2003/Hellberg2012 native images, remaining Thorell2004 images,
      raw datasets, full constructs, image integrity and complete bibliographies
    reason: Unavailable or outside the bounded assessed evidence scope.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just audit-uniprot --merge-existing --accession P60000 --accession P60068
    --accession P60069 --accession Q9F437
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000198
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000198
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input matches its committed blob.
  target_ids:
  - traitmech:000198
  command: uv run --offline python .temp/causal-20261210/inspect_chlorate_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and search entry equal the curated record; other
    changed pages are timestamp-only.
  target_ids:
  - traitmech:000198
  command: uv run --offline python .temp/causal-20261210/verify_chlorate_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-identity-canary
  name: source-identity-canary
  status: passed
  required: true
  summary: Final private canary has no schema, graph, predicate, snippet or grounding
    findings. Thirteen excerpts and four native protein identities/CDSs were checked.
    The initial two weak excerpts were corrected and their failed canary retained.
  target_ids:
  - traitmech:000198
  command: uv run --offline --with pymupdf==1.26.7 python .temp/causal-20261210/check_chlorate_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1111/j.1574-6968.2011.02321.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1574-6968.2011.02321.x
  accessed_at: '2026-12-11T13:19:46.396400Z'
  support: supports
  summary: 'Native six-page Wiley PDF: all main Methods, Results/Discussion and four
    figure images assessed. Purified native c-Id1 can donate to purified native Clr
    in vitro. Visual units correct PDF extraction: donor0.6-4microM,Clr about0.14microM,dithionite28microM,chlorate85mM.
    No explicit no-Clr/no-chlorate traces or independent replicate counts/error bars
    in the main paper. Reported MS9434.7Da and tryptic peptides link the earlier apparent6kDa
    fraction, without a full gene/accession assignment. A552 text versus A551-A558
    caption is retained. No measured KM, donor exclusivity, native necessity, upstream
    quinol connection or ATP/ion yield is inferred.'
  snapshot_sha256: 4542b71a3dcb858ca4e81d4ed88010ed2138d9f066fe732a5fa01a488997346c
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1111/j.0014-2956.2004.04290.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.0014-2956.2004.04290.x
  accessed_at: '2026-12-11T13:28:30.426372Z'
  support: supports
  summary: 'Native eight-page Wiley PDF: all main Methods, Results/Discussion and
    Figure2/3 images assessed; remaining figure captions read but images not comprehensively
    assessed. Native ATCC51718 and E.coli recombinant preparations are distinct. Printed
    mature sequence in Figure2A matches Q9F437 residues39-285; MS coverage is incomplete
    and does not certify a full construct. Recombinant sample about70percent pure,
    extra N-terminal methionine, altered heme signals and stability are explicit.
    Proposed His/Tyr cross-link is tentative, not a graph step. This is identity/construct
    context, not a new chlorite mass-balance experiment. PubMed/native UniProt/Wiley
    request DOI uses0014-2956, PDF prints1432-1033; title/authors/year/volume/pages
    agree. No separately verified alias registration is claimed.'
  snapshot_sha256: d3c6d93dddcf58dc591ba9aa387800e2fe3fc7cbfc52088a8016e6717a0f7f1f
- evidence_id: source-3
  kind: database
  reference: source:ols:CHEBI17891-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17891
  accessed_at: '2026-12-11T13:17:31.137028Z'
  support: context_only
  summary: Native active CHEBI17891 is donor, a role. Rejected as the inherited chlorate
    identity.
  snapshot_sha256: 4ae03ecf0cda43b910600ea23e8743280bd5f1ed6078897f5411f03bc09731aa
- evidence_id: source-4
  kind: database
  reference: source:ols:CHEBI16537-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16537
  accessed_at: '2026-12-11T13:17:31.967962Z'
  support: context_only
  summary: Native active CHEBI16537 is galactarate(2-),C6H8O8,charge-2; alternate
    IDs include CHEBI17444. Rejected as the inherited chlorite identity.
  snapshot_sha256: 5aea83d084b5abd4ad4295bd85d4fe27b7f2750e91b27f9723f2a01917a327c5
- evidence_id: source-5
  kind: database
  reference: source:ols:CHEBI49709-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A49709
  accessed_at: '2026-12-11T13:21:41.426716Z'
  support: context_only
  summary: Native active chlorate identity ClO3,charge-1 verified. Identity does not
    itself establish physiological flux.
  snapshot_sha256: a6e0b0e21e85e325dfa5ffb44382e7b639da9fa14d49dc6381e88eb8cad29041
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0047143-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047143
  accessed_at: '2026-12-11T13:18:28.123668Z'
  support: context_only
  summary: OLS native GO0047143 is active chlorate reductase molecular function. This
    contradicts the earlier provisional obsolete browser result. Definition assigns
    chlorate-to-chlorite reaction; no whole-organism energy-coupling identity is implied.
  snapshot_sha256: abdaf3475775c430d01db1c7722e84f6948f3a33cd9bfdc3de06da3a59d625d0
- evidence_id: source-7
  kind: database
  reference: source:quickgo:GO-0047143-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0047143
  accessed_at: '2026-12-11T13:21:42.596060Z'
  support: context_only
  summary: Independent native QuickGO response confirms active GO0047143 chlorate
    reductase activity, molecular_function and unrestricted usage. Earlier browser
    obsolescence lead is rejected.
  snapshot_sha256: 440c242f8ecef1f65ea37a34e88b7a341ea3d936a636cd5a1c77391cc7516f3f
- evidence_id: source-8
  kind: database
  reference: source:uniprot:chlorate-clrabc-cld-reference-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=accession%3AP60068+OR+accession%3AP60069+OR+accession%3AP60000+OR+accession%3AQ9F437&format=json&size=500
  accessed_at: '2026-12-11T13:19:11.726765Z'
  support: context_only
  summary: 'Four reviewed PE1 Ideonella taxon36863 entries verified: P60068/P60069/P60000
    ClrABC and Q9F437 Cld. Full sequence MD5s, native gene symbols, entry/sequence
    versions and direct primary citations checked. No native proteome cross-references.
    All three Clr CDSs translate identically from AJ566363; Cld matches AJ296077 and
    the printed mature sequence. Native precursor, mature enzyme and recombinant construct
    remain distinct; F59/P historical amino-acid conflict retained. No accession is
    invented for c-Id1.'
  snapshot_sha256: dba68f237a7c93898809bd0539428ce8df207a2f1baf4bd4cee534c87a35b3f9
- evidence_id: source-9
  kind: database
  reference: source:ncbi:AJ566363-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=AJ566363&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T13:24:28.073646Z'
  support: context_only
  summary: Native AJ566363.1 directly cites PMID12957948. Complete clrA/B/C CDSs translate
    with table11/codon_start1 to CAD97447.1/CAD97448.1/CAD97450.1 and exactly match
    P60068/P60069/P60000. No strain qualifier is present. clrD is a putative chaperone,
    not an added structural component or direct necessity result.
  snapshot_sha256: 3b9e96191e2ec0a91bfa6bb7f39fd7651b909b0da2e800a9ef705fe60c5e4232
- evidence_id: source-10
  kind: database
  reference: source:ncbi:AJ296077-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=AJ296077&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T13:31:02.627318Z'
  support: context_only
  summary: Native AJ296077.1 complete cld CDS/CAC14884.1 translates identically to285-residue
    Q9F437. Signal annotation removes38residues, with247-residue mature sequence starting39,
    matching printed Figure2A in Thorell2004. Native strain literal ATCCC51718 is
    preserved against paper ATCC51718. Native citation remains unpublished; no PMID
    is invented. Historical TrEMBL cross-reference does not override current reviewed
    UniProt status.
  snapshot_sha256: b5a6be23e7d35be6e096693abe37c851f8da3741c0ffbeb88ece0be6004f9e91
- evidence_id: source-11
  kind: primary_source
  reference: source:web:doi-10.1128-aem.69.9.5585-5592.2003-publisher-extractions
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC194937/
  accessed_at: '2026-12-11T12:32:09.659235Z'
  support: supports
  summary: 'Processed primary PMC text: main Methods, Results/Discussion, conclusion
    and eight figure captions assessed. Purified native enzyme, artificial methyl-viologen
    assays, cofactor/band characterization and gene-cluster sequence support bounded
    chemistry and component assignments. Chlorite can oxidize methyl viologen nonenzymatically;
    chlorite output is assigned rather than newly mass-balanced. ClrD chaperoning
    and signal-translocation routes remain proposals. No native images, raw data or
    full bibliography assessed. Native PMC returned a captcha and Europe PMC JATS
    timed out; those failed bodies are excluded.'
  snapshot_sha256: 98873a47d0a5dad4487f8bdcd431c568c931ed928cec259d1c92c0c7c4effb6b
- evidence_id: source-12
  kind: primary_source
  reference: source:web:doi-10.1128-aem.07303-11-publisher-extractions
  locator: https://journals.asm.org/doi/10.1128/aem.07303-11
  accessed_at: '2026-12-11T12:39:29.324648Z'
  support: supports
  summary: 'Processed primary publisher text: full main Methods, Results/Discussion,
    three tables and two captions assessed; native images not obtained. CCUG30977
    extract Cld oxygen-evolution and Clr artificial-donor assays are distinguished
    from physiological flux or ATP measurements. Aerobic-plus-chlorate Clr has n1,
    with unequal replication elsewhere; eight qRT-PCR runs are not asserted to be
    independent cultures. The no-significant-difference sentence nevertheless prints
    P<0.001. Induction does not establish a direct regulator or a specific posttranscriptional
    mechanism. Native Europe PMC routes returned403/500; no raw data or comprehensive
    bibliography assessed.'
  snapshot_sha256: da72beb996b6ba89f8febd0d63bc45d49d0973888b832291bb942741da0f7d08
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI17441-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17441
  accessed_at: '2026-12-11T12:18:18.072438Z'
  support: context_only
  summary: Active chlorite ClO2(-1) replaces the erroneous inherited CHEBI17444 galactarate
    mapping.
  snapshot_sha256: ac5371ec3efb5b80215a0ce7ebd257c5619bbc91d850b47741724ad9ce7e5b63
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI17996-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17996
  accessed_at: '2026-12-11T11:52:42.768921Z'
  support: context_only
  summary: Active chloride identity; biological coproduct assignment does not establish
    a new product balance.
  snapshot_sha256: d662d779b35f33396f731ab4b830705fdb412c6e95ee3a5efba7e63adeefea70
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379
  accessed_at: '2026-12-11T13:02:13.205165Z'
  support: context_only
  summary: Active dioxygen O2 identity; cellular oxygen reduction and energy yield
    remain outside the measured branch.
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
- evidence_id: source-16
  kind: database
  reference: source:ols:GO0050587-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050587
  accessed_at: '2026-12-11T12:25:57.059243Z'
  support: context_only
  summary: Active Cld molecular function; graph follows the assayed chlorite decomposition
    direction.
  snapshot_sha256: 3f7b1d8696177f1a53b203f970db67225f27829158e5129c6f59953c11dfd320
- evidence_id: source-17
  kind: database
  reference: source:ols:GO0019645-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019645
  accessed_at: '2026-12-11T10:24:18.226240Z'
  support: context_only
  summary: The gradient-generating anaerobic respiration process is not an exact grounding
    for the bounded terminal-enzyme branch.
  snapshot_sha256: 4f7a77c12f60916491bd485d7849be22488dc323f3cc84df7a0a994e3998a569
- evidence_id: source-18
  kind: database
  reference: source:interpro:IPR017840-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017840/
  accessed_at: '2026-12-11T11:52:43.560489Z'
  support: context_only
  summary: Broad typeII molybdopterin subunit family, rejected as an exact whole-ClrABC
    identity.
  snapshot_sha256: cc21bec046d9423d0ee16e8bd2f0949f5472be3098867b650fad9e2224097d3d
assessments:
- assessment_id: acceptor-context
  area: graph
  topic: 'Edge0: physiological acceptor context'
  outcome: supported
  summary: CCUG30977 culture conditions establish chlorate use in the represented
    organism. Activity and expression comparisons remain distinct from native deletion/complementation
    or direct regulatory causality. Uneven replication and the source significance
    inconsistency are explicit.
  target_ids:
  - traitmech:000198
  evidence_ids:
  - source-12
- assessment_id: clr-terminal-reaction
  area: graph
  topic: 'Edges1-3: native reductase and assigned intermediate'
  outcome: supported
  summary: Purification, three polypeptides, cofactors and gene-cluster sequence support
    ClrABC terminal reductase activity. Artificial-donor oxidation does not establish
    physiological flux or universal specificity. Nonenzymatic chlorite oxidation of
    methyl viologen prevents treating that assay as a direct new chlorite product
    balance. ClrD chaperoning remains proposed.
  target_ids:
  - traitmech:000198
  evidence_ids:
  - source-11
  - source-9
- assessment_id: donor-capability
  area: graph
  topic: 'Edge4: soluble donor capability in vitro'
  outcome: supported
  summary: Purified native c-Id1 supplies electrons to purified Clr in the chlorate-triggered
    assay. MS/peptide evidence links the earlier apparent6kDa fraction without a complete
    gene/accession assignment. Native figure inspection resolved microM units, while
    the wavelength reporting difference, absent explicit negative-control traces and
    unspecified independent replication remain limitations. No donor exclusivity,
    gene necessity or upstream membrane connection follows.
  target_ids:
  - traitmech:000198
  evidence_ids:
  - source-1
- assessment_id: cld-terminal-reaction
  area: graph
  topic: 'Edges5-8: chlorite input and product scope'
  outcome: supported
  summary: Native extract chlorite-dependent oxygen evolution supports the Cld reaction
    branch. Chloride is the assigned coproduct, not a newly measured complete balance.
    The separate GO function and experimentally assayed decomposition direction are
    explicit; no downstream oxygen consumption or energetic yield is inferred.
  target_ids:
  - traitmech:000198
  evidence_ids:
  - source-12
  - source-16
- assessment_id: protein-construct-identity
  area: grounding
  topic: ClrABC components and Cld precursor/mature identity
  outcome: supported
  summary: All four reviewed PE1 entries retain native genes, taxon, versions and
    verified MD5s without invented proteomes. Complete AJ566363 CDSs match ClrABC
    entries; the deposit has no strain qualifier. Cld AJ296077 matches Q9F437, with
    residues39-285 matching printed Figure2A. Native strain spelling and F59/P conflict
    are retained. Incomplete MS coverage is not complete construct verification, and
    the proposed native cross-link remains tentative.
  target_ids:
  - traitmech:000198
  evidence_ids:
  - source-11
  - source-2
  - source-8
  - source-9
  - source-10
- assessment_id: chemical-function-identity
  area: grounding
  topic: Corrected chemicals and active functions
  outcome: supported
  summary: CHEBI17891 is donor and CHEBI17444 is an alternate galactarate identifier.
    Native chlorate/chlorite identities replace both. OLS and QuickGO independently
    confirm active GO0047143, superseding the provisional obsolete browser lead. Cld
    activity, chloride and dioxygen are separately grounded.
  target_ids:
  - traitmech:000198
  evidence_ids:
  - source-3
  - source-4
  - source-5
  - source-13
  - source-6
  - source-7
  - source-16
  - source-14
  - source-15
- assessment_id: scope-boundaries
  area: grounding
  topic: Whole-module, contextual donor and energetic boundaries
  outcome: supported
  summary: IPR017840 is a subunit family, not the complete ClrABC module. GO0019645
    includes gradient generation and does not exactly identify the bounded terminal
    branch. A generic donor-protein role is retained with c-Id1 as its characterized
    example; no neighboring accession is inferred by genomic proximity.
  target_ids:
  - traitmech:000198
  evidence_ids:
  - source-18
  - source-17
  - source-1
- assessment_id: provenance-products
  area: provenance
  topic: Eighteen sources, guarded history and exact products
  outcome: supported
  summary: Twelve selected imports and six reused objects retain original hashes and
    exact receipt status. Processed primary-page blocks are distinguished from native
    Wiley PDFs. The Cld PDF DOI-prefix discrepancy is explicit and publication identity
    is supported by matching bibliographic metadata. Failed responses are excluded.
    The maintained writer/history and generated products passed checks at the declared
    source revision.
  target_ids:
  - traitmech:000198
  evidence_ids:
  - source-11
  - source-12
  - source-1
  - source-2
  - source-8
  - source-9
  - source-10
findings: []
actions: []
links:
- research/chlorate-causal-research-2026-12-11.md
- research/chlorate-causal-sources-2026-12-11.json
- history/records/chlorate_respiration/2026-12-11T134136Z-codex-61c9e3.yaml
limitations:
- The graph separates native purified Clr/c-Id1, native extract activity and native/recombinant
  Cld identity. It does not assert individual gene necessity or a complete respiratory
  chain.
- Chlorite and chloride are assigned products; donor oxidation and oxygen evolution
  are not new complete product balances. Other substrate turnover precludes universal
  specificity.
- Purified c-Id1 donor capability does not establish native necessity, exclusivity,
  a complete gene/accession assignment or membrane electron delivery. Main-paper negative-control
  traces and independent replicate counts are not explicit.
- Activity/expression comparisons have uneven replication and a reported P-value inconsistency.
  Transcriptional induction does not prove direct regulation or a specific posttranscriptional
  mechanism.
- All four protein references retain native reviewed status, versions and checksums.
  Deposited complete CDSs were translated and compared. Mature Cld printed sequence
  is not complete experimental peptide coverage or construct certification; native
  strain spelling and F59/P conflict remain explicit.
- Thorell2003 and Hellberg2012 are processed primary-page text without native images.
  Bäcklund2011 main text and all four figures were assessed. Thorell2004 main text
  and Figure2/3 images were assessed; other images were not comprehensively reviewed.
  Raw data, image integrity and complete bibliographies are outside scope.
- The Cld comparison PDF prints a different journal-ISSN DOI prefix from PubMed/UniProt
  and the Wiley TDM request. Matching publication metadata support identity; a separately
  verified alias registration is not asserted.
- The proposed Cld covalent cross-link, ClrD assembly, direct regulation, oxygen consumption
  and ATP/ion coupling remain outside the encoded mechanism. Failed native responses
  are excluded.
- Library local import and pending receipt status do not certify Drive publication.
  The inherited ClrD note is qualified while definition, hierarchy, PROPOSED status
  and other overview evidence remain outside comprehensive revalidation. This is author
  self-assessment, without independent or human scientific approval.
tags:
- microbiology
- chlorate
- respiration
- terminal-chemistry
- primary-evidence
```
