# Metal respiration: growth physiology and bounded terminal protein mechanisms

- Review: 20261211T160657Z-metal-respiration-physiology-terminal-mechanisms
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T15:02:15Z
- Finished UTC: 2026-12-11T16:06:57Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three metal-respiration graphs now separate GS-15 growth-coupled chemistry from MR-1 terminal mechanisms. Reduction direction, role/chemical identity and free-ion/mineral conflation are corrected. Reconstituted MtrCAB supports iron transfer, while partial MtrC/OmcA manganese phenotypes retain localization confounds. Complete native reference sequence checks support subunit examples without stock or construct certification.

## Scope And Provenance

All25 nodes,36 edges and8 protein-example declarations across three graphs; MR-1 canonical notes, OPEN discussions, guarded history and affected generated products. A related Electron transfer update is restricted to MtrC entry version and retrieval date; it does not count as scientific completion.

Selection: Coherent maintained microbial metal-reduction parent and iron/manganese children, selected for inherited chemistry/type errors and weakly scoped MtrC evidence. All three records and prior research leads were inspected before primary acquisition and guarded mutation. No paid provider or delegation.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base e8a48c852717add477c20d6eb9942c62e2a6b0c6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000039 | data/traits/metabolism/dissimilatory_metal_reduction.yaml | maintained | dissimilatory metal reduction |
| traitmech:000031 | data/traits/metabolism/dissimilatory_iron_reduction.yaml | maintained | dissimilatory iron reduction |
| traitmech:000108 | data/traits/metabolism/dissimilatory_manganese_reduction.yaml | maintained | dissimilatory manganese reduction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. The first attempt found stale Q8EG34 entry_version126 in Electron transfer. Its guarded metadata-only refresh and separate history resolve the mismatch; the failed attempt is preserved and the maintained checks rerun. |
| ground-nodes | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Every declared public input matches its committed blob. |
| derived-products | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Rendered scientific fields and all four changed search entries equal the three scientifically curated records and the related metadata-only Electron transfer record; other changed pages are timestamp-only. |
| source-identity-canary | passed | True | traitmech:000039, traitmech:000031, traitmech:000108 | Final candidates pass schema, graph, predicate, protein and grounding checks. All47 excerpt occurrences match retained source text. The only snippet findings are three unchanged inherited record-level warnings. Four complete CDS translations match;12 printed primers match and2 discrepancies remain. Earlier private missing/underspecified excerpt candidates and failed all-primer assumptions were preserved before correction. |

## Scientific And Domain Assessments

### Parent edges0-4 and donor edge10; iron edges0-5

graph: supported. Targets: traitmech:000039, traitmech:000031.

All nine native scanned pages establish GS-15 acetate loss, Fe(II), carbon measurements and cell growth. Amorphic oxide and ferric citrate are separate assays; citrate-only controls are negative. Magnetite and later vivianite demonstrate why Fe(II) is an operational pool rather than always a dissolved free ion. Table1 carbon balance permits biomass incorporation. The historical isolate is not silently assigned to PCA, and direct energetic/protein mechanisms remain unresolved.

### Parent edges5-10; manganese edges0-5

graph: supported. Targets: traitmech:000039, traitmech:000108.

Native Figure5, Methods and Results support acetate-coupled MnO2 reduction and growth, uninoculated controls and sustained transfers. Acid-extracted Mn(II) includes rhodochrosite; material from three counted cultures is pooled for Mn measurement. Nitrate-grown inoculum was used after nitrate depletion. Birnessite-like preparation and carbonate precipitation are explicit, and no purified terminal reductase or ATP yield is inferred.

### Parent edge11 and iron edge6; MtrCAB complex examples

graph: supported. Targets: traitmech:000039, traitmech:000031.

Purification and sedimentation support the three-component complex. Proteoliposome experiments establish transmembrane exchange with artificial internal methyl viologen. Native selected Figures1-4 were inspected. MtrA/B deletion phenotypes also change localization/assembly; they do not isolate catalytic necessity. Three accessions denote separate reference components, not one whole-complex sequence.

### Parent edges11-13; iron edges6-8

graph: supported. Targets: traitmech:000039, traitmech:000031.

White main text, Table1 and selected native Figures1/3/4 distinguish outward MtrC and protected MtrA, ferric citrate versus goethite, and measured aqueous Fe(II). MtrAB retains soluble ferric-citrate exchange but MtrC absence/removal blocks the tested goethite reaction. Main text describes donor-leakage/reductant controls whose supplemental plots remain uninspected. Replicate SD does not establish preparation independence; caption/Methods discrepancies remain explicit.

### Parent edge14, iron edge9 and manganese edge10

graph: supported. Targets: traitmech:000039, traitmech:000031, traitmech:000108.

Native cellular perturbations connect terminal metal reduction to the trait context, while GS-15 independently supplies growth-coupled physiology. Reconstitution and whole-cell kinetics alone do not establish growth yield or a full energy-conserving chain. No Shewanella protein is assigned to GS-15 and no universal MtrCAB pathway is asserted.

### Manganese edges6-10 and MtrC/OmcA nodes

graph: supported. Targets: traitmech:000108.

Myers native main text, tables and selected Figures1/2/7/8/9 support partial mutant phenotypes. Historical OmcB is MtrC; omcB mutants redistribute other cytochromes. The direct filtered-Mn(II) assay uses lactate plus formate, two parallel independent experiments and range bars. Rate and endpoint are distinct, and residual activity may include iron cycling. Newton supplies a separate partial in-frame phenotype; PV-4 complementation is not MR-1 rescue, and table/prose/replication discrepancies prevent a pooled exact effect.

### Scope: inherited background citation, double deletion and engineered truncation

graph: supported. Targets: traitmech:000039, traitmech:000031, traitmech:000108.

Gorby2006 double mtrC/omcA and secretion-mutant Fe(II) endpoints do not establish individual-MtrC necessity or growth yield. The official correction changes current units, not iron values. Morales-Florez2025 truncation processing, assembly, substrate-dependent whole-cell phenotypes and overexpression are distinguished from native contact-site or manganese proof. Detailed scope and uninspected figures/supplements remain explicit.

### All8 example declarations representing4 unique MR-1 proteins

grounding: supported. Targets: traitmech:000039, traitmech:000031, traitmech:000108.

Current unreviewed PE1 MtrA/B/C/OmcA entries use reference proteome UP000008186 and match complete AE014299.2 CDS translations and MD5s. Twelve printed binding sequences match uniquely after removing printed engineered tails; A5 and B5 disagree and are not repaired. Nineteen identified N-terminal OmcB residues match MtrC, while the initial experimental X stays unidentified. Reference identity is not full construct or stock certification.

### Exact acetate/MnO2, operational metal pools and reviewed protein labels

