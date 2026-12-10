# Representative Bacillus mechanism for expansion-driven sliding

- Review: 20261210T230516Z-bacillus-matrix-assisted-sliding
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T21:53:18Z
- Finished UTC: 2026-12-10T23:05:16Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Primary perturbation, rescue and imaging evidence supports a representative Bacillus surfactin/EPS/TasA/BslA contribution graph with explicit strain, construct and biophysical limits.

## Scope And Provenance

All eight nodes, ten edges, three sequence-matched reference examples, the new qualified NCIB3610 phenotype example and updated mechanism discussion.

Selection: The record lacked a graph and deferred protein-resolved mechanism and example curation. Its definition already distinguished colony-generated expansion from gravity-only droplet movement.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 52cda45d06ff21a15091eed4601480d9a593dfae.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000703 | data/traits/morphology/expansion_driven_sliding_motility.yaml | maintained | expansion-driven sliding motility |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| audit-graphs | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| audit-graph-protein-taxa | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| audit-predicate-domains | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| audit-snippets | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| audit-uniprot | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| ground-nodes | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| ground-predicates | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| audit-proposals | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| check-biolink-coverage | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| gen-pages | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| gen-priority-dashboard | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| gen-discussions-data | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| validate-history | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| validate-products | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| audit-writers | passed | True | traitmech:000703 | Maintained command passed; structural validation is distinct from scientific adjudication. Derived discussion generation used the pinned shared-tool revision. |
| Full repository QC | passed | True | traitmech:000703 | Full QC passed on the exact committed source revision inspected here. |
| Committed review inputs | passed | True | traitmech:000703 | All inspected public input hashes match committed blobs; selected originals remain private with verified manifest hashes. |
| Exact excerpts and isolated graph | passed | True | traitmech:000703 | Fifteen exact excerpts, native reference identities, full-length genome/protein equality, schema, graph, predicate, snippets, coverage and grounding were checked. Applied record equals guarded preview. |
| Generated scientific payloads | passed | True | traitmech:000703 | Search entry equals the maintained record; rendered graph fields agree, and other page changes are timestamps only. |

## Scientific And Domain Assessments

### Edge 9 and the canonical phenotype example

scope: supported. Targets: traitmech:000703.

MSggN NCIB3610 expansion is studied with hag and matrix/surfactin perturbations, supporting passive collective displacement rather than a diameter-only classification. S1 Table identifies an unmodified undomesticated WT lab stock; this is a strain/condition-qualified species example, not a field observation or a claim for all B. subtilis. The distinct DK1042 comI Q12L/hag background is not substituted for it. Existing gravity-only surfing exclusion and PROPOSED status remain.

### Edges 0–2: SrfAA, surfactin production and expansion

graph: supported. Targets: traitmech:000703.

The SrfAA subunit is distinguished from the entire synthesis system. Biosynthetic disruption and chemical rescue support a product-dependent contribution. MSggN mixing/imaging supports bundle development with surfactin producers; LB chemical rescue uses methanol vehicle and is concentration dependent. The 2015 S12 panel says water while its caption says NaOH. No direct catalytic assay, measured friction law, universal sufficiency or exact lipopeptide species is inferred. S4 induction concerns srfA-D, and the low-induction sectors suggesting mutations are not a clean dose-response.

### Edges 3 and 6: EPS production, bundles and expansion

graph: supported. Targets: traitmech:000703.

The node denotes matrix production, not a gene cluster misclassified as a protein. In MSggN, eps-deficient chains do not organize into the control bundles and are excluded from chimeric bundles. In LB, eps loss and inducible epsA-O support expansion, whereas externally supplied EPS fails to restore sliding despite activity in the separate S5 pellicle test. Direct side adhesion, exact polymer structure, zero sharing and a specific diffusion barrier remain unproved.

### Edges 4–5: TasA organization and later expansion

graph: supported. Targets: traitmech:000703.

The loss phenotype is partial and phase-dependent. Figures 7–9, S3 Text and S13 support localization and altered loop geometry, not measured adhesion or bending stiffness. S13 line segments from five images per strain are not independent biological replicates. S14 induction restores expansion extent at 0.05 mM IPTG or above but not normal dendritic morphology; overproduction does not enhance expansion. DR40 fluorescence is a tagged construct, and independent functional rescue of that tag was not established. TasA is not strictly required for every bundle.

### Edge 7: BslA in DK1042 hag material

graph: supported. Targets: traitmech:000703.

Deletion and induced expression support the contribution. The external rescue preparation is an E. coli BL21 lysate with a truncated pGEX_TEV_BslA42–182 construct; it is not purified full-length native protein. Rescue is partial and lost after tenfold dilution. S6 pellicle activity does not demonstrate complete sliding rescue. Main Figure 1 marks WT/bslA coculture smaller than WT-control despite the Results wording. Construct numbering is not silently reconciled to the current 181-residue reference. Hydrophobic-coat mechanics, diffusion and private benefits remain unresolved.

### Edge 8: bundle organization and outward expansion

graph: supported. Targets: traitmech:000703.

Figures 8–9 show extending filament loops and altered organization in impaired backgrounds; the source reports a time-lapse sequence. The raw movie was not reanalysed. The model is phenomenological and does not independently measure force, a bending modulus or sufficiency of each local interaction. This qualified contribution belongs to the MSggN system and is not transferred to every LB colony or mycobacterial digitate protrusion.

### Three whole-protein references and reviewed-label-only semantic identities

grounding: supported. Targets: traitmech:000703.

Reviewed P27206 (175/4), P54507 (120/1) and P71014 (130/2) are strain 168 entries, taxon 224308. Complete translations from NCIB3610 CP020102.1 exactly match all 3,587, 261 and 181 residues of those references; source loci and GenBank protein IDs are recorded. Equality does not certify study stocks, tagged/truncated constructs, whole-genome identity or the strain 168 phenotype. IPR010060 and IPR023833 are domains; IPR022121 and IPR034650 are broader families. No domain, protease activity, fungal hydrophobin equivalence or BslB paralog is substituted for an exact whole-protein role.

### Independent context and unresolved hydraulic mechanism

scope: supported. Targets: traitmech:000703.

Fall (2006) provides independent engineered-DS64 context; its KtrAB phenotype is growth-confounded and lacks complementation, so no transporter-specific edge was added. Its 18/24-hour discrepancy is retained. Pollitt (2025) supports a hydraulic interpretation under gel/humidity-sensitive conditions, not direct force measurement or a proven absence of growth. Pellicle removal does not stop extension. Supplementary mass matches are tentative, and conventional circular-colony GPL genetics are not transferred to this digitate mechanism. A bounded Bacillus graph does not claim complete microbial mechanistic coverage.

