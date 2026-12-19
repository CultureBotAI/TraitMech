# Cargo recognition and selective mitochondrial turnover in budding yeast

- Review: 20261219T233843Z-mitophagy-atg32-atg11
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-19T22:32:37Z
- Finished UTC: 2026-12-19T23:38:43Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Atg32 gives the budding yeast pathway a mitochondrial cargo receptor. Atg11 promotes initiation and a strong mitochondrial reporter response. The residual signal cannot be assigned to a single pathway. The existing fission yeast Atg43 branch is unchanged.

## Scope And Provenance

Check both yeast graphs, the two laboratory examples, the three protein examples and the boundaries of each observation.

Selection: The previous receptor assessment covered fission yeast. Primary cellular measurements and independent membrane experiments allow a separate budding yeast graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2e252f889d8d5f6816d4808563dbca76ccba5150.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000639 | data/traits/physiology/mitophagy.yaml | maintained | mitophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000639 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000639 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000639 | All eleven new excerpts and nine retained excerpts matched article XML or indexed abstract XML. |
| reporters | passed | True | traitmech:000639 | Checked 22 triplicate reporter groups, six vesicle categories across three pools, the dispersion formula and the library receipts. |
| candidate | passed | True | traitmech:000639 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000639 | The rendered evidence matches the record. The three protein examples match their entries. The earlier graph and unrelated search entries are unchanged. |
| committed-inputs | passed | True | traitmech:000639 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000639 | The live comparison was checked against the native source matches. The three legacy abstracts were also confirmed in PubMed XML. |
| Reference sequences | passed | True | traitmech:000639 | All three accession, taxon and version checks passed in the private candidate. |

## Scientific And Domain Assessments

### Does the phenotype cover other routes?

identity: supported. Targets: traitmech:000639.

The mitochondrial cargo and selective degradation define the phenotype. A reported microautophagic route precludes equating all instances with GO:0000423. The review leaves the existing definition, hierarchy and route discussion in place.

### Does the fission yeast evidence require a change?

graph: supported. Targets: traitmech:000639.

The Atg43 localization, Atg8 association and reporter results still support a bounded adaptor branch. Later regulation data leave the relation between phosphorylation, association and turnover open. The retained receptor and taxon are distinct from the example added here.

### What supports a link from a mitochondrial membrane to autophagic membranes?

graph: supported. Targets: traitmech:000639.

The receptor is on mitochondria. Structural evidence establishes a peptide contact with Atg8. In the membrane comparison a modified cytosolic fragment associated with membrane-bound Atg8 and disruption of the binding motif impaired recruitment. These observations support the adaptor assignment together. Early soluble complexes need not span two membranes.

### Why does the graph give the scaffold a positive effect on the process?

graph: supported. Targets: traitmech:000639.

Separate observations support recruitment of Atg11 by Atg32, a delay in initiation when Atg11 membrane binding is perturbed and a reduced mitochondrial reporter response. These findings support the process edge without requiring that Atg11 and Atg32 each suffice for the same activity.

### What distinguishes degradation from delivery or early complex formation?

graph: supported. Targets: traitmech:000639.

Vacuolar breakdown of the Om45 reporter releases relatively stable GFP. The effects on processing separate loss of turnover from loss of mitochondrial localization. Selective sequestration and the comparison with other pathways provide the cargo specificity missing from the reporter alone.

### Is the mitochondrial signal zero without Atg11?

evidence: supported. Targets: traitmech:000639.

The authors describe no detectable mitophagy in the S1 comparison. Mean relative mitochondrial reporter activity without Atg11 was 74.76 at baseline, 78.69 at four hours and 191.02 at 24 hours. Control means were 100, 413.40 and 1223.27. The cytosolic reporter retained a larger proportion of its control response at four hours. The graph assigns a positive contribution. It leaves the route responsible for the late residual signal open.

### What did the membrane models establish?

evidence: supported. Targets: traitmech:000639.

The Figure 5 legend and data identify C as the vesicle comparison. A Results cross-reference points to D, which covers crosslinking. The workbook gives an average tethered fraction of 37.05 percent with the receptor fragment. The adjacent 12.05 is the mean absolute deviation across three pools. A separate study shows clustering on model cargo. Neither establishes native stoichiometry.

### Do the locus and family assignments have the right scope?

grounding: supported. Targets: traitmech:000639.

SGD and UniProt agree on YIL146C and P40458. SGD and the discovery paper use ECM37. The UniProt gene synonym is ECM17. The primary name avoids the conflict. The Atg32 middle domain is too narrow for the complete receptor. IPR040040 supplies the Atg11 family identity. The mitochondrial role is bounded to the yeast evidence.

### Why are reference strain and phenotype taxa different?

