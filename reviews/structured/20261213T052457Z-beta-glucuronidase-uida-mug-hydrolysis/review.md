# Beta-glucuronidase: UidA MUG hydrolysis and assay scope

- Review: 20261213T052457Z-beta-glucuronidase-uida-mug-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T04:29:22Z
- Finished UTC: 2026-12-13T05:24:57Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the representative microbial MUG hydrolysis graph, specific enzyme-family grounding, current K-12 reference, exact chemical identities and directly measured fluorescence. Separate inferred reaction chemistry, historical sequence limits and diagnostic scope.

## Scope And Provenance

Complete record, all seven nodes and six edges, definition, protein example, citations, canonical examples, discussions, history and affected products.

Selection: One microbial enzyme-activity record; no whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e0b1afc5ed18671a08ce70c87f8d049d3f78445c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000151 | data/traits/physiology/beta_glucuronidase_activity.yaml | maintained | beta-glucuronidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000151 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000151 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000151 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000151 | Rendered scientific fields and changed definition indexes agree; unrelated protein uses, mapping owners and ontology lock are preserved. Exact-match candidate changes are restricted to this definition. |
| source-integrity | passed | True | traitmech:000151 | Thirteen original objects and thirteen exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000151 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000151 | Current P05804 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular enzyme production and aglycone wording

identity: supported. Targets: traitmech:000151.

The definition uses corresponding aglycones to include the phenolic fluorescent product. Native GO:0004566 supports the hydrolysis function without becoming an equivalent organism-level xref. The phenotype identifier, parent and PROPOSED disposition remain unchanged.

### Representative purified enzyme and molecular function

graph: supported. Targets: traitmech:000151.

Edge 0 uses direct primary full-length E. coli enzyme purification and MUG activity. The current K-12 protein example is independently supported by the Jefferson abstract and native UniProt. Exact Wallace construct and complete historical allele identity remain unverified; a representative experiment does not establish every family member substrate range.

### MUG stereochemistry and water input

graph: supported. Targets: traitmech:000151.

Edges 1–2 distinguish primary MUG substrate conversion from net hydrolytic water consumption. CHEBI:144582 preserves beta-D stereochemistry and the -1 reference charge. Exact reagent lot, buffer, concentration and dominant protonation state are not inferred from the unverified supplement.

### Direct fluorescent aglycone and complementary sugar

graph: supported. Targets: traitmech:000151.

Edges 3–4 distinguish measured 4-MU fluorescence at excitation 365 nm/emission 450 nm from complementary D-glucuronate production. Reference formulas balance atoms and charge with water, without an observed product ratio or initial anomer claim. Broad CHEBI:15748 avoids forcing a ring form; CHEBI:58720 was assessed as the pyranuronate comparison. Neutral CHEBI:17224 is a reference identity, not a claim about dominant assay speciation.

### Specific family and versioned K-12 reference

grounding: supported. Targets: traitmech:000151.

Native NF007538 / PRK10150 and the P05804 cross-reference support the beta-glucuronidase family grounding. IPR006101 is broader GH2. Current reviewed P05804 entry 192/sequence 2 is 603 residues, taxon 83333 and proteome UP000000625. Database-linked later sequence corrections preclude presuming historical sequence identity. No independent full alignment or bacteria-exclusive family distribution is asserted.

### Diagnostic phenotype and specificity limits

evidence: supported. Targets: traitmech:000151.

Edge 5 and the E. coli example use the Moberg MUG/LST workflow in more than 1400 food/dairy samples, assessed through its abstract. The reported 1.4% false positives were attributed to glucuronidase-producing staphylococci. Absence of false negatives in this sample set does not establish universal E. coli activity or species-specific identification. The cohort is not assigned the K-12 reference protein or a growth phenotype.

### Structural interpretation and untested physiology

completeness: supported. Targets: traitmech:000151.