### Original sources, access and actual receipts

provenance: supported. Targets: traitmech:000703.

Forty-one selected originals and actual import receipts are hash-verified. Pending publication is not called shared. Jautzus (2022) materials retain unknown rights because no open license was established. Failed archive/direct responses were rejected before publisher/valid-archive fallback; one catalog timeout and generic failures are not proof of source absence. Only the selected Pollitt DOCX, not the entire archive of unselected movies, was registered. No paid calls, author contact or independent sign-off occurred.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1186/1471-2180-6-31; https://pmc.ncbi.nlm.nih.gov/articles/PMC1501027/ | context_only | Original primary scientific text and captions read; bibliographic metadata verified. Actual main and supplementary panel inspection is bounded in the linked research note. Native metadata is not independent causal evidence. |
| source-2 | source:europepmc:fall2006-sliding-core-json; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1186%2F1471-2180-6-31&amp;resultType=core&amp;format=json | context_only | Original primary scientific text and captions read; bibliographic metadata verified. Actual main and supplementary panel inspection is bounded in the linked research note. Native metadata is not independent causal evidence. |
| source-3 | doi:10.1371/journal.pbio.1002141; https://pmc.ncbi.nlm.nih.gov/articles/PMC4403855/ | supports | Original primary scientific text and captions read; bibliographic metadata verified. Actual main and supplementary panel inspection is bounded in the linked research note. Native metadata is not independent causal evidence. |
| source-4 | source:europepmc:vangestel2015-sliding-core-json; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1371%2FJOURNAL.PBIO.1002141&amp;resultType=core&amp;format=json | context_only | Original primary scientific text and captions read; bibliographic metadata verified. Actual main and supplementary panel inspection is bounded in the linked research note. Native metadata is not independent causal evidence. |
| source-5 | doi:10.1038/s41396-022-01279-8; https://pmc.ncbi.nlm.nih.gov/articles/PMC9477810/ | supports | Original primary scientific text and captions read; bibliographic metadata verified. Actual main and supplementary panel inspection is bounded in the linked research note. Native metadata is not independent causal evidence. |
| source-6 | source:europepmc:jautzus2022-sliding-core-json; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1038%2FS41396-022-01279-8&amp;resultType=core&amp;format=json | context_only | Original primary scientific text and captions read; bibliographic metadata verified. Actual main and supplementary panel inspection is bounded in the linked research note. Native metadata is not independent causal evidence. |
| source-7 | doi:10.1111/1758-2229.70214; https://pmc.ncbi.nlm.nih.gov/articles/PMC12568390/ | context_only | Original primary scientific text and captions read; bibliographic metadata verified. Actual main and supplementary panel inspection is bounded in the linked research note. Native metadata is not independent causal evidence. |
| source-8 | source:europepmc:pollitt2025-sliding-core-json; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1111%2F1758-2229.70214&amp;resultType=core&amp;format=json | context_only | Original primary scientific text and captions read; bibliographic metadata verified. Actual main and supplementary panel inspection is bounded in the linked research note. Native metadata is not independent causal evidence. |
| source-9 | source:pmc:pbio.1002141.g001; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9db6/4403855/4c02c6487e8a/pbio.1002141.g001.jpg | supports | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-10 | source:pmc:pbio.1002141.g002; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9db6/4403855/32b69fcf2508/pbio.1002141.g002.jpg | supports | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-11 | source:pmc:pbio.1002141.g006; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9db6/4403855/7cb272c63a16/pbio.1002141.g006.jpg | supports | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-12 | source:pmc:pbio.1002141.g007; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9db6/4403855/9cc216298b4e/pbio.1002141.g007.jpg | supports | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-13 | source:pmc:pbio.1002141.g008; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9db6/4403855/eb70ade25f0f/pbio.1002141.g008.jpg | supports | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-14 | source:pmc:pbio.1002141.g009; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9db6/4403855/1398f64a466b/pbio.1002141.g009.jpg | supports | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-15 | source:pmc:41396_2022_1279_Fig1_HTML; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a8f9/9477810/9a6ce2417373/41396_2022_1279_Fig1_HTML.jpg | supports | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-16 | source:pmc:41396_2022_1279_Fig2_HTML; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a8f9/9477810/f2d0e87248f8/41396_2022_1279_Fig2_HTML.jpg | supports | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-17 | source:pmc:41396_2022_1279_Fig3_HTML; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a8f9/9477810/23b16792c886/41396_2022_1279_Fig3_HTML.jpg | supports | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-18 | source:pmc:41396_2022_1279_Fig4_HTML; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a8f9/9477810/477b53e3f4e3/41396_2022_1279_Fig4_HTML.jpg | supports | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-19 | source:pmc:1471-2180-6-31-1; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad25/1501027/decc7460f313/1471-2180-6-31-1.jpg | context_only | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-20 | source:pmc:1471-2180-6-31-2; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad25/1501027/992762d094c4/1471-2180-6-31-2.jpg | context_only | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-21 | source:pmc:1471-2180-6-31-3; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad25/1501027/b511380ef33f/1471-2180-6-31-3.jpg | context_only | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-22 | source:pmc:EMI4-17-e70214-g006; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3821/12568390/7be34388402e/EMI4-17-e70214-g006.jpg | context_only | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-23 | source:pmc:EMI4-17-e70214-g005; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3821/12568390/2124fd92fdce/EMI4-17-e70214-g005.jpg | context_only | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-24 | source:pmc:EMI4-17-e70214-g003; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3821/12568390/e757da38a190/EMI4-17-e70214-g003.jpg | context_only | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-25 | source:pmc:EMI4-17-e70214-g001; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3821/12568390/570b3753312f/EMI4-17-e70214-g001.jpg | context_only | All panels of this selected main figure were visually inspected against the original main text, captions and Methods. No movie analysis claimed. |
| source-26 | source:uniprot:sliding-reviewed-regulators-json; https://rest.uniprot.org/uniprotkb/search?query=%28taxonomy_id%3A1423%29+AND+%28gene%3AtasA+OR+gene%3AbslA+OR+gene%3AsrfAA%29+AND+%28reviewed%3Atrue%29&amp;format=json&amp;size=500 | context_only | Selected native identity and semantic annotations inspected. The proteome search contains sixteen results; only the three relevant NCIB3610 assemblies were adjudicated. Empty bounded protein queries do not prove absence. Native metadata is not primary sliding role evidence. |
| source-27 | source:uniprot:sliding-3610-regulators-json; https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3A3610%29+AND+%28gene%3AtasA+OR+gene%3AbslA+OR+gene%3AsrfAA%29&amp;format=json&amp;size=500 | context_only | Selected native identity and semantic annotations inspected. The proteome search contains sixteen results; only the three relevant NCIB3610 assemblies were adjudicated. Empty bounded protein queries do not prove absence. Native metadata is not primary sliding role evidence. |
| source-28 | source:uniprot:sliding-3610-proteomes-json; https://rest.uniprot.org/proteomes/search?query=3610&amp;format=json&amp;size=500 | context_only | Selected native identity and semantic annotations inspected. The proteome search contains sixteen results; only the three relevant NCIB3610 assemblies were adjudicated. Empty bounded protein queries do not prove absence. Native metadata is not primary sliding role evidence. |
| source-29 | source:uniprot:sliding-3610-proteome-regulators-json; https://rest.uniprot.org/uniprotkb/search?query=%28proteome%3AUP000189813+OR+proteome%3AUP000306535%29+AND+%28gene%3AtasA+OR+gene%3AbslA+OR+gene%3AsrfAA%29&amp;format=json&amp;size=500 | context_only | Selected native identity and semantic annotations inspected. The proteome search contains sixteen results; only the three relevant NCIB3610 assemblies were adjudicated. Empty bounded protein queries do not prove absence. Native metadata is not primary sliding role evidence. |
| source-30 | source:interpro:IPR034650-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR034650/ | context_only | Selected native identity and semantic annotations inspected. The proteome search contains sixteen results; only the three relevant NCIB3610 assemblies were adjudicated. Empty bounded protein queries do not prove absence. Native metadata is not primary sliding role evidence. |
| source-31 | source:interpro:IPR022121-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR022121/ | context_only | Selected native identity and semantic annotations inspected. The proteome search contains sixteen results; only the three relevant NCIB3610 assemblies were adjudicated. Empty bounded protein queries do not prove absence. Native metadata is not primary sliding role evidence. |
| source-32 | source:interpro:IPR023833-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023833/ | context_only | Selected native identity and semantic annotations inspected. The proteome search contains sixteen results; only the three relevant NCIB3610 assemblies were adjudicated. Empty bounded protein queries do not prove absence. Native metadata is not primary sliding role evidence. |
| source-33 | source:interpro:IPR010060-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010060/ | context_only | Selected native identity and semantic annotations inspected. The proteome search contains sixteen results; only the three relevant NCIB3610 assemblies were adjudicated. Empty bounded protein queries do not prove absence. Native metadata is not primary sliding role evidence. |
| source-34 | source:pmc:pbio.1002141.s020; https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1002141.s020&amp;type=supplementary | supports | Original DOCX text/tables inspected through OOXML; selected embedded source images inspected without claiming rendered document pages. All panels of the three selected PLOS supplementary TIFFs were inspected. Pollitt Methods and captions were read; S1-S2 embedded images were viewed. Other Pollitt supplementary images and raw movies are not claimed inspected. |
| source-35 | source:pmc:pbio.1002141.s024; https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1002141.s024&amp;type=supplementary | supports | Original DOCX text/tables inspected through OOXML; selected embedded source images inspected without claiming rendered document pages. All panels of the three selected PLOS supplementary TIFFs were inspected. Pollitt Methods and captions were read; S1-S2 embedded images were viewed. Other Pollitt supplementary images and raw movies are not claimed inspected. |
| source-36 | source:pmc:pbio.1002141.s013; https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1002141.s013&amp;type=supplementary | supports | Original DOCX text/tables inspected through OOXML; selected embedded source images inspected without claiming rendered document pages. All panels of the three selected PLOS supplementary TIFFs were inspected. Pollitt Methods and captions were read; S1-S2 embedded images were viewed. Other Pollitt supplementary images and raw movies are not claimed inspected. |
| source-37 | source:pmc:pbio.1002141.s014; https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1002141.s014&amp;type=supplementary | supports | Original DOCX text/tables inspected through OOXML; selected embedded source images inspected without claiming rendered document pages. All panels of the three selected PLOS supplementary TIFFs were inspected. Pollitt Methods and captions were read; S1-S2 embedded images were viewed. Other Pollitt supplementary images and raw movies are not claimed inspected. |
| source-38 | source:pmc:pbio.1002141.s015; https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1002141.s015&amp;type=supplementary | supports | Original DOCX text/tables inspected through OOXML; selected embedded source images inspected without claiming rendered document pages. All panels of the three selected PLOS supplementary TIFFs were inspected. Pollitt Methods and captions were read; S1-S2 embedded images were viewed. Other Pollitt supplementary images and raw movies are not claimed inspected. |
| source-39 | source:pmc:EMI4-17-e70214-s004; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12568390/supplementaryFiles | context_only | Original DOCX text/tables inspected through OOXML; selected embedded source images inspected without claiming rendered document pages. All panels of the three selected PLOS supplementary TIFFs were inspected. Pollitt Methods and captions were read; S1-S2 embedded images were viewed. Other Pollitt supplementary images and raw movies are not claimed inspected. |
| source-40 | source:pmc:41396_2022_1279_MOESM1_ESM; https://static-content.springer.com/esm/art%3A10.1038%2Fs41396-022-01279-8/MediaObjects/41396_2022_1279_MOESM1_ESM.pdf | supports | All fourteen supplementary PDF text pages read. Original pages 1, 10, 11 and 12 visually inspected, including the strain table and S4-S6 controls. Publisher copyright is retained; no open license established. |
| source-41 | source:ena:CP020102-embl; https://www.ebi.ac.uk/ena/browser/api/embl/CP020102 | context_only | ENA CP020102.1 source qualifiers and selected srfAA, tasA and yuaB CDS records inspected. Exact full-length translations compared with reviewed UniProt P27206/P54507/P71014. Equality does not certify study stocks, DK1042 mutations, constructs or whole-genome identity. |

