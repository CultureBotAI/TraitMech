# Propionate fermentation: transfer chemistry and culture evidence

- Review: 20261212T040057Z-propionate-reaction-and-culture-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T23:08:38Z
- Finished UTC: 2026-12-12T04:00:57Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate the 12S component, complete transcarboxylase and balanced transfer activities from modern culture products, retaining sequence, assay and incomplete-cycle limits.

## Scope And Provenance

One graph with 15 nodes and 16 edges, one checked protein example, qualified primary evidence and canonical note, one corrected activity-mapping row, an OPEN discussion, both histories and affected products.

Selection: Existing microbial fermentation record with 19 verified originals, including checked same-session chemical reuse. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f972566cf1a5b398cc82f05f03cf7b05143f0645.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000029 | data/traits/metabolism/propionic_acid_fermentation.yaml | maintained | propionic acid fermentation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000029 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000029 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000029 | All declared public review inputs match their exact committed blobs. |
| derived-products | passed | True | traitmech:000029 | Rendered scientific fields and the search entry equal the record; other page changes are corpus timestamps only. |
| source-canary | passed | True | traitmech:000029 | 23 selected excerpt occurrences match original primary text after Unicode/whitespace normalization, within 25 quoted words per paper. The private graph, predicate, snippet and protein-coverage checks pass. |
| native-identities | passed | True | traitmech:000029 | Selected family, activity, complex where applicable, chemical and current reference identities were checked independently of primary experimental interpretation. |
| focused-uniprot | passed | True | traitmech:000029 | The current reference-accession audit passed with zero findings. |

## Scientific And Domain Assessments

### 12S component and complete transcarboxylase

graph: supported. Targets: traitmech:000029.

Thornton reconstitution distinguishes the isolated 12S partial transfer from overall activity with 5S and biotinylated 1.3S. Hall structure supports the component reference, not a complete standalone enzyme or whole-cell flux.

### Transcarboxylation and propionate-producing CoA transfer

graph: supported. Targets: traitmech:000029.

Wood supports methylmalonyl-CoA/pyruvate transfer to propionyl-CoA/oxaloacetate. Allen supports CoA transfer from propionyl-CoA to succinate, retaining CoA on succinyl-CoA. Both reference reactions conserve atoms and charge without direct ATP formation or free CoA release.

### Independent modern culture-product observations

graph: supported. Targets: traitmech:000029.

Dank and Loivamaa support bounded anaerobic lactate consumption and propionate/acetate accumulation. Oxygen-supported acid consumption, transcript associations and calculated energy balances remain distinct from measured intracellular flux or ATP synthesis.

### Sequence history and chemical identities

grounding: supported. Targets: traitmech:000029.

Q8GBW6 is a current 524-residue Hall-linked reference. The older 604-residue report and accession wording remain unresolved. General methylmalonyl-CoA grounding does not imply both-isomer activity or silently map historical a/b forms to R/S; Thornton independently reports S activity.

### Coupled detection and partial-cycle boundaries

graph: supported. Targets: traitmech:000029.

NADH detection, ATP-consuming initiation and ATP-dependent analytical steps are separate from target chemistry. Allen reconstitution ends at malate and lacks cycle-closing steps; unequal preparation purity and contamination qualify omission interpretations. No complete fermentative energy balance or native genetic necessity is inferred.

### Representative mechanism and remaining scope

graph: supported. Targets: traitmech:000029.

The graph provides a supported representative reaction and separate culture context while preserving explicit unresolved upstream, downstream, energetic and sequence boundaries. Prior resolved discussions and older organism context are not newly validated complete pathways.

### Source integrity and exact-source validation

provenance: supported. Targets: traitmech:000029.

