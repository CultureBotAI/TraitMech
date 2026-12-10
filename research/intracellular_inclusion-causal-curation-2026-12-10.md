# Representative mechanisms for intracellular inclusions

The upper morphology class spans bodies with different chemistry and boundary
architectures. Its replacement graphs separate two representative mechanisms:
H16 PHB storage-body formation and cyanobacterial gas-vesicle shell reinforcement.
They do not imply a common biosynthetic pathway for all inclusions. The existing
definition, hierarchy, mapping status and record-level evidence are retained.

The PHB branch distinguishes native PhaC identity, synthase activity, the
stereospecific substrate, PHB polymer and the physical body. [Pfeiffer and
Jendrossek](https://doi.org/10.1128/AEM.02935-13) measured activity and granule
formation using recombinant tagged H16 proteins; omission controls and the
interference of continuous DTNB exposure bound the interpretation. The supplied
reagent is racemic, which does not establish incorporation of both stereoisomers.
[Bresan and Jendrossek](https://doi.org/10.1128/AEM.00505-17) provide native H16
microscopy and catalytic comparisons. The detailed PhaM activation, attachment
and inheritance pathway remains in the child record and is not a prerequisite
asserted by this smaller parent branch.

The physical PHB granule has no exact GO grounding in this graph. The inspected
GO:0070088 definition adds a phospholipid monolayer, whereas the native
[phospholipid-reporter experiments](https://doi.org/10.1038/srep26612) do not
support a detectable coat under their tested conditions. The negative signal is
detection-limited and does not chemically exclude every lipid. CHEBI:131525
identifies the polymer; CHEBI:15452 identifies the neutral substrate parent,
not every protonation state in the assay.

The gas-vesicle branch uses [Huber et al.](https://doi.org/10.1016/j.cell.2023.01.041).
Native Anabaena/Dolichospermum CCAP1403/13F wall images and GvpC removal/re-addition
experiments are distinguished from the selected narrow B. megaterium GvpA2/GvpB
shells produced by an operon in E. coli. GvpA is a major wall component; GvpC is
an exterior accessory component in the represented cyanobacterium. Bound GvpC
raises resistance to a subsequent collapse event. It is absent from the
B. megaterium construct and is not a universal assembly requirement. The exact
docking orientation, mutant folding and binding constants remain unresolved.

Applied pressure and GvpC effects use Biolink's broad event-likelihood relation.
Polarity remains explicit in the edge labels and descriptions. Collapse affects
the intact organelle; normalized OD500 is the pressure-assay proxy, and static
collapsed-wall images are not a time-resolved account of pressure-driven failure.
There is no universal collapse threshold, new permeability measurement, cellular
survival result or environmental depth-positioning claim. GO:0031411 denotes
the non-membrane-bounded protein organelle; GO:0033172 denotes its proteinaceous
shell. PATO:0001025 supplies pressure identity, not biological response evidence.

The protein examples are native references: P23608 for H16 PhaC and P10397/P09413
for cyanobacterial GvpA/GvpC. Reviewed status and versions were checked against
original UniProt responses. These references do not independently sequence the
experimental stocks or engineered constructs. InterPro:IPR010963 and
InterPro:IPR047870 identify whole protein families. IPR002003 is a GvpC repeat,
so the whole GvpC protein retains an explicit reviewed label-only disposition.

The former generic graph mixed enzyme activity with protein identity and
chemical synthesis with spatial body formation. Its Ppk protein was grounded
to a GO activity. Those broad branches are replaced by an explicit open
discussion covering additional inclusion mechanisms and lineage boundaries.
The H16 canonical source is updated and a cyanobacterial example is added;
the legacy haloarchaeal and magnetosome examples remain outside this new
graph-focused scientific review. One unchanged record-level Kerfeld citation
still lacks a snippet and is reported explicitly.

The selected evidence is reused from original source objects acquired during
this session, with their original acquisition times, hashes and actual library
receipts. The new GO and pressure responses have separate provenance. Two
pressure-source import attempts failed because the public request descriptor
and URL did not fit the library's supported format. Their corrected retry
retains the original bytes and full acquisition URL; failed attempts are
preserved. A pending receipt means durable local import, not verified Drive
publication. Source acquisition and passing validators alone do not establish
scientific review or completion of the remaining corpus.