Main-text E413/E504 interpretation, inhibitor-bound structures and loop comparisons remain separate from ordinary-turnover intermediates and universal family properties. Bovine and mouse experiments do not supply a human treatment effect or native microbial carbon budget. SN-38G conversion was reported in an uninspected supplement and is not used as the graph reaction. Native nutrition, location and carbon-supported growth remain unestablished.

### Original sources, corrected descriptor and guarded curation

provenance: supported. Targets: traitmech:000151.

Thirteen source objects and thirteen evidence excerpts verify locally. Failed Jefferson and supplement requests were correctly recognized as challenges rather than usable full text. The Wallace HTML request descriptor was corrected append-only before verification, preserving original bytes and retrieval time. Guarded writer/history, maintained products, live protein audit and full source-commit QC passed. Library publication remains pending; no paid calls, new CBORG availability test, independent sign-off or status promotion.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.83.22.8447; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1073%2Fpnas.83.22.8447&amp;format=json&amp;resultType=core&amp;pageSize=2 | supports | Complete native citation metadata, abstract, authors, identifiers, journal/pages, indexing and full-text links read. DOI/PMID/PMCID concordant. Metadata distinguishes free access from open-access licensing: isOpenAccess=N. No experimental Methods or original page pixels assessed in this object. |
| source-2 | source:uniprot:P05804-json; https://rest.uniprot.org/uniprotkb/P05804.json | context_only | Native accession, status/versions, sequence, organism, genes, all comments, citation identities and scopes, selected chain/motif/active-site features, sequence cross-references, proteome and family cross-references read. Not every secondary-structure or ligand-binding feature was independently assessed. |
| source-3 | source:ols:GO0004566-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004566 | context_only | Complete native OLS term response, definition, synonyms, ontology identity and all cross-references read. |
| source-4 | source:interpro:IPR006101-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR006101/ | context_only | Complete native InterPro family response, hierarchy, PRINTS match, narrative, references and cross-references read. |
| source-5 | doi:10.1128/aem.50.6.1383-1387.1985; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Faem.50.6.1383-1387.1985&amp;format=json&amp;resultType=core&amp;pageSize=2 | supports | Complete native citation metadata, abstract, author, identifiers, indexing and full-text links read. Original Methods, tables and page pixels not yet assessed. |
| source-6 | doi:10.1126/science.1191175; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1126%2Fscience.1191175&amp;format=json&amp;resultType=core&amp;pageSize=2 | supports | Complete native citation metadata, abstract, author list, identifiers, indexing, grants, full-text links and linked comment metadata read. Experimental Methods, supporting information and original figure pixels remain unassessed. Author manuscript NIHMS297325 is indexed; isOpenAccess=N does not establish redistribution licensing. |
| source-7 | source:pmc:PMC3110694-html; https://pmc.ncbi.nlm.nih.gov/articles/PMC3110694/ | supports | Native author-manuscript citation, complete abstract and main article text, all main figure captions, Table 1 text, acknowledgment, footnotes, bibliography metadata and supplement links read. Original figure pixels, crystallographic coordinates, raw data and supplementary Methods not yet inspected. No JavaScript executed. |
| source-8 | source:ncbifam:NF007538-html; https://www.ncbi.nlm.nih.gov/Structure/cdd/NF007538 | context_only | Native family identity, description, source, PSSM identifier, alignment count, threshold and dates read. The default ten displayed alignment rows were inspected as page content; no independent full sixty-sequence alignment or taxonomic-coverage audit was performed. |
| source-9 | source:ols:CHEBI144582-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:144582 | context_only | Complete native OLS term response read, including active status, label, definition where supplied, formulas, charge, available stereochemical structure, synonyms and cross-references. Linked biomedical publications were not independently reviewed. |
| source-10 | source:ols:CHEBI17224-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17224 | context_only | Complete native OLS term response read, including active status, label, definition where supplied, formulas, charge, available stereochemical structure, synonyms and cross-references. Linked biomedical publications were not independently reviewed. |
| source-11 | source:ols:CHEBI58720-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:58720 | context_only | Complete native OLS term response read, including active status, label, definition where supplied, formulas, charge, available stereochemical structure, synonyms and cross-references. Linked biomedical publications were not independently reviewed. |
| source-12 | source:ols:CHEBI15748-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15748 | context_only | Complete native OLS term response read, including active status, label, definition where supplied, formulas, charge, available stereochemical structure, synonyms and cross-references. Linked biomedical publications were not independently reviewed. |
| source-13 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water identity, definition, H2O formula, zero formal charge and full InChI read. Water is the chemically inferred input for MUG hydrolysis, not independently measured consumption in the UidA fluorescent aglycone assay. The original provider retrieval timestamp remains unknown. |