All 19 originals, immutable library metadata and pending publication receipts were verified. Earlier source reading and selected excerpt checks remain distinct. Both histories, maintained regeneration, focused accession checks and exact-source QC cover the change. Drive sharing and independent scientific sign-off are not claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1093/emboj/cdg244; https://pmc.ncbi.nlm.nih.gov/articles/PMC156002/ | supports | All 76 extracted native main-body blocks were read, including full Methods, Results/Discussion, TableI with footnotes and captions1-7. Figure pixels, raw diffraction files, deposited coordinates, complete primary sequences and cited older studies remain unassessed. Copyright is present without a checked open license; the original stays private. |
| source-2 | source:pmc:PMC276977-page-scans; https://pmc.ncbi.nlm.nih.gov/articles/PMC276977/ | supports | Complete primary paper visually assessed from17 original PMC page scans, printed171–187, with Figures1–4 and Tables1–6. Historical P.shermanii52W preparations support reversible succinate/propionate CoA transfer and a coupled partial cycle; unequal purity and cross-contamination qualify omission assays. NADH detection, ATP-consuming initiation and proposed physiological energy conservation remain distinct. No full stock/sequence mapping, fixed yield or complete measured ATP balance is established. This ZIP preserves18 unchanged original HTML/PNG responses and their source manifest; it is a local preservation package, not a publisher PDF. Copyright1964ASM; no verified open license. |
| source-3 | doi:10.1111/1462-2920.15532; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8360058/fullTextXML | supports | All81 main XML blocks, Table1 and Figures1–5 captions assessed. DSM20271 HPLC culture data support lactate consumption and propionate/acetate accumulation under anaerobic conditions, with later organic-acid consumption under oxygen supply. Complex medium, replicate groups, duration and uncertainty discrepancies, inferredCO2, theoreticalATP and proteomic-vs-functional evidence remain explicit. Figure pixels, supplements, raw data and exact historical-stock equivalence are unassessed. |
| source-4 | doi:10.1128/msystems.00615-24; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11494915/fullTextXML | supports | All167 native main reading blocks and Figures1–8 captions assessed. DSM20271 HPLC culture observations support anaerobic lactate consumption and propionate/acetate accumulation, with distinct controlled-oxygen behavior. Sampling times and ancillary experiments remain separate. Omics, adapted pathway diagrams and theoretical energetic statements are not treated as purified enzyme or flux evidence. Figure pixels, supplements, raw data and full sequence alignments are unassessed. |
| source-5 | source:uniprot:Q8GBW6-json; https://rest.uniprot.org/uniprotkb/Q8GBW6.json | context_only | Reviewed Q8GBW6 entry99/sequence4 is the 524-residue 12S subunit reference of P.freudenreichii subsp.shermanii, taxon1752, with no current gene symbol or proteome cross-reference. Hall2003 is explicitly linked to native 1ON3/1ON9 structures; an older sequence/function citation identifies St33. Current AJ535715/CAD59919.1 differs in accession prefix from the Hall main-text PS535715 notation, and historical sequence differences are acknowledged by that study. No complete deposited-polymer or construct alignment is claimed. The protein is a catalytic hexameric core component, distinct from the complete 12S/5S/biotinylated1.3S complex and its two-substrate reaction. Database broad carboxylase annotations do not supply physiological ATP hydrolysis, sodium pumping, free-CoA release, cadmium requirement or culture flux evidence. |
| source-6 | source:pmc:PMC206582-page-scans; https://pmc.ncbi.nlm.nih.gov/articles/PMC206582/ | supports | Complete primary paper visually read from eight original PMC pages5301–5308, including Tables1–2 and Figures1–6. Dark Figure4 micrographs preclude independent morphology measurement. Native and recombinant12S preparations support partial transfer to biotinylated1.3S; complete activity additionally requires5S and is followed by coupled NADH detection. L04196 reports604residues, while the current/Hall reference has524; exact sequence and stock alignment remain unresolved. No culture flux, genetic necessity or ATP output is measured. This ZIP preserves nine unchanged HTML/PNG responses and their manifest; it is a local preservation package, not a publisher PDF. Copyright1993ASM; open license unverified. |
| source-7 | source:pmc:PMC221573-page-scans; https://pmc.ncbi.nlm.nih.gov/articles/PMC221573/ | supports | Complete selected Wood and Stjernholm1961 paper read from fifteen original PMC scans289–303, including Figures1–3, Tables1–5 and equations. Excludes preceding RNA text on289 and following isomerase text on303. P.shermanii52W enzyme preparations support reversible carboxyl transfer and near-equivalent substrate/product changes. Coupled NADH/ATP analytical steps are separate from the target reaction; preparation purity, stereochemistry and cellular flux remain bounded. No ATP production or exact current protein/stock mapping is established. ZIP preserves sixteen unchanged HTML/PNG responses and a manifest; it is a local preservation bundle, not a publisher PDF. Open license unverified. |
| source-8 | source:ols:GO0047154-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047154 | context_only | Active molecular function, separate from the 12S component, complete enzyme and organism-specific protein reference. The term does not establish assay direction, substrate stereospecificity, historical construct identity or complete culture flux. Wood (1961) transfer chemistry and Thornton (1993) complete-complex reconstitution supply independent experimental support; isolated 12S performs only its partial transfer to the biotin carrier. |
| source-9 | source:ols:GO0043821-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043821 | context_only | Active molecular function, separate from the 12S component, complete enzyme and organism-specific protein reference. The term does not establish assay direction, substrate stereospecificity, historical construct identity or complete culture flux. Allen (1964) supports the selected propionate-producing CoA-transfer direction. CoA remains on succinyl-CoA; no free CoA or ATP is a direct product. |
| source-10 | source:ols:CHEBI57327-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57327 | context_only | Active (S)-methylmalonyl-CoA(5-) reference, formula C25H35N7O19P3S and charge -5. Chemical identity establishes formal balance, not exact assay protonation, intracellular speciation, enzyme specificity or measured pathway flux. The stereospecific S term is a boundary check. Thornton reports S activity, but historical a/b and natural/unnatural descriptions are not automatically assigned to modern R/S terms. This candidate is not the general graph node. |
| source-11 | source:ols:CHEBI59916-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A59916 | context_only | Active methylmalonyl-CoA(5-) reference, formula C25H35N7O19P3S and charge -5. Chemical identity establishes formal balance, not exact assay protonation, intracellular speciation, enzyme specificity or measured pathway flux. The general methylmalonyl identity is selected for the graph without asserting that both stereoisomers react. The independent Thornton S-substrate observation remains explicit in scope notes. |
| source-12 | source:ols:CHEBI57392-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57392 | context_only | Active propionyl-CoA(4-) reference, formula C24H36N7O17P3S and charge -4. Chemical identity establishes formal balance, not exact assay protonation, intracellular speciation, enzyme specificity or measured pathway flux. This CoA thioester is a transcarboxylation product and CoA-transfer substrate, distinct from free propionate. |
| source-13 | source:ols:CHEBI57292-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57292 | context_only | Active succinyl-CoA(5-) reference, formula C25H35N7O19P3S and charge -5. Chemical identity establishes formal balance, not exact assay protonation, intracellular speciation, enzyme specificity or measured pathway flux. This CoA thioester is a product of the represented forward CoA-transfer reaction, distinct from succinate and free CoA. |
| source-14 | source:ols:CHEBI17272-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17272 | context_only | Active propionate reference, formula C3H5O2 and charge -1. Chemical identity establishes formal balance, not exact assay protonation, intracellular speciation, enzyme specificity or measured pathway flux.  |
| source-15 | source:ols:CHEBI15361-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15361 | context_only | Active native pyruvate identity, definition, formula and reference charge reread for the propionate reactions or culture substrates/products. This does not determine exact assay protonation, intracellular speciation, transport or pathway flux. |
| source-16 | source:ols:CHEBI16452-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16452 | context_only | Active native oxaloacetate(2-) identity, definition, formula and reference charge reread for the propionate reactions or culture substrates/products. This does not determine exact assay protonation, intracellular speciation, transport or pathway flux. |
| source-17 | source:ols:CHEBI16651-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16651 | context_only | Active native (S)-lactate identity, definition, formula and reference charge reread for the propionate reactions or culture substrates/products. This does not determine exact assay protonation, intracellular speciation, transport or pathway flux. |
| source-18 | source:ols:CHEBI30031-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30031 | context_only | Active native succinate(2-) identity, definition, formula and reference charge reread for the propionate reactions or culture substrates/products. This does not determine exact assay protonation, intracellular speciation, transport or pathway flux. |
| source-19 | source:ols:CHEBI30089-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089 | context_only | Active native acetate identity, definition, formula and reference charge reread for the propionate reactions or culture substrates/products. This does not determine exact assay protonation, intracellular speciation, transport or pathway flux. |

