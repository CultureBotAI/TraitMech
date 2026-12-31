# When does a flagellar defect stop a cell from swimming?

A *Chlamydomonas reinhardtii* cell can swim slowly with either of two sets of dynein arms missing. When both sets were missing, [Myster and colleagues](https://doi.org/10.1083/jcb.146.4.801) observed short, paralyzed flagella. The cells sank. This gives the [nonmotility record](../data/traits/morphology/non_motile.yaml) a second explanation for loss of swimming, alongside the defect in flagellar extension described by [Pazour and colleagues](https://doi.org/10.1083/jcb.151.3.709).

## Three observations of movement

Table I on page 804 describes how the cells swam. Table II on page 808 reports swimming speed and the response to light separately.

| Cells | Flagellar arms missing | Swimming | Mean speed (µm/s) | Phototaxis score |
| --- | --- | --- | --- | --- |
| pf9-2 | I1 inner arm | Slow and smooth | 73.4 | Negative |
| pf28 | Outer arms | Slow and jerky | 51.5 | Positive |
| pf9-2 pf28 arg2 | I1 and outer arms | Short, paralyzed flagella | Unreported | Unreported |
| E2 | Outer arms, with I1 partly assembled | Slow and jerky | 36.1 | Negative |
| G4 | Outer arms, with I1 partly assembled | Slow and jerky | 41.2 | Negative |

Three of these swimmers scored negative for phototaxis. That score alone cannot identify a cell that fails to swim. The observations of paralysis leave open how much the short flagella and the failure to beat each contributed to the loss of movement.

## What returned with swimming?

[Myster et al. (1997)](https://doi.org/10.1091/mbc.8.4.607) identified the alpha heavy chain of I1 and linked its loss to failure of I1 assembly in pf9-3. The [reviewed protein entry](https://www.uniprot.org/uniprotkb/Q9SMH3/entry) and the Figure 2 caption of the 1999 paper share the accession AJ243806. The entry identifies the intact chain.

E2 and G4 contained shorter forms of this chain. The authors detected an I1 intermediate chain in the cells that recovered swimming. Immotile cells appeared again among the descendants of E2 and G4. The inheritance pattern supports the authors’ conclusion that recovery depended on the added copy of *Dhc1*. Together these observations show how even a partial I1 complex can support movement when the outer arms are absent. They leave the efficiency of the intact motor a separate question.

## Which cells appear in Figure 8?

In panels d, f and h, the dark areas mark differences from the wild-type structure. The authors identify three missing lobes in pf9-3 and one missing lobe in G4+OA and E2+OA. The suffix matters. These last two groups have outer arms and swam at mean speeds of 136.9 and 136.7 µm/s respectively. The figure gives structural evidence for partial assembly in those cells. The observation of paralysis comes from a different group in Table I.

The [source inventory](non_motile-dynein-sources-2026-12-27.json) records the passages, table rows and image checks. The [earlier review](../reviews/structured/20261226T103452Z-nonmotile-alga-passive-spreading/review.md) describes passive displacement and the IFT88 comparison. Its questions about the bacterial examples remain open.