## Limits And Additional Notes

- Author self-review without independent or human scientific sign-off. No paid research or status promotion.
- Wallace2010 native author-manuscript abstract, complete main text, main figure captions, Table 1, acknowledgments, footnotes and bibliography metadata were read. Original figure pixels, coordinates, raw data and supplementary Methods were not inspected. The linked supplement returned a download challenge rather than a PDF; its exact construct, buffer, concentrations and figure S1 remain unverified.
- The main text directly describes purified full-length E. coli beta-glucuronidase and MUG-to-4-MU fluorescence at excitation 365 nm/emission 450 nm. D-glucuronate and water are complementary net-reaction interpretation, not independently quantified products or isotope-traced inputs. No measured product ratio, initial sugar anomer, ring population or dominant assay protonation state is asserted.
- Native CHEBI:144582 preserves the beta-D MUG stereochemistry and -1 reference charge; CHEBI:17224 denotes neutral 4-methylumbelliferone. CHEBI:15748 leaves D-glucuronate ring form and anomer unspecified. CHEBI:58720 is the more specific, anomer-unspecified pyranuronate used by the native UniProt reaction, assessed as comparison rather than forced onto the fluorescence result.
- Current P05804 is reviewed entry 192, sequence version 2, 603 residues, protein evidence level 1, uidA/gurA/gusA, b1617/JW1609, taxon 83333 and proteome UP000000625. Native metadata links later sequence corrections at residue 279 and residues 420–425. Those correction papers were not independently acquired. Current sequence and length do not authenticate a complete historical allele, physical sample or exact Wallace construct.
- NCBIfam NF007538 / PRK10150 identifies beta-glucuronidase and is linked by P05804. IPR006101 is the broader GH2 family. The native family header and ten default displayed alignment rows were inspected as page content, without an independent sixty-sequence alignment or taxonomic-coverage audit. No bacteria-exclusive distribution or uniform substrate specificity is claimed.
- Jefferson1986 and Moberg1985 were assessed through complete native citation metadata and abstracts, without their original Methods, tables or page pixels. Jefferson primary HTML and the maintained LBNL fallback saved browser challenges; the successful fallback process did not acquire usable article text. No challenge script was executed, and no global absence of legal access routes is claimed.
- Moberg diagnostic results concern more than 1400 food/dairy samples in the reported MUG/LST workflow, including 1.4% false positives attributed to glucuronidase-producing staphylococci. No false negatives in that sample set does not establish universal E. coli positivity or species-specific identification. No cohort protein sequence or MUG-supported growth is inferred.
- E413/E504 structural interpretations, inhibitor complexes and bacterial-loop comparisons do not establish an observed ordinary-turnover intermediate or universal bacterial-family property. Bovine controls and mouse toxicity outcomes are separate from microbial enzyme activity and do not establish a human treatment effect. The main-text GDL uncertainty and dosing-route inconsistencies were not encoded. Native glucuronide nutrition, cellular location and carbon-supported growth remain unestablished.
- Thirteen original source objects and local library records verify; thirteen evidence occurrences match case-sensitively after documented normalization. The Wallace HTML request descriptor was corrected by appending an immutable record with empty GET parameters; the original source bytes and retrieval time are unchanged. Library publication remains pending, not shared. Empty catalog lists and failed gets do not establish remote absence.
- Previously recorded CBORG tavily, valency and context7 budget failures were reread without new calls or a new service-availability claim. Web and native public sources were used within the documented bounded search.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T052457Z-beta-glucuronidase-uida-mug-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Beta-glucuronidase: UidA MUG hydrolysis and assay scope'
started_at: '2026-12-13T04:29:22Z'
finished_at: '2026-12-13T05:24:57Z'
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
summary: Assess the representative microbial MUG hydrolysis graph, specific enzyme-family
  grounding, current K-12 reference, exact chemical identities and directly measured
  fluorescence. Separate inferred reaction chemistry, historical sequence limits and
  diagnostic scope.