grounding: supported. Targets: traitmech:000039, traitmech:000031, traitmech:000108.

Acetate and manganese dioxide have active exact chemical identities. MnO2 does not specify polymorph; free Fe(III), Fe(II) and Mn(II) terms do not identify the full assay pools. Native IPR020014 includes OmcA/MtrC/MtrF and is broader than each named protein or complete MtrCAB. General GO anaerobic respiration and exact-label searches provide context without forcing narrow process equivalence or proving ontology absence.

### 25 selected sources,47 checked excerpt occurrences, guarded history and generated artifacts

provenance: supported. Targets: traitmech:000039, traitmech:000031, traitmech:000108.

Original native publication/database objects are distinguished from processed Hartshorne/White/correction extracts and task-created image ZIPs. All21 selected native images/pages were inspected; the Hartshorne package contains main Figures1-4 despite its legacy identifier. Invalid/failed acquisition bodies and unassessed leads are excluded. Original/object/record/receipt hashes establish local durability with pending publication, not verified Drive sharing. All three guarded records, history and exact generated scientific fields passed the declared checks.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.0604517103; https://pmc.ncbi.nlm.nih.gov/articles/PMC1544091/ | supports | Native main Methods, Results, Discussion, Table1 and captions assessed. Double mtrC/omcA deletion and gspD perturbation affect24-hour ferrihydrite Fe(II), not isolated individual-MtrC necessity or growth yield. Original current units are corrected by the separately retained2009 correction. Figure pixels and supplementary files were not assessed. |
| source-2 | doi:10.1128/aem.67.1.260-269.2001; https://pmc.ncbi.nlm.nih.gov/articles/PMC92560/ | supports | Native main Methods, Results, Discussion, Tables1-4 and Figure1-9 captions assessed. OmcB denotes historical MtrC; the insertion mutants also mislocalize other cytochromes. Direct Mn(II) formaldoxime assays and partial phenotypes are separated from isolated catalysis. Reference comparison finds12 exact unique primer binding sequences and two printed discrepancies; the identified N-terminal residues match MtrC. Figure pixels are separate assets and not certified by this text assessment. |
| source-3 | doi:10.1128/aem.01142-09; https://pmc.ncbi.nlm.nih.gov/articles/PMC2794086/ | supports | Native main Methods, Table1, metal-reduction Results and Table3 assessed. Partial MR-1 mtrC phenotypes differ from PV-4 complementation. Table/prose relative-activity and replication descriptions disagree; no exact universal effect size is selected. Mn assay measures remaining oxidant; Fe assay measures Fe(II). Current-generation Results/Discussion, image pixels and supplements are outside this assessment. |
| source-4 | doi:10.1002/pro.70243; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12304082/fullTextXML | supports | Native CC-BY4.0 JATS identity checked. Main strain/construct and cellular-assay Methods, all Results and Discussion with captions assessed. MtrC domain truncation retains complex assembly but impairs selected substrates, whereas ferric EDTA and Reactive Black5 behave differently. Whole-cell assays are distinct from growth and exact native binding contacts; truncation processing, overexpression, strain-specific structure comparisons and caption inconsistencies remain explicit. Pixels, supplements, raw structures and full constructs were not assessed. |
| source-5 | source:uniprot:metal-mr1-mtrabc-omca-reference-json; https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A211586+AND+%28gene_exact%3AmtrA+OR+gene_exact%3AmtrB+OR+gene_exact%3AmtrC+OR+gene_exact%3AomcA%29&amp;format=json&amp;size=500 | context_only | Four active unreviewed PE1 MR-1 MtrA/B/C/OmcA references checked against complete native AE014299.2 CDS translations and MD5s. Current entry/sequence versions and reference-proteome links are verified. Each accession denotes an individual component, not a whole complex or experimental engineered stock. |
| source-6 | source:uniprot:UP000008186-proteome-json; https://rest.uniprot.org/proteomes/UP000008186.json | context_only | Native reference proteome identifies taxon211586 and strainMR-1, and directly links chromosomeAE014299. This establishes the unreviewed reference-protein route, not sequence identity of experimental mutant stocks. |
| source-7 | source:interpro:IPR020014-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR020014/ | context_only | Native OmcA/MtrC decaheme family includes MtrC, OmcA, MtrF and other homologues. It is broader than a specifically named MtrC subunit and cannot identify the full MtrCAB complex. The descriptive approximate protein length is not substituted for the checked native sequences. |
| source-8 | source:ols:CHEBI29035-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29035 | context_only | Active manganese(2+) identity, Mn and charge+2. Dissolved Mn(II) assay products must be distinguished from later MnCO3 precipitation and Mn(IV) mineral-phase identity. |
| source-9 | source:tavily:PMC2799772-metal-primary-extract-json; https://pmc.ncbi.nlm.nih.gov/articles/PMC2799772/ | supports | Processed main text, Methods, Results, Discussion and captions assessed. Reconstituted transmembrane exchange is distinct from native assembly-confounded deletion phenotypes. Native main Figures1-4 are separately retained; supplements and raw data remain unassessed. |
| source-10 | source:tavily:PMC3631691-metal-primary-extract-json; https://pmc.ncbi.nlm.nih.gov/articles/PMC3631691/ | supports | Processed full main text, Methods, Results, Discussion, Table1 and captions assessed. Reconstituted orientation, component controls, mineral-dependent electron exchange and aqueous Fe(II) are distinct from growth or a reconstructed physiological donor chain. Native Figures1/3/4 are separate; supplemental controls remain text-described only. |
| source-11 | source:tavily:PMC2695081-metal-primary-extract-json; https://pmc.ncbi.nlm.nih.gov/articles/PMC2695081/ | supports | Processed official correction text and corrected Table1 assessed. Electrochemical current units change from milliamperes to microamperes; ferrihydrite Fe(II) endpoint values are unchanged. This is a processed tool response, not a native publisher file. |
| source-12 | source:pmc:PMC92560-native-main-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC92560/ | supports | Native images inspected with view_image against retained main-source captions; no image-integrity or raw-data certification. Inspected figures: 1,2,7,8,9. Observations retained in the private visual assessment and source research note. |
| source-13 | source:pmc:PMC2799772-native-main-supplement-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC2799772/ | supports | Native images inspected with view_image against retained main-source captions; no image-integrity or raw-data certification. Inspected figures: 1,2,3,4. Observations retained in the private visual assessment and source research note. |
| source-14 | source:pmc:PMC3631691-native-main-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC3631691/ | supports | Native Figures1,3,4 viewed against the processed main text and captions. Immunogold/protease context, component controls, ferric-citrate/goethite distinction and donor/Fe(II) comparison assessed. Panel4B versus caption4C discrepancy retained. Figures2/5, supplementary figures and raw data not assessed. |
| source-15 | source:pmc:PMC202682-native-page-images; https://pmc.ncbi.nlm.nih.gov/articles/PMC202682/ | supports | All nine native scanned pages1472-1480 viewed. Main Methods, Results, Discussion, Tables1-3 and Figures1-7 read; bibliography visible without independent assessment of its cited works. Physiological growth/chemical coupling in historical GS-15, donor/mineral boundaries and precipitation products distinguished from unmeasured ATP/proton and protein-chain mechanisms. Some microscopy panels have poor scan contrast; no new morphological measurements or image-integrity certification. |
| source-16 | source:ols:metal-manganese-dioxide-search-json; https://www.ebi.ac.uk/ols4/api/search?q=manganese+dioxide&amp;ontology=chebi&amp;exact=true&amp;rows=20 | context_only | Exact-label OLS query returns manganese dioxide; the full term is checked separately. Formula identity does not specify the experimental mineral polymorph. |
| source-17 | source:ols:metal-lactate-search-json; https://www.ebi.ac.uk/ols4/api/search?q=lactate&amp;ontology=chebi&amp;exact=true&amp;rows=20 | context_only | Exact-label OLS query returns lactate. The general anion identity does not identify a particular enantiomer or prove a donor-specific enzyme route. |
| source-18 | source:ols:metal-function-search-json; https://www.ebi.ac.uk/ols4/api/search?q=extracellular+electron+transfer&amp;ontology=go&amp;exact=true&amp;rows=20 | context_only | This exact-label OLS GO query returns no results. It is a bounded query, not exhaustive ontology absence or evidence that a whole MtrCAB complex equals one protein family. |
| source-19 | source:ols:CHEBI136511-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A136511 | context_only | Active native manganese dioxide identity, formula MnO2 and charge 0. The chemical identity does not independently establish a tested polymorph, enantiomer, physiological role or protein mechanism. |
| source-20 | source:ols:CHEBI24996-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A24996 | context_only | Active native lactate identity, formula C3H5O3 and charge -1. The chemical identity does not independently establish a tested polymorph, enantiomer, physiological role or protein mechanism. |
| source-21 | source:ols:CHEBI29033-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29033 | context_only | Active free iron(2+) ion identity; not an exact iron-mineral phase or Fe(II) chelate. |
| source-22 | source:ols:CHEBI29034-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29034 | context_only | Active free iron(3+) ion; not an exact identity for ferric citrate, goethite, hematite or lepidocrocite. |
| source-23 | source:ncbi:AE014299-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AE014299&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native complete MR-1 reference genome AE014299.2 retained for new MtrABC/OmcA CDS and historical-primer comparison; prior Psr/Dms verification does not itself establish these new links. |
| source-24 | source:ols:GO0009061-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009061 | context_only | Active general anaerobic-respiration biological-process identity; assay-specific metal context remains separate. |
| source-25 | source:ols:CHEBI30089-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089 | context_only | Active acetate identity, C2H3O2 and charge minus one, used to identify the donor in the GS-15 culture experiments without specifying its oxidation enzymes. |

