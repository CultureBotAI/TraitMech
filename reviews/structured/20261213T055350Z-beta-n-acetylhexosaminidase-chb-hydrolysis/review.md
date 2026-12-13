# Beta-N-acetylhexosaminidase: Chb hydrolysis and sugar retention

- Review: 20261213T055350Z-beta-n-acetylhexosaminidase-chb-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T04:57:23Z
- Finished UTC: 2026-12-13T05:53:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the representative microbial Chb hydrolysis graph, exact aryl substrate and initial sugar configuration, direct aglycone assay, retained nomenclature, versioned protein reference and construct discrepancy. Separate crystal ligand, proposed catalytic intermediates and the independent YS-1 phenotype.

## Scope And Provenance

Complete record, all seven nodes and six edges, definition, protein example, citations, canonical example, discussions, history and affected products.

Selection: One microbial enzyme-activity record; no whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f59d9658a0d08a358c8ddadf168d3fcb47cf397d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000157 | data/traits/physiology/beta_n_acetylhexosaminidase_activity.yaml | maintained | beta-N-acetylhexosaminidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000157 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000157 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000157 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000157 | Rendered scientific fields agree; unchanged definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000157 | Sixteen original objects and thirteen exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000157 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000157 | Current Q54468 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular phenotype and molecular function

identity: supported. Targets: traitmech:000157.

Native nomenclature and GO support the retained enzyme-production definition and aliases. EC3.2.1.52 and GO:0004563 denote molecular functions, without becoming equivalent organism-level xrefs. Identifier, definition, parent and PROPOSED disposition remain unchanged.

### Purified Chb activity and catalytic interpretation

graph: supported. Targets: traitmech:000157.

Edge 0 uses direct purified wild-type and mutant aryl-substrate activity. Prag original full text and all seven renders distinguish residual D539A/E540A/E540D activity from absence of activity, and preliminary screens from purified kinetics. Mutant structures support residue-positioning and proton-donation interpretations without capturing an ordinary-turnover oxazolinium intermediate. The printed KM units remain unresolved and no absolute KM is encoded.

### Exact substrate and inferred hydrolytic water

graph: supported. Targets: traitmech:000157.

Edges 1–2 distinguish directly assayed PNP-GlcNAc from net water consumption. CHEBI:90343 preserves the neutral beta-D aryl glycoside. Prag kinetics use this substrate; the di-N-acetylchitobiose in its mutant crystals is distinct, with CHEBI:28681 assessed as a chemical comparison. Water consumption was not measured or isotope-traced.

### Initial beta sugar and chromogenic aglycone

graph: supported. Targets: traitmech:000157.

Edges 3–4 separate Drouillard HPLC evidence of early beta predominance and later mutarotation from Prag direct nitrophenol detection at 405 nm. CHEBI:28009 specifies the initially released beta-D sugar; legacy CHEBI:59640 is overbroad and CHEBI:506227 is D-specific but anomer-unspecified. Reference formulas balance with water, without a measured ratio or dominant nitrophenol protonation claim. Drouillard original chromatograms and exact timing remain unverified.

### GH20 family and current bacterial reference

grounding: supported. Targets: traitmech:000157.

Native IPR025705 is the whole GH20 beta-hexosaminidase family; family membership does not establish universal substrate specificity or bacterial applicability of eukaryotic subunit narratives. Reviewed Q54468 entry145/sequence1 is an885-residue precursor, taxon615, with no supplied proteome. Its P484/S566 differs from the Prag Q484/S566 correction. Tews establishes cloned Serratia chb and heterologous E.coli expression; the historical full construct and native strain remain unauthenticated.

### Independent microbial enzyme-production example

evidence: supported. Targets: traitmech:000157.

Edge 5 and the canonical example use the native YS-1 abstract. Its acetylated oligomer, aryl-substrate and alcohol-transfer observations do not authenticate Q54468 or the mutant constructs. Unacetylated chitobiose differs from acetylated chitooligosaccharides. The observation does not establish a species-wide phenotype, native growth on the selected aryl substrate or NagZ/muropeptide cleavage.

