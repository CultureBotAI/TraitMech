# Substrate-level phosphorylation: direct transfer and strain boundaries

- Review: 20261212T043822Z-slp-transfer-and-strain-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T00:08:39Z
- Finished UTC: 2026-12-12T04:38:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate two balanced ATP-forming transfers and their protein identities, correct SF370/HSC5 attribution, and retain direct-product, construct, in vivo flux and pathway-context limits.

## Scope And Provenance

One graph with eleven nodes and twelve edges, two checked protein references, three added evidence entries, one corrected canonical example, two corrected activity mappings, two relocated pinned pathway contexts, an OPEN discussion, both histories and affected products.

Selection: Existing microbial energy-metabolism record with eighteen verified source objects, including seven checked same-session reuses. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9f74eeaa4671d75119639c8584ab8d09b9545ed4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000804 | data/traits/metabolism/substrate_level_phosphorylation.yaml | maintained | Substrate-level phosphorylation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000804 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000804 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1000804 | All declared public review inputs match their exact committed blobs. |
| derived-products | passed | True | METPO:1000804 | Rendered scientific fields, relocated pathway context and search entry equal the record; unrelated page changes are corpus timestamps only. |
| source-canary | passed | True | METPO:1000804 | Seventeen selected excerpt occurrences match the inspected source representations after Unicode/whitespace normalization, within 25 quoted words per paper. Bock publisher text is distinguished from native full text. Focused graph, predicate, snippet and protein-coverage checks pass. |
| native-identities | passed | True | METPO:1000804 | Native family, function, chemical and reference identities were checked separately from experimental interpretation. Both reference transfers balance atoms and charge; pinned pathway contexts retain their organism and component boundaries. |
| focused-uniprot | passed | True | METPO:1000804 | The current P0A6A3 and P37306 reference-accession audit passed with zero findings. |

## Scientific And Domain Assessments

### ATP-forming direct transfers

graph: supported. Targets: METPO:1000804.

Bock supports an acetate-kinase ATP-forming extract assay; Kim supports ATP formation by purified tagged YbcF. Acetyl phosphate plus ADP yields acetate plus ATP; carbamoyl phosphate plus ADP yields carbamate plus ATP. Selected reference forms balance atoms and charge without imposing assay protonation or magnesium binding.

### Protein and molecular-function identities

grounding: supported. Targets: METPO:1000804.

GO kinase identifiers name molecular functions. InterPro:IPR003964 names the carbamate-kinase family and native P37306 membership is confirmed. Its arginine annotation does not override the primary allantoin context. The broader acetate/propionate kinase family is insufficient for an exact acetate-specific protein node, which remains reviewed label-only.

### Direct product, assay direction and cellular interpretation

graph: supported. Targets: METPO:1000804.

Kim measures endpoint ATP with purified protein; carbamate is the assigned direct coproduct rather than a separately quantified product. Its subsequent spontaneous conversion explains the broader net GO reaction. Bock extract measurements and Schutze genetic ATP pools are separate experiments; ATP pools do not establish synthesis flux or purified AckA turnover.

### HSC5 experiment and SF370 reference

provenance: supported. Targets: METPO:1000804.

Publisher Methods and Table 1 identify HSC5 as the experimental Streptococcus background, whereas the Q99YT9 reference is SF370. SF370 locus nomenclature does not authenticate an HSC5 construct. The mistaken pairing is retracted and the associated canonical example replaced with independently supported K12 YbcF evidence.

### Reference proteins and pathway examples

graph: supported. Targets: METPO:1000804.

Current AckA and YbcF references remain separate from exact historical sequences and tagged constructs. YbcF ATP biochemistry does not establish a requirement for allantoin degradation; glycerol/DMSO cultures are not a purely fermentative demonstration. The two pinned pathway links supply component chemistry in Thermotoga and Halobacterium, without equating those organisms or pathways to the experimental stocks.

### Representative mechanism and remaining scope

graph: supported. Targets: METPO:1000804.

The graph supplies two supported direct-transfer examples, with every edge carrying source evidence. It does not assert all SLP routes, a fixed ATP yield, universal anaerobic dependence, complete organism pathways or whole-cell flux. Exact construct and additional-route questions remain explicitly OPEN.

### Source integrity and exact-source validation

provenance: supported. Targets: METPO:1000804.