grounding: supported. Targets: traitmech:000639.

The two reviewed protein sequences come from S288c. The laboratory example uses BY derivatives and remains at the species level. No assumption about sequence identity across strains is required.

### Which sources were rechecked?

provenance: supported. Targets: traitmech:000639.

All 20 occurrences match article or abstract XML. The three older PubMed abstracts and the newly added registry records were checked individually. The nine files from the previous review match their hashes. Several representations from one study count as one publication. The manifest records pending publication separately from local verification.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| fukuda2020xml | doi:10.7554/elife.61245; https://pmc-oa-opendata.s3.amazonaws.com/PMC7609059.1/PMC7609059.1.xml?md5=eec167bd6ec0116cdcd7406de01e2d3f — Fission yeast receptor and reporter Results | supports | The checked excerpts still link Atg43 to mitochondrial Atg8 recruitment and vacuolar turnover in the fission yeast example. |
| fukuda2020pdf | doi:10.7554/elife.61245; https://pmc-oa-opendata.s3.amazonaws.com/PMC7609059.1/PMC7609059.1.pdf?md5=96292aa8d38d7e2cd7fc0e109ed968d0 — Figures 1–4 as assessed in the prior review | supports | The earlier figure assessment distinguished mitochondrial turnover from association and growth. The file matches that review. |
| fukuda2020fig1supp1 | source:mitoph-fukuda2020fig1supp1:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC7609059.1/elife-61245-fig1-figsupp1.jpg?md5=21b5d07b6e28a60ddbf98b18700458b2 — Figure 1 supplement in the prior review | supports | The retained material provides the previously assessed controls for processing of the mitochondrial reporter. |
| liu2026xml | doi:10.1016/j.jbc.2026.111326; https://pmc-oa-opendata.s3.amazonaws.com/PMC13018932.1/PMC13018932.1.xml?md5=a93dd4fa9f0fe967117ca8ca8bfadba1 — Atg43 regulation and residual activity | supports | The existing regulatory qualification and excerpt are preserved. Residual effects leave other mechanisms unresolved. |
| O13709 | source:uniprot:O13709-json; https://rest.uniprot.org/uniprotkb/O13709.json — Reference protein retained from the prior review | supports | O13709 identifies Atg43 in the fission yeast reference. The old protein example is unchanged. |
| IPR013898 | source:interpro:IPR013898-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013898/ — Earlier Atg43 grounding | supports | The previous review assessed this term for Atg43. It supplies no identity for Atg32. |
| GO0140580 | source:ols:GO0140580-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0140580 — Definition and term status | supports | The function couples a mitochondrial membrane to the forming autophagosome. Binding free Atg8 alone would not establish this function. |
| GO0000423 | source:ols:GO0000423-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0000423 — Definition and term status | supports | The term covers selective mitochondrial degradation through macroautophagy. It does not encompass all routes included in the phenotype. |
| taxonomy4896 | source:uniprot-taxonomy:4896-json; https://rest.uniprot.org/taxonomy/4896.json — Fission yeast species in the previous assessment | supports | The earlier Schizosaccharomyces pombe example retains its species assignment. |
| okapub | doi:10.1016/j.devcel.2009.06.013; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=19619494&amp;retmode=xml — Abstract, respiratory cultures after logarithmic growth | supports | The authors report selective capture and transport to the vacuole. They propose a receptor function for Atg32. |
| atg32entry | source:uniprot:P40458-json; https://rest.uniprot.org/uniprotkb/P40458.json — Primary name, locus, versions and GO evidence | supports | Reviewed P40458 is the S288c ATG32 product. Its systematic locus agrees with SGD even though the two synonym fields differ. |
| kanpub | doi:10.1016/j.devcel.2009.06.014; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=19619495&amp;retmode=xml — Abstract, gene identification and scope of the phenotype | supports | The authors name YIL146C ATG32, place Atg32 on mitochondria and distinguish its requirement from bulk autophagy. |
| kispub | doi:10.4161/auto.4034; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=17377488&amp;retmode=xml — Abstract, microscopy and selective versus nonselective phases | supports | Preferential microautophagy and successive forms of mitochondrial turnover restrict the interpretation of a mitochondrial signal. |
| kondopub | doi:10.1074/jbc.m111.299917; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=22308029&amp;retmode=xml — Abstract, binding peptide, variants and early assembly | supports | The peptide structure and cellular perturbations distinguish binding to Atg8 and association with Atg11. An initial complex can form before an isolation membrane. |
| matchpub | doi:10.1080/15548627.2025.2551678; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=40899612&amp;retmode=xml — Abstract, cellular timing and model membranes | supports | The yeast comparison concerns initiation timing. Reconstitution on a mitochondrial mimic shows vesicle clustering and provides separate evidence for tethering. |
| aokixml | doi:10.1091/mbc.e11-02-0145; https://pmc-oa-opendata.s3.amazonaws.com/PMC3164466.1/PMC3164466.1.xml — Results, Figures 2D and 3C and associated localization and interaction controls | supports | An Atg32 variant retained mitochondrial localization, showed little Atg11 association and lost detectable processing of the Om45 reporter. A separate assay still detected Atg8 association. |
| matsxml | doi:10.1371/journal.pbio.3000377; https://pmc-oa-opendata.s3.amazonaws.com/PMC6687201.1/PMC6687201.1.xml — Results on selective flux, Figure 5 and the text citing Figures S1, S3 and S4 | supports | The cellular comparison supports Atg11 involvement. The soluble receptor fragment links the scaffold to model vesicles. The authors separately discuss nonselective turnover. |
| sgdatg | source:sgd:S000001408-locus-json; https://www.yeastgenome.org/backend/locus/S000001408 — Active ORF, alias, reference protein and NCBI Gene identifier | supports | SGD assigns ATG32, ECM37, YIL146C and P40458 to a single locus. YIL146C resolves the alias discrepancy. |
| atgmid | source:interpro:IPR063962-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR063962/ — Domain type, name and member signatures | supports | IPR063962 and PF29921 describe a middle domain. Neither denotes the intact receptor. |
| matsdata | source:pmc:PMC6687201-s010-xlsx; https://pmc-oa-opendata.s3.amazonaws.com/PMC6687201.1/pbio.3000377.s010.xlsx — Fig1, S1 rows 40–73 and Fig5 rows 16–24 | supports | The mitochondrial reporter still has a late signal without Atg11. The fraction of vesicles scored as tethered in the model was averaged over three pools. N24 reports mean absolute deviation. |
| Q12527 | source:uniprot:Q12527-json; https://rest.uniprot.org/uniprotkb/Q12527.json — Primary name, sequence versions and SGD cross-references | supports | Reviewed Q12527 is the S288c ATG11 product at YPR049C. The annotation for mitochondrial adaptor activity cites the membrane mimic study. |
| IPR040040 | source:interpro:IPR040040-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR040040/ — Integrated family type and description | supports | The family includes the broader selective autophagy scaffold. The budding yeast evidence bounds the specific role described here. |
| taxonomy559292 | source:uniprot:taxonomy-559292-json; https://rest.uniprot.org/taxonomy/559292 — Taxon and parent | supports | The reference strain is nested under Saccharomyces cerevisiae. |
| taxonomy4932 | source:uniprot:taxonomy-4932-json; https://rest.uniprot.org/taxonomy/4932.json — Species record | supports | Taxon 4932 denotes Saccharomyces cerevisiae, the scope of the added laboratory example. |
| refproteome | source:uniprot:UP000002311-json; https://rest.uniprot.org/proteomes/UP000002311.json — Proteome type and taxonomy | supports | UP000002311 identifies the S288c reference proteome. It cannot authenticate sequences in the experimental stocks. |
| earlier | reviews/structured/20261214T042233Z-mitophagy-atg43-adaptor/review.yaml; Atg43 in fission yeast | supports | The earlier review documents the fission yeast receptor, the protein reference, the processing controls and the limits on a regulatory interpretation. |
| go | Gene Ontology; GO:0140580 and GO:0000423 | supports | The adaptor activity links two membranes. The selective macroautophagy process is one route to the phenotype. |