## Limits And Additional Notes

- GS-15 growth and MR-1 protein experiments are separate branches. Historical GS-15 is not equated with retained Geobacter sulfurreducens PCA; definitions, hierarchy, REVIEWED status and non-MR-1 canonical examples remain outside comprehensive revalidation.
- Iron and manganese product pools include extraction, complexation or precipitation. A free-ion identity and universal dissolved-product assertion would overstate the assay. MnO2 grounding does not certify mineral polymorph, crystallinity or particle surface.
- MtrCAB proteoliposomes establish an artificial-donor terminal activity, not a complete native electron chain or growth/ATP yield. MtrC is required for the tested goethite exchange, but MtrAB retains soluble ferric-citrate exchange.
- Native MtrA/B deletion phenotypes include assembly/localization effects. Native OmcB/MtrC insertion mutants also mislocalize other cytochromes and retain manganese reduction; component contribution is distinct from isolated direct catalysis or universal necessity.
- Myers manganese kinetics use mixed lactate/formate medium, two parallel experiments and range bars. The approximately25percent rate result is not the Figure9 endpoint ratio; residual activity may include iron cycling.
- Newton Table3/prose relative activities and Fe-assay replication descriptions disagree; PV-4 complementation is not an MR-1 rescue. Mn remaining-oxidant and direct Mn(II) measurements are distinct.
- Gorby double-deletion and secretion-mutant endpoints do not establish individual-MtrC necessity. The official correction changes current units; it leaves the Fe(II) endpoint values unchanged.
- Morales-Florez engineered truncation processing, substrate-specific requirements, overexpression and cross-species structures are not direct native binding-site or manganese evidence. Figures, supplements, raw structures and full constructs were not assessed.
- Four complete reference CDSs and native protein MD5s match. Twelve printed primer binding sequences match uniquely, while A5 and B5 disagree with the reference. The initial unidentified N-terminal residue remains unidentified. These checks do not certify experimental stocks or full constructs.
- All nine Lovley main page images were assessed. Selected Myers, Hartshorne and White main figures were viewed; the Hartshorne package name contains supplement but only main Figures1-4 are present. Other figures, supplements and raw data remain outside the specified scope.
- Hartshorne/White main text and the Gorby correction are processed extracts, distinguished from native originals. Download interstitials/CAPTCHA and failed requests are excluded. Myers1988 remains an abstract-level access lead and supports no new edge.
- Exact-label ontology searches are bounded. Broad families and free-ion terms are not forced into exact identities. Hydrogen, flavin, community methane and other organismal routes remain OPEN rather than denied.
- Forty-seven edge/example excerpt occurrences use checked short fragments; repeated fragments across related records are not independent evidence. The three inherited record-level missing-snippet warnings are unchanged.
- All selected library objects/records/receipts are checked for local durability. Pending/deferred publication is not verified Drive sharing. This is author self-assessment without independent or human scientific approval.
- A live shared-accession audit exposed stale Q8EG34 entry_version126 in Electron transfer. Its entry version and retrieval date were guardedly refreshed with separate history; that record is not added to the scientifically completed cohort. The failed initial audit and subsequent rerun are retained.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T160657Z-metal-respiration-physiology-terminal-mechanisms
kind: batch
repository: culturebotai/TraitMech
title: 'Metal respiration: growth physiology and bounded terminal protein mechanisms'
started_at: '2026-12-11T15:02:15Z'
finished_at: '2026-12-11T16:06:57Z'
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
summary: Three metal-respiration graphs now separate GS-15 growth-coupled chemistry
  from MR-1 terminal mechanisms. Reduction direction, role/chemical identity and free-ion/mineral
  conflation are corrected. Reconstituted MtrCAB supports iron transfer, while partial
  MtrC/OmcA manganese phenotypes retain localization confounds. Complete native reference
  sequence checks support subunit examples without stock or construct certification.