source:
  git_revision: e0b1afc5ed18671a08ce70c87f8d049d3f78445c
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
    sha256: 2a534e863847077d1de69d9f36901d35f848f7433a0f75e160113ef1ad511cad
    role: context
  - path: app/discussions/data.js
    sha256: 1ada94c96ec7dbe27c6443714b5d94a5d0416fe4ebedf1e6a828e551e3581261
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/beta_glucuronidase_activity.yaml
    sha256: e7e56663ec1c794c60226a8f4f02113a837f4d9df18fc4241cc23e820147da5c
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
  - path: history/records/beta_glucuronidase_activity/2026-12-13T045925Z-codex-83789d.yaml
    sha256: 2afe33bb23cbb3d7196ac30e69f53aa1c7f787036febf27bb5571c4b01583a11
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: b222c6342a12c7c7390c8061370cf8ee10c0f4443a81e244bc17fe63dc07b5ad
    role: context
  - path: pages/category/physiology.html
    sha256: 466e7681ea843a8009a4bc27540d9711498212322a80f7b2c06ca12f63259cd4
    role: context
  - path: pages/data/traits.json
    sha256: 57150f452a432e028433c9b84a7c5b2651b3852e7c1aff39f5a4e158485a6929
    role: context
  - path: pages/traits/physiology/beta_glucuronidase_activity.html
    sha256: a1062a152c5f95574d9724f0aba8dd644149adcb49e3b022800e41d165852065
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 59289d6bef81634c639a9735ba53b3ee4738f4fae9ca4f68d6edf291ca6425a6
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 7f58ab3d53712ac455f8d69712fe78da0d4ae33d236fd3e369c5135bcf24d7ec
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
    sha256: 67be294f65027b320f406e9598f7886f2e4f594b6f017fbf0e19bf8085e10eb2
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: e24d2db4caf2e6822e53710cbad96522a94a8ae04b91e7dfa01504fa2613c84f
    role: context
  - path: research/beta_glucuronidase_activity-causal-research-2026-12-13.md
    sha256: 125ff3da21a858d96b7ef85047e1bfe47c6dc6849f6d3fb1ed70520465ad3750
    role: context
  - path: research/beta_glucuronidase_activity-causal-sources-2026-12-13.json
    sha256: 37b0013c490b31891fab6e19aba5fe89ecab68a5e032fe0ebe2cfcd189772336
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
- target_id: traitmech:000151
  path: data/traits/physiology/beta_glucuronidase_activity.yaml
  label: beta-glucuronidase activity
  kind: maintained
  ownership_note: Guarded curation of one physiology record and required provenance/products;
    phenotype identity, parent and PROPOSED disposition retained.