## Limits And Additional Notes

- The mitochondrial reporter retains a signal without Atg11. Neither the selective fraction of the late response nor an absolute zero follows from that comparison.
- Three pools of vesicles were scored in a model system. The workbook uses mean absolute deviation for this comparison. It does not establish native stoichiometry.
- SGD and UniProt give different gene synonyms. Both identify the same primary name, locus and accession.
- The PMC open-access XML request for the Kondo-Okamoto paper returned HTTP 404. The PubMed record supports the abstract excerpts. No failed transfer counts as an original.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T233843Z-mitophagy-atg32-atg11
kind: record
repository: culturebotai/TraitMech
title: Cargo recognition and selective mitochondrial turnover in budding yeast
started_at: '2026-12-19T22:32:37Z'
finished_at: '2026-12-19T23:38:43Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the sources, reporter data, accession records
    and previous review. No independent reviewer signed off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Atg32 gives the budding yeast pathway a mitochondrial cargo receptor. Atg11
  promotes initiation and a strong mitochondrial reporter response. The residual signal
  cannot be assigned to a single pathway. The existing fission yeast Atg43 branch
  is unchanged.
source:
  git_revision: 2e252f889d8d5f6816d4808563dbca76ccba5150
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
    sha256: fe87766f884ba1f9a578b3927f887a2537405055415e3aebd49e69f53702e9b1
    role: context
  - path: app/dashboard/priority.json
    sha256: 10167b3ed60313aaa0e7610e2d23d4ff5f77fdb1c375562a954baac743f11eeb
    role: context
  - path: app/discussions/data.js
    sha256: 0963eada296a8fcccfebe918989399b1dfdfab71af18f4cb7ce3b960a7333137
    role: context
  - path: data/traits/physiology/mitophagy.yaml
    sha256: bc959c4a14a633464146f180cefbe748269ec8455e4bf14aa7f43ba9adf481c0
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/records/mitophagy/2026-12-19T223350Z-codex-96967b.yaml
    sha256: 05e6c2573f6cef5bed17ee37ca907bc5fe716789e5c827e3650b260d6ab18c4e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: a032ab22429a9f3196822ed6f731697120725662439faa889ea10c3f366bcbc1
    role: context
  - path: pages/category/physiology.html
    sha256: 8e4f637ded248727d7a6e48d41c817c78911f26d51dcf88628df28ff227c3e02
    role: context
  - path: pages/data/traits.json
    sha256: ac403565dfb13e0436fbb639685282ffc8c1860463e4a866b6b3ef6ef8ec7b16
    role: context
  - path: pages/traits/physiology/mitophagy.html
    sha256: bcd09d8702b0007a9ea86f0f51e5a49e908915bf363198b9e5616b1f9915143b
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 3ec4a2e06100d662d9ff88a1543c5ffdf2252ed6fd17369c252f0bec5bb2d6a3
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d574da20d9bcd3560826fc41cc79db2eae3a9edb86b9ea42164c1e9d1c1c1059
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 8a6b281aacdf5dc29a43bbbe005d695e1b7b7f178544caefbfeb69f620416147
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 8ff1f52a379a23319bf2666a64d448040f65f116c220f5701271897e9baa84f2
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: c66b8a63bb60bdc604a508447af0471683afd125b09aeefe64387294ee8177d5
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f9fad033840997dec65a8e0546ed56e83c454351a5de09575c39c80a0338baf1
    role: context
  - path: research/mitophagy-causal-research-2026-12-14.md
    sha256: d5bfc2ca5388c843c4e2c0224bf844230ddc6cd5a8e2647cc2ddb42539b43d9b
    role: context
  - path: research/mitophagy-causal-research-2026-12-19.md
    sha256: 257390cec6e30d835632f02eb311a102f7822aaf98e5a044b14fcd982779d96d
    role: context
  - path: research/mitophagy-causal-sources-2026-12-14.json
    sha256: 78dc3162124bd2dc35e2f25157beabc00f28a56c561754bbc7009f70a87444a9
    role: context
  - path: research/mitophagy-causal-sources-2026-12-19.json
    sha256: a3a04764ccbcb1725f3817b42eea4e222f0e50c46903666bc714d7f946f10f2c
    role: context
  - path: reviews/structured/20261214T042233Z-mitophagy-atg43-adaptor/review.yaml
    sha256: 23355739e64a804ff1aa824be5d08a5d3945e4c6ba2d778d6de435f3261af39c
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/mitophagy.yaml
  target_id: traitmech:000639
  label: mitophagy
  ownership_note: Assess mitochondrial recognition and vacuolar degradation in budding
    yeast. Keep the fission yeast receptor mechanism separate.