### Source access, stereochemical timing and native physiology

completeness: supported. Targets: traitmech:000157.

Drouillard supports retention through its native abstract, after three failed original-access routes; full Methods and chromatograms remain unassessed. Early beta product is distinct from later equilibrium. Tews localization and Prag periplasmic purification concern heterologous E.coli. Proton donation, acetamido participation and rescue-water proposals retain their inferential status. No ordinary-turnover intermediate, native localization or growth benefit is asserted.

### Original sources and guarded curation

provenance: supported. Targets: traitmech:000157.

Sixteen original source objects and thirteen exact evidence occurrences verify locally. Seven PDF page renders were assessed; original bytes and failed access attempts are preserved. Two chemical sources were reused without reimport. Guarded writer/history, maintained products, live protein audit and full source-commit QC passed. Library publication is pending; no paid calls, new CBORG availability test, independent sign-off or status promotion.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/0378-1119(95)00848-9; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8621090+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native PMID-selected citation metadata, abstract, authors, journal/pages, identifiers, indexing and full-text links read. DOI/PMID concordant; isOpenAccess=N, no PMC article. Original Methods, figures and full Results have not been acquired. The original unquoted DOI query returned zero hits and is preserved separately as a query diagnostic. |
| source-2 | source:uniprot:Q54468-json; https://rest.uniprot.org/uniprotkb/Q54468.json | context_only | Native identity, versions, complete sequence, organism, genes, all comments and two citations, complete cross-reference list and all non-secondary-structure features read. Not every secondary-structure feature was independently assessed. |
| source-3 | source:ols:GO0004563-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004563 | context_only | Complete native OLS term response, definition, synonyms, molecular-function namespace, EC/MetaCyc/Reactome cross-references and links read. |
| source-4 | source:interpro:IPR025705-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR025705/ | context_only | Complete native InterPro family response, member databases, hierarchy, narrative, citations, GO/EC links and representative-structure identity read. |
| source-5 | doi:10.1021/jf020965x; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A12617608+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native citation metadata, abstract, authors, identifiers, indexing and full-text links read. isOpenAccess=N and no PMC article. Metadata remains separate from any independently acquired original PDF. |
| source-6 | doi:10.1006/jmbi.2000.3906; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A10884356+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native citation metadata, abstract, authors, identifiers, indexing and full-text links read. isOpenAccess=N and no PMC article. Metadata remains separate from any independently acquired original PDF. |
| source-7 | doi:10.1006/jmbi.2000.3906; https://www.tau.ac.il/~prag/pdfs/chitobiase_jmb.pdf | supports | Complete seven-page original PDF text, both tables, all three structural figures and captions, Methods, acknowledgments and bibliography were read; all seven original page renders were visually inspected. Raw coordinates, structure factors and independently acquired cited experiments were not assessed. |
| source-8 | doi:10.1042/bj3280945; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9396742+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete citation metadata, abstract, indexing and original full-text links read. The abstract is separately scoped from any subsequent full-paper acquisition. |
| source-9 | source:iubmb:EC3.2.1.52-html; https://iubmb.qmul.ac.uk/enzyme/EC3/2/1/52.html | context_only | Complete original HTML, accepted and systematic names, aliases, reaction, comments, historical EC notes, bibliography and links read. Referenced animal and plant studies were not independently acquired. |
| source-10 | source:ols:CHEBI90343-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:90343 | context_only | Complete native term response, definition, formula, charge, stereochemical structure strings, synonyms, cross-references and links read. |
| source-11 | source:ols:CHEBI59640-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:59640 | context_only | Complete native term response, definition, synonyms, annotations, cross-reference and links read. |
| source-12 | source:ols:CHEBI28009-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:28009 | context_only | Complete native term response, definition, formula, charge, full stereochemical structure strings, synonyms, cross-references and links read. |
| source-13 | source:ols:CHEBI28681-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:28681 | context_only | Complete native term response, definition, formula, charge, stereochemical strings/WURCS, synonyms, cross-references and links read. |
| source-14 | source:ols:CHEBI506227-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:506227 | context_only | Complete native term response, definition, formula, charge, stereochemical strings/WURCS, synonyms, cross-references and links read. |
| source-15 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water identifier, name, definition, formula, charge and standard InChI were read; retained original acquisition provenance. |
| source-16 | source:ols:CHEBI16836-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16836 | context_only | Complete native OLS term response read, including definition, formula, charge, structure strings, synonyms, cross-references and links. |