All eighteen selected objects, immutable local library records and pending publication receipts were verified. Seventeen excerpt occurrences were checked against their actual representations. Native full text, native abstract, publisher-rendered text and same-session reuse remain distinct. Guarded curation, both histories, maintained regeneration, focused accession audit and exact-source QC cover this change. Successful Drive sharing and independent scientific sign-off are not claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:P0A6A3-json; https://rest.uniprot.org/uniprotkb/P0A6A3.json | context_only | Reviewed 400-residue E. coli K12 AckA reference, entry 145/sequence 1, ackA/b2296/JW2293 and UP000000625. Native genome and function citations explicitly include MG1655. This supports a source-compatible current reference alongside the separately assessed MG1655 genetic experiments, without a complete historical construct alignment. The database reaction is written in the acetate-phosphorylating direction; it does not itself demonstrate forward ATP synthesis. Native sequence-conflict annotations at positions 221 and 240 concern an older reference and remain unresolved here. The broad acetate/propionate kinase family cannot establish exact substrate specificity. Other primary papers listed by UniProt are discovery context, not newly assessed full-text evidence. |
| source-2 | source:uniprot:Q99YT9-json; https://rest.uniprot.org/uniprotkb/Q99YT9.json | context_only | Current unreviewed 316-residue SF370/ATCC700294 ArcC reference, entry148/sequence1, SPy1541 and UP000000750. The entry cites the SF370 genome and gives automated catalytic annotations; it does not link the Cusumano HSC5 deletion experiment or establish a matching historical construct. Primary publisher Methods/Table1 separately identify HSC5, with SF370 used for locus nomenclature. Native full text remains unavailable after retained access failures. Preserve this reference check as evidence for correcting the existing strain conflation, not as a demonstrated purified ArcC assay or ATP-forming activity of this exact sequence. |
| source-3 | doi:10.1128/jb.177.8.2002-2007.1995; https://pmc.ncbi.nlm.nih.gov/articles/PMC176842/ | supports | Native PMC bibliographic article page with complete author abstract and references, without native full-text body. |
| source-4 | source:asm:jb-177-2002-1995-web-pdf-extraction; https://journals.asm.org/doi/pdf/10.1128/jb.177.8.2002-2007.1995 | supports | Local preservation JSON containing unmodified web-tool line extractions from the primary publisher PDF. Main text and figure captions were read; no native PDF bytes or figure pixels were acquired. Text with damaged micro symbols or superscripts is excluded from quantitative claims. Not a model-authored literature summary. |
| source-5 | doi:10.4014/jmb.2210.10037; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9843812/fullTextXML | supports | Complete native main-text sections, seven figure captions and three table texts read. Figure pixels, supplement and raw data were not acquired or inspected; cited earlier studies were not newly verified. |
| source-6 | source:uniprot:P37306-json; https://rest.uniprot.org/uniprotkb/P37306.json | context_only | Reviewed 297-residue E. coli K12 AllK/YbcF reference, entry 163/sequence 2, b0521/JW0510 and UP000000625. The native entry explicitly links Kim PMID36384810 and its MG1655 background. The purified primary construct carries an N-terminal six-His tag; no complete historical construct alignment is asserted. Native annotation separates direct carbamate/ATP chemistry from the net reaction including spontaneous hydrolysis. Its direct-reaction evidence is curator inference ECO:0000305; ATP-forming primary assays and formal chemistry are assessed separately. An automated arginine-process annotation does not override the paper’s explicit allantoin-pathway scope. The older C-terminal sequence conflict at positions 279–297 remains unresolved. The database’s temperature optimum wording reflects only the tested 28-versus-37-degree comparison and is not adopted as a global enzyme optimum. Other cited papers are not newly verified. |
| source-7 | source:ols:GO0008804-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008804 | context_only | Active carbamate-kinase molecular function. The native definition is the net reaction including carbamate hydrolysis and is written in the ATP-consuming direction. Kim and the separately checked UniProt direct reaction support the selected ATP-forming transfer to carbamate. This identifier does not identify a protein family, require an arginine pathway or independently establish the direction and measured products of an assay. |
| source-8 | source:ols:CHEBI58228-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58228 | context_only | Active molecular ion with checked formula and charge for a formal direct ATP-forming transfer. The selected canonical protonation state does not identify the complete magnesium-bound assay species. The assigned carbamate coproduct is not a separately measured product in Kim; spontaneous hydrolysis remains outside this direct kinase reaction. |
| source-9 | source:ols:CHEBI13941-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A13941 | context_only | Active molecular ion with checked formula and charge for a formal direct ATP-forming transfer. The selected canonical protonation state does not identify the complete magnesium-bound assay species. The assigned carbamate coproduct is not a separately measured product in Kim; spontaneous hydrolysis remains outside this direct kinase reaction. |
| source-10 | source:interpro:IPR003964-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003964/ | context_only | Native carbamate-kinase family identity, with current P37306 membership independently confirmed in its UniProt cross-references. This supports a taxon-agnostic carbamate-kinase family node, with the ATP-forming direction and allantoin-associated example restricted by Kim primary evidence. The entry description emphasizes arginine degradation and summarizes a net reaction; neither its arginine-process annotation nor its downstream product wording overrides the selected primary allantoin context and direct carbamate product. No family-wide reaction direction, complete pathway, exact historical construct sequence or separate verification of the cited structural literature is asserted. |
| source-11 | source:asm:iai-00916-13-web-methods; https://journals.asm.org/doi/10.1128/iai.00916-13 | supports | Partial publisher HTML rendered by the web tool: Methods, Table 1, Table 2, initial growth Results and Figure 2 caption. Selected only to correct experimental strain and assay attribution. Native full-text downloads failed; no native full article, figure pixels, supplements or host-interaction claims are authenticated here. |
| source-12 | source:ols:GO0008776-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776 | context_only | Active acetate-kinase molecular function, distinct from an AckA protein identity. Its canonical definition is written in the ATP-consuming direction; experimental evidence must establish the selected ATP-forming direction. No catalytic activity or ATP flux follows solely from this term. |
| source-13 | source:ols:CHEBI22191-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A22191 | context_only | Active acetyl phosphate(2-) reference chemical, formula C2H3O5P and charge -2. Supports formal atom/charge balance; does not establish exact intracellular protonation, metal binding, concentration or ATP turnover. |
| source-14 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616 | context_only | Active ATP(4-) reference chemical, formula C10H12N5O13P3 and charge -4. Supports formal atom/charge balance; does not establish exact intracellular protonation, metal binding, concentration or ATP turnover. |
| source-15 | source:ols:CHEBI456216-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216 | context_only | Active ADP(3-) reference chemical, formula C10H12N5O10P2 and charge -3. Supports formal atom/charge balance; does not establish exact intracellular protonation, metal binding, concentration or ATP turnover. |
| source-16 | source:ols:CHEBI30089-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089 | context_only | Active acetate reference chemical, formula C2H3O2 and charge -1. Supports formal atom/charge balance; does not establish exact intracellular protonation, metal binding, concentration or ATP turnover. |
| source-17 | source:interpro:IPR004372-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004372/ | context_only | The native family includes acetate and propionate kinases and is broader than an acetate-specific functional protein node. It cannot alone establish AckA specificity or an exact organism/experimental construct. Retain this as a boundary check; no exact protein-family equivalence is imposed. |
| source-18 | doi:10.3389/fmicb.2020.00233; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML | supports | Selected SLP reuse of a previously assessed complete primary XML: MG1655 genetic perturbations, culture products, ATP pools and reported complementation. Current rereading covers pertinent Methods/Results, Tables1–3 and Discussion; no purified AckA assay, ATP flux or exact current construct equality is established. Figure pixels, supplementary rescue table and raw data remain unassessed. |

