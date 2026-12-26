# What determines the product of Ggt activity?

The [gamma-glutamyltransferase record](../data/traits/physiology/gamma_glutamyltransferase_activity.yaml) follows a single donor, glutathione. Ggt first releases cysteinylglycine and holds the gamma-glutamyl group covalently. The molecule that receives this group determines the second product.

| Acceptor | Second product | Evidence |
| --- | --- | --- |
| Water | L-glutamate | [EC 3.4.19.13](https://iubmb.qmul.ac.uk/enzyme/EC3/4/19/13.html) and [RHEA:28807](https://www.rhea-db.org/rhea/28807) |
| An amino acid in a transfer assay | A new gamma-glutamyl amino acid | [EC 2.3.2.2](https://iubmb.qmul.ac.uk/enzyme/EC2/3/2/2.html) and [RHEA:23904](https://www.rhea-db.org/rhea/23904) |

[Okada and colleagues](https://pubmed.ncbi.nlm.nih.gov/16618936/) observed the bound intermediate and a separate complex with glutamate in *Escherichia coli* K-12. The position of water in the first structure supports a hydrolysis step. [Suzuki and colleagues](https://pubmed.ncbi.nlm.nih.gov/2877974/) observed both activities in the same purified fraction.

## What happens in cells?

[Loss of Ggt activity](https://pubmed.ncbi.nlm.nih.gov/2887543/) affected extracellular glutathione. A [separate physiological comparison](https://pubmed.ncbi.nlm.nih.gov/8104180/) showed that K-12 required Ggt to use a gamma-glutamyl peptide as an amino acid source. The authors proposed hydrolysis in the periplasm followed by uptake. [Other peptidases](https://pubmed.ncbi.nlm.nih.gov/11157967/) can split the remaining cysteinylglycine.

GO:0036374 describes hydrolysis. GO:0003840 is obsolete because the transfer assay does not establish a physiological reaction. The graph therefore links hydrolysis to the cellular phenotype. A [biochemical panel in a second species](https://doi.org/10.3389/fgene.2023.1240581) showed activity in two isolates. That observation cannot assign the K-12 protein or distinguish the acceptors.

## How to read the transfer equation

[P18956](https://www.uniprot.org/uniprotkb/P18956/entry) lists the general transfer equation with a peptide donor. The purified enzyme study identifies glutathione as one possible donor. Substituting it into the general equation identifies cysteinylglycine as the leaving peptide. The study lists L-arginine among the acceptors. The graph uses a generic amino acid with an uncharged side chain to illustrate the reaction. It does not assign that charge to arginine or a measured rate to a particular donor and acceptor pair.

The [source inventory](gamma_glutamyltransferase_activity-causal-sources-2026-12-26.json) gives both reaction balances. Each equation has net charge −1 on each side. The transfer equation preserves the same side chain, R, in the acceptor and the product.