## Limits And Additional Notes

- Wood (1961) and Allen (1964) historical 52W enzyme preparations, Thornton (1993) native/recombinant subunit experiments, Hall (2003) recombinant structure and modern DSM 20271 cultures are separate experimental objects. Exact stocks and full construct identities are not silently equated.
- The 12S component supports a partial carboxyl transfer. Complete transfer to pyruvate requires 5S and biotinylated 1.3S; GO:0047154 belongs on the molecular function rather than the protein component.
- Current Q8GBW6 is a reviewed 524-residue Hall-linked component reference. The older L04196 report describes 604 residues, and Hall PS535715 wording differs from current AJ535715 metadata. No full construct/deposited-polymer alignment resolves these differences.
- Both reference reactions conserve atoms and charge. CoA remains on succinyl-CoA in the propionate-producing CoA transfer. Free CO2, free CoA and ATP production are not direct outputs of the represented transcarboxylation.
- Historical preparations retain contamination and unequal-purity limitations. Coupled NADH detection, ATP-consuming initiation and ATP-dependent analytical reactions are separate from the target transfer chemistry. Complete cellular ATP yield is not measured.
- Allen partial reconstitution ends at malate and does not close the fermentative cycle. Wood substrate/product assays and Thornton subunit reconstitution strengthen local chemistry, not complete pathway flux or native genetic necessity.
- The general methylmalonyl-CoA grounding does not assert both-isomer activity. Historical a/b and natural/unnatural labels are not automatically mapped to R/S; Thornton independently reports S activity in its partial-reaction assay.
- Modern extracellular acid measurements support bounded anaerobic lactate-fed culture behavior. Oxygen-dependent acid consumption, transcript associations and theoretical energy calculations are not substituted for direct intracellular flux or ATP measurements.
- All original Thornton and Wood scan pages were visually read. Thornton Figure 4 micrographs are dark and cannot support independent morphology measurements. The preceding and following articles sharing Wood first/last scans are explicitly excluded.
- Nineteen selected source objects have verified local records and pending publication receipts. No successful Drive sharing or remote-catalog absence is claimed.
- The open discussion retains complete cycle, energy, alternative-route and strain-alignment gaps. Author self-review is not independent scientific sign-off.
- The preserved older evidence[1] DOI:10.3389/fmicb.2021.703525 entry lacks a snippet, matching the unchanged existing audit baseline. New evidence and all graph edges have checked snippets; the retained record-level gap is not described as resolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T040057Z-propionate-reaction-and-culture-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Propionate fermentation: transfer chemistry and culture evidence'
started_at: '2026-12-11T23:08:38Z'
finished_at: '2026-12-12T04:00:57Z'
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
summary: Separate the 12S component, complete transcarboxylase and balanced transfer
  activities from modern culture products, retaining sequence, assay and incomplete-cycle
  limits.