## Limits And Additional Notes

- Representative Bacillus mechanism and author self-review, not independent human sign-off or whole-corpus completion. PROPOSED status is unchanged.
- Four original main texts and Methods/captions read. Actual main figures inspected: 2015 Figures 1, 2 and 6–9; 2022 Figures 1–4; 2006 Figures 1–3; 2025 Figures 2–5. Other main figures and raw movies were not reanalysed.
- 2015 S1 Table and S3 Text DOCX contents and S12–S14 TIFFs inspected. All 14 text pages of the 2022 supplement read; actual pages 1 and 10–12 checked. Pollitt DOCX text/tables and embedded S1–S2 images viewed; other supplemental images not claimed inspected. DOCX extraction is not rendered-page inspection.
- Partial/phase-specific rescue, different media/strain backgrounds, source caption discrepancies, unverified fluorescent/truncated construct sequences and unmeasured physical parameters remain explicit.
- Three reference proteins have exact complete NCIB3610 genome sequence matches but do not certify experimental stock alleles or transfer phenotype to strain 168. All retain justified reviewed-label-only semantic grounding.
- All 41 selected source receipts were verified; their actual pending/shared status is retained in the public manifest. Original copyrighted/source files remain private.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T230516Z-bacillus-matrix-assisted-sliding
kind: record
repository: culturebotai/TraitMech
title: Representative Bacillus mechanism for expansion-driven sliding
started_at: '2026-12-10T21:53:18Z'
finished_at: '2026-12-10T23:05:16Z'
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
summary: Primary perturbation, rescue and imaging evidence supports a representative
  Bacillus surfactin/EPS/TasA/BslA contribution graph with explicit strain, construct
  and biophysical limits.