source:
  git_revision: e8a48c852717add477c20d6eb9942c62e2a6b0c6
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
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: fcb6d72c279268289382b09f3edbccaf3f8ac217637d3fc301c7d778279c9168
    role: context
  - path: app/dashboard/priority.json
    sha256: 7da44d9aee7eb23fed2090ef28c5b0dc8c35778ed0b7a9ed8b11f7f34eec6e63
    role: context
  - path: app/discussions/data.js
    sha256: 22a199798463f7e701fde5422e75f378892b563fd735916acebaeb623aedbe63
    role: context
  - path: data/traits/metabolism/dissimilatory_iron_reduction.yaml
    sha256: bf404c118edc7cd45fcb619c512a27f5efaaba7e45ee940961613d7a0b3843e5
    role: target
  - path: data/traits/metabolism/dissimilatory_manganese_reduction.yaml
    sha256: 1e248ef8eb79c02feb484f7358076f00b30a843a9c76557ce037f49c8f665414
    role: target
  - path: data/traits/metabolism/dissimilatory_metal_reduction.yaml
    sha256: 32b33776ff3e853042a487dc8b6d3fab2707d5780e9f3abf10ad03504146f308
    role: target
  - path: data/traits/metabolism/electron_transfer.yaml
    sha256: aadcfb89381aad24e26c20cabd3fb52dc751496d9ad5635ed8c797e40743a4e9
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
  - path: history/records/dissimilatory_iron_reduction/2026-12-11T154600Z-codex-8d8c33.yaml
    sha256: f0e64698fa62134fc72dcb4ddcbedba8b48235d89d51b80f50d038a6fc4feeda
    role: context
  - path: history/records/dissimilatory_manganese_reduction/2026-12-11T154602Z-codex-453281.yaml
    sha256: d59cf5f1b058a32c1d925011bd77d00e1fa6497554d645f4ea06de267474727a
    role: context
  - path: history/records/dissimilatory_metal_reduction/2026-12-11T154557Z-codex-81736a.yaml
    sha256: b1fdee23ea2d9ed1589aa24f1b4a80ebcdf148798caa5376d76f4d493134298f
    role: context
  - path: history/records/electron_transfer/2026-12-11T154939Z-codex-4964e2.yaml
    sha256: b62a21327951872d091784fce1d745ed8c5d63d62cad6ac833168419414ca327
    role: context
  - path: history/records/iodate_respiration/2026-09-15T035345Z-codex-4bddaf.yaml
    sha256: f381527827218e931d0870077c63301f0f32dc25a6f909d69d7775172ce62755
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: b50f9a83bb73a345f32a0faf44c7bad3584ee66cb7d9fe4c6d776e970ed044bf
    role: context
  - path: pages/traits/metabolism/dissimilatory_iron_reduction.html
    sha256: be2b52bed957cd969bcc7dc642a305ce11fa929a092d6d3322b1c0addd55b2b6
    role: context
  - path: pages/traits/metabolism/dissimilatory_manganese_reduction.html
    sha256: 051b046c3aaa48a31db1126252a363f10c14da05fda8b0b527e05f520897fe6e
    role: context
  - path: pages/traits/metabolism/dissimilatory_metal_reduction.html
    sha256: d1f49a78a5f7db2ba5e57dff87fa83e135776ce4284bfa7861816ab9154b9d09
    role: context
  - path: pages/traits/metabolism/electron_transfer.html
    sha256: 59f91b2ad7150da83009cc776d8fae31a2ee77e5eac922af3c10b380bb88a7cc
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: e948da773ca2880ad3513e07f6c5f32c036f4e4a40eeb09f01661a3ba8a830c6
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 3489c72961f974dd256277f4db31f3614f2f1f87de2899aeb2dfa411312f30a3
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d646bf15edc6b519fc7192e410ae19e3bc8a0144806c68e019490e20161c2f8f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a27e615cf894df0ae5926e64b07675374475751fa5c88719efa5548eb4357f71
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: d9eafd82443d75f818b5e41fe0f1cbbd3e3e874e6864633ab355395e86326462
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 10a9e704afef9f49fbb06f28cddd06d50a0b758ea4289c944cd931f91416096a
    role: context
  - path: research/metal-respiration-causal-research-2026-12-11.md
    sha256: 6b40c3373db05f7c9c5c39ce3cd308e582b5700f32db5c051cd064a53fae1567
    role: context
  - path: research/metal-respiration-causal-sources-2026-12-11.json
    sha256: a7cb651f1288848617881f8e5ffc8a3a3458208966f316ec9bea3ed96f7fe1c0
    role: context
  - path: research/traits/metabolism/dissimilatory_iron_reduction-deep-research-falcon.md
    sha256: f8b738d8ee38a22376dc6bcbba3bd5f090973ef7f9e5ff2eeb25104abb4004ed
    role: context
  - path: research/traits/metabolism/dissimilatory_manganese_reduction-deep-research-falcon.md
    sha256: 5a41e60792774cd56215785c4abb0238e4ef87b892f5aaf89ea58bf8b0298a90
    role: context
  - path: research/traits/metabolism/dissimilatory_metal_reduction-deep-research-falcon.md
    sha256: 94981cbe6339a1eb75b1140d33be98403787193feb893f6ae4738516e435a4d1
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_iodate_respiration_trait.py
    sha256: 88a5a174543f73b87d358b5e7201d644dc4fb948428057dddca17e2200434314
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000039
  path: data/traits/metabolism/dissimilatory_metal_reduction.yaml
  label: dissimilatory metal reduction
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
- target_id: traitmech:000031
  path: data/traits/metabolism/dissimilatory_iron_reduction.yaml
  label: dissimilatory iron reduction
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
- target_id: traitmech:000108
  path: data/traits/metabolism/dissimilatory_manganese_reduction.yaml
  label: dissimilatory manganese reduction
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: All25 nodes,36 edges and8 protein-example declarations across three
    graphs; MR-1 canonical notes, OPEN discussions, guarded history and affected generated
    products. A related Electron transfer update is restricted to MtrC entry version
    and retrieval date; it does not count as scientific completion.
  selection: Coherent maintained microbial metal-reduction parent and iron/manganese
    children, selected for inherited chemistry/type errors and weakly scoped MtrC
    evidence. All three records and prior research leads were inspected before primary
    acquisition and guarded mutation. No paid provider or delegation.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Inherited definitions, hierarchy, REVIEWED statuses, other canonical examples
      and record-level evidence
    reason: Preserved outside comprehensive revalidation; three record-level missing-snippet
      warnings remain.
  - target: Full native upstream electron chains, direct ATP/proton stoichiometry,
      hydrogen/flavin/methane-associated routes and other taxa
    reason: Not resolved by the selected experiments; OPEN discussion retained.
  - target: Unselected native figures, supplements, raw data, complete constructs
      and experimental stocks
    reason: Not comprehensively assessed; original figure/page scope is listed source
      by source.
  - target: Myers1988 full text and mechanistic assertions based solely on Falcon/search
      prose
    reason: Unresolved access lead or discovery material, not support for new edges.
  - target: Electron transfer graph beyond Q8EG34 entry metadata
    reason: The shared-accession audit required a metadata refresh only; full mechanistic
      review remains queued.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully. The first
    attempt found stale Q8EG34 entry_version126 in Electron transfer. Its guarded
    metadata-only refresh and separate history resolve the mismatch; the failed attempt
    is preserved and the maintained checks rerun.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just audit-uniprot --merge-existing --accession Q8CVD4 --accession Q8EG33
    --accession Q8EG34 --accession Q8EG35
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input matches its committed blob.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: uv run --offline python .temp/causal-20261210/inspect_metal_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and all four changed search entries equal the
    three scientifically curated records and the related metadata-only Electron transfer
    record; other changed pages are timestamp-only.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: uv run --offline python .temp/causal-20261210/verify_metal_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-identity-canary
  name: source-identity-canary
  status: passed
  required: true
  summary: Final candidates pass schema, graph, predicate, protein and grounding checks.
    All47 excerpt occurrences match retained source text. The only snippet findings
    are three unchanged inherited record-level warnings. Four complete CDS translations
    match;12 printed primers match and2 discrepancies remain. Earlier private missing/underspecified
    excerpt candidates and failed all-primer assumptions were preserved before correction.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_metal_drafts.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.0604517103
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1544091/
  accessed_at: '2026-12-11T15:03:05.674624Z'
  support: supports
  summary: Native main Methods, Results, Discussion, Table1 and captions assessed.
    Double mtrC/omcA deletion and gspD perturbation affect24-hour ferrihydrite Fe(II),
    not isolated individual-MtrC necessity or growth yield. Original current units
    are corrected by the separately retained2009 correction. Figure pixels and supplementary
    files were not assessed.
  snapshot_sha256: 878cb0b16c2c009b6b4e83cd7cc2d43d513a88f3041ea38d4f9832dbadf27d70
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/aem.67.1.260-269.2001
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC92560/
  accessed_at: '2026-12-11T15:07:41.406358Z'
  support: supports
  summary: Native main Methods, Results, Discussion, Tables1-4 and Figure1-9 captions
    assessed. OmcB denotes historical MtrC; the insertion mutants also mislocalize
    other cytochromes. Direct Mn(II) formaldoxime assays and partial phenotypes are
    separated from isolated catalysis. Reference comparison finds12 exact unique primer
    binding sequences and two printed discrepancies; the identified N-terminal residues
    match MtrC. Figure pixels are separate assets and not certified by this text assessment.
  snapshot_sha256: 3e9b5cd8169c2b77cf98cc1919926405976d6fef1e15132e26c8806641b44e88
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/aem.01142-09
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2794086/
  accessed_at: '2026-12-11T15:07:57.151545Z'
  support: supports
  summary: Native main Methods, Table1, metal-reduction Results and Table3 assessed.
    Partial MR-1 mtrC phenotypes differ from PV-4 complementation. Table/prose relative-activity
    and replication descriptions disagree; no exact universal effect size is selected.
    Mn assay measures remaining oxidant; Fe assay measures Fe(II). Current-generation
    Results/Discussion, image pixels and supplements are outside this assessment.
  snapshot_sha256: 1f8e396bc2c967b65116d0cd71311f13b2e73fba0721c1f7b35400048339941f
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1002/pro.70243
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12304082/fullTextXML
  accessed_at: '2026-12-11T15:14:28.474134Z'
  support: supports
  summary: Native CC-BY4.0 JATS identity checked. Main strain/construct and cellular-assay
    Methods, all Results and Discussion with captions assessed. MtrC domain truncation
    retains complex assembly but impairs selected substrates, whereas ferric EDTA
    and Reactive Black5 behave differently. Whole-cell assays are distinct from growth
    and exact native binding contacts; truncation processing, overexpression, strain-specific
    structure comparisons and caption inconsistencies remain explicit. Pixels, supplements,
    raw structures and full constructs were not assessed.
  snapshot_sha256: f94a0ed693d70fae19fc0d6bfebe4c630e82f7e1fe943bc0e6e0d23ee04a6bb1