source:
  git_revision: f972566cf1a5b398cc82f05f03cf7b05143f0645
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
    sha256: b1120bb125c86d6de791704da06d3b6ffa6daec2197407c52f5bdb530e2f8b5b
    role: context
  - path: app/discussions/data.js
    sha256: 2406c315653b894b85a89a0d2f66322aefc116296a6bf210c0ecd84ee31ecbf8
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/propionic_acid_fermentation.yaml
    sha256: dbebbf6a714516fde8cdc4cc49550b76be987f8d0d40d9e020d641b3dd8dc9ac
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/propionic_acid_fermentation/2026-12-12T033000Z-codex-d734cd.yaml
    sha256: 898731d6a0575a0bea25ce020e249904edb3f7db871ba9bb8387dd64e91895c1
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 1e53eb737a47e3d0c10829a0fdf4625600adfd195d2f5f56924964decf289b2f
    role: context
  - path: pages/data/traits.json
    sha256: 2fd95a832bc8d5fee797d88d8cece347161bfc45657c41a68dbbd8151343547a
    role: context
  - path: pages/traits/metabolism/propionic_acid_fermentation.html
    sha256: 35ada90e667b76201502780a59b5a2c79acb8962dc787ed700ae6cc225fecc51
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a0d4c07c6f410678467f388b7b889fccf22be96f307be5aabadec0a6124458fd
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: dc89c13a5bb269d3505eaf8277cf7ed32c5ba6b753c21890165710f43e85a8df
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 1f345f6406e7b467fe4a26f91900d2b81e2a7098b015f9c1eff5d45d3e9b8a5a
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 5b4aea3da73e91aea347f1906516628ac7538b9c82bef636e5ee510c579d98ba
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: ce4b4672767f4c87ba6c686ed86a37616a0ececfea8bed3c718f96a43abbecf5
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7c1f8a273cea2aff692b363a53a606c771447d15526ee546de4310ca2553da07
    role: context
  - path: research/propionate-causal-research-2026-12-12.md
    sha256: 93a5d8228df6dd3c9104fbf438e5ce0aca821735a1e692ae7b7aded1b2972d47
    role: context
  - path: research/propionate-causal-sources-2026-12-12.json
    sha256: 2135b599f0732f9a18002a65a89c621153c6e834b0c342cd0766c740ace74159
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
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
- target_id: traitmech:000029
  path: data/traits/metabolism/propionic_acid_fermentation.yaml
  label: propionic acid fermentation
  kind: maintained
  ownership_note: Scoped maintained trait curation through the guarded writer, both
    history layers and regenerated products. Any associated mapping correction requires
    independent native activity-identity verification; no schema or ontology ownership
    is asserted.