scope:
  description: Complete record, all seven nodes and six edges, definition, protein
    example, citations, canonical examples, discussions, history and affected products.
  selection: One microbial enzyme-activity record; no whole-family or corpus completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000151
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected experimental material
    reason: Wallace supplemental Methods, original figure pixels, coordinates and
      raw data; Jefferson and Moberg original Methods/pages; independently acquired
      sequence-correction papers.
  - target: Native physiology and other family members
    reason: No native glucuronide nutrition, cellular location, carbon-supported growth,
      universal family specificity or human treatment effect.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000151
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000151
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000151
  command: uv run --offline python .temp/causal-20261210/inspect_bgur_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and changed definition indexes agree; unrelated
    protein uses, mapping owners and ontology lock are preserved. Exact-match candidate
    changes are restricted to this definition.
  target_ids:
  - traitmech:000151
  command: uv run --offline python .temp/causal-20261210/verify_bgur_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Thirteen original objects and thirteen exact evidence occurrences verify
    locally; publication remains pending.
  target_ids:
  - traitmech:000151
  command: uv run --offline python .temp/causal-20261210/verify_bgur_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000151
  command: uv run --offline python .temp/causal-20261210/check_bgur_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current P05804 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000151
  command: uv run --offline python .temp/causal-20261210/run_bgur_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.83.22.8447
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1073%2Fpnas.83.22.8447&format=json&resultType=core&pageSize=2
  accessed_at: '2026-12-13T04:34:00.240415Z'
  support: supports
  summary: 'Complete native citation metadata, abstract, authors, identifiers, journal/pages,
    indexing and full-text links read. DOI/PMID/PMCID concordant. Metadata distinguishes
    free access from open-access licensing: isOpenAccess=N. No experimental Methods
    or original page pixels assessed in this object.'
  snapshot_sha256: 93acffd72fef45ae158f484666468ff7a9e0e46acb0f08e5f44eb871926f58c0
- evidence_id: source-2
  kind: database
  reference: source:uniprot:P05804-json
  locator: https://rest.uniprot.org/uniprotkb/P05804.json
  accessed_at: '2026-12-13T04:39:29.096717Z'
  support: context_only
  summary: Native accession, status/versions, sequence, organism, genes, all comments,
    citation identities and scopes, selected chain/motif/active-site features, sequence
    cross-references, proteome and family cross-references read. Not every secondary-structure
    or ligand-binding feature was independently assessed.
  snapshot_sha256: 2c631b186cc932eb79e16053a233cf44b1f6631a4856af4f041b89c63b070d4d
- evidence_id: source-3
  kind: database
  reference: source:ols:GO0004566-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004566
  accessed_at: '2026-12-13T04:39:29.410112Z'
  support: context_only
  summary: Complete native OLS term response, definition, synonyms, ontology identity
    and all cross-references read.
  snapshot_sha256: 468bacf7d371eed3684b45fd3a6450dc01b90732e2f14d6481ad8f873e0c3840
- evidence_id: source-4
  kind: database
  reference: source:interpro:IPR006101-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR006101/
  accessed_at: '2026-12-13T04:39:29.709673Z'
  support: context_only
  summary: Complete native InterPro family response, hierarchy, PRINTS match, narrative,
    references and cross-references read.
  snapshot_sha256: 63f63e24bc5aa3f5c779b8a9363f940a467f5ca521d19c4d25324fa1a59b71b0
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/aem.50.6.1383-1387.1985
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Faem.50.6.1383-1387.1985&format=json&resultType=core&pageSize=2
  accessed_at: '2026-12-13T04:39:30.029570Z'
  support: supports
  summary: Complete native citation metadata, abstract, author, identifiers, indexing
    and full-text links read. Original Methods, tables and page pixels not yet assessed.
  snapshot_sha256: f2445271dce86dba5ad0e5e98e4a888b947a3fff4cdec8df5e3fe8afcdf0a6da
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1126/science.1191175
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1126%2Fscience.1191175&format=json&resultType=core&pageSize=2
  accessed_at: '2026-12-13T04:41:42.566547Z'
  support: supports
  summary: Complete native citation metadata, abstract, author list, identifiers,
    indexing, grants, full-text links and linked comment metadata read. Experimental
    Methods, supporting information and original figure pixels remain unassessed.
    Author manuscript NIHMS297325 is indexed; isOpenAccess=N does not establish redistribution
    licensing.
  snapshot_sha256: 957462f5afdafe79fb59d1360959159d269906ab1c536c80f8b930a0ae5e60fe
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:PMC3110694-html
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3110694/
  accessed_at: '2026-12-13T04:44:23.686316Z'
  support: supports
  summary: Native author-manuscript citation, complete abstract and main article text,
    all main figure captions, Table 1 text, acknowledgment, footnotes, bibliography
    metadata and supplement links read. Original figure pixels, crystallographic coordinates,
    raw data and supplementary Methods not yet inspected. No JavaScript executed.
  snapshot_sha256: a1061aca44f304c1d564469faeee65f26dfac01d3be66d94bb2cb011c9c08a8f