scope:
  description: Check both yeast graphs, the two laboratory examples, the three protein
    examples and the boundaries of each observation.
  selection: The previous receptor assessment covered fission yeast. Primary cellular
    measurements and independent membrane experiments allow a separate budding yeast
    graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000639
  exclusions:
  - target: Independent analysis of raw micrographs and reconstruction of exact stock
      sequences
    reason: The numerical comparisons use published source tables. The reference records
      identify proteins at their documented scope.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000639
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All eleven new excerpts and nine retained excerpts matched article XML
    or indexed abstract XML.
  target_ids:
  - traitmech:000639
  command: uv run --offline python .temp/causal-20261210/verify_mtcargo_sources_v246.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: reporters
  name: reporters
  status: passed
  required: true
  summary: Checked 22 triplicate reporter groups, six vesicle categories across three
    pools, the dispersion formula and the library receipts.
  target_ids:
  - traitmech:000639
  command: uv run --offline python .temp/causal-20261210/write_mtcargo_provenance_v257.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the graph, predicate, snippet, protein coverage and
    node type checks in the source corpus.
  target_ids:
  - traitmech:000639
  command: uv run --offline python .temp/causal-20261210/check_mitocapture_candidates_v257.py
    mitocapture check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The rendered evidence matches the record. The three protein examples match
    their entries. The earlier graph and unrelated search entries are unchanged.
  target_ids:
  - traitmech:000639
  command: uv run --offline python .temp/causal-20261210/verify_mitocapture_products_v257.py
    mitocapture v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000639
  command: uv run --offline python .temp/causal-20261210/inspect_mitocapture_final_v1.py
    mitocapture v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: The live comparison was checked against the native source matches. The
    three legacy abstracts were also confirmed in PubMed XML.
  target_ids:
  - traitmech:000639
  command: just verify-snippets --record .temp/causal-20261210/mtcargo-record-draft.yaml
    --out .temp/causal-20261210/mtcargo-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-examples
  name: Reference sequences
  status: passed
  required: true
  summary: All three accession, taxon and version checks passed in the private candidate.
  target_ids:
  - traitmech:000639
  command: just audit-uniprot --traits-dir .temp/causal-20261210/mitocapture-joint-pilot246-candidates
    --out .temp/causal-20261210/mtcargo-canary-uniprot.tsv --accession O13709,P40458,Q12527
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: fukuda2020xml
  kind: primary_source
  reference: doi:10.7554/elife.61245
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7609059.1/PMC7609059.1.xml?md5=eec167bd6ec0116cdcd7406de01e2d3f
    — Fission yeast receptor and reporter Results
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The checked excerpts still link Atg43 to mitochondrial Atg8 recruitment
    and vacuolar turnover in the fission yeast example.
  snapshot_sha256: 1d991668b1606ce406a6f1d75c71d0c2b6de058ca69327418cfa3dbfdcec4e36