scope:
  description: One graph with 15 nodes and 16 edges, one checked protein example,
    qualified primary evidence and canonical note, one corrected activity-mapping
    row, an OPEN discussion, both histories and affected products.
  selection: Existing microbial fermentation record with 19 verified originals, including
    checked same-session chemical reuse. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000029
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition, hierarchy, mapping status, older evidence, historical resolved
      discussions and earlier history
    reason: Preserved context rather than newly authenticated complete mechanisms.
  - target: Complete cellular energy balance, pathway exclusivity, additional taxa
      and unassessed raw/supplementary evidence
    reason: Source-specific limits and OPEN discussions remain explicit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just audit-uniprot --merge-existing --accession Q8GBW6
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000029
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000029
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public review inputs match their exact committed blobs.
  target_ids:
  - traitmech:000029
  command: uv run --offline python .temp/causal-20261210/inspect_propionate_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and the search entry equal the record; other
    page changes are corpus timestamps only.
  target_ids:
  - traitmech:000029
  command: uv run --offline python .temp/causal-20261210/verify_propionate_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: 23 selected excerpt occurrences match original primary text after Unicode/whitespace
    normalization, within 25 quoted words per paper. The private graph, predicate,
    snippet and protein-coverage checks pass.
  target_ids:
  - traitmech:000029
  command: uv run --offline python .temp/causal-20261210/check_propionate_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Selected family, activity, complex where applicable, chemical and current
    reference identities were checked independently of primary experimental interpretation.
  target_ids:
  - traitmech:000029
  command: uv run --offline python .temp/causal-20261210/check_propionate_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The current reference-accession audit passed with zero findings.
  target_ids:
  - traitmech:000029
  command: uv run --offline python .temp/causal-20261210/run_propionate_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1093/emboj/cdg244
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC156002/
  accessed_at: '2026-12-11T23:09:56.700769Z'
  support: supports
  summary: All 76 extracted native main-body blocks were read, including full Methods,
    Results/Discussion, TableI with footnotes and captions1-7. Figure pixels, raw
    diffraction files, deposited coordinates, complete primary sequences and cited
    older studies remain unassessed. Copyright is present without a checked open license;
    the original stays private.
  snapshot_sha256: c3e6c8568e138789684beb1df96b4f91c78700972a5e3a6a9bd51bf85c416be4
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:PMC276977-page-scans
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC276977/
  accessed_at: '2026-12-12T00:51:04.085046Z'
  support: supports
  summary: Complete primary paper visually assessed from17 original PMC page scans,
    printed171–187, with Figures1–4 and Tables1–6. Historical P.shermanii52W preparations
    support reversible succinate/propionate CoA transfer and a coupled partial cycle;
    unequal purity and cross-contamination qualify omission assays. NADH detection,
    ATP-consuming initiation and proposed physiological energy conservation remain
    distinct. No full stock/sequence mapping, fixed yield or complete measured ATP
    balance is established. This ZIP preserves18 unchanged original HTML/PNG responses
    and their source manifest; it is a local preservation package, not a publisher
    PDF. Copyright1964ASM; no verified open license.
  snapshot_sha256: 0f2504d56794fe2eff29bb8a301d467058817b35967f57ed23ea9f1523cdf790
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1111/1462-2920.15532
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8360058/fullTextXML
  accessed_at: '2026-12-12T00:53:02.413268Z'
  support: supports
  summary: All81 main XML blocks, Table1 and Figures1–5 captions assessed. DSM20271
    HPLC culture data support lactate consumption and propionate/acetate accumulation
    under anaerobic conditions, with later organic-acid consumption under oxygen supply.
    Complex medium, replicate groups, duration and uncertainty discrepancies, inferredCO2,
    theoreticalATP and proteomic-vs-functional evidence remain explicit. Figure pixels,
    supplements, raw data and exact historical-stock equivalence are unassessed.
  snapshot_sha256: a69ef6faa3a9d6253a07dc3a5b0c8e114d2fffaeedfef0e72fd12b8dd8bbe65a
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/msystems.00615-24
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11494915/fullTextXML
  accessed_at: '2026-12-12T00:53:02.908808Z'
  support: supports
  summary: All167 native main reading blocks and Figures1–8 captions assessed. DSM20271
    HPLC culture observations support anaerobic lactate consumption and propionate/acetate
    accumulation, with distinct controlled-oxygen behavior. Sampling times and ancillary
    experiments remain separate. Omics, adapted pathway diagrams and theoretical energetic
    statements are not treated as purified enzyme or flux evidence. Figure pixels,
    supplements, raw data and full sequence alignments are unassessed.
  snapshot_sha256: 10546a59b8d9701f947bac265849faafe38d8e7307a361970bf2ee902f91840d
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Q8GBW6-json
  locator: https://rest.uniprot.org/uniprotkb/Q8GBW6.json
  accessed_at: '2026-12-12T00:30:26.180737Z'
  support: context_only
  summary: Reviewed Q8GBW6 entry99/sequence4 is the 524-residue 12S subunit reference
    of P.freudenreichii subsp.shermanii, taxon1752, with no current gene symbol or
    proteome cross-reference. Hall2003 is explicitly linked to native 1ON3/1ON9 structures;
    an older sequence/function citation identifies St33. Current AJ535715/CAD59919.1
    differs in accession prefix from the Hall main-text PS535715 notation, and historical
    sequence differences are acknowledged by that study. No complete deposited-polymer
    or construct alignment is claimed. The protein is a catalytic hexameric core component,
    distinct from the complete 12S/5S/biotinylated1.3S complex and its two-substrate
    reaction. Database broad carboxylase annotations do not supply physiological ATP
    hydrolysis, sodium pumping, free-CoA release, cadmium requirement or culture flux
    evidence.
  snapshot_sha256: 3112d01f3984cc59eddfadea817109813e1eb30df4ee0c3ace34d34686460aa2
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:PMC206582-page-scans
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC206582/
  accessed_at: '2026-12-12T02:00:30.267765Z'
  support: supports
  summary: Complete primary paper visually read from eight original PMC pages5301–5308,
    including Tables1–2 and Figures1–6. Dark Figure4 micrographs preclude independent
    morphology measurement. Native and recombinant12S preparations support partial
    transfer to biotinylated1.3S; complete activity additionally requires5S and is
    followed by coupled NADH detection. L04196 reports604residues, while the current/Hall
    reference has524; exact sequence and stock alignment remain unresolved. No culture
    flux, genetic necessity or ATP output is measured. This ZIP preserves nine unchanged
    HTML/PNG responses and their manifest; it is a local preservation package, not
    a publisher PDF. Copyright1993ASM; open license unverified.
  snapshot_sha256: 311ad4c1ae8011c801c4c8846660ad144c5cfeb1b4451ae6d22bd4aa3dfcdf3e
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:PMC221573-page-scans
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC221573/
  accessed_at: '2026-12-12T02:03:51.238761Z'
  support: supports
  summary: Complete selected Wood and Stjernholm1961 paper read from fifteen original
    PMC scans289–303, including Figures1–3, Tables1–5 and equations. Excludes preceding
    RNA text on289 and following isomerase text on303. P.shermanii52W enzyme preparations
    support reversible carboxyl transfer and near-equivalent substrate/product changes.
    Coupled NADH/ATP analytical steps are separate from the target reaction; preparation
    purity, stereochemistry and cellular flux remain bounded. No ATP production or
    exact current protein/stock mapping is established. ZIP preserves sixteen unchanged
    HTML/PNG responses and a manifest; it is a local preservation bundle, not a publisher
    PDF. Open license unverified.
  snapshot_sha256: 4f01c7e381bf6d4dd4b4291e40c5372cffa444a3d54d436df762a60f8b7c5b41
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0047154-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047154
  accessed_at: '2026-12-12T02:56:21.347340Z'
  support: context_only
  summary: Active molecular function, separate from the 12S component, complete enzyme
    and organism-specific protein reference. The term does not establish assay direction,
    substrate stereospecificity, historical construct identity or complete culture
    flux. Wood (1961) transfer chemistry and Thornton (1993) complete-complex reconstitution
    supply independent experimental support; isolated 12S performs only its partial
    transfer to the biotin carrier.
  snapshot_sha256: 97b71729b5692f29ab50ea0db6f44a29ea2b4c3af54acd7a8996ebded784ac8b
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0043821-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043821
  accessed_at: '2026-12-12T02:56:21.348249Z'
  support: context_only
  summary: Active molecular function, separate from the 12S component, complete enzyme
    and organism-specific protein reference. The term does not establish assay direction,
    substrate stereospecificity, historical construct identity or complete culture
    flux. Allen (1964) supports the selected propionate-producing CoA-transfer direction.
    CoA remains on succinyl-CoA; no free CoA or ATP is a direct product.
  snapshot_sha256: c06df5680abb68cbb62d8622dfad1f0032c79a44284cbabf2ce19bb91229777f
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI57327-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57327
  accessed_at: '2026-12-12T02:56:21.348569Z'
  support: context_only
  summary: Active (S)-methylmalonyl-CoA(5-) reference, formula C25H35N7O19P3S and
    charge -5. Chemical identity establishes formal balance, not exact assay protonation,
    intracellular speciation, enzyme specificity or measured pathway flux. The stereospecific
    S term is a boundary check. Thornton reports S activity, but historical a/b and
    natural/unnatural descriptions are not automatically assigned to modern R/S terms.
    This candidate is not the general graph node.
  snapshot_sha256: df0c7f0071d5f9c4cc7625ecf4b4e7fb5f7e325c77b0af8712a92e820c6a3198
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI59916-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A59916
  accessed_at: '2026-12-12T02:56:21.348873Z'
  support: context_only
  summary: Active methylmalonyl-CoA(5-) reference, formula C25H35N7O19P3S and charge
    -5. Chemical identity establishes formal balance, not exact assay protonation,
    intracellular speciation, enzyme specificity or measured pathway flux. The general
    methylmalonyl identity is selected for the graph without asserting that both stereoisomers
    react. The independent Thornton S-substrate observation remains explicit in scope
    notes.
  snapshot_sha256: 1d2b74be3ad001224ec39cb2e2956fc1fe111d3f1b3dae1a4bdd0afd4653fc8a
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI57392-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57392
  accessed_at: '2026-12-12T02:56:21.349335Z'
  support: context_only
  summary: Active propionyl-CoA(4-) reference, formula C24H36N7O17P3S and charge -4.
    Chemical identity establishes formal balance, not exact assay protonation, intracellular
    speciation, enzyme specificity or measured pathway flux. This CoA thioester is
    a transcarboxylation product and CoA-transfer substrate, distinct from free propionate.
  snapshot_sha256: 661e497a943ca60f1275ff9c9b37d7d8de26a40d049a81e05853f419a3159f46
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI57292-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57292
  accessed_at: '2026-12-12T02:56:21.350010Z'
  support: context_only
  summary: Active succinyl-CoA(5-) reference, formula C25H35N7O19P3S and charge -5.
    Chemical identity establishes formal balance, not exact assay protonation, intracellular
    speciation, enzyme specificity or measured pathway flux. This CoA thioester is
    a product of the represented forward CoA-transfer reaction, distinct from succinate
    and free CoA.
  snapshot_sha256: 19e8586651e118ab2a9713e6d8e1adeb560a063a465e96b3e322b1d5db937cc2
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI17272-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17272
  accessed_at: '2026-12-12T02:56:21.350466Z'
  support: context_only
  summary: 'Active propionate reference, formula C3H5O2 and charge -1. Chemical identity
    establishes formal balance, not exact assay protonation, intracellular speciation,
    enzyme specificity or measured pathway flux. '
  snapshot_sha256: 8c1277f89828a120f9b1e36cfc821653008e3810da07209996850eeafe22dc30
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI15361-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15361
  accessed_at: '2026-12-12T01:04:13.594956Z'
  support: context_only
  summary: Active native pyruvate identity, definition, formula and reference charge
    reread for the propionate reactions or culture substrates/products. This does
    not determine exact assay protonation, intracellular speciation, transport or
    pathway flux.
  snapshot_sha256: 5d0e53c801cd58a5d4fb40fc92a7ae1caa9c6fb083dc3d8903cce3c93e33b774
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI16452-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16452
  accessed_at: '2026-12-12T01:04:13.594956Z'
  support: context_only
  summary: Active native oxaloacetate(2-) identity, definition, formula and reference
    charge reread for the propionate reactions or culture substrates/products. This
    does not determine exact assay protonation, intracellular speciation, transport
    or pathway flux.
  snapshot_sha256: 3dc8516ada5c6b10e66d1fd8b8220cf53e9edc2219c134a6549c376d308146b7
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI16651-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16651
  accessed_at: '2026-12-12T01:04:13.594956Z'
  support: context_only
  summary: Active native (S)-lactate identity, definition, formula and reference charge
    reread for the propionate reactions or culture substrates/products. This does
    not determine exact assay protonation, intracellular speciation, transport or
    pathway flux.
  snapshot_sha256: dd8c8a5ee1e3be9ade047661f5333752d9270ca62a34364fb7029f71b5bc1f85