## Limits And Additional Notes

- Author self-review without independent or human scientific sign-off; no paid research or status promotion.
- Prag2000 original seven-page author-hosted PDF, extracted text, both tables, all three figures/captions, Methods and bibliography were assessed; all seven page renders were inspected. Raw coordinates, structure factors and independently acquired cited experiments were not assessed. Public author hosting does not establish an open reuse license.
- Prag kinetics use p-nitrophenyl-NAG at 10 micromolar–5mM in 0.1M potassium phosphate,pH7.9,42C,following p-nitrophenol at405nm. The di-N-acetylchitobiose ligand in D539A/E540D crystals is a separate chemical. The original Table1 prints KM in micromolar, with values inconsistent with a simple reading of the stated concentration range. The units were not silently corrected and absolute KM values are not encoded.
- D539A,E540A and E540D retain measurable activity; the double mutant activity was too low for kinetic analysis. Preliminary X-NAG screens are distinct from purified pNP kinetics. D539N construction failed. Proton donation by E540, multiple positioning/binding roles for D539, substrate-acetamido participation and a rescue-water proposal are interpretations; no ordinary-turnover oxazolinium intermediate was directly captured.
- Drouillard1997 was assessed through its complete native abstract/citation metadata. It explicitly reports HPLC separation of GlcNAc anomers after PNP-GlcNAc hydrolysis, early beta predominance and alpha predominance at mutarotation equilibrium. Publisher and EuropePMC PDF requests and the maintained LBNL OpenAlex route failed with HTTP403. Original Methods, chromatograms, timing and anomer ratios remain unverified. No claim of global full-text absence is made.
- Current reviewed Q54468 entry145/sequence1 is an885-residue precursor,taxon615,with no Proteomes cross-reference in the complete response. Native P484/S566 differs from the Q484/S566 correction reported by Prag; a full historical construct is not authenticated. Tews periplasmic localization and Prag purification concern heterologous E.coli. No native strain or proteome assignment is inferred from STRING/PaxDB identifiers.
- Tews1996 and Kurakake2003 were assessed through native abstracts and citation metadata. YS-1 enzyme production, substrate specificity and alcohol-transfer results are separate from the Chb mutant experiments; no Q54468 identity is assigned to YS-1. The abstract distinguishes acetylated chitooligosaccharides from unacetylated chitobiose. Native growth, NagZ/muropeptide equivalence and species-wide activity are not established.
- Native IPR025705 is the whole GH20 beta-hexosaminidase family. Eukaryotic A/B/S subunit narratives and other family activities are not universal bacterial properties. The representative experiment does not establish identical specificity in every family member.
- CHEBI90343 preserves beta-D aryl-substrate stereochemistry; CHEBI28009 is the initially released beta-D product reference. Legacy CHEBI59640 lacks D/anomer specificity; CHEBI506227 is D-specific/anomer-unspecified. CHEBI28681 supplies the acetylated disaccharide comparison with unspecified reducing-end anomer. Water and reference stoichiometry are chemical interpretation; no observed product ratio or dominant nitrophenol protonation state is claimed.
- Sixteen original objects and thirteen evidence occurrences verify locally. PDF quotes were checked against original page renders; inline nomenclature markup was removed without introducing characters. All library publication receipts remain pending, not shared. Empty catalog results and failed gets do not prove remote absence. The original water retrieval timestamp remains unknown.
- Saved CBORG tavily,valency and context7 budget failures were reread without new calls or a new availability claim. Web discovery, native public sources and the maintained LBNL ladder supplied the bounded source checks.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T055350Z-beta-n-acetylhexosaminidase-chb-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Beta-N-acetylhexosaminidase: Chb hydrolysis and sugar retention'
started_at: '2026-12-13T04:57:23Z'
finished_at: '2026-12-13T05:53:50Z'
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
summary: Assess the representative microbial Chb hydrolysis graph, exact aryl substrate
  and initial sugar configuration, direct aglycone assay, retained nomenclature, versioned
  protein reference and construct discrepancy. Separate crystal ligand, proposed catalytic
  intermediates and the independent YS-1 phenotype.
