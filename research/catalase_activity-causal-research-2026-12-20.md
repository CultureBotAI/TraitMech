# Which steps connect heme catalase to the cellular phenotype?

The [catalase activity record](../data/traits/physiology/catalase_activity.yaml) describes a capacity of a cell. The enzyme carries out the reaction. The [review of catalase families](https://doi.org/10.1007/s00018-003-3206-5) distinguishes monofunctional catalases, catalase-peroxidases and manganese-containing catalases. The graph follows the first class.

## What the chemistry establishes

The [mechanism paper](https://doi.org/10.1021/ja9018572) describes oxidation of the enzyme to Compound I. Another molecule of hydrogen peroxide reacts with this intermediate, returning the enzyme to its resting state. The authors used simulations to study the reduction step. The graph leaves the detailed route of proton and electron transfer open.

The net reaction converts two hydrogen peroxide molecules to two water molecules and one dioxygen molecule. [Heme biosynthesis](https://doi.org/10.3390/microorganisms10050926) can supply the cofactor. The heme remains in the enzyme. The former cofactor edge cited a different enzyme class, so the revised graph links the product of biosynthesis to the enzyme that contains it.

## What the yeast evidence establishes

The [sequence comparison](https://doi.org/10.1111/j.1432-1033.1986.tb10065.x) supports a conserved environment around heme in yeast catalase T. The [curated Ctt1 entry](https://www.uniprot.org/uniprotkb/P06115/entry) identifies its cofactor and reaction. The [yeast activity study](https://pubmed.ncbi.nlm.nih.gov/24563848/) distinguishes Ctt1 activity from Cta1 activity. Those observations do not directly show Compound I in the yeast experiment.

The [domain description](https://www.ncbi.nlm.nih.gov/Structure/cdd/smart01060) contains the product wording previously attributed to the family review. The revised record cites the database for that wording. The [source inventory](catalase_activity-causal-sources-2026-12-20.json) records the exact checks and their limits. The existing regulatory branches and bacterial examples remain outside this assessment.