source:
  git_revision: 52cda45d06ff21a15091eed4601480d9a593dfae
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 5a8a37f4e4b6c2a330d70d30763557b28b99d7ab23c31995300591b49138fb0e
    role: context
  - path: app/dashboard/priority.json
    sha256: c827a92c92dbb9fdb8e6744a54f877874edea7b1282307490f3d008b82b8a7a6
    role: context
  - path: app/discussions/data.js
    sha256: f723a3cd719fd4f3618d1efca40981cedf8a26b5a3d5be066377934734c5775a
    role: context
  - path: data/traits/morphology/expansion_driven_sliding_motility.yaml
    sha256: 3b4956f454227f6a19f635fc138f0e8b21163120da1b02205c26c31febd391fd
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
  - path: history/records/expansion_driven_sliding_motility/2026-12-10T222642Z-codex-7315ec.yaml
    sha256: 9dfb3c3dcf556e5f51effad69cdde24753085f06e0700e0433031dd48714c612
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 945bd993d6b4c1ea52a0e6fdd827b68e90bdd9d5e02d729ab7d70696d5bb7dac
    role: context
  - path: pages/traits/morphology/expansion_driven_sliding_motility.html
    sha256: 3cbc2b52780b97b9971a513f0733eb34cf1a662bc60b7657a23591304a632c7c
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 66ec14ddfde2a0f0755a749177ad90c5c30cad327fa906ddc4fc79a4417ab70d
    role: context
  - path: research/sliding-causal-curation-2026-12-10.md
    sha256: 2a61f7aabf3642cb7c46cc9a777aa300fb803f75f2b966bd0bd3d97b618dfed6
    role: context
  - path: research/sliding-causal-sources-2026-12-10.json
    sha256: c3fda19419c43e1426fbdbf3dda690bacab45488a57b0d8a5201edcbeb8a243a
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000703
  path: data/traits/morphology/expansion_driven_sliding_motility.yaml
  label: expansion-driven sliding motility
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/expansion_driven_sliding_motility.yaml
    role: authoritative trait record
scope:
  description: All eight nodes, ten edges, three sequence-matched reference examples,
    the new qualified NCIB3610 phenotype example and updated mechanism discussion.
  selection: The record lacked a graph and deferred protein-resolved mechanism and
    example curation. Its definition already distinguished colony-generated expansion
    from gravity-only droplet movement.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000703
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Original definition, hierarchy, existing evidence and first two naming/identifier
      discussions
    reason: Read and preserved; historical ontology and letter-source claims were
      not all independently renewed in this mechanism cycle.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just audit-uniprot --merge-existing --accession P27206 --accession P54507
    --accession P71014
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed; structural validation is distinct from scientific
    adjudication. Derived discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000703
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the exact committed source revision inspected here.
  target_ids:
  - traitmech:000703
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: Committed review inputs
  status: passed
  required: true
  summary: All inspected public input hashes match committed blobs; selected originals
    remain private with verified manifest hashes.
  target_ids:
  - traitmech:000703
  command: uv run python .temp/causal-20261210/inspect_sliding_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Exact excerpts and isolated graph
  status: passed
  required: true
  summary: Fifteen exact excerpts, native reference identities, full-length genome/protein
    equality, schema, graph, predicate, snippets, coverage and grounding were checked.
    Applied record equals guarded preview.
  target_ids:
  - traitmech:000703
  command: uv run python .temp/causal-20261210/check_sliding_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: Generated scientific payloads
  status: passed
  required: true
  summary: Search entry equals the maintained record; rendered graph fields agree,
    and other page changes are timestamps only.
  target_ids:
  - traitmech:000703
  command: uv run python .temp/causal-20261210/verify_sliding_products.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1186/1471-2180-6-31
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1501027/
  accessed_at: '2026-12-10T21:56:27Z'
  support: context_only
  summary: Original primary scientific text and captions read; bibliographic metadata
    verified. Actual main and supplementary panel inspection is bounded in the linked
    research note. Native metadata is not independent causal evidence.
  snapshot_sha256: 68c800cc7f43a0933bccdeddb9c0e72721523f66231579433f066b52d7313bf7
- evidence_id: source-2
  kind: database
  reference: source:europepmc:fall2006-sliding-core-json
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1186%2F1471-2180-6-31&resultType=core&format=json
  accessed_at: '2026-12-10T21:56:26Z'
  support: context_only
  summary: Original primary scientific text and captions read; bibliographic metadata
    verified. Actual main and supplementary panel inspection is bounded in the linked
    research note. Native metadata is not independent causal evidence.
  snapshot_sha256: 5065779bec16399de7dfa515bdaae437963ab6301befc26341936a61bb36955b
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1371/journal.pbio.1002141
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4403855/
  accessed_at: '2026-12-10T21:56:37Z'
  support: supports
  summary: Original primary scientific text and captions read; bibliographic metadata
    verified. Actual main and supplementary panel inspection is bounded in the linked
    research note. Native metadata is not independent causal evidence.
  snapshot_sha256: bbd3f5afae9c9b9812e9fc925132d36e17ef1996514fd7874b00aad46a60d94a
- evidence_id: source-4
  kind: database
  reference: source:europepmc:vangestel2015-sliding-core-json
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1371%2FJOURNAL.PBIO.1002141&resultType=core&format=json
  accessed_at: '2026-12-10T21:56:37Z'
  support: context_only
  summary: Original primary scientific text and captions read; bibliographic metadata
    verified. Actual main and supplementary panel inspection is bounded in the linked
    research note. Native metadata is not independent causal evidence.
  snapshot_sha256: 64559ab0554431dfc6186d8406c5a9a59b86ab32f5ba44f9ce4318d821ffedac
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1038/s41396-022-01279-8
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9477810/
  accessed_at: '2026-12-10T21:56:38Z'
  support: supports
  summary: Original primary scientific text and captions read; bibliographic metadata
    verified. Actual main and supplementary panel inspection is bounded in the linked
    research note. Native metadata is not independent causal evidence.
  snapshot_sha256: bfdcb35a121b0c90d4d5d507afaa778ec88e1c51dfe63aecd7f0699ba01149f3