source:
  git_revision: f59d9658a0d08a358c8ddadf168d3fcb47cf397d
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
    sha256: a03a3e8a0849f1f76f021caf3ccd9d79a7c9f2f551bbf05f6e393c2345ed20fe
    role: context
  - path: app/discussions/data.js
    sha256: 471cd09e8159d9de1fe6c728faf5024da31ec1bf48b45ee613a7ee706c10b95a
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/beta_n_acetylhexosaminidase_activity.yaml
    sha256: a0ba4eda0705a6ec3d3fa18e2c8faa04d374bbc3ad4d39a0d6273bb1a2ce657b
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
  - path: history/records/beta_n_acetylhexosaminidase_activity/2026-12-13T053203Z-codex-3a9ffb.yaml
    sha256: 02a022c044877b37ca35f459e8d867a800f23ef16e0a5806d62a8094f37fb86a
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 74db054240e0696a319bc76c82cad0e978646eb222236ec31ca2da9c973041f7
    role: context
  - path: pages/category/physiology.html
    sha256: ab08d5c431c1585183fb72f8e35a8f1116398165cbed51aa04bf482721db6970
    role: context
  - path: pages/data/traits.json
    sha256: 8729165c354cbba87e78cb54a5c5a56d772de5d2c575630e9fa19fbfde783179
    role: context
  - path: pages/traits/physiology/beta_n_acetylhexosaminidase_activity.html
    sha256: 53b3a66219de7d5586a8903629c938ce817cd03c3592ad52a1069d9f5e063388
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 745ceffc8ca2c2afe1d02567a6a2fde6a397e1f039171d2a42600cff2455c1ba
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: c499abfd1895f24f08dcd1f6a26219cd583482419be6a3300c159a4cb3040e75
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: bf7158c433c19a8961bafe1d9be8fbf4c01db1a2e431d1496f12c6d2e3c12724
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a2bfe8f7235719c2d486988ecd8249cc358ebb4e399b5eca510b8a7958b1ba17
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 4c7d5f2a1f488229b368a572736a5e07dc3be14e5c8a12912a1904f4cea6f656
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 1b63a7ad1a1f5029fa382371fb83a0a0f123d262457f693cfc2e98ae181e9183
    role: context
  - path: research/beta_n_acetylhexosaminidase_activity-causal-research-2026-12-13.md
    sha256: 65b610fff7d1d6d9eca49e82da91747d504e3cc0bb1a1b3f84ca493d848a3ff5
    role: context
  - path: research/beta_n_acetylhexosaminidase_activity-causal-sources-2026-12-13.json
    sha256: 7719425abe19cfda11aa1be7de3fbc3dba86b13e8a9ded47934dd79ec7fea2a5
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
- target_id: traitmech:000157
  path: data/traits/physiology/beta_n_acetylhexosaminidase_activity.yaml
  label: beta-N-acetylhexosaminidase activity
  kind: maintained
  ownership_note: Guarded curation of one physiology record and required provenance/products;
    definition, synonyms, phenotype identity, parent and PROPOSED disposition retained.