- evidence_id: source-8
  kind: database
  reference: source:ncbifam:NF007538-html
  locator: https://www.ncbi.nlm.nih.gov/Structure/cdd/NF007538
  accessed_at: '2026-12-13T04:51:11.073028Z'
  support: context_only
  summary: Native family identity, description, source, PSSM identifier, alignment
    count, threshold and dates read. The default ten displayed alignment rows were
    inspected as page content; no independent full sixty-sequence alignment or taxonomic-coverage
    audit was performed.
  snapshot_sha256: 0d5b14cd19fa958cc8b1ac6d55b9384830524795521facb40fc8ece509caa68e
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI144582-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:144582
  accessed_at: '2026-12-13T04:45:17.919376Z'
  support: context_only
  summary: Complete native OLS term response read, including active status, label,
    definition where supplied, formulas, charge, available stereochemical structure,
    synonyms and cross-references. Linked biomedical publications were not independently
    reviewed.
  snapshot_sha256: f2faec68788e2b420cc56cd5815d60cb6b5e86169800a0d07095174f1dbe614d
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI17224-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17224
  accessed_at: '2026-12-13T04:45:18.386305Z'
  support: context_only
  summary: Complete native OLS term response read, including active status, label,
    definition where supplied, formulas, charge, available stereochemical structure,
    synonyms and cross-references. Linked biomedical publications were not independently
    reviewed.
  snapshot_sha256: ec1e94e22e6f6eb38a21fd09eedaf2b443453f6deef96c684ec8a2361043b536
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI58720-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:58720
  accessed_at: '2026-12-13T04:45:18.832150Z'
  support: context_only
  summary: Complete native OLS term response read, including active status, label,
    definition where supplied, formulas, charge, available stereochemical structure,
    synonyms and cross-references. Linked biomedical publications were not independently
    reviewed.
  snapshot_sha256: 9e6139cc84d0df860f4f0175ea30c1f0c0540ebc1f609da253327ec139152e3c
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI15748-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15748
  accessed_at: '2026-12-13T04:45:19.245750Z'
  support: context_only
  summary: Complete native OLS term response read, including active status, label,
    definition where supplied, formulas, charge, available stereochemical structure,
    synonyms and cross-references. Linked biomedical publications were not independently
    reviewed.
  snapshot_sha256: f30d98f82ab3b4de1bd9ea381761b1406b0b1ef539091e8699752dbad0c0dd42
- evidence_id: source-13
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T04:46:04.960763Z'
  support: context_only
  summary: Native water identity, definition, H2O formula, zero formal charge and
    full InChI read. Water is the chemically inferred input for MUG hydrolysis, not
    independently measured consumption in the UidA fluorescent aglycone assay. The
    original provider retrieval timestamp remains unknown.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular enzyme production and aglycone wording
  outcome: supported
  summary: The definition uses corresponding aglycones to include the phenolic fluorescent
    product. Native GO:0004566 supports the hydrolysis function without becoming an
    equivalent organism-level xref. The phenotype identifier, parent and PROPOSED
    disposition remain unchanged.
  target_ids:
  - traitmech:000151
  evidence_ids:
  - source-3
  - source-7
  - source-5
- assessment_id: protein-function
  area: graph
  topic: Representative purified enzyme and molecular function
  outcome: supported
  summary: Edge 0 uses direct primary full-length E. coli enzyme purification and
    MUG activity. The current K-12 protein example is independently supported by the
    Jefferson abstract and native UniProt. Exact Wallace construct and complete historical
    allele identity remain unverified; a representative experiment does not establish
    every family member substrate range.
  target_ids:
  - traitmech:000151
  evidence_ids:
  - source-7
  - source-6
  - source-1
  - source-2