- evidence_id: source-6
  kind: database
  reference: source:europepmc:jautzus2022-sliding-core-json
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1038%2FS41396-022-01279-8&resultType=core&format=json
  accessed_at: '2026-12-10T21:56:38Z'
  support: context_only
  summary: Original primary scientific text and captions read; bibliographic metadata
    verified. Actual main and supplementary panel inspection is bounded in the linked
    research note. Native metadata is not independent causal evidence.
  snapshot_sha256: 68881c98afcb6929fd5c203efc83240404724d2bd49cd204b6cfafa76ba69405
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1111/1758-2229.70214
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC12568390/
  accessed_at: '2026-12-10T21:56:39Z'
  support: context_only
  summary: Original primary scientific text and captions read; bibliographic metadata
    verified. Actual main and supplementary panel inspection is bounded in the linked
    research note. Native metadata is not independent causal evidence.
  snapshot_sha256: c417a300bfb0108c4c0a357efe185d8ded1d4fdd2fabdb7ee408702e0b57e507
- evidence_id: source-8
  kind: database
  reference: source:europepmc:pollitt2025-sliding-core-json
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1111%2F1758-2229.70214&resultType=core&format=json
  accessed_at: '2026-12-10T21:56:39Z'
  support: context_only
  summary: Original primary scientific text and captions read; bibliographic metadata
    verified. Actual main and supplementary panel inspection is bounded in the linked
    research note. Native metadata is not independent causal evidence.
  snapshot_sha256: 077d8265dfdb5d80d8de0701cde0c446a22c3b10f7f76e84dca5201a4a700805
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:pbio.1002141.g001
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9db6/4403855/4c02c6487e8a/pbio.1002141.g001.jpg
  accessed_at: '2026-12-10T22:04:34Z'
  support: supports
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: ff1ca01ead5d131a1a05e924eacb0d95836de52034d11dc88c0f1bdefb3307fb
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:pbio.1002141.g002
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9db6/4403855/32b69fcf2508/pbio.1002141.g002.jpg
  accessed_at: '2026-12-10T22:04:35Z'
  support: supports
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: a4e3a4e9cfc1bd8942b13ecca840ab00867e2e2a58b82bad4a7d3fd4cf192e28
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:pbio.1002141.g006
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9db6/4403855/7cb272c63a16/pbio.1002141.g006.jpg
  accessed_at: '2026-12-10T22:04:35Z'
  support: supports
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: ad466d4812d286303081d448ce38f42c42c71bb063551ad464bf1bd12a396aaf
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:pbio.1002141.g007
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9db6/4403855/9cc216298b4e/pbio.1002141.g007.jpg
  accessed_at: '2026-12-10T22:04:35Z'
  support: supports
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: 9ba12487bba0d6835166e6984535ea2170216837347b1dbc318c3cad3ac6f69b
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:pbio.1002141.g008
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9db6/4403855/eb70ade25f0f/pbio.1002141.g008.jpg
  accessed_at: '2026-12-10T22:04:36Z'
  support: supports
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: 36bc680384cd46109e09a4fc0cd22487ab177d32bcc09bfcc57a14f0147b7ed6
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:pbio.1002141.g009
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9db6/4403855/1398f64a466b/pbio.1002141.g009.jpg
  accessed_at: '2026-12-10T22:04:36Z'
  support: supports
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: 1d910305f7feb1db8ddc7a85ab887a5307ac319f15e2251f6e73d7ac161adb0c
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:41396_2022_1279_Fig1_HTML
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a8f9/9477810/9a6ce2417373/41396_2022_1279_Fig1_HTML.jpg
  accessed_at: '2026-12-10T22:04:37Z'
  support: supports
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: 7a167b25b685c655407cdad11fa96eab1859432d41df44816a52dc7ed5525c69
- evidence_id: source-16
  kind: primary_source
  reference: source:pmc:41396_2022_1279_Fig2_HTML
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a8f9/9477810/f2d0e87248f8/41396_2022_1279_Fig2_HTML.jpg
  accessed_at: '2026-12-10T22:04:37Z'
  support: supports
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: 9c8470c2f98cfa4a4dd015008d350ee8e3af602f41a9c900721811b57ffd5318
- evidence_id: source-17
  kind: primary_source
  reference: source:pmc:41396_2022_1279_Fig3_HTML
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a8f9/9477810/23b16792c886/41396_2022_1279_Fig3_HTML.jpg
  accessed_at: '2026-12-10T22:04:37Z'
  support: supports
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: 309a6cd8f14a576c7145f8912868fc918d50ab24c797e94cee92640979c62453
- evidence_id: source-18
  kind: primary_source
  reference: source:pmc:41396_2022_1279_Fig4_HTML
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a8f9/9477810/477b53e3f4e3/41396_2022_1279_Fig4_HTML.jpg
  accessed_at: '2026-12-10T22:04:38Z'
  support: supports
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: b210b70d0a4b2fa38156fa3f778b86288dd6f8e6ab86b7813c3ee31d2223b69d
- evidence_id: source-19
  kind: primary_source
  reference: source:pmc:1471-2180-6-31-1
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad25/1501027/decc7460f313/1471-2180-6-31-1.jpg
  accessed_at: '2026-12-10T22:04:38Z'
  support: context_only
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: d239e2b83972f8cfb96cb5e7d8435a5d6e788e26c9d796bcac7ffdcba44276e3
- evidence_id: source-20
  kind: primary_source
  reference: source:pmc:1471-2180-6-31-2
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad25/1501027/992762d094c4/1471-2180-6-31-2.jpg
  accessed_at: '2026-12-10T22:04:38Z'
  support: context_only
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: 7c2d99b26ecb6a440a89a3438ab37e183ad42d8492e7a210c9a6d95f77377f19
- evidence_id: source-21
  kind: primary_source
  reference: source:pmc:1471-2180-6-31-3
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad25/1501027/b511380ef33f/1471-2180-6-31-3.jpg
  accessed_at: '2026-12-10T22:04:39Z'
  support: context_only
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: 422867fca96e8478fde1ba0d160e62a0f5e8cfc0a174108977d3f2e6b17d2fc9
- evidence_id: source-22
  kind: primary_source
  reference: source:pmc:EMI4-17-e70214-g006
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3821/12568390/7be34388402e/EMI4-17-e70214-g006.jpg
  accessed_at: '2026-12-10T22:04:39Z'
  support: context_only
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: 4bad0bad8eba5c52d6dfb20c99607d1d1a8d149d4ed9fd9176956599cae11ea3
- evidence_id: source-23
  kind: primary_source
  reference: source:pmc:EMI4-17-e70214-g005
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3821/12568390/2124fd92fdce/EMI4-17-e70214-g005.jpg
  accessed_at: '2026-12-10T22:04:40Z'
  support: context_only
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: 303619b43dfd9d6b3463f292b06f11d55f8cc0a3b111e47fa29934ef4ce17c85
- evidence_id: source-24
  kind: primary_source
  reference: source:pmc:EMI4-17-e70214-g003
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3821/12568390/e757da38a190/EMI4-17-e70214-g003.jpg
  accessed_at: '2026-12-10T22:04:40Z'
  support: context_only
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: b538545248e3a61eee49e1d550ad6ee1b3c142c768e9b00b2e5bdb88622ee37e
- evidence_id: source-25
  kind: primary_source
  reference: source:pmc:EMI4-17-e70214-g001
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3821/12568390/570b3753312f/EMI4-17-e70214-g001.jpg
  accessed_at: '2026-12-10T22:04:40Z'
  support: context_only
  summary: All panels of this selected main figure were visually inspected against
    the original main text, captions and Methods. No movie analysis claimed.
  snapshot_sha256: 7c14537cb3602af8b91bb6a2b7024ec2c20b9950b9748c5635ae8941ce233e99