scope:
  description: Complete record, all seven nodes and six edges, definition, protein
    example, citations, canonical example, discussions, history and affected products.
  selection: One microbial enzyme-activity record; no whole-family or corpus completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000157
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected experimental material
    reason: Drouillard original Methods and chromatograms, Tews and Kurakake original
      full text, raw coordinates/structure factors and independently acquired cited
      experiments.
  - target: Untested physiology and identities
    reason: No authenticated historical full construct or YS-1 sequence identity,
      native growth, NagZ/muropeptide equivalence or universal GH20 specificity.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000157
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000157
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000157
  command: uv run --offline python .temp/causal-20261210/inspect_bhex_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; unchanged definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000157
  command: uv run --offline python .temp/causal-20261210/verify_bhex_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Sixteen original objects and thirteen exact evidence occurrences verify
    locally; publication remains pending.
  target_ids:
  - traitmech:000157
  command: uv run --offline python .temp/causal-20261210/verify_bhex_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000157
  command: uv run --offline python .temp/causal-20261210/check_bhex_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current Q54468 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000157
  command: uv run --offline python .temp/causal-20261210/run_bhex_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/0378-1119(95)00848-9
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8621090+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T05:00:38.241733Z'
  support: supports
  summary: Complete native PMID-selected citation metadata, abstract, authors, journal/pages,
    identifiers, indexing and full-text links read. DOI/PMID concordant; isOpenAccess=N,
    no PMC article. Original Methods, figures and full Results have not been acquired.
    The original unquoted DOI query returned zero hits and is preserved separately
    as a query diagnostic.
  snapshot_sha256: 0c119f7f7d9cdf8e52cc7eba2affae889a71106247469d609775d318444ae94d
- evidence_id: source-2
  kind: database
  reference: source:uniprot:Q54468-json
  locator: https://rest.uniprot.org/uniprotkb/Q54468.json
  accessed_at: '2026-12-13T05:10:16.835146Z'
  support: context_only
  summary: Native identity, versions, complete sequence, organism, genes, all comments
    and two citations, complete cross-reference list and all non-secondary-structure
    features read. Not every secondary-structure feature was independently assessed.
  snapshot_sha256: 01b9d9a8aa0c02b573b2d0cc410961a630a820f0bef0fc710d4e59f30602840d
- evidence_id: source-3
  kind: database
  reference: source:ols:GO0004563-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004563
  accessed_at: '2026-12-13T05:10:17.105965Z'
  support: context_only
  summary: Complete native OLS term response, definition, synonyms, molecular-function
    namespace, EC/MetaCyc/Reactome cross-references and links read.
  snapshot_sha256: a18713c15a143b413249a7e0476e5b3ea809593cdce587fffdb030adf545b5dd
- evidence_id: source-4
  kind: database
  reference: source:interpro:IPR025705-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR025705/
  accessed_at: '2026-12-13T05:10:17.382031Z'
  support: context_only
  summary: Complete native InterPro family response, member databases, hierarchy,
    narrative, citations, GO/EC links and representative-structure identity read.
  snapshot_sha256: f543e5875ba3580d7981a8077b305bfc50095376a73f065fc3316f83c4b0a5c2
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1021/jf020965x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A12617608+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T05:10:17.693870Z'
  support: supports
  summary: Complete native citation metadata, abstract, authors, identifiers, indexing
    and full-text links read. isOpenAccess=N and no PMC article. Metadata remains
    separate from any independently acquired original PDF.
  snapshot_sha256: fbd5f33c89d641e225562b176c6387305408194cd0830eec787ed3699c2733c2
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1006/jmbi.2000.3906
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A10884356+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T05:10:18.088531Z'
  support: supports
  summary: Complete native citation metadata, abstract, authors, identifiers, indexing
    and full-text links read. isOpenAccess=N and no PMC article. Metadata remains
    separate from any independently acquired original PDF.
  snapshot_sha256: 88aba1392cfc11eb0d2b3f123bc0506c51ce8f09e29f4ae22281175b7b6ee6da
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1006/jmbi.2000.3906
  locator: https://www.tau.ac.il/~prag/pdfs/chitobiase_jmb.pdf
  accessed_at: '2026-12-13T05:10:18.401113Z'
  support: supports
  summary: Complete seven-page original PDF text, both tables, all three structural
    figures and captions, Methods, acknowledgments and bibliography were read; all
    seven original page renders were visually inspected. Raw coordinates, structure
    factors and independently acquired cited experiments were not assessed.
  snapshot_sha256: 8506038caffd4fedfc7c4ea41098865059850c23d9eca95faebe98c2f4437e16
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1042/bj3280945
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9396742+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T05:14:00.166873Z'
  support: supports
  summary: Complete citation metadata, abstract, indexing and original full-text links
    read. The abstract is separately scoped from any subsequent full-paper acquisition.
  snapshot_sha256: 1db9b95b377990bd57b3c44e12f1a0d35106e9f9d2a9621507a82b10efc9db9b