## Limits And Additional Notes

- Archaeal crude-extract ATP formation, E. coli gene-deletion ATP pools and purified tagged YbcF ATP formation are distinct experiments. They do not establish one common strain, exact historical constructs or a complete cellular energy balance.
- The Bock source comprises a native author abstract and a separate publisher-rendered PDF text extraction. Native PDF bytes and figure pixels were unavailable. Whole-cell products and ATP measurements remain separate from the coupled extract assay.
- Schutze is a checked same-session source reuse with targeted rereading. Its genetic ATP-pool observations are not a measurement of purified AckA turnover or cellular ATP flux; supplementary rescue data and figure pixels are not newly assessed.
- Kim used N-terminally His-tagged YbcF and a 60-minute endpoint ATP assay. Reported kinetic estimates are not newly verified initial rates or a global temperature optimum. Crude lysates have substantial background.
- Carbamate is the assigned direct coproduct, not a separately quantified assay output. Downstream spontaneous hydrolysis explains the net GO definition but is excluded from the direct kinase transfer. Canonical charged forms do not establish exact assay metal binding or protonation.
- The YbcF study uses an allantoin context. Its glycerol/DMSO-containing anaerobic cultures do not show that YbcF is required for degradation or growth, and do not establish universal anaerobic dependence of SLP.
- Current P0A6A3 and P37306 reference identities are source-compatible examples, not complete tagged-construct alignments. Older native sequence-conflict annotations remain unresolved.
- The corrected Cusumano strain interpretation uses bounded publisher-rendered Methods and Table 1 plus the native Q99YT9 reference. No complete native article, host result or purified HSC5 kinase activity is newly authenticated.
- InterPro:IPR003964 identifies the carbamate-kinase family and includes the current YbcF reference. Its arginine annotation does not assign an arginine pathway to the primary allantoin example. The broader acetate/propionate kinase family is not used as an exact acetate-kinase protein identity.
- Pinned PathwayMech routes provide component chemistry in their stated organisms. The links do not imply identity to experimental stocks, complete pathways or transport into the linked organisms.
- Eighteen selected objects have verified local records and pending publication receipts. Failed remote retrieval does not prove remote absence, and successful Drive sharing is not claimed.
- The OPEN discussion retains exact construct, in vivo ATP-flux and additional-route gaps. Preserved older definition, evidence and canonical examples are not newly authenticated complete mechanisms. Author self-review is not independent scientific sign-off.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T043822Z-slp-transfer-and-strain-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Substrate-level phosphorylation: direct transfer and strain boundaries'
started_at: '2026-12-12T00:08:39Z'
finished_at: '2026-12-12T04:38:22Z'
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
summary: Separate two balanced ATP-forming transfers and their protein identities,
  correct SF370/HSC5 attribution, and retain direct-product, construct, in vivo flux
  and pathway-context limits.