- evidence_id: source-5
  kind: database
  reference: source:uniprot:metal-mr1-mtrabc-omca-reference-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A211586+AND+%28gene_exact%3AmtrA+OR+gene_exact%3AmtrB+OR+gene_exact%3AmtrC+OR+gene_exact%3AomcA%29&format=json&size=500
  accessed_at: '2026-12-11T15:17:28.041631Z'
  support: context_only
  summary: Four active unreviewed PE1 MR-1 MtrA/B/C/OmcA references checked against
    complete native AE014299.2 CDS translations and MD5s. Current entry/sequence versions
    and reference-proteome links are verified. Each accession denotes an individual
    component, not a whole complex or experimental engineered stock.
  snapshot_sha256: 0e10fcec6a3296367f4b5e149f30cb92f74de0eae0091171697fd6fef7c042b5
- evidence_id: source-6
  kind: database
  reference: source:uniprot:UP000008186-proteome-json
  locator: https://rest.uniprot.org/proteomes/UP000008186.json
  accessed_at: '2026-12-11T15:17:28.883324Z'
  support: context_only
  summary: Native reference proteome identifies taxon211586 and strainMR-1, and directly
    links chromosomeAE014299. This establishes the unreviewed reference-protein route,
    not sequence identity of experimental mutant stocks.
  snapshot_sha256: 9c6fc8c5495fc23e818a4c6322e466c11e063e1438242c625bfc4569890d79da
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR020014-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR020014/
  accessed_at: '2026-12-11T15:17:29.633359Z'
  support: context_only
  summary: Native OmcA/MtrC decaheme family includes MtrC, OmcA, MtrF and other homologues.
    It is broader than a specifically named MtrC subunit and cannot identify the full
    MtrCAB complex. The descriptive approximate protein length is not substituted
    for the checked native sequences.
  snapshot_sha256: e29862a1b4a456b6bcf2e4680aa74d3584fa04ef90daad3dd249ad054c05ccc4
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI29035-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29035
  accessed_at: '2026-12-11T15:17:30.364445Z'
  support: context_only
  summary: Active manganese(2+) identity, Mn and charge+2. Dissolved Mn(II) assay
    products must be distinguished from later MnCO3 precipitation and Mn(IV) mineral-phase
    identity.
  snapshot_sha256: f47698279d77937ab02145731bf1070e5b4cd7f8c4304874863432489ad28170