- evidence_id: source-9
  kind: database
  reference: source:iubmb:EC3.2.1.52-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC3/2/1/52.html
  accessed_at: '2026-12-13T05:15:56.730935Z'
  support: context_only
  summary: Complete original HTML, accepted and systematic names, aliases, reaction,
    comments, historical EC notes, bibliography and links read. Referenced animal
    and plant studies were not independently acquired.
  snapshot_sha256: 52eebc97da750787ca82d581a7dad440a9d065b771a28136407134a761d2927a
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI90343-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:90343
  accessed_at: '2026-12-13T05:15:56.446796Z'
  support: context_only
  summary: Complete native term response, definition, formula, charge, stereochemical
    structure strings, synonyms, cross-references and links read.
  snapshot_sha256: 06e0402c9e7498049665ce78467efabf461332fe906b40e793b3277762080940
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI59640-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:59640
  accessed_at: '2026-12-13T05:16:48.263508Z'
  support: context_only
  summary: Complete native term response, definition, synonyms, annotations, cross-reference
    and links read.
  snapshot_sha256: 0a3f55fb28cc5a6afedf4e0382d810f73f2e427d197f798ad2753dfa90f348d5
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI28009-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:28009
  accessed_at: '2026-12-13T05:18:03.372707Z'
  support: context_only
  summary: Complete native term response, definition, formula, charge, full stereochemical
    structure strings, synonyms, cross-references and links read.
  snapshot_sha256: 0066905f165361d9c3fa9f640ae5afd449c0e8020462136f3038f35fee600b3c
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI28681-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:28681
  accessed_at: '2026-12-13T05:20:21.603705Z'
  support: context_only
  summary: Complete native term response, definition, formula, charge, stereochemical
    strings/WURCS, synonyms, cross-references and links read.
  snapshot_sha256: b5fa4395a9a65db15073ad89128db71bcb40c742fb4ddbf828d1422399bb5574
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI506227-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:506227
  accessed_at: '2026-12-13T05:21:22.618295Z'
  support: context_only
  summary: Complete native term response, definition, formula, charge, stereochemical
    strings/WURCS, synonyms, cross-references and links read.
  snapshot_sha256: 5339f008f94e339119b50dfc96c57297c9974d726802f980563606834c192db1
- evidence_id: source-15
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T05:16:47.749921Z'
  support: context_only
  summary: Native water identifier, name, definition, formula, charge and standard
    InChI were read; retained original acquisition provenance.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI16836-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16836
  accessed_at: '2026-12-13T05:16:47.753742Z'
  support: context_only
  summary: Complete native OLS term response read, including definition, formula,
    charge, structure strings, synonyms, cross-references and links.
  snapshot_sha256: 9ab5bc7b90820feb2316974b46b8bd60503d7ba65112dec678440491af0d0f69
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular phenotype and molecular function
  outcome: supported
  summary: Native nomenclature and GO support the retained enzyme-production definition
    and aliases. EC3.2.1.52 and GO:0004563 denote molecular functions, without becoming
    equivalent organism-level xrefs. Identifier, definition, parent and PROPOSED disposition
    remain unchanged.
  target_ids:
  - traitmech:000157
  evidence_ids:
  - source-9
  - source-3
  - source-5
- assessment_id: protein-function
  area: graph
  topic: Purified Chb activity and catalytic interpretation
  outcome: supported
  summary: Edge 0 uses direct purified wild-type and mutant aryl-substrate activity.
    Prag original full text and all seven renders distinguish residual D539A/E540A/E540D
    activity from absence of activity, and preliminary screens from purified kinetics.
    Mutant structures support residue-positioning and proton-donation interpretations
    without capturing an ordinary-turnover oxazolinium intermediate. The printed KM
    units remain unresolved and no absolute KM is encoded.
  target_ids:
  - traitmech:000157
  evidence_ids:
  - source-7
  - source-6
  - source-2