- evidence_id: source-26
  kind: database
  reference: source:uniprot:sliding-reviewed-regulators-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28taxonomy_id%3A1423%29+AND+%28gene%3AtasA+OR+gene%3AbslA+OR+gene%3AsrfAA%29+AND+%28reviewed%3Atrue%29&format=json&size=500
  accessed_at: '2026-12-10T22:06:41Z'
  support: context_only
  summary: Selected native identity and semantic annotations inspected. The proteome
    search contains sixteen results; only the three relevant NCIB3610 assemblies were
    adjudicated. Empty bounded protein queries do not prove absence. Native metadata
    is not primary sliding role evidence.
  snapshot_sha256: eccb2f43f922c92a0b1713d30f52ccde955ddb21b19b60434f91e3f4b52f9b86
- evidence_id: source-27
  kind: database
  reference: source:uniprot:sliding-3610-regulators-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3A3610%29+AND+%28gene%3AtasA+OR+gene%3AbslA+OR+gene%3AsrfAA%29&format=json&size=500
  accessed_at: '2026-12-10T22:06:42Z'
  support: context_only
  summary: Selected native identity and semantic annotations inspected. The proteome
    search contains sixteen results; only the three relevant NCIB3610 assemblies were
    adjudicated. Empty bounded protein queries do not prove absence. Native metadata
    is not primary sliding role evidence.
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-28
  kind: database
  reference: source:uniprot:sliding-3610-proteomes-json
  locator: https://rest.uniprot.org/proteomes/search?query=3610&format=json&size=500
  accessed_at: '2026-12-10T22:06:43Z'
  support: context_only
  summary: Selected native identity and semantic annotations inspected. The proteome
    search contains sixteen results; only the three relevant NCIB3610 assemblies were
    adjudicated. Empty bounded protein queries do not prove absence. Native metadata
    is not primary sliding role evidence.
  snapshot_sha256: 0b6286e619c35be16b487abd9c54496e8dd3a2c648222003e6eda3ddef69d121
- evidence_id: source-29
  kind: database
  reference: source:uniprot:sliding-3610-proteome-regulators-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28proteome%3AUP000189813+OR+proteome%3AUP000306535%29+AND+%28gene%3AtasA+OR+gene%3AbslA+OR+gene%3AsrfAA%29&format=json&size=500
  accessed_at: '2026-12-10T22:10:01Z'
  support: context_only
  summary: Selected native identity and semantic annotations inspected. The proteome
    search contains sixteen results; only the three relevant NCIB3610 assemblies were
    adjudicated. Empty bounded protein queries do not prove absence. Native metadata
    is not primary sliding role evidence.
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-30
  kind: database
  reference: source:interpro:IPR034650-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR034650/
  accessed_at: '2026-12-10T22:10:01Z'
  support: context_only
  summary: Selected native identity and semantic annotations inspected. The proteome
    search contains sixteen results; only the three relevant NCIB3610 assemblies were
    adjudicated. Empty bounded protein queries do not prove absence. Native metadata
    is not primary sliding role evidence.
  snapshot_sha256: b97f876b6b93abe2dcf36b5bb53aa22861afba4c2aa1581136d9f4c5991a2453
- evidence_id: source-31
  kind: database
  reference: source:interpro:IPR022121-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR022121/
  accessed_at: '2026-12-10T22:10:02Z'
  support: context_only
  summary: Selected native identity and semantic annotations inspected. The proteome
    search contains sixteen results; only the three relevant NCIB3610 assemblies were
    adjudicated. Empty bounded protein queries do not prove absence. Native metadata
    is not primary sliding role evidence.
  snapshot_sha256: b55f4dfc03d16d6b93221457fd87d591fa27797cd246989b593bb0f48a3cdad4
- evidence_id: source-32
  kind: database
  reference: source:interpro:IPR023833-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023833/
  accessed_at: '2026-12-10T22:10:03Z'
  support: context_only
  summary: Selected native identity and semantic annotations inspected. The proteome
    search contains sixteen results; only the three relevant NCIB3610 assemblies were
    adjudicated. Empty bounded protein queries do not prove absence. Native metadata
    is not primary sliding role evidence.
  snapshot_sha256: 75d065a9c80a260d79b284429f7ebf4fee018c0a30d6bc797ef838f7286f32be
- evidence_id: source-33
  kind: database
  reference: source:interpro:IPR010060-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010060/
  accessed_at: '2026-12-10T22:10:04Z'
  support: context_only
  summary: Selected native identity and semantic annotations inspected. The proteome
    search contains sixteen results; only the three relevant NCIB3610 assemblies were
    adjudicated. Empty bounded protein queries do not prove absence. Native metadata
    is not primary sliding role evidence.
  snapshot_sha256: 12f9f3a38eebbdad6485eab55f652fbcbe3d45ce5865d72cd3cd3dcf75afd149
- evidence_id: source-34
  kind: primary_source
  reference: source:pmc:pbio.1002141.s020
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1002141.s020&type=supplementary
  accessed_at: '2026-12-10T22:14:13Z'
  support: supports
  summary: Original DOCX text/tables inspected through OOXML; selected embedded source
    images inspected without claiming rendered document pages. All panels of the three
    selected PLOS supplementary TIFFs were inspected. Pollitt Methods and captions
    were read; S1-S2 embedded images were viewed. Other Pollitt supplementary images
    and raw movies are not claimed inspected.
  snapshot_sha256: 164a543722268227d9c7c3f89b79081a20f9496df7994a912f59a7ca437bb5c5