source:
  git_revision: 9f74eeaa4671d75119639c8584ab8d09b9545ed4
  state: git_commit
  inputs:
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
    sha256: cee3642e1c660d08502fc4024f21538358f3df080f0f17387c463b3327b33076
    role: context
  - path: app/dashboard/priority.json
    sha256: 96d6ce88326ab10441ed90887138fda072426a65241ba738d75853cf9d92894a
    role: context
  - path: app/discussions/data.js
    sha256: ff22d926b16afd1cf2fdbe9e769658606e90e56f09faa32be01d9d2ff433808b
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: e7fd45db3720209fac56f63f3e67a52c35b976bd50f1557e2016b2b748d82401
    role: context
  - path: data/traits/metabolism/substrate_level_phosphorylation.yaml
    sha256: 3ba64e465c5a79b319f75ae81eefd9116c9da48ce705da3fa364f3bf9310cd27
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
  - path: history/records/substrate_level_phosphorylation/2026-12-12T040603Z-codex-a4fddf.yaml
    sha256: 6c65c755f2237d2c115497072a620ab2e25cb2a81a6f26d7512b9550af7d1cf6
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 7de34448db6aec5c2412fec0818a9a2bbf631dcffedef1a56f309baf8a918ac0
    role: context
  - path: pages/data/traits.json
    sha256: e249da8a2e712eff07066ba85d766e46861503be0f32095228b1521e012f964b
    role: context
  - path: pages/traits/metabolism/substrate_level_phosphorylation.html
    sha256: 9970771f27a48e9a9a4529b3b4e6657f7aa56e19c2029448cd9323121d8faf41
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3667037e57f17074562860f39596bf47e1146084e173d4b5433a5bd7134b44db
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: cd6f3c235ea5fb1360084be7bb647ce58a297ce3045e6fde5f6ba838add26a11
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 03fba5091bcea9b5ee2d6bb349dfa2f9bdffd374916ab8378cb209be4ae04a98
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 2d2d3ce34b1587949e2af628a761318258ad4200fc30cc9120793da9708465a9
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 9bc9b511c5ac8097a119ca03d4c4196c313427528b6f4c16530c56120aebac95
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 615c7907d28b0d4e65200ea6218fc73e00d1b05ca87b275af46e3f91699eeda2
    role: context
  - path: research/slp-causal-research-2026-12-12.md
    sha256: 15e3b8414b300e1c54073c052cc9ecea2abf24d88b2f87c59b6454a153e7912d
    role: context
  - path: research/slp-causal-sources-2026-12-12.json
    sha256: 945d56cdccd795e4d4adbba5f5eae9571578ca16cb8fd75c6d90c042eafe0df1
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_pathway_context_links.py
    sha256: 4e9ba44d2306f5d0f86b39fb8f59fc6be5cd200767854dd2987a32b39252fc24
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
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
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/check_pathway_links.py
    sha256: 208abc567fe7036a181eea579ae0e4c686949af2c7f11f09547111791cf5ad4a
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
- target_id: METPO:1000804
  path: data/traits/metabolism/substrate_level_phosphorylation.yaml
  label: Substrate-level phosphorylation
  kind: maintained
  ownership_note: The authorized change belongs to this maintained TraitRecord and
    its guarded writer, curation event, repository history and derived products. The
    associated activity mappings and pinned pathway-context manifest were explicitly
    corrected in the same validated source commit.