- evidence_id: fukuda2020pdf
  kind: primary_source
  reference: doi:10.7554/elife.61245
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7609059.1/PMC7609059.1.pdf?md5=96292aa8d38d7e2cd7fc0e109ed968d0
    — Figures 1–4 as assessed in the prior review
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The earlier figure assessment distinguished mitochondrial turnover from
    association and growth. The file matches that review.
  snapshot_sha256: 1e12662242c05a529ff54e86b49ffda9d77c3523f06f26fe41dd7dfa5d415e8c
- evidence_id: fukuda2020fig1supp1
  kind: primary_source
  reference: source:mitoph-fukuda2020fig1supp1:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7609059.1/elife-61245-fig1-figsupp1.jpg?md5=21b5d07b6e28a60ddbf98b18700458b2
    — Figure 1 supplement in the prior review
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The retained material provides the previously assessed controls for processing
    of the mitochondrial reporter.
  snapshot_sha256: b473c0d25189b60c259ca8795e172ffeeed46555759945dec5114838efdd8ecb
- evidence_id: liu2026xml
  kind: primary_source
  reference: doi:10.1016/j.jbc.2026.111326
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13018932.1/PMC13018932.1.xml?md5=a93dd4fa9f0fe967117ca8ca8bfadba1
    — Atg43 regulation and residual activity
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The existing regulatory qualification and excerpt are preserved. Residual
    effects leave other mechanisms unresolved.
  snapshot_sha256: d05d5333b0b8c5bfeb89a98b94dec7f06543c938520ac51fba4ae26d031b4230
- evidence_id: O13709
  kind: database
  reference: source:uniprot:O13709-json
  locator: https://rest.uniprot.org/uniprotkb/O13709.json — Reference protein retained
    from the prior review
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: O13709 identifies Atg43 in the fission yeast reference. The old protein
    example is unchanged.
  snapshot_sha256: 33cca51f62876bcde6d443a38ca0169c09cd3c600d24661cff21f99eca15f51a
- evidence_id: IPR013898
  kind: database
  reference: source:interpro:IPR013898-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013898/ — Earlier
    Atg43 grounding
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The previous review assessed this term for Atg43. It supplies no identity
    for Atg32.
  snapshot_sha256: e20c4ef2520dd39d7a0a4de39b3d1cd56c45fe3d5ae39ad153814300e370a3ac
- evidence_id: GO0140580
  kind: database
  reference: source:ols:GO0140580-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0140580
    — Definition and term status
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The function couples a mitochondrial membrane to the forming autophagosome.
    Binding free Atg8 alone would not establish this function.
  snapshot_sha256: 896496daf425e518fa3fa28468d71a3dcf5127b2a3d031e5e0ef0c29e5adcf5f
- evidence_id: GO0000423
  kind: database
  reference: source:ols:GO0000423-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0000423
    — Definition and term status
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The term covers selective mitochondrial degradation through macroautophagy.
    It does not encompass all routes included in the phenotype.
  snapshot_sha256: 7cb7d3289a3ccf0f501430ee0f02dfdb585e0108b7f303f55d0451f5a7faf857