- evidence_id: source-9
  kind: primary_source
  reference: source:tavily:PMC2799772-metal-primary-extract-json
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2799772/
  accessed_at: '2026-12-11T15:06:58.487318Z'
  support: supports
  summary: Processed main text, Methods, Results, Discussion and captions assessed.
    Reconstituted transmembrane exchange is distinct from native assembly-confounded
    deletion phenotypes. Native main Figures1-4 are separately retained; supplements
    and raw data remain unassessed.
  snapshot_sha256: a492e6754545d46790dbf4cf8c2f76fc172eb47292c8032770cdcc1e22395242
- evidence_id: source-10
  kind: primary_source
  reference: source:tavily:PMC3631691-metal-primary-extract-json
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3631691/
  accessed_at: '2026-12-11T15:14:28.732678Z'
  support: supports
  summary: Processed full main text, Methods, Results, Discussion, Table1 and captions
    assessed. Reconstituted orientation, component controls, mineral-dependent electron
    exchange and aqueous Fe(II) are distinct from growth or a reconstructed physiological
    donor chain. Native Figures1/3/4 are separate; supplemental controls remain text-described
    only.
  snapshot_sha256: 41db24e50ae6b97a03f177205393a4e264c74b4d9be5eeac0fd8b611f997273f
- evidence_id: source-11
  kind: primary_source
  reference: source:tavily:PMC2695081-metal-primary-extract-json
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2695081/
  accessed_at: '2026-12-11T15:11:10.403983Z'
  support: supports
  summary: Processed official correction text and corrected Table1 assessed. Electrochemical
    current units change from milliamperes to microamperes; ferrihydrite Fe(II) endpoint
    values are unchanged. This is a processed tool response, not a native publisher
    file.
  snapshot_sha256: 614545621956d6f95bab39a6aaf426e32964978740ad51f892debff5b4eb2998
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:PMC92560-native-main-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC92560/
  accessed_at: '2026-12-11T15:25:09.391046Z'
  support: supports
  summary: 'Native images inspected with view_image against retained main-source captions;
    no image-integrity or raw-data certification. Inspected figures: 1,2,7,8,9. Observations
    retained in the private visual assessment and source research note.'
  snapshot_sha256: 88e0c6ee9b04b36d0239d3864cf5fa7881dc49bd812bd2b255339d6d5ab471c0
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:PMC2799772-native-main-supplement-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2799772/
  accessed_at: '2026-12-11T15:26:48.353548Z'
  support: supports
  summary: 'Native images inspected with view_image against retained main-source captions;
    no image-integrity or raw-data certification. Inspected figures: 1,2,3,4. Observations
    retained in the private visual assessment and source research note.'
  snapshot_sha256: a56634271fec78fcb5b566f3a82da58452531f356bedfd9e017ea6eb8346c677
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:PMC3631691-native-main-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3631691/
  accessed_at: '2026-12-11T15:27:58.095429Z'
  support: supports
  summary: Native Figures1,3,4 viewed against the processed main text and captions.
    Immunogold/protease context, component controls, ferric-citrate/goethite distinction
    and donor/Fe(II) comparison assessed. Panel4B versus caption4C discrepancy retained.
    Figures2/5, supplementary figures and raw data not assessed.
  snapshot_sha256: 80ae029254e0c7a7701301a97355b17cafe7ebd720912194ebfe19dfca4ca19c
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:PMC202682-native-page-images
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC202682/
  accessed_at: '2026-12-11T15:28:42.628106Z'
  support: supports
  summary: All nine native scanned pages1472-1480 viewed. Main Methods, Results, Discussion,
    Tables1-3 and Figures1-7 read; bibliography visible without independent assessment
    of its cited works. Physiological growth/chemical coupling in historical GS-15,
    donor/mineral boundaries and precipitation products distinguished from unmeasured
    ATP/proton and protein-chain mechanisms. Some microscopy panels have poor scan
    contrast; no new morphological measurements or image-integrity certification.
  snapshot_sha256: 34e3eb466a26003ac145509547e112c7467444a928a753ff943f3aba81822271
- evidence_id: source-16
  kind: database
  reference: source:ols:metal-manganese-dioxide-search-json
  locator: https://www.ebi.ac.uk/ols4/api/search?q=manganese+dioxide&ontology=chebi&exact=true&rows=20
  accessed_at: '2026-12-11T15:26:23.951182Z'
  support: context_only
  summary: Exact-label OLS query returns manganese dioxide; the full term is checked
    separately. Formula identity does not specify the experimental mineral polymorph.
  snapshot_sha256: 5f087b4c84caa7a76b5267a8f4eaa02838c1758bddf90d1f9d0e60a6b16f922e
- evidence_id: source-17
  kind: database
  reference: source:ols:metal-lactate-search-json
  locator: https://www.ebi.ac.uk/ols4/api/search?q=lactate&ontology=chebi&exact=true&rows=20
  accessed_at: '2026-12-11T15:26:24.800894Z'
  support: context_only
  summary: Exact-label OLS query returns lactate. The general anion identity does
    not identify a particular enantiomer or prove a donor-specific enzyme route.
  snapshot_sha256: 9efdeee991dafc93e891ffb3cf7226a74db56f7cdd91e4274029d23d8bbe5f5c
- evidence_id: source-18
  kind: database
  reference: source:ols:metal-function-search-json
  locator: https://www.ebi.ac.uk/ols4/api/search?q=extracellular+electron+transfer&ontology=go&exact=true&rows=20
  accessed_at: '2026-12-11T15:26:57.951091Z'
  support: context_only
  summary: This exact-label OLS GO query returns no results. It is a bounded query,
    not exhaustive ontology absence or evidence that a whole MtrCAB complex equals
    one protein family.
  snapshot_sha256: 8d33fdeb26a2d16294a3c5f4a7f444578bb462aa6036d45a15e9bfadfe47fbd2
- evidence_id: source-19
  kind: database
  reference: source:ols:CHEBI136511-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A136511
  accessed_at: '2026-12-11T15:31:33.505977Z'
  support: context_only
  summary: Active native manganese dioxide identity, formula MnO2 and charge 0. The
    chemical identity does not independently establish a tested polymorph, enantiomer,
    physiological role or protein mechanism.
  snapshot_sha256: 28780582ab5eb83020348dbe9eaf4d59c804870b59c0e7040122829ca197ba14