scope:
  description: One graph with eleven nodes and twelve edges, two checked protein references,
    three added evidence entries, one corrected canonical example, two corrected activity
    mappings, two relocated pinned pathway contexts, an OPEN discussion, both histories
    and affected products.
  selection: Existing microbial energy-metabolism record with eighteen verified source
    objects, including seven checked same-session reuses. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000804
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition, hierarchy, mapping status, two older evidence entries, first
      two canonical examples and earlier history
    reason: Preserved context rather than newly authenticated complete mechanisms.
  - target: Exact historical constructs, whole-cell ATP flux, unassessed figure pixels
      and supplementary or raw data
    reason: Explicit evidence boundaries remain in the graph, source manifest and
      OPEN discussion.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just audit-uniprot --merge-existing --accession P0A6A3 --accession P37306
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000804
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - METPO:1000804
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public review inputs match their exact committed blobs.
  target_ids:
  - METPO:1000804
  command: uv run --offline python .temp/causal-20261210/inspect_slp_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields, relocated pathway context and search entry
    equal the record; unrelated page changes are corpus timestamps only.
  target_ids:
  - METPO:1000804
  command: uv run --offline python .temp/causal-20261210/verify_slp_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Seventeen selected excerpt occurrences match the inspected source representations
    after Unicode/whitespace normalization, within 25 quoted words per paper. Bock
    publisher text is distinguished from native full text. Focused graph, predicate,
    snippet and protein-coverage checks pass.
  target_ids:
  - METPO:1000804
  command: uv run --offline python .temp/causal-20261210/check_slp_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Native family, function, chemical and reference identities were checked
    separately from experimental interpretation. Both reference transfers balance
    atoms and charge; pinned pathway contexts retain their organism and component
    boundaries.
  target_ids:
  - METPO:1000804
  command: uv run --offline python .temp/causal-20261210/check_slp_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The current P0A6A3 and P37306 reference-accession audit passed with zero
    findings.
  target_ids:
  - METPO:1000804
  command: uv run --offline python .temp/causal-20261210/run_slp_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:P0A6A3-json
  locator: https://rest.uniprot.org/uniprotkb/P0A6A3.json
  accessed_at: '2026-12-12T02:31:57.920480Z'
  support: context_only
  summary: Reviewed 400-residue E. coli K12 AckA reference, entry 145/sequence 1,
    ackA/b2296/JW2293 and UP000000625. Native genome and function citations explicitly
    include MG1655. This supports a source-compatible current reference alongside
    the separately assessed MG1655 genetic experiments, without a complete historical
    construct alignment. The database reaction is written in the acetate-phosphorylating
    direction; it does not itself demonstrate forward ATP synthesis. Native sequence-conflict
    annotations at positions 221 and 240 concern an older reference and remain unresolved
    here. The broad acetate/propionate kinase family cannot establish exact substrate
    specificity. Other primary papers listed by UniProt are discovery context, not
    newly assessed full-text evidence.
  snapshot_sha256: e8c283701de652cc42c4d4c9ece638ccab84b6566ac36086b2469b024531efe5
- evidence_id: source-2
  kind: database
  reference: source:uniprot:Q99YT9-json
  locator: https://rest.uniprot.org/uniprotkb/Q99YT9.json
  accessed_at: '2026-12-12T01:55:12.827256Z'
  support: context_only
  summary: Current unreviewed 316-residue SF370/ATCC700294 ArcC reference, entry148/sequence1,
    SPy1541 and UP000000750. The entry cites the SF370 genome and gives automated
    catalytic annotations; it does not link the Cusumano HSC5 deletion experiment
    or establish a matching historical construct. Primary publisher Methods/Table1
    separately identify HSC5, with SF370 used for locus nomenclature. Native full
    text remains unavailable after retained access failures. Preserve this reference
    check as evidence for correcting the existing strain conflation, not as a demonstrated
    purified ArcC assay or ATP-forming activity of this exact sequence.
  snapshot_sha256: c058d30353edcfa0c4852f1fca3dc159a9487d13f1c766a9475c483c32961c1f
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/jb.177.8.2002-2007.1995
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC176842/
  accessed_at: '2026-12-12T02:47:58.509820Z'
  support: supports
  summary: Native PMC bibliographic article page with complete author abstract and
    references, without native full-text body.
  snapshot_sha256: d2281af6e2e1aebc7331303a358d5e3ac16dca795ce125429eaf0daf2f286ae2
- evidence_id: source-4
  kind: primary_source
  reference: source:asm:jb-177-2002-1995-web-pdf-extraction
  locator: https://journals.asm.org/doi/pdf/10.1128/jb.177.8.2002-2007.1995
  accessed_at: '2026-12-12T02:47:58.509820Z'
  support: supports
  summary: Local preservation JSON containing unmodified web-tool line extractions
    from the primary publisher PDF. Main text and figure captions were read; no native
    PDF bytes or figure pixels were acquired. Text with damaged micro symbols or superscripts
    is excluded from quantitative claims. Not a model-authored literature summary.
  snapshot_sha256: 54c844f65bb5624eec684143802a7d88df3c34aa05460125cf52a8e86a9c06f5
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.4014/jmb.2210.10037
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9843812/fullTextXML
  accessed_at: '2026-12-12T03:15:33.446785Z'
  support: supports
  summary: Complete native main-text sections, seven figure captions and three table
    texts read. Figure pixels, supplement and raw data were not acquired or inspected;
    cited earlier studies were not newly verified.
  snapshot_sha256: cba5edd372681424c8d07a74240169c3ebd714670ff106702d148909314525da