- evidence_id: source-18
  kind: database
  reference: source:ols:CHEBI30031-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30031
  accessed_at: '2026-12-12T01:04:13.594956Z'
  support: context_only
  summary: Active native succinate(2-) identity, definition, formula and reference
    charge reread for the propionate reactions or culture substrates/products. This
    does not determine exact assay protonation, intracellular speciation, transport
    or pathway flux.
  snapshot_sha256: 678f611ccae15fba06ccef837754c191856e5f2dbd6ff02f69b88cb33a679f01
- evidence_id: source-19
  kind: database
  reference: source:ols:CHEBI30089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089
  accessed_at: '2026-12-12T01:04:13.594956Z'
  support: context_only
  summary: Active native acetate identity, definition, formula and reference charge
    reread for the propionate reactions or culture substrates/products. This does
    not determine exact assay protonation, intracellular speciation, transport or
    pathway flux.
  snapshot_sha256: c746bb01aa92fe3e7dec17634cd63447c02d30c64dcbee8968d1b0fd225cc37a
assessments:
- assessment_id: component-complex
  area: graph
  topic: 12S component and complete transcarboxylase
  outcome: supported
  summary: Thornton reconstitution distinguishes the isolated 12S partial transfer
    from overall activity with 5S and biotinylated 1.3S. Hall structure supports the
    component reference, not a complete standalone enzyme or whole-cell flux.
  target_ids:
  - traitmech:000029
  evidence_ids:
  - source-6
  - source-1
  - source-5