- evidence_id: taxonomy4896
  kind: database
  reference: source:uniprot-taxonomy:4896-json
  locator: https://rest.uniprot.org/taxonomy/4896.json — Fission yeast species in
    the previous assessment
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The earlier Schizosaccharomyces pombe example retains its species assignment.
  snapshot_sha256: 40efab4a26c4564d44f999cf690971857fa247eb31a12663ac2afe0886733438
- evidence_id: okapub
  kind: primary_source
  reference: doi:10.1016/j.devcel.2009.06.013
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19619494&retmode=xml
    — Abstract, respiratory cultures after logarithmic growth
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The authors report selective capture and transport to the vacuole. They
    propose a receptor function for Atg32.
  snapshot_sha256: 0fa9887641fc7d7632949ca3a924292108977b0a47edfc01d5e3ddc45f9be5a1
- evidence_id: atg32entry
  kind: database
  reference: source:uniprot:P40458-json
  locator: https://rest.uniprot.org/uniprotkb/P40458.json — Primary name, locus, versions
    and GO evidence
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: Reviewed P40458 is the S288c ATG32 product. Its systematic locus agrees
    with SGD even though the two synonym fields differ.
  snapshot_sha256: a3cfb611ba55b6b43f389356739eb694441b9bc0520f207f0d8d303a69820949
- evidence_id: kanpub
  kind: primary_source
  reference: doi:10.1016/j.devcel.2009.06.014
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19619495&retmode=xml
    — Abstract, gene identification and scope of the phenotype
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The authors name YIL146C ATG32, place Atg32 on mitochondria and distinguish
    its requirement from bulk autophagy.
  snapshot_sha256: 50a21cc4dbc243338623fa75709ab5d99351a7f5952bb642aaa39d8d57040226
- evidence_id: kispub
  kind: primary_source
  reference: doi:10.4161/auto.4034
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17377488&retmode=xml
    — Abstract, microscopy and selective versus nonselective phases
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: Preferential microautophagy and successive forms of mitochondrial turnover
    restrict the interpretation of a mitochondrial signal.
  snapshot_sha256: 0a9fe57d8085fdaf80adbc04c670948da22b541654aff26cbd9d2a1d5d393d62
- evidence_id: kondopub
  kind: primary_source
  reference: doi:10.1074/jbc.m111.299917
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22308029&retmode=xml
    — Abstract, binding peptide, variants and early assembly
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The peptide structure and cellular perturbations distinguish binding to
    Atg8 and association with Atg11. An initial complex can form before an isolation
    membrane.
  snapshot_sha256: a2756df6a7bade8beb77055ba4819cc011fc0f85688762d7bee000087b81f127
- evidence_id: matchpub
  kind: primary_source
  reference: doi:10.1080/15548627.2025.2551678
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=40899612&retmode=xml
    — Abstract, cellular timing and model membranes
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The yeast comparison concerns initiation timing. Reconstitution on a mitochondrial
    mimic shows vesicle clustering and provides separate evidence for tethering.
  snapshot_sha256: 6054e017cd5a1faf1262556cfa7187ada417ef797bb543af31d8c063bc47760b
- evidence_id: aokixml
  kind: primary_source
  reference: doi:10.1091/mbc.e11-02-0145
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3164466.1/PMC3164466.1.xml
    — Results, Figures 2D and 3C and associated localization and interaction controls
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: An Atg32 variant retained mitochondrial localization, showed little Atg11
    association and lost detectable processing of the Om45 reporter. A separate assay
    still detected Atg8 association.
  snapshot_sha256: 003215e94b411d9edf9f34aaf1307e169cc4d5f931e534664a7ec524f92936a0
- evidence_id: matsxml
  kind: primary_source
  reference: doi:10.1371/journal.pbio.3000377
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6687201.1/PMC6687201.1.xml
    — Results on selective flux, Figure 5 and the text citing Figures S1, S3 and S4
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The cellular comparison supports Atg11 involvement. The soluble receptor
    fragment links the scaffold to model vesicles. The authors separately discuss
    nonselective turnover.
  snapshot_sha256: 32ddc7ce049e040943ff99acffe86cfb43510d5e0dba71944a994b87e30fd16b
- evidence_id: sgdatg
  kind: database
  reference: source:sgd:S000001408-locus-json
  locator: https://www.yeastgenome.org/backend/locus/S000001408 — Active ORF, alias,
    reference protein and NCBI Gene identifier
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: SGD assigns ATG32, ECM37, YIL146C and P40458 to a single locus. YIL146C
    resolves the alias discrepancy.
  snapshot_sha256: 3578f922c9a403b72534303eda4b534a88af1c20a6e5290748f32d21806ba021