- evidence_id: source-6
  kind: database
  reference: source:uniprot:P37306-json
  locator: https://rest.uniprot.org/uniprotkb/P37306.json
  accessed_at: '2026-12-12T03:28:29.403953Z'
  support: context_only
  summary: Reviewed 297-residue E. coli K12 AllK/YbcF reference, entry 163/sequence
    2, b0521/JW0510 and UP000000625. The native entry explicitly links Kim PMID36384810
    and its MG1655 background. The purified primary construct carries an N-terminal
    six-His tag; no complete historical construct alignment is asserted. Native annotation
    separates direct carbamate/ATP chemistry from the net reaction including spontaneous
    hydrolysis. Its direct-reaction evidence is curator inference ECO:0000305; ATP-forming
    primary assays and formal chemistry are assessed separately. An automated arginine-process
    annotation does not override the paper’s explicit allantoin-pathway scope. The
    older C-terminal sequence conflict at positions 279–297 remains unresolved. The
    database’s temperature optimum wording reflects only the tested 28-versus-37-degree
    comparison and is not adopted as a global enzyme optimum. Other cited papers are
    not newly verified.
  snapshot_sha256: 527e4603d6980e31b7104b7dda97bebd271e4a218acba464989426c31e1cae7e
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0008804-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008804
  accessed_at: '2026-12-12T03:40:14.093403Z'
  support: context_only
  summary: Active carbamate-kinase molecular function. The native definition is the
    net reaction including carbamate hydrolysis and is written in the ATP-consuming
    direction. Kim and the separately checked UniProt direct reaction support the
    selected ATP-forming transfer to carbamate. This identifier does not identify
    a protein family, require an arginine pathway or independently establish the direction
    and measured products of an assay.
  snapshot_sha256: e8620ded7194cc1f71e6baa0c239c56e5e9f03c84deabd66f6601dc2827d3c12
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI58228-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58228
  accessed_at: '2026-12-12T03:42:30.296716Z'
  support: context_only
  summary: Active molecular ion with checked formula and charge for a formal direct
    ATP-forming transfer. The selected canonical protonation state does not identify
    the complete magnesium-bound assay species. The assigned carbamate coproduct is
    not a separately measured product in Kim; spontaneous hydrolysis remains outside
    this direct kinase reaction.
  snapshot_sha256: 18aa2f5de39987926c7ae1df49e8371eb41a693556d65683e6a7608bae7bb4e7
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI13941-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A13941
  accessed_at: '2026-12-12T03:42:30.297917Z'
  support: context_only
  summary: Active molecular ion with checked formula and charge for a formal direct
    ATP-forming transfer. The selected canonical protonation state does not identify
    the complete magnesium-bound assay species. The assigned carbamate coproduct is
    not a separately measured product in Kim; spontaneous hydrolysis remains outside
    this direct kinase reaction.
  snapshot_sha256: 3c8d1f4f9eb50b3bcb3ff8569d1fba24513a4e8263757a8dc2f1883741c6108a
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR003964-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003964/
  accessed_at: '2026-12-12T03:45:19.964760Z'
  support: context_only
  summary: Native carbamate-kinase family identity, with current P37306 membership
    independently confirmed in its UniProt cross-references. This supports a taxon-agnostic
    carbamate-kinase family node, with the ATP-forming direction and allantoin-associated
    example restricted by Kim primary evidence. The entry description emphasizes arginine
    degradation and summarizes a net reaction; neither its arginine-process annotation
    nor its downstream product wording overrides the selected primary allantoin context
    and direct carbamate product. No family-wide reaction direction, complete pathway,
    exact historical construct sequence or separate verification of the cited structural
    literature is asserted.
  snapshot_sha256: 94566e1a39708d2add7058f671492183162520f5e45d11f1edacbeb1847a5c4a
- evidence_id: source-11
  kind: primary_source
  reference: source:asm:iai-00916-13-web-methods
  locator: https://journals.asm.org/doi/10.1128/iai.00916-13
  accessed_at: '2026-12-12T03:19:25.086045Z'
  support: supports
  summary: 'Partial publisher HTML rendered by the web tool: Methods, Table 1, Table
    2, initial growth Results and Figure 2 caption. Selected only to correct experimental
    strain and assay attribution. Native full-text downloads failed; no native full
    article, figure pixels, supplements or host-interaction claims are authenticated
    here.'
  snapshot_sha256: d858aa294a19915c9c609681b9252dc1020a3faafc2c6ed3e7e4f4d6225f33df
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0008776-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776
  accessed_at: '2026-12-12T03:54:45.454815Z'
  support: context_only
  summary: Active acetate-kinase molecular function, distinct from an AckA protein
    identity. Its canonical definition is written in the ATP-consuming direction;
    experimental evidence must establish the selected ATP-forming direction. No catalytic
    activity or ATP flux follows solely from this term.
  snapshot_sha256: 5b76d72ed893ecbf97a79f2f4ba3f01381fab380d81827bfc34582e423af2e79
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI22191-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A22191
  accessed_at: '2026-12-12T03:54:45.454815Z'
  support: context_only
  summary: Active acetyl phosphate(2-) reference chemical, formula C2H3O5P and charge
    -2. Supports formal atom/charge balance; does not establish exact intracellular
    protonation, metal binding, concentration or ATP turnover.
  snapshot_sha256: 5721c531ea36977f69f5a409d59b6dec1a08a26e1aafa0816532916b31f5b75b
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616
  accessed_at: '2026-12-12T03:54:45.454815Z'
  support: context_only
  summary: Active ATP(4-) reference chemical, formula C10H12N5O13P3 and charge -4.
    Supports formal atom/charge balance; does not establish exact intracellular protonation,
    metal binding, concentration or ATP turnover.
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI456216-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216
  accessed_at: '2026-12-12T03:54:45.454815Z'
  support: context_only
  summary: Active ADP(3-) reference chemical, formula C10H12N5O10P2 and charge -3.
    Supports formal atom/charge balance; does not establish exact intracellular protonation,
    metal binding, concentration or ATP turnover.
  snapshot_sha256: 2391d12ceb17b2475ef7b12e6f8b1a0d7a00f1dbee575866383c9240cd27c694
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI30089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089
  accessed_at: '2026-12-12T03:54:45.454815Z'
  support: context_only
  summary: Active acetate reference chemical, formula C2H3O2 and charge -1. Supports
    formal atom/charge balance; does not establish exact intracellular protonation,
    metal binding, concentration or ATP turnover.
  snapshot_sha256: c746bb01aa92fe3e7dec17634cd63447c02d30c64dcbee8968d1b0fd225cc37a