- assessment_id: balanced-transfers
  area: graph
  topic: Transcarboxylation and propionate-producing CoA transfer
  outcome: supported
  summary: Wood supports methylmalonyl-CoA/pyruvate transfer to propionyl-CoA/oxaloacetate.
    Allen supports CoA transfer from propionyl-CoA to succinate, retaining CoA on
    succinyl-CoA. Both reference reactions conserve atoms and charge without direct
    ATP formation or free CoA release.
  target_ids:
  - traitmech:000029
  evidence_ids:
  - source-7
  - source-2
  - source-8
  - source-9
- assessment_id: culture-context
  area: graph
  topic: Independent modern culture-product observations
  outcome: supported
  summary: Dank and Loivamaa support bounded anaerobic lactate consumption and propionate/acetate
    accumulation. Oxygen-supported acid consumption, transcript associations and calculated
    energy balances remain distinct from measured intracellular flux or ATP synthesis.
  target_ids:
  - traitmech:000029
  evidence_ids:
  - source-3
  - source-4
- assessment_id: reference-stereochemistry
  area: grounding
  topic: Sequence history and chemical identities
  outcome: supported
  summary: Q8GBW6 is a current 524-residue Hall-linked reference. The older 604-residue
    report and accession wording remain unresolved. General methylmalonyl-CoA grounding
    does not imply both-isomer activity or silently map historical a/b forms to R/S;
    Thornton independently reports S activity.
  target_ids:
  - traitmech:000029
  evidence_ids:
  - source-1
  - source-6
  - source-5
  - source-11
  - source-10