- assessment_id: inputs
  area: graph
  topic: MUG stereochemistry and water input
  outcome: supported
  summary: Edges 1–2 distinguish primary MUG substrate conversion from net hydrolytic
    water consumption. CHEBI:144582 preserves beta-D stereochemistry and the -1 reference
    charge. Exact reagent lot, buffer, concentration and dominant protonation state
    are not inferred from the unverified supplement.
  target_ids:
  - traitmech:000151
  evidence_ids:
  - source-7
  - source-9
  - source-13
  - source-3
- assessment_id: outputs
  area: graph
  topic: Direct fluorescent aglycone and complementary sugar
  outcome: supported
  summary: Edges 3–4 distinguish measured 4-MU fluorescence at excitation 365 nm/emission
    450 nm from complementary D-glucuronate production. Reference formulas balance
    atoms and charge with water, without an observed product ratio or initial anomer
    claim. Broad CHEBI:15748 avoids forcing a ring form; CHEBI:58720 was assessed
    as the pyranuronate comparison. Neutral CHEBI:17224 is a reference identity, not
    a claim about dominant assay speciation.
  target_ids:
  - traitmech:000151
  evidence_ids:
  - source-7
  - source-9
  - source-10
  - source-12
  - source-11
  - source-13
  - source-3
- assessment_id: family-reference
  area: grounding
  topic: Specific family and versioned K-12 reference
  outcome: supported
  summary: Native NF007538 / PRK10150 and the P05804 cross-reference support the beta-glucuronidase
    family grounding. IPR006101 is broader GH2. Current reviewed P05804 entry 192/sequence
    2 is 603 residues, taxon 83333 and proteome UP000000625. Database-linked later
    sequence corrections preclude presuming historical sequence identity. No independent
    full alignment or bacteria-exclusive family distribution is asserted.
  target_ids:
  - traitmech:000151
  evidence_ids:
  - source-8
  - source-4
  - source-2
  - source-1
- assessment_id: diagnostic
  area: evidence
  topic: Diagnostic phenotype and specificity limits
  outcome: supported
  summary: Edge 5 and the E. coli example use the Moberg MUG/LST workflow in more
    than 1400 food/dairy samples, assessed through its abstract. The reported 1.4%
    false positives were attributed to glucuronidase-producing staphylococci. Absence
    of false negatives in this sample set does not establish universal E. coli activity
    or species-specific identification. The cohort is not assigned the K-12 reference
    protein or a growth phenotype.
  target_ids:
  - traitmech:000151
  evidence_ids:
  - source-5
  - source-1
- assessment_id: mechanism-limits
  area: completeness
  topic: Structural interpretation and untested physiology
  outcome: supported
  summary: Main-text E413/E504 interpretation, inhibitor-bound structures and loop
    comparisons remain separate from ordinary-turnover intermediates and universal
    family properties. Bovine and mouse experiments do not supply a human treatment
    effect or native microbial carbon budget. SN-38G conversion was reported in an
    uninspected supplement and is not used as the graph reaction. Native nutrition,
    location and carbon-supported growth remain unestablished.
  target_ids:
  - traitmech:000151
  evidence_ids:
  - source-7
  - source-6
  - source-2
- assessment_id: provenance
  area: provenance
  topic: Original sources, corrected descriptor and guarded curation
  outcome: supported
  summary: Thirteen source objects and thirteen evidence excerpts verify locally.
    Failed Jefferson and supplement requests were correctly recognized as challenges
    rather than usable full text. The Wallace HTML request descriptor was corrected
    append-only before verification, preserving original bytes and retrieval time.
    Guarded writer/history, maintained products, live protein audit and full source-commit
    QC passed. Library publication remains pending; no paid calls, new CBORG availability
    test, independent sign-off or status promotion.
  target_ids:
  - traitmech:000151
  evidence_ids:
  - source-7
  - source-1
  - source-2