- evidence_id: source-35
  kind: primary_source
  reference: source:pmc:pbio.1002141.s024
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1002141.s024&type=supplementary
  accessed_at: '2026-12-10T22:14:14Z'
  support: supports
  summary: Original DOCX text/tables inspected through OOXML; selected embedded source
    images inspected without claiming rendered document pages. All panels of the three
    selected PLOS supplementary TIFFs were inspected. Pollitt Methods and captions
    were read; S1-S2 embedded images were viewed. Other Pollitt supplementary images
    and raw movies are not claimed inspected.
  snapshot_sha256: 3c5d84f02c801c69105f1e68fc125b17254de627bfd01a4ede3178074669f8a2
- evidence_id: source-36
  kind: primary_source
  reference: source:pmc:pbio.1002141.s013
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1002141.s013&type=supplementary
  accessed_at: '2026-12-10T22:14:16Z'
  support: supports
  summary: Original DOCX text/tables inspected through OOXML; selected embedded source
    images inspected without claiming rendered document pages. All panels of the three
    selected PLOS supplementary TIFFs were inspected. Pollitt Methods and captions
    were read; S1-S2 embedded images were viewed. Other Pollitt supplementary images
    and raw movies are not claimed inspected.
  snapshot_sha256: 16d9ee87068230856c92a2edf076f23027951c7778451ba886625f9e1dab3b82
- evidence_id: source-37
  kind: primary_source
  reference: source:pmc:pbio.1002141.s014
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1002141.s014&type=supplementary
  accessed_at: '2026-12-10T22:14:17Z'
  support: supports
  summary: Original DOCX text/tables inspected through OOXML; selected embedded source
    images inspected without claiming rendered document pages. All panels of the three
    selected PLOS supplementary TIFFs were inspected. Pollitt Methods and captions
    were read; S1-S2 embedded images were viewed. Other Pollitt supplementary images
    and raw movies are not claimed inspected.
  snapshot_sha256: 5c02e5feeca714e52907d598b0f18a2711ef69dc294c0982c2ec893826882de8
- evidence_id: source-38
  kind: primary_source
  reference: source:pmc:pbio.1002141.s015
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1002141.s015&type=supplementary
  accessed_at: '2026-12-10T22:14:18Z'
  support: supports
  summary: Original DOCX text/tables inspected through OOXML; selected embedded source
    images inspected without claiming rendered document pages. All panels of the three
    selected PLOS supplementary TIFFs were inspected. Pollitt Methods and captions
    were read; S1-S2 embedded images were viewed. Other Pollitt supplementary images
    and raw movies are not claimed inspected.
  snapshot_sha256: e56ef53fb389aa89f5d8ece6291d6a93b5e2cf1ce3587ae38a013d8d255457aa
- evidence_id: source-39
  kind: primary_source
  reference: source:pmc:EMI4-17-e70214-s004
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12568390/supplementaryFiles
  accessed_at: '2026-12-10T22:14:18Z'
  support: context_only
  summary: Original DOCX text/tables inspected through OOXML; selected embedded source
    images inspected without claiming rendered document pages. All panels of the three
    selected PLOS supplementary TIFFs were inspected. Pollitt Methods and captions
    were read; S1-S2 embedded images were viewed. Other Pollitt supplementary images
    and raw movies are not claimed inspected.
  snapshot_sha256: 8d080a57c5b86c7676cc937df13b4a916dcbd13d5d279c2c508271ed51237ac9
- evidence_id: source-40
  kind: primary_source
  reference: source:pmc:41396_2022_1279_MOESM1_ESM
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs41396-022-01279-8/MediaObjects/41396_2022_1279_MOESM1_ESM.pdf
  accessed_at: '2026-12-10T22:16:23Z'
  support: supports
  summary: All fourteen supplementary PDF text pages read. Original pages 1, 10, 11
    and 12 visually inspected, including the strain table and S4-S6 controls. Publisher
    copyright is retained; no open license established.
  snapshot_sha256: eedaaa74b71d944cf6bc534646f7dedd4df6e1a2909efe2adb1ca64d9588a2c4
- evidence_id: source-41
  kind: database
  reference: source:ena:CP020102-embl
  locator: https://www.ebi.ac.uk/ena/browser/api/embl/CP020102
  accessed_at: '2026-12-10T22:11:17Z'
  support: context_only
  summary: ENA CP020102.1 source qualifiers and selected srfAA, tasA and yuaB CDS
    records inspected. Exact full-length translations compared with reviewed UniProt
    P27206/P54507/P71014. Equality does not certify study stocks, DK1042 mutations,
    constructs or whole-genome identity.
  snapshot_sha256: 384130355b5ca5225de0ba508c6c200822a0f96298ab55934243d7d027808c82
assessments:
- assessment_id: phenotype-boundary
  area: scope
  topic: Edge 9 and the canonical phenotype example
  outcome: supported
  summary: MSggN NCIB3610 expansion is studied with hag and matrix/surfactin perturbations,
    supporting passive collective displacement rather than a diameter-only classification.
    S1 Table identifies an unmodified undomesticated WT lab stock; this is a strain/condition-qualified
    species example, not a field observation or a claim for all B. subtilis. The distinct
    DK1042 comI Q12L/hag background is not substituted for it. Existing gravity-only
    surfing exclusion and PROPOSED status remain.
  target_ids:
  - traitmech:000703
  evidence_ids:
  - source-3
  - source-34
  - source-9
  - source-5
  - source-40
- assessment_id: surfactin-contribution
  area: graph
  topic: 'Edges 0–2: SrfAA, surfactin production and expansion'
  outcome: supported
  summary: The SrfAA subunit is distinguished from the entire synthesis system. Biosynthetic
    disruption and chemical rescue support a product-dependent contribution. MSggN
    mixing/imaging supports bundle development with surfactin producers; LB chemical
    rescue uses methanol vehicle and is concentration dependent. The 2015 S12 panel
    says water while its caption says NaOH. No direct catalytic assay, measured friction
    law, universal sufficiency or exact lipopeptide species is inferred. S4 induction
    concerns srfA-D, and the low-induction sectors suggesting mutations are not a
    clean dose-response.
  target_ids:
  - traitmech:000703
  evidence_ids:
  - source-3
  - source-5
  - source-34
  - source-40
  - source-10
  - source-36
  - source-18