- evidence_id: source-20
  kind: database
  reference: source:ols:CHEBI24996-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A24996
  accessed_at: '2026-12-11T15:31:34.383618Z'
  support: context_only
  summary: Active native lactate identity, formula C3H5O3 and charge -1. The chemical
    identity does not independently establish a tested polymorph, enantiomer, physiological
    role or protein mechanism.
  snapshot_sha256: cf4c97c072803b3b4e961f15b4b1a638cffb367dc7909559588c1712e73bce4a
- evidence_id: source-21
  kind: database
  reference: source:ols:CHEBI29033-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29033
  accessed_at: '2026-12-11T07:55:41.601607Z'
  support: context_only
  summary: Active free iron(2+) ion identity; not an exact iron-mineral phase or Fe(II)
    chelate.
  snapshot_sha256: c5c1c5b3076e0dcb8e40aaaf4c88ee49ed5c25487a72b8b15e697356d32da1ea
- evidence_id: source-22
  kind: database
  reference: source:ols:CHEBI29034-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29034
  accessed_at: '2026-12-11T07:55:42.357635Z'
  support: context_only
  summary: Active free iron(3+) ion; not an exact identity for ferric citrate, goethite,
    hematite or lepidocrocite.
  snapshot_sha256: 5205de4f7ee5b2d8fc5e5d2b20dcdb74d0e9361e177e02da26de2b071b1a30d4
- evidence_id: source-23
  kind: database
  reference: source:ncbi:AE014299-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=AE014299&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T09:35:41.414991Z'
  support: context_only
  summary: Native complete MR-1 reference genome AE014299.2 retained for new MtrABC/OmcA
    CDS and historical-primer comparison; prior Psr/Dms verification does not itself
    establish these new links.
  snapshot_sha256: 24867620ed19ec41ecc65c2cadc102116af035f94a76adbfe54b61bba78fb308
- evidence_id: source-24
  kind: database
  reference: source:ols:GO0009061-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009061
  accessed_at: '2026-12-11T14:50:01.860231Z'
  support: context_only
  summary: Active general anaerobic-respiration biological-process identity; assay-specific
    metal context remains separate.
  snapshot_sha256: c34b7b45704d3ef30b8d30ad475b731f9469ab6b3b8969ca33b1bf8ae0360d91
- evidence_id: source-25
  kind: database
  reference: source:ols:CHEBI30089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089
  accessed_at: '2026-12-11T06:18:51.240490Z'
  support: context_only
  summary: Active acetate identity, C2H3O2 and charge minus one, used to identify
    the donor in the GS-15 culture experiments without specifying its oxidation enzymes.
  snapshot_sha256: c746bb01aa92fe3e7dec17634cd63447c02d30c64dcbee8968d1b0fd225cc37a
assessments:
- assessment_id: gs15-iron-growth
  area: graph
  topic: Parent edges0-4 and donor edge10; iron edges0-5
  outcome: supported
  summary: All nine native scanned pages establish GS-15 acetate loss, Fe(II), carbon
    measurements and cell growth. Amorphic oxide and ferric citrate are separate assays;
    citrate-only controls are negative. Magnetite and later vivianite demonstrate
    why Fe(II) is an operational pool rather than always a dissolved free ion. Table1
    carbon balance permits biomass incorporation. The historical isolate is not silently
    assigned to PCA, and direct energetic/protein mechanisms remain unresolved.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  evidence_ids:
  - source-15
- assessment_id: gs15-manganese-growth
  area: graph
  topic: Parent edges5-10; manganese edges0-5
  outcome: supported
  summary: Native Figure5, Methods and Results support acetate-coupled MnO2 reduction
    and growth, uninoculated controls and sustained transfers. Acid-extracted Mn(II)
    includes rhodochrosite; material from three counted cultures is pooled for Mn
    measurement. Nitrate-grown inoculum was used after nitrate depletion. Birnessite-like
    preparation and carbonate precipitation are explicit, and no purified terminal
    reductase or ATP yield is inferred.
  target_ids:
  - traitmech:000039
  - traitmech:000108
  evidence_ids:
  - source-15
- assessment_id: mtrcab-assembly-transfer
  area: graph
  topic: Parent edge11 and iron edge6; MtrCAB complex examples
  outcome: supported
  summary: Purification and sedimentation support the three-component complex. Proteoliposome
    experiments establish transmembrane exchange with artificial internal methyl viologen.
    Native selected Figures1-4 were inspected. MtrA/B deletion phenotypes also change
    localization/assembly; they do not isolate catalytic necessity. Three accessions
    denote separate reference components, not one whole-complex sequence.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  evidence_ids:
  - source-9
  - source-13
  - source-5
  - source-6
  - source-23
- assessment_id: iron-substrate-product-specificity
  area: graph
  topic: Parent edges11-13; iron edges6-8
  outcome: supported
  summary: White main text, Table1 and selected native Figures1/3/4 distinguish outward
    MtrC and protected MtrA, ferric citrate versus goethite, and measured aqueous
    Fe(II). MtrAB retains soluble ferric-citrate exchange but MtrC absence/removal
    blocks the tested goethite reaction. Main text describes donor-leakage/reductant
    controls whose supplemental plots remain uninspected. Replicate SD does not establish
    preparation independence; caption/Methods discrepancies remain explicit.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  evidence_ids:
  - source-10
  - source-14
- assessment_id: terminal-arm-versus-respiration
  area: graph
  topic: Parent edge14, iron edge9 and manganese edge10
  outcome: supported
  summary: Native cellular perturbations connect terminal metal reduction to the trait
    context, while GS-15 independently supplies growth-coupled physiology. Reconstitution
    and whole-cell kinetics alone do not establish growth yield or a full energy-conserving
    chain. No Shewanella protein is assigned to GS-15 and no universal MtrCAB pathway
    is asserted.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  evidence_ids:
  - source-9
  - source-13
  - source-2
  - source-15
- assessment_id: manganese-component-contributions
  area: graph
  topic: Manganese edges6-10 and MtrC/OmcA nodes
  outcome: supported
  summary: Myers native main text, tables and selected Figures1/2/7/8/9 support partial
    mutant phenotypes. Historical OmcB is MtrC; omcB mutants redistribute other cytochromes.
    The direct filtered-Mn(II) assay uses lactate plus formate, two parallel independent
    experiments and range bars. Rate and endpoint are distinct, and residual activity
    may include iron cycling. Newton supplies a separate partial in-frame phenotype;
    PV-4 complementation is not MR-1 rescue, and table/prose/replication discrepancies
    prevent a pooled exact effect.
  target_ids:
  - traitmech:000108
  evidence_ids:
  - source-2
  - source-12
  - source-3