- assessment_id: assay-completeness
  area: graph
  topic: Coupled detection and partial-cycle boundaries
  outcome: supported
  summary: NADH detection, ATP-consuming initiation and ATP-dependent analytical steps
    are separate from target chemistry. Allen reconstitution ends at malate and lacks
    cycle-closing steps; unequal preparation purity and contamination qualify omission
    interpretations. No complete fermentative energy balance or native genetic necessity
    is inferred.
  target_ids:
  - traitmech:000029
  evidence_ids:
  - source-2
  - source-7
  - source-6
- assessment_id: bounded-completeness
  area: graph
  topic: Representative mechanism and remaining scope
  outcome: supported
  summary: The graph provides a supported representative reaction and separate culture
    context while preserving explicit unresolved upstream, downstream, energetic and
    sequence boundaries. Prior resolved discussions and older organism context are
    not newly validated complete pathways.
  target_ids:
  - traitmech:000029
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-6
  - source-7
  - source-2
- assessment_id: provenance-products
  area: provenance
  topic: Source integrity and exact-source validation
  outcome: supported
  summary: All 19 originals, immutable library metadata and pending publication receipts
    were verified. Earlier source reading and selected excerpt checks remain distinct.
    Both histories, maintained regeneration, focused accession checks and exact-source
    QC cover the change. Drive sharing and independent scientific sign-off are not
    claimed.
  target_ids:
  - traitmech:000029
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-6
  - source-7
  - source-2
findings: []
actions: []
links:
- research/propionate-causal-research-2026-12-12.md
- research/propionate-causal-sources-2026-12-12.json
- history/records/propionic_acid_fermentation/2026-12-12T033000Z-codex-d734cd.yaml
limitations:
- Wood (1961) and Allen (1964) historical 52W enzyme preparations, Thornton (1993)
  native/recombinant subunit experiments, Hall (2003) recombinant structure and modern
  DSM 20271 cultures are separate experimental objects. Exact stocks and full construct
  identities are not silently equated.
- The 12S component supports a partial carboxyl transfer. Complete transfer to pyruvate
  requires 5S and biotinylated 1.3S; GO:0047154 belongs on the molecular function
  rather than the protein component.
- Current Q8GBW6 is a reviewed 524-residue Hall-linked component reference. The older
  L04196 report describes 604 residues, and Hall PS535715 wording differs from current
  AJ535715 metadata. No full construct/deposited-polymer alignment resolves these
  differences.
- Both reference reactions conserve atoms and charge. CoA remains on succinyl-CoA
  in the propionate-producing CoA transfer. Free CO2, free CoA and ATP production
  are not direct outputs of the represented transcarboxylation.
- Historical preparations retain contamination and unequal-purity limitations. Coupled
  NADH detection, ATP-consuming initiation and ATP-dependent analytical reactions
  are separate from the target transfer chemistry. Complete cellular ATP yield is
  not measured.
- Allen partial reconstitution ends at malate and does not close the fermentative
  cycle. Wood substrate/product assays and Thornton subunit reconstitution strengthen
  local chemistry, not complete pathway flux or native genetic necessity.
- The general methylmalonyl-CoA grounding does not assert both-isomer activity. Historical
  a/b and natural/unnatural labels are not automatically mapped to R/S; Thornton independently
  reports S activity in its partial-reaction assay.
- Modern extracellular acid measurements support bounded anaerobic lactate-fed culture
  behavior. Oxygen-dependent acid consumption, transcript associations and theoretical
  energy calculations are not substituted for direct intracellular flux or ATP measurements.
- All original Thornton and Wood scan pages were visually read. Thornton Figure 4
  micrographs are dark and cannot support independent morphology measurements. The
  preceding and following articles sharing Wood first/last scans are explicitly excluded.
- Nineteen selected source objects have verified local records and pending publication
  receipts. No successful Drive sharing or remote-catalog absence is claimed.
- The open discussion retains complete cycle, energy, alternative-route and strain-alignment
  gaps. Author self-review is not independent scientific sign-off.
- The preserved older evidence[1] DOI:10.3389/fmicb.2021.703525 entry lacks a snippet,
  matching the unchanged existing audit baseline. New evidence and all graph edges
  have checked snippets; the retained record-level gap is not described as resolved.
tags:
- microbiology
- fermentation
- propionate
- primary-evidence
```