- evidence_id: atgmid
  kind: database
  reference: source:interpro:IPR063962-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR063962/ — Domain type,
    name and member signatures
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: IPR063962 and PF29921 describe a middle domain. Neither denotes the intact
    receptor.
  snapshot_sha256: 1124bd513d6806303be9743fc673f41250d0f324fa955ff86459ef7ca0e6b83e
- evidence_id: matsdata
  kind: primary_source
  reference: source:pmc:PMC6687201-s010-xlsx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6687201.1/pbio.3000377.s010.xlsx
    — Fig1, S1 rows 40–73 and Fig5 rows 16–24
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The mitochondrial reporter still has a late signal without Atg11. The fraction
    of vesicles scored as tethered in the model was averaged over three pools. N24
    reports mean absolute deviation.
  snapshot_sha256: 4ec2ce69cc4d3965d9af4e34774f99cbb5d9a998e43ea508f2bf8045f9e01276
- evidence_id: Q12527
  kind: database
  reference: source:uniprot:Q12527-json
  locator: https://rest.uniprot.org/uniprotkb/Q12527.json — Primary name, sequence
    versions and SGD cross-references
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: Reviewed Q12527 is the S288c ATG11 product at YPR049C. The annotation for
    mitochondrial adaptor activity cites the membrane mimic study.
  snapshot_sha256: 4d46308a4cf3f92b058240629640e559e8ebb5f80f9bd133d62c8ec10c0a48d7
- evidence_id: IPR040040
  kind: database
  reference: source:interpro:IPR040040-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR040040/ — Integrated
    family type and description
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The family includes the broader selective autophagy scaffold. The budding
    yeast evidence bounds the specific role described here.
  snapshot_sha256: b42504315ac4ada43608ff13b6cab99587d03219f1ae9314449949a502546d63
- evidence_id: taxonomy559292
  kind: database
  reference: source:uniprot:taxonomy-559292-json
  locator: https://rest.uniprot.org/taxonomy/559292 — Taxon and parent
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The reference strain is nested under Saccharomyces cerevisiae.
  snapshot_sha256: 9ebcfe8a317cc0c25c329a3a6a7cc9eaa863bb2dfebe5eaff9a34628c6684810
- evidence_id: taxonomy4932
  kind: database
  reference: source:uniprot:taxonomy-4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json — Species record
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: Taxon 4932 denotes Saccharomyces cerevisiae, the scope of the added laboratory
    example.
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
- evidence_id: refproteome
  kind: database
  reference: source:uniprot:UP000002311-json
  locator: https://rest.uniprot.org/proteomes/UP000002311.json — Proteome type and
    taxonomy
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: UP000002311 identifies the S288c reference proteome. It cannot authenticate
    sequences in the experimental stocks.
  snapshot_sha256: 8c920c3b3be88de74cd850e140e4f5dc6a5fbffd9630d719d6b319b2b2707d04
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261214T042233Z-mitophagy-atg43-adaptor/review.yaml
  locator: Atg43 in fission yeast
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The earlier review documents the fission yeast receptor, the protein reference,
    the processing controls and the limits on a regulatory interpretation.
  snapshot_sha256: 23355739e64a804ff1aa824be5d08a5d3945e4c6ba2d778d6de435f3261af39c
- evidence_id: go
  kind: authority
  reference: Gene Ontology
  locator: GO:0140580 and GO:0000423
  accessed_at: '2026-12-19T22:32:37Z'
  support: supports
  summary: The adaptor activity links two membranes. The selective macroautophagy
    process is one route to the phenotype.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Does the phenotype cover other routes?
  outcome: supported
  summary: The mitochondrial cargo and selective degradation define the phenotype.
    A reported microautophagic route precludes equating all instances with GO:0000423.
    The review leaves the existing definition, hierarchy and route discussion in place.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - kispub
  - GO0000423
  - go
  - fukuda2020xml
- assessment_id: fission
  area: graph
  topic: Does the fission yeast evidence require a change?
  outcome: supported
  summary: The Atg43 localization, Atg8 association and reporter results still support
    a bounded adaptor branch. Later regulation data leave the relation between phosphorylation,
    association and turnover open. The retained receptor and taxon are distinct from
    the example added here.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - earlier
  - fukuda2020xml
  - fukuda2020pdf
  - fukuda2020fig1supp1
  - liu2026xml
  - O13709
  - IPR013898
  - taxonomy4896