- evidence_id: source-17
  kind: database
  reference: source:interpro:IPR004372-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004372/
  accessed_at: '2026-12-12T03:54:45.454815Z'
  support: context_only
  summary: The native family includes acetate and propionate kinases and is broader
    than an acetate-specific functional protein node. It cannot alone establish AckA
    specificity or an exact organism/experimental construct. Retain this as a boundary
    check; no exact protein-family equivalence is imposed.
  snapshot_sha256: 07aac36a8dde34a0bd2fbad3c469917d09071c023886eba99387bef162441591
- evidence_id: source-18
  kind: primary_source
  reference: doi:10.3389/fmicb.2020.00233
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML
  accessed_at: '2026-12-12T03:54:45.454815Z'
  support: supports
  summary: 'Selected SLP reuse of a previously assessed complete primary XML: MG1655
    genetic perturbations, culture products, ATP pools and reported complementation.
    Current rereading covers pertinent Methods/Results, Tables1–3 and Discussion;
    no purified AckA assay, ATP flux or exact current construct equality is established.
    Figure pixels, supplementary rescue table and raw data remain unassessed.'
  snapshot_sha256: c3e4ee9d44393214db5b1beeea15e2c5c91205a04ab7ee59f25b86d72564d954
assessments:
- assessment_id: balanced-transfers
  area: graph
  topic: ATP-forming direct transfers
  outcome: supported
  summary: Bock supports an acetate-kinase ATP-forming extract assay; Kim supports
    ATP formation by purified tagged YbcF. Acetyl phosphate plus ADP yields acetate
    plus ATP; carbamoyl phosphate plus ADP yields carbamate plus ATP. Selected reference
    forms balance atoms and charge without imposing assay protonation or magnesium
    binding.
  target_ids:
  - METPO:1000804
  evidence_ids:
  - source-4
  - source-5
  - source-12
  - source-13
  - source-8
  - source-9
- assessment_id: protein-function
  area: grounding
  topic: Protein and molecular-function identities
  outcome: supported
  summary: GO kinase identifiers name molecular functions. InterPro:IPR003964 names
    the carbamate-kinase family and native P37306 membership is confirmed. Its arginine
    annotation does not override the primary allantoin context. The broader acetate/propionate
    kinase family is insufficient for an exact acetate-specific protein node, which
    remains reviewed label-only.
  target_ids:
  - METPO:1000804
  evidence_ids:
  - source-5
  - source-7
  - source-10
  - source-17
  - source-6
- assessment_id: assay-boundaries
  area: graph
  topic: Direct product, assay direction and cellular interpretation
  outcome: supported
  summary: Kim measures endpoint ATP with purified protein; carbamate is the assigned
    direct coproduct rather than a separately quantified product. Its subsequent spontaneous
    conversion explains the broader net GO reaction. Bock extract measurements and
    Schutze genetic ATP pools are separate experiments; ATP pools do not establish
    synthesis flux or purified AckA turnover.
  target_ids:
  - METPO:1000804
  evidence_ids:
  - source-5
  - source-4
  - source-18
  - source-7
- assessment_id: strain-correction
  area: provenance
  topic: HSC5 experiment and SF370 reference
  outcome: supported
  summary: Publisher Methods and Table 1 identify HSC5 as the experimental Streptococcus
    background, whereas the Q99YT9 reference is SF370. SF370 locus nomenclature does
    not authenticate an HSC5 construct. The mistaken pairing is retracted and the
    associated canonical example replaced with independently supported K12 YbcF evidence.
  target_ids:
  - METPO:1000804
  evidence_ids:
  - source-11
  - source-2
  - source-5
  - source-6
