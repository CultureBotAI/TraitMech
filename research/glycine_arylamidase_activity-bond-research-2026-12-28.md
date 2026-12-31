# Which bond does PepN cleave in the glycine assay?

[Chandu and Nandi (2003)](https://doi.org/10.1099/mic.0.26518-0) observed that purified *E. coli* PepN released a coloured product from glycine p-nitroanilide. The [glycine arylamidase graph](../data/traits/physiology/glycine_arylamidase_activity.yaml) now distinguishes the enzyme’s broad function from the particular bond tested.

## What the assay establishes

The authors define the reporter abbreviation in the substrate list. They name the glycine derivative there and again in Table 1. The Results include glycine among the substrates hydrolysed by purified PepN. The authors calibrated the 410 nm signal with free reporter. This supports release of [4-nitroaniline](https://www.ebi.ac.uk/chebi/CHEBI:17064). The signal gives no separate measurement of free glycine.

[PubChem CID 3738367](https://pubchem.ncbi.nlm.nih.gov/compound/3738367) identifies the substrate as 2-amino-N-(4-nitrophenyl)acetamide. In the archived standard InChI, carbon 8 is the glycyl carbonyl carbon. Nitrogen 10 connects that carbon to ring carbon 6. Hydrolysis breaks the C8–N10 bond. Nitrogen 10 stays attached to the ring. A hydroxyl completes the carboxyl group of [glycine](https://www.ebi.ac.uk/chebi/CHEBI:15428) in the neutral balance.

| Contribution | Neutral formula | Basis |
| --- | --- | --- |
| Glycine p-nitroanilide | C8H9N3O3 | Named substrate and PubChem structure |
| Water | H2O | Net hydrolysis input |
| Glycine | C2H5NO2 | Inferred coproduct |
| 4-Nitroaniline | C6H6N2O2 | Calibrated optical readout |

Each side contains eight carbons, eleven hydrogens, three nitrogens and four oxygens. Neutral formulas describe the balance only. No isotope tracing or assignment of a catalytic water molecule follows from it.

## Why the function changed

The [earlier graph](glycine_arylamidase_activity-causal-research-2026-12-13.md) used [GO:0004177](https://amigo.geneontology.org/amigo/term/GO:0004177). Its definition describes removal of a residue from a polypeptide. This reporter contains just one amino acid. The more specific child [GO:0016285](https://amigo.geneontology.org/amigo/term/GO:0016285) explicitly covers arylamides and has a direct annotation on [K-12 PepN](https://www.uniprot.org/uniprotkb/P04825/entry). Its name reflects a general alanine preference. In their comparison of four substrates, Chandu and Nandi ranked the arginine reporter first and the glycine reporter last. The ordering concerns those substrates.

The archived P04825 entry links the parent term to [the 2003 paper](https://pubmed.ncbi.nlm.nih.gov/14663077/). It cites three other studies ([16885166](https://pubmed.ncbi.nlm.nih.gov/16885166/), [18416562](https://pubmed.ncbi.nlm.nih.gov/18416562/) and [19622865](https://pubmed.ncbi.nlm.nih.gov/19622865/)) for the child. These are annotation links. This review did not inspect those three papers. The protein is a reference for the assayed family member. The sequence of the historical construct remains unverified.

[GO:0016811](https://amigo.geneontology.org/amigo/term/GO:0016811) describes the chemical bond broadly. The verified PepN function retains information about aminoacyl substrates. [GO:0047680](https://amigo.geneontology.org/amigo/term/GO:0047680) specifies aniline, which lacks the nitro group. [GO:0047415](https://amigo.geneontology.org/amigo/term/GO:0047415) releases the same coloured product from a different acyl group. Neither supplies an exact reaction for the glycine reporter.

## Where the inference stops

The [Leu-Gly reporter](leucyl_glycine_arylamidase_activity-routes-research-2026-12-27.md) contains an additional peptide bond and a naphthyl group. Even a possible glycyl intermediate there would release 2-naphthylamine. The [cystine proposal](cystine_arylamidase_activity-first-cleavage-research-2026-12-27.md) shares the optical product but uses a different substrate and protein. Neither comparison establishes PepN activity in those assays or identifies an enzyme in diagnostic isolates.

The [source inventory](glycine_arylamidase_activity-bond-sources-2026-12-28.json) gives the exact evidence locations and annotation versions. The archived author text preserves the substrate identity and qualitative result. Its damaged numerical entries and missing figure images preclude a fresh estimate of rates or individual mutant effects.