- assessment_id: boundary-evidence
  area: graph
  topic: 'Scope: inherited background citation, double deletion and engineered truncation'
  outcome: supported
  summary: Gorby2006 double mtrC/omcA and secretion-mutant Fe(II) endpoints do not
    establish individual-MtrC necessity or growth yield. The official correction changes
    current units, not iron values. Morales-Florez2025 truncation processing, assembly,
    substrate-dependent whole-cell phenotypes and overexpression are distinguished
    from native contact-site or manganese proof. Detailed scope and uninspected figures/supplements
    remain explicit.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  evidence_ids:
  - source-1
  - source-11
  - source-4
- assessment_id: protein-reference-identity
  area: grounding
  topic: All8 example declarations representing4 unique MR-1 proteins
  outcome: supported
  summary: Current unreviewed PE1 MtrA/B/C/OmcA entries use reference proteome UP000008186
    and match complete AE014299.2 CDS translations and MD5s. Twelve printed binding
    sequences match uniquely after removing printed engineered tails; A5 and B5 disagree
    and are not repaired. Nineteen identified N-terminal OmcB residues match MtrC,
    while the initial experimental X stays unidentified. Reference identity is not
    full construct or stock certification.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  evidence_ids:
  - source-5
  - source-6
  - source-23
  - source-2
  - source-12
- assessment_id: semantic-boundaries
  area: grounding
  topic: Exact acetate/MnO2, operational metal pools and reviewed protein labels
  outcome: supported
  summary: Acetate and manganese dioxide have active exact chemical identities. MnO2
    does not specify polymorph; free Fe(III), Fe(II) and Mn(II) terms do not identify
    the full assay pools. Native IPR020014 includes OmcA/MtrC/MtrF and is broader
    than each named protein or complete MtrCAB. General GO anaerobic respiration and
    exact-label searches provide context without forcing narrow process equivalence
    or proving ontology absence.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  evidence_ids:
  - source-19
  - source-25
  - source-8
  - source-22
  - source-21
  - source-7
  - source-24
  - source-18
- assessment_id: provenance-and-products
  area: provenance
  topic: 25 selected sources,47 checked excerpt occurrences, guarded history and generated
    artifacts
  outcome: supported
  summary: Original native publication/database objects are distinguished from processed
    Hartshorne/White/correction extracts and task-created image ZIPs. All21 selected
    native images/pages were inspected; the Hartshorne package contains main Figures1-4
    despite its legacy identifier. Invalid/failed acquisition bodies and unassessed
    leads are excluded. Original/object/record/receipt hashes establish local durability
    with pending publication, not verified Drive sharing. All three guarded records,
    history and exact generated scientific fields passed the declared checks.
  target_ids:
  - traitmech:000039
  - traitmech:000031
  - traitmech:000108
  evidence_ids:
  - source-15
  - source-9
  - source-13
  - source-10
  - source-14
  - source-2
  - source-12
  - source-3
  - source-1
  - source-11
  - source-4
  - source-5
findings: []
actions: []
links:
- research/metal-respiration-causal-research-2026-12-11.md
- research/metal-respiration-causal-sources-2026-12-11.json
- history/records/dissimilatory_metal_reduction/2026-12-11T154557Z-codex-81736a.yaml
- history/records/dissimilatory_iron_reduction/2026-12-11T154600Z-codex-8d8c33.yaml
- history/records/dissimilatory_manganese_reduction/2026-12-11T154602Z-codex-453281.yaml
- history/records/electron_transfer/2026-12-11T154939Z-codex-4964e2.yaml
limitations:
- GS-15 growth and MR-1 protein experiments are separate branches. Historical GS-15
  is not equated with retained Geobacter sulfurreducens PCA; definitions, hierarchy,
  REVIEWED status and non-MR-1 canonical examples remain outside comprehensive revalidation.
- Iron and manganese product pools include extraction, complexation or precipitation.
  A free-ion identity and universal dissolved-product assertion would overstate the
  assay. MnO2 grounding does not certify mineral polymorph, crystallinity or particle
  surface.
- MtrCAB proteoliposomes establish an artificial-donor terminal activity, not a complete
  native electron chain or growth/ATP yield. MtrC is required for the tested goethite
  exchange, but MtrAB retains soluble ferric-citrate exchange.
- Native MtrA/B deletion phenotypes include assembly/localization effects. Native
  OmcB/MtrC insertion mutants also mislocalize other cytochromes and retain manganese
  reduction; component contribution is distinct from isolated direct catalysis or
  universal necessity.
- Myers manganese kinetics use mixed lactate/formate medium, two parallel experiments
  and range bars. The approximately25percent rate result is not the Figure9 endpoint
  ratio; residual activity may include iron cycling.
- Newton Table3/prose relative activities and Fe-assay replication descriptions disagree;
  PV-4 complementation is not an MR-1 rescue. Mn remaining-oxidant and direct Mn(II)
  measurements are distinct.
- Gorby double-deletion and secretion-mutant endpoints do not establish individual-MtrC
  necessity. The official correction changes current units; it leaves the Fe(II) endpoint
  values unchanged.
- Morales-Florez engineered truncation processing, substrate-specific requirements,
  overexpression and cross-species structures are not direct native binding-site or
  manganese evidence. Figures, supplements, raw structures and full constructs were
  not assessed.
- Four complete reference CDSs and native protein MD5s match. Twelve printed primer
  binding sequences match uniquely, while A5 and B5 disagree with the reference. The
  initial unidentified N-terminal residue remains unidentified. These checks do not
  certify experimental stocks or full constructs.
- All nine Lovley main page images were assessed. Selected Myers, Hartshorne and White
  main figures were viewed; the Hartshorne package name contains supplement but only
  main Figures1-4 are present. Other figures, supplements and raw data remain outside
  the specified scope.
- Hartshorne/White main text and the Gorby correction are processed extracts, distinguished
  from native originals. Download interstitials/CAPTCHA and failed requests are excluded.
  Myers1988 remains an abstract-level access lead and supports no new edge.
- Exact-label ontology searches are bounded. Broad families and free-ion terms are
  not forced into exact identities. Hydrogen, flavin, community methane and other
  organismal routes remain OPEN rather than denied.
- Forty-seven edge/example excerpt occurrences use checked short fragments; repeated
  fragments across related records are not independent evidence. The three inherited
  record-level missing-snippet warnings are unchanged.
- All selected library objects/records/receipts are checked for local durability.
  Pending/deferred publication is not verified Drive sharing. This is author self-assessment
  without independent or human scientific approval.
- A live shared-accession audit exposed stale Q8EG34 entry_version126 in Electron
  transfer. Its entry version and retrieval date were guardedly refreshed with separate
  history; that record is not added to the scientifically completed cohort. The failed
  initial audit and subsequent rerun are retained.
tags:
- microbiology
- metal-respiration
- iron
- manganese
- mtrcab
- primary-evidence
```