- assessment_id: inputs
  area: graph
  topic: Exact substrate and inferred hydrolytic water
  outcome: supported
  summary: Edges 1–2 distinguish directly assayed PNP-GlcNAc from net water consumption.
    CHEBI:90343 preserves the neutral beta-D aryl glycoside. Prag kinetics use this
    substrate; the di-N-acetylchitobiose in its mutant crystals is distinct, with
    CHEBI:28681 assessed as a chemical comparison. Water consumption was not measured
    or isotope-traced.
  target_ids:
  - traitmech:000157
  evidence_ids:
  - source-7
  - source-8
  - source-10
  - source-13
  - source-15
- assessment_id: outputs
  area: graph
  topic: Initial beta sugar and chromogenic aglycone
  outcome: supported
  summary: Edges 3–4 separate Drouillard HPLC evidence of early beta predominance
    and later mutarotation from Prag direct nitrophenol detection at 405 nm. CHEBI:28009
    specifies the initially released beta-D sugar; legacy CHEBI:59640 is overbroad
    and CHEBI:506227 is D-specific but anomer-unspecified. Reference formulas balance
    with water, without a measured ratio or dominant nitrophenol protonation claim.
    Drouillard original chromatograms and exact timing remain unverified.
  target_ids:
  - traitmech:000157
  evidence_ids:
  - source-8
  - source-7
  - source-12
  - source-11
  - source-14
  - source-16
  - source-10
  - source-15
- assessment_id: family-reference
  area: grounding
  topic: GH20 family and current bacterial reference
  outcome: supported
  summary: Native IPR025705 is the whole GH20 beta-hexosaminidase family; family membership
    does not establish universal substrate specificity or bacterial applicability
    of eukaryotic subunit narratives. Reviewed Q54468 entry145/sequence1 is an885-residue
    precursor, taxon615, with no supplied proteome. Its P484/S566 differs from the
    Prag Q484/S566 correction. Tews establishes cloned Serratia chb and heterologous
    E.coli expression; the historical full construct and native strain remain unauthenticated.
  target_ids:
  - traitmech:000157
  evidence_ids:
  - source-4
  - source-2
  - source-1
  - source-7
- assessment_id: phenotype
  area: evidence
  topic: Independent microbial enzyme-production example
  outcome: supported
  summary: Edge 5 and the canonical example use the native YS-1 abstract. Its acetylated
    oligomer, aryl-substrate and alcohol-transfer observations do not authenticate
    Q54468 or the mutant constructs. Unacetylated chitobiose differs from acetylated
    chitooligosaccharides. The observation does not establish a species-wide phenotype,
    native growth on the selected aryl substrate or NagZ/muropeptide cleavage.
  target_ids:
  - traitmech:000157
  evidence_ids:
  - source-5
  - source-3
- assessment_id: mechanism-limits
  area: completeness
  topic: Source access, stereochemical timing and native physiology
  outcome: supported
  summary: Drouillard supports retention through its native abstract, after three
    failed original-access routes; full Methods and chromatograms remain unassessed.
    Early beta product is distinct from later equilibrium. Tews localization and Prag
    periplasmic purification concern heterologous E.coli. Proton donation, acetamido
    participation and rescue-water proposals retain their inferential status. No ordinary-turnover
    intermediate, native localization or growth benefit is asserted.
  target_ids:
  - traitmech:000157
  evidence_ids:
  - source-8
  - source-7
  - source-1
  - source-2
- assessment_id: provenance
  area: provenance
  topic: Original sources and guarded curation
  outcome: supported
  summary: Sixteen original source objects and thirteen exact evidence occurrences
    verify locally. Seven PDF page renders were assessed; original bytes and failed
    access attempts are preserved. Two chemical sources were reused without reimport.
    Guarded writer/history, maintained products, live protein audit and full source-commit
    QC passed. Library publication is pending; no paid calls, new CBORG availability
    test, independent sign-off or status promotion.
  target_ids:
  - traitmech:000157
  evidence_ids:
  - source-7
  - source-8
  - source-9
  - source-2
