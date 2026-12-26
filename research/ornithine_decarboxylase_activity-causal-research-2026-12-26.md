# How does SpeC account for ornithine decarboxylase activity?

The [trait record](../data/traits/physiology/ornithine_decarboxylase_activity.yaml) describes a cell that produces active ornithine decarboxylase. In *Escherichia coli* K-12, [Cunningham-Rundles and Maas](https://pubmed.ncbi.nlm.nih.gov/1102531/) linked the **speC** locus to a near loss of activity in cell extracts. The growth result involved defects in two enzymes. It cannot establish the effect of losing SpeC alone.

A [later sequence study](https://pubmed.ncbi.nlm.nih.gov/7828866/) identified the biosynthetic enzyme encoded by **speC**. The reviewed [K-12 protein P21169](https://www.uniprot.org/uniprotkb/P21169/entry) matches the reported length of 711 residues and identifies the [ornithine decarboxylase family](https://www.ncbi.nlm.nih.gov/Structure/cdd/NF010092). A shared N-terminal domain alone cannot distinguish enzymes acting on ornithine, lysine and arginine.

## Why does a proton appear in the graph?

[EC 4.1.1.17](https://iubmb.qmul.ac.uk/enzyme/EC4/1/1/17.html) names L-ornithine, putrescine and carbon dioxide. [RHEA:22964](https://www.rhea-db.org/rhea/22964) specifies charged forms. The [source inventory](ornithine_decarboxylase_activity-causal-sources-2026-12-26.json) records the checks against ChEBI and the archived Rhea text.

| Participant | Formula | Charge |
| --- | --- | ---: |
| L-ornithinium | C₅H₁₃N₂O₂ | +1 |
| Hydron | H | +1 |
| Putrescine dication | C₄H₁₄N₂ | +2 |
| Carbon dioxide | CO₂ | 0 |

Putrescine retains four carbons. Carbon dioxide accounts for the fifth. One proton on the input side brings both sides to fourteen hydrogens and a charge of +2. The equation makes no claim about proton transport. Pyridoxal phosphate is a cofactor and does not appear in the net balance.
