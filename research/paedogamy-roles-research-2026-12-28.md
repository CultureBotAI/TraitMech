# Can clone pairings identify the parents of a diatom auxospore?

In *Plagiogramma tsawwassen*, Van4:1, Van4:7 and Van5:1 produced no auxospores on their own. Each of the three possible pairs produced auxospores. If each clone had one of just two fixed mating roles, two of these clones would have to share a role. The three results cannot all represent contributions from two clones in opposite, fixed roles.

That leaves a question central to [paedogamy](../data/traits/physiology/paedogamy.yaml). Did one gametangium supply both gametes? The pairing results cannot tell us.

## Which combinations count?

I compared the printed [Table 3](https://doi.org/10.1371/journal.pone.0181413.t003) with two XML versions of [Kaczmarska and colleagues’ study](https://doi.org/10.1371/journal.pone.0181413). All three versions report the same observations. I matched the row and column labels for the 14 *P. tsawwassen* clones and counted each distinct pair once. A dash marks an untested pair. I kept single-clone controls on the diagonal separate from mixed cultures.

| Clones that produced auxospores alone in each pair | Auxospores | Gametes only | No sexual products | Untested |
| --- | ---: | ---: | ---: | ---: |
| Neither | 14 | 4 | 9 | 18 |
| One | 11 | 5 | 10 | 14 |
| Both | 0 | 2 | 1 | 3 |

The authors set aside four clones and their mixtures because those clones produced auxospores on their own (p. 19). This excludes 11 of 25 mixed pairs with auxospores. It also explains why Van4:7 has six partners with auxospores in the table but only four in the authors’ discussion on p. 20. Van4:5 and Van4:12 both produced auxospores alone. The [previous comparison](paedogamy-parentage-research-2026-12-27.md) lists the controls.

## Testing the fixed roles assumption

Of the 45 possible pairs among the ten remaining clones, the authors tested 27. Fourteen produced auxospores. Six groups of three clones had auxospores in all three pairings. In each group the paper labels one clone male, one female and one PL. The authors use PL for a clone that produces auxospores with both male and female partners.

Four of the six groups share no pair, although some share a clone.

| Male | PL | Female |
| --- | --- | --- |
| Van4:1 | Van4:7 | Van5:1 |
| Van4:1 | Van4:8 | Van5:5 |
| Van5:2 | Van4:7 | Van5:5 |
| Van5:6 | Van5:12 | Van5:5 |

Each row requires at least one pair sharing a role under any assignment of two fixed roles. The four rows therefore give a lower bound of four such pairs. I checked all 1,024 ways to assign two roles to ten clones, without imposing the published labels. At most ten of the 14 pairs could have opposite roles. When I set aside the three PL clones, all five remaining pairs with auxospores had one male and one female label.

This calculation tests three assumptions together. Each clone always plays the same role, the roles must be opposite, and both clones contributed to each positive result. At least one assumption must fail. The count of four concerns pairings under a model. It gives no count of fusions within one gametangium.

## What can the images resolve?

The authors use two nuclei to identify a gamete (p. 10). They label [Figure 3G](https://doi.org/10.1371/journal.pone.0181413.g003) as gamete fusion, but identify the male cell as a secondary spermatocyte with one nucleus. The female gamete has two. Panel H shows the same pair. The partners came from different gametangia.

The wall marker on p. 5 links auxospores to parental chains. The authors report consistent sex expression for Van5:1, Van5:2 and Van5:6 across observations several years apart (p. 20). None of those three belongs to the four excluded controls. This comparison leaves the nuclear parentage of the controls unresolved.

A mechanism for paedogamy still needs evidence that follows two gametes from a shared gametangium and identifies what brings about their fusion. The [source inventory and calculation](paedogamy-roles-sources-2026-12-28.json) give the clone labels, pairings, groups of three and counts for every possible number of pairs sharing a role.
