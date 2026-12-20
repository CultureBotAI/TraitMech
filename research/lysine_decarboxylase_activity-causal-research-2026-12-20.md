# Which protein converts lysine to cadaverine?

CadA catalyzes the reaction in the *Escherichia coli* K-12 example. The previous graph listed a second protein, CadB, on the same enzyme node. The [CadB record](https://www.uniprot.org/uniprotkb/P0AAE8/entry) identifies an antiporter. Its presence alongside the enzyme did not justify assigning it the same catalytic function.

## Following the carbon atoms

[EC 4.1.1.18](https://iubmb.qmul.ac.uk/enzyme/EC4/1/1/18.html) identifies L-lysine as the substrate. Five of its six carbon atoms remain in cadaverine. The carboxyl carbon leaves as carbon dioxide.

The [reviewed CadA entry](https://www.uniprot.org/uniprotkb/P0A9H3/entry) links the reaction to RHEA:22352 and specifies its four chemical participants. The charged equation is

**L-lysinium⁺ + H⁺ → cadaverine²⁺ + CO₂**

The proton balances hydrogen and electric charge. Each side contains six carbon atoms, sixteen hydrogens, two nitrogens and two oxygens. The net charge on each side is +2.

## Choosing the enzyme family

[Moreau](https://pubmed.ncbi.nlm.nih.gov/17209032/) names CadA in the article title and reports the activity in *E. coli*. The reviewed protein entry lists two related profiles. [NF011929](https://www.ncbi.nlm.nih.gov/Structure/cdd/NF011929) agrees with the gene name and the inducible enzyme annotation. [NF011928](https://www.ncbi.nlm.nih.gov/Structure/cdd/NF011928) describes LdcC. These matches belong to one accession. The species and K-12 examples likewise describe the same study.

GO:0008923 names the reaction that the enzyme catalyzes. The trait describes a cell that produces an active lysine decarboxylase. An exact ontology match for the whole phenotype remains open.

The [source manifest](lysine_decarboxylase_activity-causal-sources-2026-12-20.json) records the evidence for each step and the limits of the comparisons.