- assessment_id: construct-context
  area: graph
  topic: Reference proteins and pathway examples
  outcome: supported
  summary: Current AckA and YbcF references remain separate from exact historical
    sequences and tagged constructs. YbcF ATP biochemistry does not establish a requirement
    for allantoin degradation; glycerol/DMSO cultures are not a purely fermentative
    demonstration. The two pinned pathway links supply component chemistry in Thermotoga
    and Halobacterium, without equating those organisms or pathways to the experimental
    stocks.
  target_ids:
  - METPO:1000804
  evidence_ids:
  - source-18
  - source-5
  - source-1
  - source-6
- assessment_id: bounded-completeness
  area: graph
  topic: Representative mechanism and remaining scope
  outcome: supported
  summary: The graph supplies two supported direct-transfer examples, with every edge
    carrying source evidence. It does not assert all SLP routes, a fixed ATP yield,
    universal anaerobic dependence, complete organism pathways or whole-cell flux.
    Exact construct and additional-route questions remain explicitly OPEN.
  target_ids:
  - METPO:1000804
  evidence_ids:
  - source-4
  - source-18
  - source-5
- assessment_id: provenance-products
  area: provenance
  topic: Source integrity and exact-source validation
  outcome: supported
  summary: All eighteen selected objects, immutable local library records and pending
    publication receipts were verified. Seventeen excerpt occurrences were checked
    against their actual representations. Native full text, native abstract, publisher-rendered
    text and same-session reuse remain distinct. Guarded curation, both histories,
    maintained regeneration, focused accession audit and exact-source QC cover this
    change. Successful Drive sharing and independent scientific sign-off are not claimed.
  target_ids:
  - METPO:1000804
  evidence_ids:
  - source-3
  - source-18
  - source-5
  - source-11
  - source-4
findings: []
actions: []
links:
- research/slp-causal-research-2026-12-12.md
- research/slp-causal-sources-2026-12-12.json
- history/records/substrate_level_phosphorylation/2026-12-12T040603Z-codex-a4fddf.yaml
limitations:
- Archaeal crude-extract ATP formation, E. coli gene-deletion ATP pools and purified
  tagged YbcF ATP formation are distinct experiments. They do not establish one common
  strain, exact historical constructs or a complete cellular energy balance.
- The Bock source comprises a native author abstract and a separate publisher-rendered
  PDF text extraction. Native PDF bytes and figure pixels were unavailable. Whole-cell
  products and ATP measurements remain separate from the coupled extract assay.
- Schutze is a checked same-session source reuse with targeted rereading. Its genetic
  ATP-pool observations are not a measurement of purified AckA turnover or cellular
  ATP flux; supplementary rescue data and figure pixels are not newly assessed.
- Kim used N-terminally His-tagged YbcF and a 60-minute endpoint ATP assay. Reported
  kinetic estimates are not newly verified initial rates or a global temperature optimum.
  Crude lysates have substantial background.
- Carbamate is the assigned direct coproduct, not a separately quantified assay output.
  Downstream spontaneous hydrolysis explains the net GO definition but is excluded
  from the direct kinase transfer. Canonical charged forms do not establish exact
  assay metal binding or protonation.
- The YbcF study uses an allantoin context. Its glycerol/DMSO-containing anaerobic
  cultures do not show that YbcF is required for degradation or growth, and do not
  establish universal anaerobic dependence of SLP.
- Current P0A6A3 and P37306 reference identities are source-compatible examples, not
  complete tagged-construct alignments. Older native sequence-conflict annotations
  remain unresolved.
- The corrected Cusumano strain interpretation uses bounded publisher-rendered Methods
  and Table 1 plus the native Q99YT9 reference. No complete native article, host result
  or purified HSC5 kinase activity is newly authenticated.
- InterPro:IPR003964 identifies the carbamate-kinase family and includes the current
  YbcF reference. Its arginine annotation does not assign an arginine pathway to the
  primary allantoin example. The broader acetate/propionate kinase family is not used
  as an exact acetate-kinase protein identity.
- Pinned PathwayMech routes provide component chemistry in their stated organisms.
  The links do not imply identity to experimental stocks, complete pathways or transport
  into the linked organisms.
- Eighteen selected objects have verified local records and pending publication receipts.
  Failed remote retrieval does not prove remote absence, and successful Drive sharing
  is not claimed.
- The OPEN discussion retains exact construct, in vivo ATP-flux and additional-route
  gaps. Preserved older definition, evidence and canonical examples are not newly
  authenticated complete mechanisms. Author self-review is not independent scientific
  sign-off.
tags:
- microbiology
- energy-metabolism
- substrate-level-phosphorylation
- primary-evidence
```