findings: []
actions: []
links:
- research/beta_glucuronidase_activity-causal-sources-2026-12-13.json
- research/beta_glucuronidase_activity-causal-research-2026-12-13.md
- history/records/beta_glucuronidase_activity/2026-12-13T045925Z-codex-83789d.yaml
limitations:
- Author self-review without independent or human scientific sign-off. No paid research
  or status promotion.
- Wallace2010 native author-manuscript abstract, complete main text, main figure captions,
  Table 1, acknowledgments, footnotes and bibliography metadata were read. Original
  figure pixels, coordinates, raw data and supplementary Methods were not inspected.
  The linked supplement returned a download challenge rather than a PDF; its exact
  construct, buffer, concentrations and figure S1 remain unverified.
- The main text directly describes purified full-length E. coli beta-glucuronidase
  and MUG-to-4-MU fluorescence at excitation 365 nm/emission 450 nm. D-glucuronate
  and water are complementary net-reaction interpretation, not independently quantified
  products or isotope-traced inputs. No measured product ratio, initial sugar anomer,
  ring population or dominant assay protonation state is asserted.
- Native CHEBI:144582 preserves the beta-D MUG stereochemistry and -1 reference charge;
  CHEBI:17224 denotes neutral 4-methylumbelliferone. CHEBI:15748 leaves D-glucuronate
  ring form and anomer unspecified. CHEBI:58720 is the more specific, anomer-unspecified
  pyranuronate used by the native UniProt reaction, assessed as comparison rather
  than forced onto the fluorescence result.
- Current P05804 is reviewed entry 192, sequence version 2, 603 residues, protein
  evidence level 1, uidA/gurA/gusA, b1617/JW1609, taxon 83333 and proteome UP000000625.
  Native metadata links later sequence corrections at residue 279 and residues 420–425.
  Those correction papers were not independently acquired. Current sequence and length
  do not authenticate a complete historical allele, physical sample or exact Wallace
  construct.
- NCBIfam NF007538 / PRK10150 identifies beta-glucuronidase and is linked by P05804.
  IPR006101 is the broader GH2 family. The native family header and ten default displayed
  alignment rows were inspected as page content, without an independent sixty-sequence
  alignment or taxonomic-coverage audit. No bacteria-exclusive distribution or uniform
  substrate specificity is claimed.
- Jefferson1986 and Moberg1985 were assessed through complete native citation metadata
  and abstracts, without their original Methods, tables or page pixels. Jefferson
  primary HTML and the maintained LBNL fallback saved browser challenges; the successful
  fallback process did not acquire usable article text. No challenge script was executed,
  and no global absence of legal access routes is claimed.
- Moberg diagnostic results concern more than 1400 food/dairy samples in the reported
  MUG/LST workflow, including 1.4% false positives attributed to glucuronidase-producing
  staphylococci. No false negatives in that sample set does not establish universal
  E. coli positivity or species-specific identification. No cohort protein sequence
  or MUG-supported growth is inferred.
- E413/E504 structural interpretations, inhibitor complexes and bacterial-loop comparisons
  do not establish an observed ordinary-turnover intermediate or universal bacterial-family
  property. Bovine controls and mouse toxicity outcomes are separate from microbial
  enzyme activity and do not establish a human treatment effect. The main-text GDL
  uncertainty and dosing-route inconsistencies were not encoded. Native glucuronide
  nutrition, cellular location and carbon-supported growth remain unestablished.
- Thirteen original source objects and local library records verify; thirteen evidence
  occurrences match case-sensitively after documented normalization. The Wallace HTML
  request descriptor was corrected by appending an immutable record with empty GET
  parameters; the original source bytes and retrieval time are unchanged. Library
  publication remains pending, not shared. Empty catalog lists and failed gets do
  not establish remote absence.
- Previously recorded CBORG tavily, valency and context7 budget failures were reread
  without new calls or a new service-availability claim. Web and native public sources
  were used within the documented bounded search.
tags:
- microbiology
- beta-glucuronidase
- uida
- mug-hydrolysis
```