- assessment_id: eps-contribution
  area: graph
  topic: 'Edges 3 and 6: EPS production, bundles and expansion'
  outcome: supported
  summary: The node denotes matrix production, not a gene cluster misclassified as
    a protein. In MSggN, eps-deficient chains do not organize into the control bundles
    and are excluded from chimeric bundles. In LB, eps loss and inducible epsA-O support
    expansion, whereas externally supplied EPS fails to restore sliding despite activity
    in the separate S5 pellicle test. Direct side adhesion, exact polymer structure,
    zero sharing and a specific diffusion barrier remain unproved.
  target_ids:
  - traitmech:000703
  evidence_ids:
  - source-3
  - source-5
  - source-34
  - source-40
  - source-11
  - source-14
  - source-18
- assessment_id: tasa-contribution
  area: graph
  topic: 'Edges 4–5: TasA organization and later expansion'
  outcome: supported
  summary: The loss phenotype is partial and phase-dependent. Figures 7–9, S3 Text
    and S13 support localization and altered loop geometry, not measured adhesion
    or bending stiffness. S13 line segments from five images per strain are not independent
    biological replicates. S14 induction restores expansion extent at 0.05 mM IPTG
    or above but not normal dendritic morphology; overproduction does not enhance
    expansion. DR40 fluorescence is a tagged construct, and independent functional
    rescue of that tag was not established. TasA is not strictly required for every
    bundle.
  target_ids:
  - traitmech:000703
  evidence_ids:
  - source-3
  - source-34
  - source-35
  - source-37
  - source-38
  - source-12
- assessment_id: bsla-contribution
  area: graph
  topic: 'Edge 7: BslA in DK1042 hag material'
  outcome: supported
  summary: Deletion and induced expression support the contribution. The external
    rescue preparation is an E. coli BL21 lysate with a truncated pGEX_TEV_BslA42–182
    construct; it is not purified full-length native protein. Rescue is partial and
    lost after tenfold dilution. S6 pellicle activity does not demonstrate complete
    sliding rescue. Main Figure 1 marks WT/bslA coculture smaller than WT-control
    despite the Results wording. Construct numbering is not silently reconciled to
    the current 181-residue reference. Hydrophobic-coat mechanics, diffusion and private
    benefits remain unresolved.
  target_ids:
  - traitmech:000703
  evidence_ids:
  - source-5
  - source-40
  - source-15
  - source-18
- assessment_id: collective-displacement
  area: graph
  topic: 'Edge 8: bundle organization and outward expansion'
  outcome: supported
  summary: Figures 8–9 show extending filament loops and altered organization in impaired
    backgrounds; the source reports a time-lapse sequence. The raw movie was not reanalysed.
    The model is phenomenological and does not independently measure force, a bending
    modulus or sufficiency of each local interaction. This qualified contribution
    belongs to the MSggN system and is not transferred to every LB colony or mycobacterial
    digitate protrusion.
  target_ids:
  - traitmech:000703
  evidence_ids:
  - source-3
  - source-13
  - source-14
- assessment_id: reference-identity
  area: grounding
  topic: Three whole-protein references and reviewed-label-only semantic identities
  outcome: supported
  summary: Reviewed P27206 (175/4), P54507 (120/1) and P71014 (130/2) are strain 168
    entries, taxon 224308. Complete translations from NCIB3610 CP020102.1 exactly
    match all 3,587, 261 and 181 residues of those references; source loci and GenBank
    protein IDs are recorded. Equality does not certify study stocks, tagged/truncated
    constructs, whole-genome identity or the strain 168 phenotype. IPR010060 and IPR023833
    are domains; IPR022121 and IPR034650 are broader families. No domain, protease
    activity, fungal hydrophobin equivalence or BslB paralog is substituted for an
    exact whole-protein role.
  target_ids:
  - traitmech:000703
  evidence_ids:
  - source-26
  - source-28
  - source-41
  - source-33
  - source-32
  - source-31
  - source-30
- assessment_id: open-physical-mechanisms
  area: scope
  topic: Independent context and unresolved hydraulic mechanism
  outcome: supported
  summary: Fall (2006) provides independent engineered-DS64 context; its KtrAB phenotype
    is growth-confounded and lacks complementation, so no transporter-specific edge
    was added. Its 18/24-hour discrepancy is retained. Pollitt (2025) supports a hydraulic
    interpretation under gel/humidity-sensitive conditions, not direct force measurement
    or a proven absence of growth. Pellicle removal does not stop extension. Supplementary
    mass matches are tentative, and conventional circular-colony GPL genetics are
    not transferred to this digitate mechanism. A bounded Bacillus graph does not
    claim complete microbial mechanistic coverage.
  target_ids:
  - traitmech:000703
  evidence_ids:
  - source-1
  - source-7
  - source-19
  - source-39
  - source-25
- assessment_id: source-provenance
  area: provenance
  topic: Original sources, access and actual receipts
  outcome: supported
  summary: Forty-one selected originals and actual import receipts are hash-verified.
    Pending publication is not called shared. Jautzus (2022) materials retain unknown
    rights because no open license was established. Failed archive/direct responses
    were rejected before publisher/valid-archive fallback; one catalog timeout and
    generic failures are not proof of source absence. Only the selected Pollitt DOCX,
    not the entire archive of unselected movies, was registered. No paid calls, author
    contact or independent sign-off occurred.
  target_ids:
  - traitmech:000703
  evidence_ids:
  - source-3
  - source-5
  - source-1
  - source-7
  - source-40
findings: []
actions: []
links:
- research/sliding-causal-curation-2026-12-10.md
- research/sliding-causal-sources-2026-12-10.json
- history/records/expansion_driven_sliding_motility/2026-12-10T222642Z-codex-7315ec.yaml
limitations:
- Representative Bacillus mechanism and author self-review, not independent human
  sign-off or whole-corpus completion. PROPOSED status is unchanged.
- 'Four original main texts and Methods/captions read. Actual main figures inspected:
  2015 Figures 1, 2 and 6–9; 2022 Figures 1–4; 2006 Figures 1–3; 2025 Figures 2–5.
  Other main figures and raw movies were not reanalysed.'
- 2015 S1 Table and S3 Text DOCX contents and S12–S14 TIFFs inspected. All 14 text
  pages of the 2022 supplement read; actual pages 1 and 10–12 checked. Pollitt DOCX
  text/tables and embedded S1–S2 images viewed; other supplemental images not claimed
  inspected. DOCX extraction is not rendered-page inspection.
- Partial/phase-specific rescue, different media/strain backgrounds, source caption
  discrepancies, unverified fluorescent/truncated construct sequences and unmeasured
  physical parameters remain explicit.
- Three reference proteins have exact complete NCIB3610 genome sequence matches but
  do not certify experimental stock alleles or transfer phenotype to strain 168. All
  retain justified reviewed-label-only semantic grounding.
- All 41 selected source receipts were verified; their actual pending/shared status
  is retained in the public manifest. Original copyrighted/source files remain private.
tags:
- microbiology
- surface-motility
- causal-graphs
- strain-context
```