- assessment_id: binding
  area: graph
  topic: What supports a link from a mitochondrial membrane to autophagic membranes?
  outcome: supported
  summary: The receptor is on mitochondria. Structural evidence establishes a peptide
    contact with Atg8. In the membrane comparison a modified cytosolic fragment associated
    with membrane-bound Atg8 and disruption of the binding motif impaired recruitment.
    These observations support the adaptor assignment together. Early soluble complexes
    need not span two membranes.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - kanpub
  - kondopub
  - matsxml
  - GO0140580
- assessment_id: scaffold
  area: graph
  topic: Why does the graph give the scaffold a positive effect on the process?
  outcome: supported
  summary: Separate observations support recruitment of Atg11 by Atg32, a delay in
    initiation when Atg11 membrane binding is perturbed and a reduced mitochondrial
    reporter response. These findings support the process edge without requiring that
    Atg11 and Atg32 each suffice for the same activity.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - kanpub
  - matchpub
  - aokixml
  - matsdata
- assessment_id: degradation
  area: graph
  topic: What distinguishes degradation from delivery or early complex formation?
  outcome: supported
  summary: Vacuolar breakdown of the Om45 reporter releases relatively stable GFP.
    The effects on processing separate loss of turnover from loss of mitochondrial
    localization. Selective sequestration and the comparison with other pathways provide
    the cargo specificity missing from the reporter alone.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - aokixml
  - okapub
  - kanpub
  - kondopub
- assessment_id: reporter
  area: evidence
  topic: Is the mitochondrial signal zero without Atg11?
  outcome: supported
  summary: The authors describe no detectable mitophagy in the S1 comparison. Mean
    relative mitochondrial reporter activity without Atg11 was 74.76 at baseline,
    78.69 at four hours and 191.02 at 24 hours. Control means were 100, 413.40 and
    1223.27. The cytosolic reporter retained a larger proportion of its control response
    at four hours. The graph assigns a positive contribution. It leaves the route
    responsible for the late residual signal open.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - matsxml
  - matsdata
- assessment_id: membranes
  area: evidence
  topic: What did the membrane models establish?
  outcome: supported
  summary: The Figure 5 legend and data identify C as the vesicle comparison. A Results
    cross-reference points to D, which covers crosslinking. The workbook gives an
    average tethered fraction of 37.05 percent with the receptor fragment. The adjacent
    12.05 is the mean absolute deviation across three pools. A separate study shows
    clustering on model cargo. Neither establishes native stoichiometry.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - matsxml
  - matsdata
  - matchpub
- assessment_id: proteins
  area: grounding
  topic: Do the locus and family assignments have the right scope?
  outcome: supported
  summary: SGD and UniProt agree on YIL146C and P40458. SGD and the discovery paper
    use ECM37. The UniProt gene synonym is ECM17. The primary name avoids the conflict.
    The Atg32 middle domain is too narrow for the complete receptor. IPR040040 supplies
    the Atg11 family identity. The mitochondrial role is bounded to the yeast evidence.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - kanpub
  - sgdatg
  - atg32entry
  - atgmid
  - Q12527
  - IPR040040
- assessment_id: taxa
  area: grounding
  topic: Why are reference strain and phenotype taxa different?
  outcome: supported
  summary: The two reviewed protein sequences come from S288c. The laboratory example
    uses BY derivatives and remains at the species level. No assumption about sequence
    identity across strains is required.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - taxonomy4932
  - taxonomy559292
  - refproteome
  - matsxml
- assessment_id: evidence_files
  area: provenance
  topic: Which sources were rechecked?
  outcome: supported
  summary: All 20 occurrences match article or abstract XML. The three older PubMed
    abstracts and the newly added registry records were checked individually. The
    nine files from the previous review match their hashes. Several representations
    from one study count as one publication. The manifest records pending publication
    separately from local verification.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - earlier
  - kanpub
  - okapub
  - kispub
  - matsdata
findings: []
actions: []
links:
- research/mitophagy-causal-sources-2026-12-19.json
- research/mitophagy-causal-research-2026-12-19.md
- history/records/mitophagy/2026-12-19T223350Z-codex-96967b.yaml
- research/mitophagy-causal-sources-2026-12-14.json
- reviews/structured/20261214T042233Z-mitophagy-atg43-adaptor/review.yaml
limitations:
- The mitochondrial reporter retains a signal without Atg11. Neither the selective
  fraction of the late response nor an absolute zero follows from that comparison.
- Three pools of vesicles were scored in a model system. The workbook uses mean absolute
  deviation for this comparison. It does not establish native stoichiometry.
- SGD and UniProt give different gene synonyms. Both identify the same primary name,
  locus and accession.
- The PMC open-access XML request for the Kondo-Okamoto paper returned HTTP 404. The
  PubMed record supports the abstract excerpts. No failed transfer counts as an original.
tags:
- microbiology
- yeast
- mitophagy
```