findings: []
actions: []
links:
- research/beta_n_acetylhexosaminidase_activity-causal-sources-2026-12-13.json
- research/beta_n_acetylhexosaminidase_activity-causal-research-2026-12-13.md
- history/records/beta_n_acetylhexosaminidase_activity/2026-12-13T053203Z-codex-3a9ffb.yaml
limitations:
- Author self-review without independent or human scientific sign-off; no paid research
  or status promotion.
- Prag2000 original seven-page author-hosted PDF, extracted text, both tables, all
  three figures/captions, Methods and bibliography were assessed; all seven page renders
  were inspected. Raw coordinates, structure factors and independently acquired cited
  experiments were not assessed. Public author hosting does not establish an open
  reuse license.
- Prag kinetics use p-nitrophenyl-NAG at 10 micromolar–5mM in 0.1M potassium phosphate,pH7.9,42C,following
  p-nitrophenol at405nm. The di-N-acetylchitobiose ligand in D539A/E540D crystals
  is a separate chemical. The original Table1 prints KM in micromolar, with values
  inconsistent with a simple reading of the stated concentration range. The units
  were not silently corrected and absolute KM values are not encoded.
- D539A,E540A and E540D retain measurable activity; the double mutant activity was
  too low for kinetic analysis. Preliminary X-NAG screens are distinct from purified
  pNP kinetics. D539N construction failed. Proton donation by E540, multiple positioning/binding
  roles for D539, substrate-acetamido participation and a rescue-water proposal are
  interpretations; no ordinary-turnover oxazolinium intermediate was directly captured.
- Drouillard1997 was assessed through its complete native abstract/citation metadata.
  It explicitly reports HPLC separation of GlcNAc anomers after PNP-GlcNAc hydrolysis,
  early beta predominance and alpha predominance at mutarotation equilibrium. Publisher
  and EuropePMC PDF requests and the maintained LBNL OpenAlex route failed with HTTP403.
  Original Methods, chromatograms, timing and anomer ratios remain unverified. No
  claim of global full-text absence is made.
- Current reviewed Q54468 entry145/sequence1 is an885-residue precursor,taxon615,with
  no Proteomes cross-reference in the complete response. Native P484/S566 differs
  from the Q484/S566 correction reported by Prag; a full historical construct is not
  authenticated. Tews periplasmic localization and Prag purification concern heterologous
  E.coli. No native strain or proteome assignment is inferred from STRING/PaxDB identifiers.
- Tews1996 and Kurakake2003 were assessed through native abstracts and citation metadata.
  YS-1 enzyme production, substrate specificity and alcohol-transfer results are separate
  from the Chb mutant experiments; no Q54468 identity is assigned to YS-1. The abstract
  distinguishes acetylated chitooligosaccharides from unacetylated chitobiose. Native
  growth, NagZ/muropeptide equivalence and species-wide activity are not established.
- Native IPR025705 is the whole GH20 beta-hexosaminidase family. Eukaryotic A/B/S
  subunit narratives and other family activities are not universal bacterial properties.
  The representative experiment does not establish identical specificity in every
  family member.
- CHEBI90343 preserves beta-D aryl-substrate stereochemistry; CHEBI28009 is the initially
  released beta-D product reference. Legacy CHEBI59640 lacks D/anomer specificity;
  CHEBI506227 is D-specific/anomer-unspecified. CHEBI28681 supplies the acetylated
  disaccharide comparison with unspecified reducing-end anomer. Water and reference
  stoichiometry are chemical interpretation; no observed product ratio or dominant
  nitrophenol protonation state is claimed.
- Sixteen original objects and thirteen evidence occurrences verify locally. PDF quotes
  were checked against original page renders; inline nomenclature markup was removed
  without introducing characters. All library publication receipts remain pending,
  not shared. Empty catalog results and failed gets do not prove remote absence. The
  original water retrieval timestamp remains unknown.
- Saved CBORG tavily,valency and context7 budget failures were reread without new
  calls or a new availability claim. Web discovery, native public sources and the
  maintained LBNL ladder supplied the bounded source checks.
tags:
- microbiology
- beta-n-acetylhexosaminidase
- chitobiase
- hydrolysis
- stereochemistry
```
