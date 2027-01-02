#!/usr/bin/env python3
"""Curate Stage 5 grouped review remediation (Cycle 1 #1981, Cycle 2 #1995, Cycle 3–11 #2002).

Resolves the 4 actionable open findings from the Cycle 1 Stage 4 corpus-wide
record and cohort review (`reviews/workflow/mech-goal-sequence-20261019/cycle-000001/stage-04/revision-0001/evidence.yaml`,
tracked in GitHub issue #1981), the 6 actionable open findings from the
Cycle 2 Stage 4 corpus-wide record and cohort review
(`reviews/workflow/mech-goal-sequence-20261019/cycle-000002/stage-04/revision-0001/evidence.yaml`,
tracked in GitHub issue #1995), the 17 actionable open findings from the
Cycle 3 Stage 4 corpus-wide record and cohort review
(`reviews/workflow/mech-goal-sequence-20261019/cycle-000003/stage-04/revision-0001/evidence.yaml`,
tracked in GitHub issue #2002), the 18 actionable open findings from the
Cycle 4 Stage 4 corpus-wide record and cohort review
(`reviews/workflow/mech-goal-sequence-20261019/cycle-000004/stage-04/revision-0001/evidence.yaml`,
tracked in GitHub issue #2002), the 7 actionable open findings from the
Cycle 5 Stage 4 corpus-wide record and cohort review
(`reviews/workflow/mech-goal-sequence-20261019/cycle-000005/stage-04/revision-0001/evidence.yaml`,
tracked in GitHub issue #2002), the 13 actionable open findings from the
Cycle 6 Stage 4 corpus-wide record and cohort review
(`reviews/workflow/mech-goal-sequence-20261019/cycle-000006/stage-04/revision-0001/evidence.yaml`,
tracked in GitHub issue #2002), the 15 actionable open findings from the
Cycle 7 Stage 4 corpus-wide record and cohort review
(`reviews/workflow/mech-goal-sequence-20261019/cycle-000007/stage-04/revision-0001/evidence.yaml`,
tracked in GitHub issue #2002), the 12 actionable open findings from the
Cycle 8 Stage 4 corpus-wide record and cohort review
(`reviews/workflow/mech-goal-sequence-20261019/cycle-000008/stage-04/revision-0001/evidence.yaml`,
tracked in GitHub issue #2002), the 9 actionable open findings from the
Cycle 9 Stage 4 corpus-wide record and cohort review
(`reviews/workflow/mech-goal-sequence-20261019/cycle-000009/stage-04/revision-0001/evidence.yaml`,
tracked in GitHub issue #2002), the 14 actionable open findings from the
Cycle 10 Stage 4 corpus-wide record and cohort review
(`reviews/workflow/mech-goal-sequence-20261019/cycle-000010/stage-04/revision-0001/evidence.yaml`,
tracked in GitHub issue #2002), and the 12 actionable open findings from the
Cycle 11 Stage 4 corpus-wide record and cohort review
(`reviews/workflow/mech-goal-sequence-20261019/cycle-000011/stage-04/revision-0001/evidence.yaml`,
tracked in GitHub issue #2002):
- `F-DEF-SRC-CYANOPHYCIN-001`..`004` (Cycle 1 #1981, 4 records)
- `F-DEF-SRC-CARBON-FIXATION-010`..`015` (Cycle 2 #1995, 6 records)
- `F-C3S4-DEF-SRC-001`..`017` (Cycle 3 #2002, 17 records)
- `F-C4S4-DEF-SRC-001`..`018` (Cycle 4 #2002, 18 records)
- `F-C5S4-DEF-SRC-001`..`007` (Cycle 5 #2002, 7 records)
- `F-C6S4-DEF-SRC-001`..`013` (Cycle 6 #2002, 13 records)
- `F-C7S4-DEF-SRC-001`..`015` (Cycle 7 #2002, 15 records)
- `F-C8S4-DEF-SRC-001`..`012` (Cycle 8 #2002, 12 records)
- `F-C9S4-DEF-SRC-001`..`009` (Cycle 9 #2002, 9 records)
- `F-C10S4-DEF-SRC-001`..`014` (Cycle 10 #2002, 14 records)
- `F-C11S4-DEF-SRC-001`..`012` (Cycle 11 #2002, 12 records)

Default is dry-run; pass `--apply` to write changes via `write_validated_trait`
and `record_curation_event`.

Usage:
    python scripts/curate_stage5_review_findings.py
    python scripts/curate_stage5_review_findings.py --apply
"""

from __future__ import annotations

import argparse
import copy
import csv
import re
import sys
import tempfile
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_evidence_snippets as aes

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

from traitmech.curate.curation_event import record_curation_event  # noqa: E402
from traitmech.validation.write_validated import (  # noqa: E402
    ValidationFailedError,
    emit_trait_yaml,
    validate_trait,
    write_validated_trait,
)

DO_NOT_WORK_PATH = REPO_ROOT / "DO_NOT_WORK.md"
EVIDENCE_SNIPPET_BASELINE_REL = Path("conf/evidence_snippet_baseline.tsv")
CURATOR = "claude"
TIMESTAMP = "2026-10-22T05:20:00Z"
CYCLE2_TIMESTAMP = "2026-10-23T16:05:00Z"
CYCLE3_TIMESTAMP = "2026-10-24T02:45:00Z"
CYCLE4_TIMESTAMP = "2026-10-25T12:55:00Z"
CYCLE5_TIMESTAMP = "2026-10-25T21:40:00Z"
CYCLE6_TIMESTAMP = "2026-10-26T08:15:00Z"
CYCLE7_TIMESTAMP = "2026-10-30T22:10:00Z"
CYCLE8_TIMESTAMP = "2026-10-31T10:45:00Z"
CYCLE9_TIMESTAMP = "2026-11-04T11:10:00Z"
CYCLE10_TIMESTAMP = "2026-11-04T23:20:00Z"
CYCLE11_TIMESTAMP = "2026-11-15T04:10:30Z"
ACTION = "ADD_RECORD_LEVEL_DEFINITION_SOURCE_EVIDENCE"
NOTE_TIMESTAMP = "2026-12-31T04:04:18Z"
NOTE_ACTION = "QUALIFY_EVIDENCE_NOTE"

# Each predecessor lists the fields that differed from evidence_entry before
# remediation. All other fields must match exactly. None for a field means
# it was absent. A None predecessor requires the entire reference to be absent.
# Replacements target evidence[0] unless an explicit evidence_index is given.
GAO_PREDECESSOR = {
    "reference": "PMID:32855333",
    "notes": (
        "Gao et al. support a systematic defense-gene prediction and heterologous "
        "reconstitution campaign that discovered widespread antiviral gene cassettes."
    ),
}
FILLOL_SALOM_PREDECESSOR = {
    "reference": "PMID:35985290",
    "notes": (
        "Fillol-Salom et al. support phage-inducible chromosomal islands as carriers of "
        "mobile-element defense mechanisms."
    ),
}
WEIN_PREDECESSOR = {
    "reference": "https://europepmc.org/article/PPR/PPR668921",
    "notes": (
        "Wein et al. support bacterial CARD-like domains as parts of anti-phage defense "
        "systems."
    ),
}

REMEDIATION_SPECS: dict[str, dict[str, Any]] = {
    "data/traits/morphology/cyanophycin_granule.yaml": {
        "identifier": "traitmech:000673",
        "finding_id": "F-DEF-SRC-CYANOPHYCIN-001",
        "timestamp": TIMESTAMP,
        "definition_source": "DOI:10.1128/AEM.01298-18",
        "predecessor": None,
        "evidence_entry": {
            "reference": "DOI:10.1128/AEM.01298-18",
            "snippet": (
                "Cyanophycin accumulates in the form of opaque and light-scattering "
                "granules in the cell"
            ),
            "notes": (
                "Watzer and Forchhammer (2018), Introduction and Abstract, directly "
                "read in publisher HTML: cyanophycin accumulates as opaque, "
                "light-scattering intracellular storage granules serving as a "
                'temporary nitrogen reserve (abstract: "cyanophycin can be used as a '
                'temporary nitrogen storage"). Supports the record definition and '
                "definition_source."
            ),
        },
        "changes": (
            "Added DOI:10.1128/AEM.01298-18 with verified verbatim snippet to "
            "record-level evidence to match definition_source (Stage 5 remediation "
            "of F-DEF-SRC-CYANOPHYCIN-001 in group G-STAGE4-RECORD-LEVEL-DEFINITION-SOURCE, "
            "issue #1981)."
        ),
    },
    "data/traits/environment/cadmium_tolerant.yaml": {
        "identifier": "traitmech:000013",
        "finding_id": "F-DEF-SRC-CADMIUM-002",
        "timestamp": TIMESTAMP,
        "definition_source": "PMID:12829273",
        "predecessor": None,
        "evidence_entry": {
            "reference": "PMID:12829273",
            "snippet": (
                "CBA efflux pumps driven by proteins of the resistance-nodulation-cell "
                "division superfamily, P-type ATPases, cation diffusion facilitator "
                "and chromate proteins"
            ),
            "notes": (
                "Nies (2003, FEMS Microbiol Rev 27:313-339) reviews prokaryotic "
                "heavy-metal resistance mediated by RND-family CBA efflux pumps "
                "(including CzcCBA), P-type ATPases, and cation diffusion facilitators, "
                "supporting the record definition and definition_source for cadmium tolerance."
            ),
        },
        "changes": (
            "Added PMID:12829273 (Nies 2003) with verified verbatim snippet to "
            "record-level evidence to match definition_source (Stage 5 remediation "
            "of F-DEF-SRC-CADMIUM-002 in group G-STAGE4-RECORD-LEVEL-DEFINITION-SOURCE, "
            "issue #1981)."
        ),
    },
    "data/traits/environment/cobalt_tolerant.yaml": {
        "identifier": "traitmech:000015",
        "finding_id": "F-DEF-SRC-COBALT-003",
        "timestamp": TIMESTAMP,
        "definition_source": "PMID:12829273",
        "predecessor": None,
        "evidence_entry": {
            "reference": "PMID:12829273",
            "snippet": (
                "CBA efflux pumps driven by proteins of the resistance-nodulation-cell "
                "division superfamily, P-type ATPases, cation diffusion facilitator "
                "and chromate proteins"
            ),
            "notes": (
                "Nies (2003, FEMS Microbiol Rev 27:313-339) reviews prokaryotic "
                "heavy-metal resistance mediated by RND-family CBA efflux pumps "
                "(including CzcCBA and CnrCBA) and cation diffusion facilitators, "
                "supporting the record definition and definition_source for cobalt tolerance."
            ),
        },
        "changes": (
            "Added PMID:12829273 (Nies 2003) with verified verbatim snippet to "
            "record-level evidence to match definition_source (Stage 5 remediation "
            "of F-DEF-SRC-COBALT-003 in group G-STAGE4-RECORD-LEVEL-DEFINITION-SOURCE, "
            "issue #1981)."
        ),
    },
    "data/traits/environment/zinc_tolerant.yaml": {
        "identifier": "traitmech:000014",
        "finding_id": "F-DEF-SRC-ZINC-004",
        "timestamp": TIMESTAMP,
        "definition_source": "PMID:12829273",
        "predecessor": None,
        "evidence_entry": {
            "reference": "PMID:12829273",
            "snippet": (
                "CBA efflux pumps driven by proteins of the resistance-nodulation-cell "
                "division superfamily, P-type ATPases, cation diffusion facilitator "
                "and chromate proteins"
            ),
            "notes": (
                "Nies (2003, FEMS Microbiol Rev 27:313-339) reviews prokaryotic "
                "heavy-metal resistance mediated by RND-family CBA efflux pumps "
                "(including CzcCBA), P-type ATPases (including ZntA), and cation "
                "diffusion facilitators, supporting the record definition and "
                "definition_source for zinc tolerance."
            ),
        },
        "changes": (
            "Added PMID:12829273 (Nies 2003) with verified verbatim snippet to "
            "record-level evidence to match definition_source (Stage 5 remediation "
            "of F-DEF-SRC-ZINC-004 in group G-STAGE4-RECORD-LEVEL-DEFINITION-SOURCE, "
            "issue #1981)."
        ),
    },
    "data/traits/metabolism/carbon_fixation.yaml": {
        "identifier": "traitmech:000019",
        "finding_id": "F-DEF-SRC-CARBON-FIXATION-010",
        "timestamp": CYCLE2_TIMESTAMP,
        "definition_source": "DOI:10.1128/AEM.02473-10",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Berg review of the distribution of autotrophic CO2-fixation pathways "
                "establishes that, besides the Calvin-Benson-Bassham cycle, five further "
                "autotrophic carbon-fixation pathways are known, parent of the six pathway "
                "sub-variants proposed here."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1128/AEM.02473-10",
            "snippet": (
                "The reductive pentose phosphate cycle is the quantitatively most "
                "important mechanism of autotrophic CO2 fixation in nature."
            ),
            "notes": (
                'Berg (2011) "Ecological aspects of the distribution of different '
                'autotrophic CO2 fixation pathways" — authoritative review of the '
                "six known pathways."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1128/AEM.02473-10 (already "
            "present on causal_graphs[0].edges[11]) to record-level evidence[0] to "
            "match definition_source (Cycle 2 Stage 5 remediation of "
            "F-DEF-SRC-CARBON-FIXATION-010 in group "
            "G-C2S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #1995)."
        ),
    },
    "data/traits/metabolism/wood_ljungdahl_pathway.yaml": {
        "identifier": "traitmech:000022",
        "finding_id": "F-DEF-SRC-WOOD-LJUNGDAHL-011",
        "timestamp": CYCLE2_TIMESTAMP,
        "definition_source": "DOI:10.1016/j.bbapap.2008.08.012",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Ragsdale & Pierce, \"Acetogenesis and the Wood-Ljungdahl pathway of CO2 "
                "fixation\", is the reference treatment of this reductive acetyl-CoA "
                "pathway."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1016/j.bbapap.2008.08.012",
            "snippet": (
                "use the reductive acetyl-CoA or Wood-Ljungdahl pathway as their "
                "main mechanism for energy conservation and for synthesis of "
                "acetyl-CoA and cell carbon from CO2"
            ),
            "notes": (
                "Ragsdale & Pierce (2008) review the enzymology and bioenergetics "
                "of the Wood–Ljungdahl pathway."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1016/j.bbapap.2008.08.012 "
            "(already present on causal_graphs[0].edges[0]) to record-level "
            "evidence[0] to match definition_source (Cycle 2 Stage 5 remediation of "
            "F-DEF-SRC-WOOD-LJUNGDAHL-011 in group "
            "G-C2S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #1995)."
        ),
    },
    "data/traits/metabolism/propionic_acid_fermentation.yaml": {
        "identifier": "traitmech:000029",
        "finding_id": "F-DEF-SRC-PROPIONIC-FERM-012",
        "timestamp": CYCLE2_TIMESTAMP,
        "definition_source": "DOI:10.3390/molecules31020333",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Review of classical fermentations describes propionic acid fermentation "
                "(acetic acid, propionic acid, CO2) and propionibacteria as its agents, "
                "including the Wood-Werkman route."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.3390/molecules31020333",
            "snippet": (
                "substrates such as glucose, glycerol or lactic acid are converted "
                "into propionic acid"
            ),
            "notes": (
                "Review of microbial propionic acid fermentation pathways "
                "(Wood-Werkman cycle and acrylate pathway), metabolic engineering, "
                "and bioprocess optimization."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.3390/molecules31020333 "
            "(already present on causal_graphs[0].edges[1]) to record-level "
            "evidence[0] to match definition_source (Cycle 2 Stage 5 remediation of "
            "F-DEF-SRC-PROPIONIC-FERM-012 in group "
            "G-C2S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #1995)."
        ),
    },
    "data/traits/metabolism/manganese_oxidation.yaml": {
        "identifier": "traitmech:000032",
        "finding_id": "F-DEF-SRC-MANGANESE-OX-013",
        "timestamp": CYCLE2_TIMESTAMP,
        "definition_source": "DOI:10.1016/j.tim.2005.07.009",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1016/j.tim.2005.07.009",
            "snippet": (
                "the reaction might involve a unique multicopper oxidase system "
                "capable of a two-electron oxidation of the substrate"
            ),
            "notes": (
                'Tebo et al., "Geomicrobiology of manganese(II) oxidation", supports '
                "bacterial Mn(II) oxidation to Mn oxides via a multicopper-oxidase "
                "mechanism."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1016/j.tim.2005.07.009 "
            "(already present on causal_graphs[0].edges[3]) to record-level "
            "evidence[0] to match definition_source (Cycle 2 Stage 5 remediation of "
            "F-DEF-SRC-MANGANESE-OX-013 in group "
            "G-C2S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #1995)."
        ),
    },
    "data/traits/metabolism/cellulolysis.yaml": {
        "identifier": "traitmech:000111",
        "finding_id": "F-DEF-SRC-CELLULOLYSIS-014",
        "timestamp": CYCLE2_TIMESTAMP,
        "definition_source": "DOI:10.1128/MMBR.66.3.506-577.2002",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1128/MMBR.66.3.506-577.2002",
            "snippet": "complexed cellulase systems",
            "notes": (
                "Lynd et al. review microbial cellulose utilization, its enzymology, "
                "and cellulosome systems."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1128/MMBR.66.3.506-577.2002 "
            "(already present on causal_graphs[0].edges[15]) to record-level "
            "evidence[0] to match definition_source (Cycle 2 Stage 5 remediation of "
            "F-DEF-SRC-CELLULOLYSIS-014 in group "
            "G-C2S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #1995)."
        ),
    },
    "data/traits/metabolism/chitinolysis.yaml": {
        "identifier": "traitmech:000112",
        "finding_id": "F-DEF-SRC-CHITINOLYSIS-015",
        "timestamp": CYCLE2_TIMESTAMP,
        "definition_source": "DOI:10.3389/fmicb.2013.00149",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.3389/fmicb.2013.00149",
            "snippet": (
                "initial hydrolysis of the (1→4)-β-glycoside bond, as seen for "
                "chitinase-catalyzed chitin degradation"
            ),
            "notes": (
                "Beier & Bertilsson review bacterial chitin degradation mechanisms "
                "and ecophysiological strategies."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.3389/fmicb.2013.00149 "
            "(already present on causal_graphs[0].edges[6]) to record-level "
            "evidence[0] to match definition_source (Cycle 2 Stage 5 remediation of "
            "F-DEF-SRC-CHITINOLYSIS-015 in group "
            "G-C2S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #1995)."
        ),
    },
    "data/traits/physiology/photoorganoheterotrophic.yaml": {
        "identifier": "METPO:1000659",
        "finding_id": "F-C3S4-DEF-SRC-001",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.1016/B978-012373944-5.00083-3",
        "predecessor": None,
        "evidence_entry": {
            "reference": "DOI:10.1016/B978-012373944-5.00083-3",
            "snippet": "use of light",
            "notes": (
                "Bryant & Frigaard (2006) overview chapter supports light as the "
                "energy source in photoheterotrophy categories."
            ),
        },
        "changes": (
            "Appended record-level evidence entry for definition_source "
            "DOI:10.1016/B978-012373944-5.00083-3 using the verified verbatim "
            "snippet already present on causal_graphs[0].edges[0].evidence[0] "
            "(Cycle 3 Stage 5 remediation of F-C3S4-DEF-SRC-001 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/physiology/oxidase_activity.yaml": {
        "identifier": "traitmech:000076",
        "finding_id": "F-C3S4-DEF-SRC-002",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.3390/microorganisms10050926",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.3390/microorganisms10050926",
            "snippet": (
                "Cytochrome c oxidases of the heme–copper oxygen reductase family A"
            ),
            "notes": (
                "Hederstedt reviews bacterial cytochrome c oxidase, the terminal "
                "respiratory oxidase detected by the oxidase test."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.3390/microorganisms10050926 "
            "(already present on causal_graphs[0].edges[9].evidence[0]) to "
            "record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-002 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/peritrichous.yaml": {
        "identifier": "traitmech:000060",
        "finding_id": "F-C3S4-DEF-SRC-003",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.1093/femsre/fuv034",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1093/femsre/fuv034",
            "snippet": "five to six flagellar filaments distributed over the cell body",
            "notes": (
                "Schuhmacher et al. describe peritrichous (surface-distributed) "
                "flagellation as one of the conserved flagellation patterns."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1093/femsre/fuv034 "
            "(already present on causal_graphs[0].edges[2].evidence[0]) to "
            "record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-003 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/proteorhodopsin_phototrophy.yaml": {
        "identifier": "traitmech:000036",
        "finding_id": "F-C3S4-DEF-SRC-004",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.289.5486.1902",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1126/science.289.5486.1902",
            "snippet": "bound retinal to form an active, light-driven proton pump",
            "notes": (
                "Béjà et al. identified proteorhodopsin, a retinal-binding "
                "light-driven proton pump in an uncultivated marine bacterium, as "
                "evidence for a new type of phototrophy in the sea."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1126/science.289.5486.1902 "
            "(already present on causal_graphs[0].edges[0].evidence[0]) to "
            "record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-004 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/starch_degradation.yaml": {
        "identifier": "traitmech:000115",
        "finding_id": "F-C3S4-DEF-SRC-005",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.1016/S0168-1656(01)00407-2",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1016/S0168-1656(01)00407-2",
            "snippet": (
                "the use of starch-converting enzymes in the production of "
                "maltodextrin, modified starches, or glucose and fructose syrups"
            ),
            "notes": (
                "van der Maarel et al. review starch-converting enzymes of the "
                "alpha-amylase family that hydrolyze starch to oligosaccharides and "
                "glucose."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1016/S0168-1656(01)00407-2 "
            "(already present on causal_graphs[0].edges[0].evidence[0]) to "
            "record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-005 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/three_hydroxypropionate_bicycle.yaml": {
        "identifier": "traitmech:000023",
        "finding_id": "F-C3S4-DEF-SRC-006",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.1128/AEM.02473-10",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1128/AEM.02473-10",
            "snippet": (
                "The 3-hydroxypropionate (Fuchs-Holo) bi-cycle. Enzymes: 1, "
                "acetyl-CoA carboxylase"
            ),
            "notes": (
                "Berg review describes the 3-hydroxypropionate bicycle and its "
                "association with Chloroflexus."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1128/AEM.02473-10 "
            "(already present on causal_graphs[0].edges[9].evidence[0]) to "
            "record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-006 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/ethanol_fermentation.yaml": {
        "identifier": "traitmech:000028",
        "finding_id": "F-C3S4-DEF-SRC-007",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.3389/fmicb.2021.703525",
        "evidence_index": 1,
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.3389/fmicb.2021.703525",
            "snippet": (
                "fermentation is defined as an anaerobic bacterial redox process of "
                "an organic substrate leading to different products"
            ),
            "notes": (
                "Review of fermentative energy conservation supports ethanol as an "
                "NADH-reoxidizing fermentation end product."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.3389/fmicb.2021.703525 "
            "(already present on causal_graphs[0].edges[0].evidence[0]) to "
            "record-level evidence[1] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-007 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/lactic_acid_fermentation.yaml": {
        "identifier": "traitmech:000026",
        "finding_id": "F-C3S4-DEF-SRC-008",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.3389/fmicb.2021.703525",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.3389/fmicb.2021.703525",
            "snippet": (
                "fermentation is defined as an anaerobic bacterial redox process of "
                "an organic substrate leading to different products"
            ),
            "notes": (
                "Review of energy conservation in anaerobic fermentations supports "
                "lactate as a fermentation end product generated with "
                "substrate-level phosphorylation."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.3389/fmicb.2021.703525 "
            "(already present on causal_graphs[0].edges[0].evidence[0]) to "
            "record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-008 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/mixed_acid_fermentation.yaml": {
        "identifier": "traitmech:000027",
        "finding_id": "F-C3S4-DEF-SRC-009",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.3389/fmicb.2021.703525",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.3389/fmicb.2021.703525",
            "snippet": (
                "fermentation is defined as an anaerobic bacterial redox process of "
                "an organic substrate leading to different products"
            ),
            "notes": (
                "Review of fermentative energy conservation lists acetate, ethanol, "
                "lactate, succinate and formate as products of mixed-acid "
                "fermentation."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.3389/fmicb.2021.703525 "
            "(already present on sibling ethanol_fermentation.yaml and "
            "lactic_acid_fermentation.yaml causal_graphs[0].edges[0].evidence[0]) to "
            "record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-009 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/fermentative_hydrogen_production.yaml": {
        "identifier": "traitmech:000109",
        "finding_id": "F-C3S4-DEF-SRC-010",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.3389/fmicb.2021.703525",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.3389/fmicb.2021.703525",
            "snippet": (
                "fermentation is defined as an anaerobic bacterial redox process of "
                "an organic substrate leading to different products"
            ),
            "notes": (
                "Review of fermentative energy conservation supports H2 production "
                "as a redox-balancing fermentation output via hydrogenases."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.3389/fmicb.2021.703525 "
            "(already present on sibling ethanol_fermentation.yaml and "
            "lactic_acid_fermentation.yaml causal_graphs[0].edges[0].evidence[0]) to "
            "record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-010 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/calvin_benson_bassham_cycle.yaml": {
        "identifier": "traitmech:000020",
        "finding_id": "F-C3S4-DEF-SRC-011",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.1128/AEM.02473-10",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1128/AEM.02473-10",
            "snippet": (
                "The reductive pentose phosphate cycle is the quantitatively most "
                "important mechanism of autotrophic CO2 fixation in nature."
            ),
            "notes": (
                "Berg review identifies the Calvin-Benson-Bassham (reductive pentose "
                "phosphate) cycle as the reference autotrophic pathway against which "
                "the other five are distinguished."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1128/AEM.02473-10 "
            "(already present on parent record carbon_fixation.yaml evidence[0]) to "
            "record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-011 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/dissimilatory_manganese_reduction.yaml": {
        "identifier": "traitmech:000108",
        "finding_id": "F-C3S4-DEF-SRC-012",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.1128/mr.55.2.259-287.1991",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1128/mr.55.2.259-287.1991",
            "snippet": (
                "The oxidation of organic matter coupled to the reduction of Fe(III) "
                "or Mn(IV) is one of the most important biogeochemical reactions in "
                "aquatic sediments, soils, and groundwater"
            ),
            "notes": (
                "Lovley establishes dissimilatory Fe(III)/Mn(IV) reduction as "
                "energy-conserving anaerobic respiration on metal-oxide acceptors."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1128/mr.55.2.259-287.1991 "
            "(already present on parent record dissimilatory_metal_reduction.yaml "
            "evidence[0]) to record-level evidence[0] to match definition_source "
            "(Cycle 3 Stage 5 remediation of F-C3S4-DEF-SRC-012 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/dissimilatory_nitrate_reduction_to_ammonium.yaml": {
        "identifier": "traitmech:000030",
        "finding_id": "F-C3S4-DEF-SRC-013",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.1254070",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1126/science.1254070",
            "snippet": (
                "Denitrification converts nitrate into nitrogenous gas and thus "
                "removes fixed nitrogen from the biosphere, whereas ammonification "
                "converts nitrate into ammonium"
            ),
            "notes": (
                "Kraft et al. show the donor-to-acceptor ratio governs whether "
                "nitrate respiration ends in ammonium (DNRA) or N2 (denitrification)."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1126/science.1254070 "
            "(already present on parent record nitrate_respiration.yaml "
            "evidence[0]) to record-level evidence[0] to match definition_source "
            "(Cycle 3 Stage 5 remediation of F-C3S4-DEF-SRC-013 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/free_living.yaml": {
        "identifier": "traitmech:000048",
        "finding_id": "F-C3S4-DEF-SRC-014",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro1341",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro1341",
            "snippet": "free-living microbial taxa",
            "notes": (
                "Martiny et al. support biogeographic patterning of free-living "
                "microbial taxa across environments."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro1341 "
            "(already present on sibling record soil_dwelling.yaml evidence[1]) to "
            "record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-014 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/amphitrichous.yaml": {
        "identifier": "traitmech:000059",
        "finding_id": "F-C3S4-DEF-SRC-015",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.1093/femsre/fuv034",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1093/femsre/fuv034",
            "snippet": (
                "Bacteria differ in number and location of their flagella that "
                "appear in regular patterns at the cell surface (flagellation "
                "pattern)."
            ),
            "notes": (
                "Schuhmacher et al. describe bipolar (amphitrichous) flagellation "
                "among the flagellation patterns governed by FlhF/FlhG."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1093/femsre/fuv034 "
            "(already present on sibling record polar_flagellation.yaml evidence[0]) "
            "to record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-015 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/lophotrichous.yaml": {
        "identifier": "traitmech:000058",
        "finding_id": "F-C3S4-DEF-SRC-016",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.1093/femsre/fuv034",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1093/femsre/fuv034",
            "snippet": (
                "Bacteria differ in number and location of their flagella that "
                "appear in regular patterns at the cell surface (flagellation "
                "pattern)."
            ),
            "notes": (
                "Schuhmacher et al. describe polar tufts of flagella (lophotrichous) "
                "among the regular flagellation patterns bacteria maintain."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1093/femsre/fuv034 "
            "(already present on sibling record polar_flagellation.yaml evidence[0]) "
            "to record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-016 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/monotrichous.yaml": {
        "identifier": "traitmech:000057",
        "finding_id": "F-C3S4-DEF-SRC-017",
        "timestamp": CYCLE3_TIMESTAMP,
        "definition_source": "DOI:10.1093/femsre/fuv034",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1093/femsre/fuv034",
            "snippet": (
                "Bacteria differ in number and location of their flagella that "
                "appear in regular patterns at the cell surface (flagellation "
                "pattern)."
            ),
            "notes": (
                "Schuhmacher et al. describe single-flagellum (monotrichous, polar) "
                "flagellation as one regular flagellation pattern."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1093/femsre/fuv034 "
            "(already present on sibling record polar_flagellation.yaml evidence[0]) "
            "to record-level evidence[0] to match definition_source (Cycle 3 Stage 5 "
            "remediation of F-C3S4-DEF-SRC-017 in group "
            "G-C3S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/habitat_association.yaml": {
        "identifier": "traitmech:000047",
        "finding_id": "F-C4S4-DEF-SRC-001",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro1341",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro1341",
            "snippet": "free-living microbial taxa",
            "notes": (
                'Martiny et al., "Microbial biogeography", support habitat/niche as '
                "a structuring axis of microbial distribution; parent of the habitat "
                "sub-variants."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro1341 "
            "(already present on child records free_living.yaml evidence[0] and "
            "soil_dwelling.yaml evidence[1]) to record-level evidence[0] to match "
            "definition_source (Cycle 4 Stage 5 remediation of F-C4S4-DEF-SRC-001 "
            "in group G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/environment/neutrophilic.yaml": {
        "identifier": "METPO:1003001",
        "finding_id": "F-C4S4-DEF-SRC-002",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro2549",
        "predecessor": {"snippet": "cytoplasmic pH ... must maintain for growth"},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro2549",
            "snippet": "external pH values outside the cytoplasmic pH",
            "notes": (
                "Supports pH growth preference as tied to cytoplasmic pH requirements."
            ),
        },
        "changes": (
            "Replaced elliptical record-level evidence[0].snippet on "
            "DOI:10.1038/nrmicro2549 with contiguous verbatim snippet already "
            "present on causal_graphs[0].edges[0].evidence[0] (Cycle 4 Stage 5 "
            "remediation of F-C4S4-DEF-SRC-002 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/reductive_tca_cycle.yaml": {
        "identifier": "traitmech:000021",
        "finding_id": "F-C4S4-DEF-SRC-003",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1128/AEM.02473-10",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1128/AEM.02473-10",
            "snippet": (
                "the second autotrophic CO2 fixation cycle (the reductive citric "
                "acid cycle) had been discovered"
            ),
            "notes": (
                "Berg review describes the reductive citric acid cycle as functional "
                "in anaerobic/microaerophilic autotrophs."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1128/AEM.02473-10 "
            "(already present on parent record carbon_fixation.yaml "
            "causal_graphs[0].edges[12].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 4 Stage 5 remediation of "
            "F-C4S4-DEF-SRC-003 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/cell_shape.yaml": {
        "identifier": "METPO:1000666",
        "finding_id": "F-C4S4-DEF-SRC-004",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro1205",
        "predecessor": {
            "snippet": "bacterial cell wall ... primary role in maintaining cell shape",
        },
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro1205",
            "snippet": "primary role in maintaining cell shape",
            "notes": (
                "Supports bacterial cell shape as determined by cell wall and "
                "cytoskeletal elements."
            ),
        },
        "changes": (
            "Replaced elliptical record-level evidence[0].snippet on "
            "DOI:10.1038/nrmicro1205 with contiguous verbatim snippet already "
            "present on causal_graphs[0].edges[0].evidence[0] (Cycle 4 Stage 5 "
            "remediation of F-C4S4-DEF-SRC-004 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/flagellar_arrangement.yaml": {
        "identifier": "traitmech:000056",
        "finding_id": "F-C4S4-DEF-SRC-005",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1093/femsre/fuv034",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1093/femsre/fuv034",
            "snippet": (
                "Bacteria differ in number and location of their flagella that "
                "appear in regular patterns at the cell surface (flagellation "
                "pattern)."
            ),
            "notes": (
                "Schuhmacher, Thormann & Bange describe how bacteria maintain a "
                "regular number and cellular location of flagella (the flagellation "
                "pattern); parent of the specific arrangement sub-variants."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1093/femsre/fuv034 "
            "(already present on child records polar_flagellation.yaml, "
            "amphitrichous.yaml, lophotrichous.yaml, and monotrichous.yaml "
            "evidence[0]) to record-level evidence[0] to match definition_source "
            "(Cycle 4 Stage 5 remediation of F-C4S4-DEF-SRC-005 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/orange_pigmented.yaml": {
        "identifier": "METPO:1003026",
        "finding_id": "F-C4S4-DEF-SRC-006",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1080/1040841X.2025.2526423",
        "predecessor": {"snippet": "orange ... pigmentation in bacteria"},
        "evidence_entry": {
            "reference": "DOI:10.1080/1040841X.2025.2526423",
            "snippet": "red, pink, orange, and yellow pigmentation in bacteria",
            "notes": (
                "Supports orange microbial pigmentation as a bacterial "
                "carotenoid-associated color phenotype."
            ),
        },
        "changes": (
            "Replaced elliptical record-level evidence[0].snippet on "
            "DOI:10.1080/1040841X.2025.2526423 with contiguous verbatim snippet "
            "already present on parent record carotenoid_pigmentation.yaml and "
            "sibling records pink_pigmented.yaml and yellow_pigmented.yaml "
            "evidence[0] (Cycle 4 Stage 5 remediation of F-C4S4-DEF-SRC-006 in "
            "group G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/spirochete_shaped.yaml": {
        "identifier": "METPO:1000693",
        "finding_id": "F-C4S4-DEF-SRC-007",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1073/pnas.200221797",
        "predecessor": {
            "snippet": "periplasmic flagella ... confer in part its flat-wave morphology",
        },
        "evidence_entry": {
            "reference": "DOI:10.1073/pnas.200221797",
            "snippet": (
                "cell morphology is either a helix, a flat wave, or an irregularly "
                "shaped helix"
            ),
            "notes": (
                "Supports spirochete morphology as a cell-cylinder and "
                "periplasmic-flagella interaction."
            ),
        },
        "changes": (
            "Replaced elliptical record-level evidence[0].snippet on "
            "DOI:10.1073/pnas.200221797 with contiguous verbatim snippet already "
            "present on causal_graphs[0].edges[3].evidence[0] (Cycle 4 Stage 5 "
            "remediation of F-C4S4-DEF-SRC-007 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/physiology/chemolithoautotrophic.yaml": {
        "identifier": "METPO:1000637",
        "finding_id": "F-C4S4-DEF-SRC-008",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1146/annurev.micro.52.1.191",
        "predecessor": {"snippet": "physiology ... of chemoautotrophic bacteria"},
        "evidence_entry": {
            "reference": "DOI:10.1146/annurev.micro.52.1.191",
            "snippet": "Carbon Dioxide Fixation in Chemoautotrophs",
            "notes": "Review supports chemoautotrophic bacterial CO2 fixation.",
        },
        "changes": (
            "Replaced elliptical record-level evidence[0].snippet on "
            "DOI:10.1146/annurev.micro.52.1.191 with contiguous verbatim snippet "
            "already present on causal_graphs[0].edges[5].evidence[0] and parent "
            "record chemoautotrophic.yaml evidence[0] (Cycle 4 Stage 5 remediation "
            "of F-C4S4-DEF-SRC-008 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/gao_her_system.yaml": {
        "identifier": "traitmech:000409",
        "finding_id": "F-C4S4-DEF-SRC-009",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.aba0372",
        "predecessor": GAO_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1126/science.aba0372",
            "snippet": (
                "By systematic defense gene prediction and heterologous "
                "reconstitution, here we discover 29 widespread antiviral gene "
                "cassettes, collectively present in 32% of all sequenced bacterial "
                "and archaeal genomes, that mediate protection against specific "
                "bacteriophages."
            ),
            "notes": (
                "Gao et al. support a systematic defense-gene prediction and "
                "heterologous reconstitution campaign that discovered widespread "
                "antiviral gene cassettes (PMID:32855333 / DOI:10.1126/science.aba0372)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32855333 to "
            "DOI:10.1126/science.aba0372 (same Gao et al. 2020 publication) to "
            "match definition_source while preserving the verified verbatim snippet "
            "and PMID cross-reference in notes (Cycle 4 Stage 5 remediation of "
            "F-C4S4-DEF-SRC-009 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/gao_hhe_system.yaml": {
        "identifier": "traitmech:000353",
        "finding_id": "F-C4S4-DEF-SRC-010",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.aba0372",
        "predecessor": GAO_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1126/science.aba0372",
            "snippet": (
                "By systematic defense gene prediction and heterologous "
                "reconstitution, here we discover 29 widespread antiviral gene "
                "cassettes, collectively present in 32% of all sequenced bacterial "
                "and archaeal genomes, that mediate protection against specific "
                "bacteriophages."
            ),
            "notes": (
                "Gao et al. support a systematic defense-gene prediction and "
                "heterologous reconstitution campaign that discovered widespread "
                "antiviral gene cassettes (PMID:32855333 / DOI:10.1126/science.aba0372)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32855333 to "
            "DOI:10.1126/science.aba0372 (same Gao et al. 2020 publication) to "
            "match definition_source while preserving the verified verbatim snippet "
            "and PMID cross-reference in notes (Cycle 4 Stage 5 remediation of "
            "F-C4S4-DEF-SRC-010 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/gao_iet_system.yaml": {
        "identifier": "traitmech:000354",
        "finding_id": "F-C4S4-DEF-SRC-011",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.aba0372",
        "predecessor": GAO_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1126/science.aba0372",
            "snippet": (
                "By systematic defense gene prediction and heterologous "
                "reconstitution, here we discover 29 widespread antiviral gene "
                "cassettes, collectively present in 32% of all sequenced bacterial "
                "and archaeal genomes, that mediate protection against specific "
                "bacteriophages."
            ),
            "notes": (
                "Gao et al. support a systematic defense-gene prediction and "
                "heterologous reconstitution campaign that discovered widespread "
                "antiviral gene cassettes (PMID:32855333 / DOI:10.1126/science.aba0372)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32855333 to "
            "DOI:10.1126/science.aba0372 (same Gao et al. 2020 publication) to "
            "match definition_source while preserving the verified verbatim snippet "
            "and PMID cross-reference in notes (Cycle 4 Stage 5 remediation of "
            "F-C4S4-DEF-SRC-011 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/gao_mza_system.yaml": {
        "identifier": "traitmech:000355",
        "finding_id": "F-C4S4-DEF-SRC-012",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.aba0372",
        "predecessor": GAO_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1126/science.aba0372",
            "snippet": (
                "By systematic defense gene prediction and heterologous "
                "reconstitution, here we discover 29 widespread antiviral gene "
                "cassettes, collectively present in 32% of all sequenced bacterial "
                "and archaeal genomes, that mediate protection against specific "
                "bacteriophages."
            ),
            "notes": (
                "Gao et al. support a systematic defense-gene prediction and "
                "heterologous reconstitution campaign that discovered widespread "
                "antiviral gene cassettes (PMID:32855333 / DOI:10.1126/science.aba0372)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32855333 to "
            "DOI:10.1126/science.aba0372 (same Gao et al. 2020 publication) to "
            "match definition_source while preserving the verified verbatim snippet "
            "and PMID cross-reference in notes (Cycle 4 Stage 5 remediation of "
            "F-C4S4-DEF-SRC-012 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/gao_ppl_system.yaml": {
        "identifier": "traitmech:000356",
        "finding_id": "F-C4S4-DEF-SRC-013",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.aba0372",
        "predecessor": GAO_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1126/science.aba0372",
            "snippet": (
                "By systematic defense gene prediction and heterologous "
                "reconstitution, here we discover 29 widespread antiviral gene "
                "cassettes, collectively present in 32% of all sequenced bacterial "
                "and archaeal genomes, that mediate protection against specific "
                "bacteriophages."
            ),
            "notes": (
                "Gao et al. support a systematic defense-gene prediction and "
                "heterologous reconstitution campaign that discovered widespread "
                "antiviral gene cassettes (PMID:32855333 / DOI:10.1126/science.aba0372)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32855333 to "
            "DOI:10.1126/science.aba0372 (same Gao et al. 2020 publication) to "
            "match definition_source while preserving the verified verbatim snippet "
            "and PMID cross-reference in notes (Cycle 4 Stage 5 remediation of "
            "F-C4S4-DEF-SRC-013 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/gao_qat_system.yaml": {
        "identifier": "traitmech:000359",
        "finding_id": "F-C4S4-DEF-SRC-014",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.aba0372",
        "predecessor": GAO_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1126/science.aba0372",
            "snippet": (
                "By systematic defense gene prediction and heterologous "
                "reconstitution, here we discover 29 widespread antiviral gene "
                "cassettes, collectively present in 32% of all sequenced bacterial "
                "and archaeal genomes, that mediate protection against specific "
                "bacteriophages."
            ),
            "notes": (
                "Gao et al. support a systematic defense-gene prediction and "
                "heterologous reconstitution campaign that discovered widespread "
                "antiviral gene cassettes (PMID:32855333 / DOI:10.1126/science.aba0372)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32855333 to "
            "DOI:10.1126/science.aba0372 (same Gao et al. 2020 publication) to "
            "match definition_source while preserving the verified verbatim snippet "
            "and PMID cross-reference in notes (Cycle 4 Stage 5 remediation of "
            "F-C4S4-DEF-SRC-014 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/gao_rl_system.yaml": {
        "identifier": "traitmech:000352",
        "finding_id": "F-C4S4-DEF-SRC-015",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.aba0372",
        "predecessor": GAO_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1126/science.aba0372",
            "snippet": (
                "By systematic defense gene prediction and heterologous "
                "reconstitution, here we discover 29 widespread antiviral gene "
                "cassettes, collectively present in 32% of all sequenced bacterial "
                "and archaeal genomes, that mediate protection against specific "
                "bacteriophages."
            ),
            "notes": (
                "Gao et al. support a systematic defense-gene prediction and "
                "heterologous reconstitution campaign that discovered widespread "
                "antiviral gene cassettes (PMID:32855333 / DOI:10.1126/science.aba0372)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32855333 to "
            "DOI:10.1126/science.aba0372 (same Gao et al. 2020 publication) to "
            "match definition_source while preserving the verified verbatim snippet "
            "and PMID cross-reference in notes (Cycle 4 Stage 5 remediation of "
            "F-C4S4-DEF-SRC-015 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/gao_tery_system.yaml": {
        "identifier": "traitmech:000360",
        "finding_id": "F-C4S4-DEF-SRC-016",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.aba0372",
        "predecessor": GAO_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1126/science.aba0372",
            "snippet": (
                "By systematic defense gene prediction and heterologous "
                "reconstitution, here we discover 29 widespread antiviral gene "
                "cassettes, collectively present in 32% of all sequenced bacterial "
                "and archaeal genomes, that mediate protection against specific "
                "bacteriophages."
            ),
            "notes": (
                "Gao et al. support a systematic defense-gene prediction and "
                "heterologous reconstitution campaign that discovered widespread "
                "antiviral gene cassettes (PMID:32855333 / DOI:10.1126/science.aba0372)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32855333 to "
            "DOI:10.1126/science.aba0372 (same Gao et al. 2020 publication) to "
            "match definition_source while preserving the verified verbatim snippet "
            "and PMID cross-reference in notes (Cycle 4 Stage 5 remediation of "
            "F-C4S4-DEF-SRC-016 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/gao_tmn_system.yaml": {
        "identifier": "traitmech:000357",
        "finding_id": "F-C4S4-DEF-SRC-017",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.aba0372",
        "predecessor": GAO_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1126/science.aba0372",
            "snippet": (
                "By systematic defense gene prediction and heterologous "
                "reconstitution, here we discover 29 widespread antiviral gene "
                "cassettes, collectively present in 32% of all sequenced bacterial "
                "and archaeal genomes, that mediate protection against specific "
                "bacteriophages."
            ),
            "notes": (
                "Gao et al. support a systematic defense-gene prediction and "
                "heterologous reconstitution campaign that discovered widespread "
                "antiviral gene cassettes (PMID:32855333 / DOI:10.1126/science.aba0372)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32855333 to "
            "DOI:10.1126/science.aba0372 (same Gao et al. 2020 publication) to "
            "match definition_source while preserving the verified verbatim snippet "
            "and PMID cross-reference in notes (Cycle 4 Stage 5 remediation of "
            "F-C4S4-DEF-SRC-017 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/gao_upx_system.yaml": {
        "identifier": "traitmech:000358",
        "finding_id": "F-C4S4-DEF-SRC-018",
        "timestamp": CYCLE4_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.aba0372",
        "predecessor": GAO_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1126/science.aba0372",
            "snippet": (
                "By systematic defense gene prediction and heterologous "
                "reconstitution, here we discover 29 widespread antiviral gene "
                "cassettes, collectively present in 32% of all sequenced bacterial "
                "and archaeal genomes, that mediate protection against specific "
                "bacteriophages."
            ),
            "notes": (
                "Gao et al. support a systematic defense-gene prediction and "
                "heterologous reconstitution campaign that discovered widespread "
                "antiviral gene cassettes (PMID:32855333 / DOI:10.1126/science.aba0372)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32855333 to "
            "DOI:10.1126/science.aba0372 (same Gao et al. 2020 publication) to "
            "match definition_source while preserving the verified verbatim snippet "
            "and PMID cross-reference in notes (Cycle 4 Stage 5 remediation of "
            "F-C4S4-DEF-SRC-018 in group "
            "G-C4S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    # Cycle 5 Stage 5 remediation (#2002): 7 open findings from Cycle 5 Stage 4
    "data/traits/genomics/gao_her_duf_system.yaml": {
        "identifier": "traitmech:000361",
        "finding_id": "F-C5S4-DEF-SRC-001",
        "timestamp": CYCLE5_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.aba0372",
        "predecessor": GAO_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1126/science.aba0372",
            "snippet": (
                "By systematic defense gene prediction and heterologous "
                "reconstitution, here we discover 29 widespread antiviral gene "
                "cassettes, collectively present in 32% of all sequenced bacterial "
                "and archaeal genomes, that mediate protection against specific "
                "bacteriophages."
            ),
            "notes": (
                "Gao et al. support a systematic defense-gene prediction and "
                "heterologous reconstitution campaign that discovered widespread "
                "antiviral gene cassettes (PMID:32855333 / DOI:10.1126/science.aba0372)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32855333 to "
            "DOI:10.1126/science.aba0372 (same Gao et al. 2020 publication) to "
            "match definition_source while preserving the verified verbatim snippet "
            "and PMID cross-reference in notes (Cycle 5 Stage 5 remediation of "
            "F-C5S4-DEF-SRC-001 in group "
            "G-C5S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/gao_her_sir_system.yaml": {
        "identifier": "traitmech:000362",
        "finding_id": "F-C5S4-DEF-SRC-002",
        "timestamp": CYCLE5_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.aba0372",
        "predecessor": GAO_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1126/science.aba0372",
            "snippet": (
                "By systematic defense gene prediction and heterologous "
                "reconstitution, here we discover 29 widespread antiviral gene "
                "cassettes, collectively present in 32% of all sequenced bacterial "
                "and archaeal genomes, that mediate protection against specific "
                "bacteriophages."
            ),
            "notes": (
                "Gao et al. support a systematic defense-gene prediction and "
                "heterologous reconstitution campaign that discovered widespread "
                "antiviral gene cassettes (PMID:32855333 / DOI:10.1126/science.aba0372)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32855333 to "
            "DOI:10.1126/science.aba0372 (same Gao et al. 2020 publication) to "
            "match definition_source while preserving the verified verbatim snippet "
            "and PMID cross-reference in notes (Cycle 5 Stage 5 remediation of "
            "F-C5S4-DEF-SRC-002 in group "
            "G-C5S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/genome_streamlining.yaml": {
        "identifier": "traitmech:000099",
        "finding_id": "F-C5S4-DEF-SRC-003",
        "timestamp": CYCLE5_TIMESTAMP,
        "definition_source": "DOI:10.1038/ismej.2014.60",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/ismej.2014.60",
            "snippet": "minimizes resources required for replication",
            "notes": (
                "Giovannoni et al. set out streamlining theory, explaining small "
                "streamlined genomes of abundant oligotrophic microbes."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/ismej.2014.60 "
            "(already present on oligotrophic.yaml "
            "causal_graphs[0].edges[2].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 5 Stage 5 remediation of "
            "F-C5S4-DEF-SRC-003 in group "
            "G-C5S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/biopolymer_degradation.yaml": {
        "identifier": "traitmech:000110",
        "finding_id": "F-C5S4-DEF-SRC-004",
        "timestamp": CYCLE5_TIMESTAMP,
        "definition_source": "DOI:10.1016/j.cbpa.2015.10.018",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1016/j.cbpa.2015.10.018",
            "snippet": (
                "The enzymatic degradation of cellulose and hemicellulose is "
                "accomplished in Nature via the collective action of multiple "
                "carbohydrate-active enzymes"
            ),
            "notes": (
                "Cragg et al. review lignocellulose degradation mechanisms across "
                "the tree of life, using complementary enzymes to deconstruct plant "
                "biopolymers; parent of the polymer-specific sub-variants."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1016/j.cbpa.2015.10.018 "
            "(already present on saprotrophy.yaml "
            "causal_graphs[0].edges[5].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 5 Stage 5 remediation of "
            "F-C5S4-DEF-SRC-004 in group "
            "G-C5S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/denitrification.yaml": {
        "identifier": "traitmech:000104",
        "finding_id": "F-C5S4-DEF-SRC-005",
        "timestamp": CYCLE5_TIMESTAMP,
        "definition_source": "DOI:10.1128/mmbr.61.4.533-616.1997",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1128/mmbr.61.4.533-616.1997",
            "snippet": "N oxides as terminal electron acceptors",
            "notes": (
                "Zumft reviews the cell biology and molecular basis of "
                "denitrification, the stepwise respiratory reduction of nitrate to "
                "dinitrogen."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1128/mmbr.61.4.533-616.1997 "
            "(already present on ancestor records nitrogen_respiration.yaml and "
            "anaerobic_respiration.yaml evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 5 Stage 5 remediation of "
            "F-C5S4-DEF-SRC-005 in group "
            "G-C5S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/metabolism/sulfur_oxidation.yaml": {
        "identifier": "traitmech:000106",
        "finding_id": "F-C5S4-DEF-SRC-006",
        "timestamp": CYCLE5_TIMESTAMP,
        "definition_source": "DOI:10.1111/j.1574-6976.2009.00187.x",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1111/j.1574-6976.2009.00187.x",
            "snippet": "lithotrophic sulfur oxidation",
            "notes": (
                "Ghosh & Dam review the biochemistry and molecular biology of "
                "lithotrophic sulfur oxidation across bacteria and archaea."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1111/j.1574-6976.2009.00187.x "
            "(already present on lithotrophic.yaml "
            "causal_graphs[0].edges[2].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 5 Stage 5 remediation of "
            "F-C5S4-DEF-SRC-006 in group "
            "G-C5S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/physiology/catalase_activity.yaml": {
        "identifier": "traitmech:000075",
        "finding_id": "F-C5S4-DEF-SRC-007",
        "timestamp": CYCLE5_TIMESTAMP,
        "definition_source": "DOI:10.1007/s00018-003-3206-5",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1007/s00018-003-3206-5",
            "snippet": (
                "hydrogen peroxide to water and molecular oxygen, serving to "
                "protect cells"
            ),
            "notes": (
                "Chelikani, Fita & Loewen review the diversity of catalases, "
                "enzymes that dismutate hydrogen peroxide to water and oxygen."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1007/s00018-003-3206-5 "
            "(already present on oxidative_stress_response.yaml evidence[1]) to "
            "record-level evidence[0] to match definition_source (Cycle 5 Stage 5 "
            "remediation of F-C5S4-DEF-SRC-007 in group "
            "G-C5S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/fs_giy_yig_system.yaml": {
        "identifier": "traitmech:000346",
        "finding_id": "F-C6S4-DEF-SRC-001",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1016/j.cell.2022.07.014",
        "predecessor": FILLOL_SALOM_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1016/j.cell.2022.07.014",
            "snippet": (
                "the phage-inducible chromosomal islands (PICIs), carry an "
                "impressive arsenal of defense mechanisms"
            ),
            "notes": (
                "Fillol-Salom et al. support phage-inducible chromosomal islands as "
                "carriers of mobile-element defense mechanisms "
                "(PMID:35985290 / DOI:10.1016/j.cell.2022.07.014)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:35985290 to "
            "DOI:10.1016/j.cell.2022.07.014 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while preserving "
            "the PubMed cross-reference in notes (Cycle 6 Stage 5 remediation of "
            "F-C6S4-DEF-SRC-001 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/fs_hepn_tm_system.yaml": {
        "identifier": "traitmech:000347",
        "finding_id": "F-C6S4-DEF-SRC-002",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1016/j.cell.2022.07.014",
        "predecessor": FILLOL_SALOM_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1016/j.cell.2022.07.014",
            "snippet": (
                "the phage-inducible chromosomal islands (PICIs), carry an "
                "impressive arsenal of defense mechanisms"
            ),
            "notes": (
                "Fillol-Salom et al. support phage-inducible chromosomal islands as "
                "carriers of mobile-element defense mechanisms "
                "(PMID:35985290 / DOI:10.1016/j.cell.2022.07.014)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:35985290 to "
            "DOI:10.1016/j.cell.2022.07.014 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while preserving "
            "the PubMed cross-reference in notes (Cycle 6 Stage 5 remediation of "
            "F-C6S4-DEF-SRC-002 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/fs_hp_system.yaml": {
        "identifier": "traitmech:000348",
        "finding_id": "F-C6S4-DEF-SRC-003",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1016/j.cell.2022.07.014",
        "predecessor": FILLOL_SALOM_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1016/j.cell.2022.07.014",
            "snippet": (
                "the phage-inducible chromosomal islands (PICIs), carry an "
                "impressive arsenal of defense mechanisms"
            ),
            "notes": (
                "Fillol-Salom et al. support phage-inducible chromosomal islands as "
                "carriers of mobile-element defense mechanisms "
                "(PMID:35985290 / DOI:10.1016/j.cell.2022.07.014)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:35985290 to "
            "DOI:10.1016/j.cell.2022.07.014 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while preserving "
            "the PubMed cross-reference in notes (Cycle 6 Stage 5 remediation of "
            "F-C6S4-DEF-SRC-003 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/fs_hp_sdh_sah_system.yaml": {
        "identifier": "traitmech:000349",
        "finding_id": "F-C6S4-DEF-SRC-004",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1016/j.cell.2022.07.014",
        "predecessor": FILLOL_SALOM_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1016/j.cell.2022.07.014",
            "snippet": (
                "the phage-inducible chromosomal islands (PICIs), carry an "
                "impressive arsenal of defense mechanisms"
            ),
            "notes": (
                "Fillol-Salom et al. support phage-inducible chromosomal islands as "
                "carriers of mobile-element defense mechanisms "
                "(PMID:35985290 / DOI:10.1016/j.cell.2022.07.014)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:35985290 to "
            "DOI:10.1016/j.cell.2022.07.014 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while preserving "
            "the PubMed cross-reference in notes (Cycle 6 Stage 5 remediation of "
            "F-C6S4-DEF-SRC-004 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/fs_hsdr_like_system.yaml": {
        "identifier": "traitmech:000350",
        "finding_id": "F-C6S4-DEF-SRC-005",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1016/j.cell.2022.07.014",
        "predecessor": FILLOL_SALOM_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1016/j.cell.2022.07.014",
            "snippet": (
                "the phage-inducible chromosomal islands (PICIs), carry an "
                "impressive arsenal of defense mechanisms"
            ),
            "notes": (
                "Fillol-Salom et al. support phage-inducible chromosomal islands as "
                "carriers of mobile-element defense mechanisms "
                "(PMID:35985290 / DOI:10.1016/j.cell.2022.07.014)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:35985290 to "
            "DOI:10.1016/j.cell.2022.07.014 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while preserving "
            "the PubMed cross-reference in notes (Cycle 6 Stage 5 remediation of "
            "F-C6S4-DEF-SRC-005 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/fs_sma_system.yaml": {
        "identifier": "traitmech:000351",
        "finding_id": "F-C6S4-DEF-SRC-006",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1016/j.cell.2022.07.014",
        "predecessor": FILLOL_SALOM_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1016/j.cell.2022.07.014",
            "snippet": (
                "the phage-inducible chromosomal islands (PICIs), carry an "
                "impressive arsenal of defense mechanisms"
            ),
            "notes": (
                "Fillol-Salom et al. support phage-inducible chromosomal islands as "
                "carriers of mobile-element defense mechanisms "
                "(PMID:35985290 / DOI:10.1016/j.cell.2022.07.014)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:35985290 to "
            "DOI:10.1016/j.cell.2022.07.014 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while preserving "
            "the PubMed cross-reference in notes (Cycle 6 Stage 5 remediation of "
            "F-C6S4-DEF-SRC-006 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/mazef_system.yaml": {
        "identifier": "traitmech:000345",
        "finding_id": "F-C6S4-DEF-SRC-007",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1098/rsbl.2025.0080",
        "predecessor": {
            "reference": "PMID:40494395",
            "notes": (
                "Nikolic et al. directly tested MazEF as an Escherichia coli "
                "toxin-antitoxin module protecting against RNA phages."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1098/rsbl.2025.0080",
            "snippet": (
                "we investigated the role of a model toxin-antitoxin system, "
                "MazEF, in protecting Escherichia coli against two RNA phage "
                "species"
            ),
            "notes": (
                "Nikolic et al. directly tested MazEF as an Escherichia coli "
                "toxin-antitoxin module protecting against RNA phages "
                "(PMID:40494395 / DOI:10.1098/rsbl.2025.0080)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:40494395 to "
            "DOI:10.1098/rsbl.2025.0080 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while preserving "
            "the PubMed cross-reference in notes (Cycle 6 Stage 5 remediation of "
            "F-C6S4-DEF-SRC-007 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/mok_hok_sok_system.yaml": {
        "identifier": "traitmech:000372",
        "finding_id": "F-C6S4-DEF-SRC-008",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1128/jb.178.7.2044-2050.1996",
        "predecessor": {
            "reference": "PMID:8606182",
            "notes": (
                "Pecota and Wood tested whether a plasmid-carried hok/sok locus can act as "
                "a phage-exclusion mechanism."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1128/jb.178.7.2044-2050.1996",
            "snippet": (
                "To investigate whether the hok/sok locus evolved as a "
                "phage-exclusion mechanism, Escherichia coli cells that contain "
                "hok/sok on a pBR322-based plasmid were challenged with T1, T4, "
                "T5, T7, and lambda phage."
            ),
            "notes": (
                "Pecota and Wood tested whether a plasmid-carried hok/sok locus "
                "can act as a phage-exclusion mechanism "
                "(PMID:8606182 / DOI:10.1128/jb.178.7.2044-2050.1996)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:8606182 to "
            "DOI:10.1128/jb.178.7.2044-2050.1996 so definition_source has an "
            "exact matching snippet-backed record-level evidence item while "
            "preserving the PubMed cross-reference in notes (Cycle 6 Stage 5 "
            "remediation of F-C6S4-DEF-SRC-008 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/pfiat_system.yaml": {
        "identifier": "traitmech:000365",
        "finding_id": "F-C6S4-DEF-SRC-009",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1111/1751-7915.13570",
        "predecessor": {
            "reference": "PMID:32246813",
            "notes": (
                "Li et al. experimentally identify PA0729 and Rorf0727 in the Pf4 prophage "
                "as a PfiT/PfiA type II toxin-antitoxin pair."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1111/1751-7915.13570",
            "snippet": (
                "we provided experimental evidence to demonstrate that PA0729 "
                "and the upstream ORF Rorf0727 near the right attachment site of "
                "Pf4 form a type II toxin/antitoxin (TA) pair."
            ),
            "notes": (
                "Li et al. experimentally identify PA0729 and Rorf0727 in the "
                "Pf4 prophage as a PfiT/PfiA type II toxin-antitoxin pair "
                "(PMID:32246813 / DOI:10.1111/1751-7915.13570)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:32246813 to "
            "DOI:10.1111/1751-7915.13570 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while preserving "
            "the PubMed cross-reference in notes (Cycle 6 Stage 5 remediation of "
            "F-C6S4-DEF-SRC-009 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/prrc_system.yaml": {
        "identifier": "traitmech:000364",
        "finding_id": "F-C6S4-DEF-SRC-010",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1186/1743-422X-7-360",
        "predecessor": {
            "reference": "PMID:21129205",
            "notes": (
                "Uzan et al. name PrrC as a T4-mediated phage-exclusion system that "
                "activates a latent endoribonuclease."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1186/1743-422X-7-360",
            "snippet": (
                "phage exclusion systems that involve T4-mediated activation of "
                "a latent endoribonuclease (PrrC) and cofactor-assisted "
                "activation of EF-Tu proteolysis (Gol-Lit)"
            ),
            "notes": (
                "Uzan et al. name PrrC as a T4-mediated phage-exclusion system "
                "that activates a latent endoribonuclease "
                "(PMID:21129205 / DOI:10.1186/1743-422X-7-360)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:21129205 to "
            "DOI:10.1186/1743-422X-7-360 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while preserving "
            "the PubMed cross-reference in notes (Cycle 6 Stage 5 remediation of "
            "F-C6S4-DEF-SRC-010 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/rloc_system.yaml": {
        "identifier": "traitmech:000366",
        "finding_id": "F-C6S4-DEF-SRC-011",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1111/j.1365-2958.2008.06387.x",
        "predecessor": {
            "reference": "PMID:18681940",
            "notes": (
                "Davidov and Kaufmann identify RloC as a conserved bacterial wobble "
                "nucleotide-excising, zinc-responsive tRNase related to PrrC."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1111/j.1365-2958.2008.06387.x",
            "snippet": (
                "The conserved bacterial protein RloC, a distant homologue of "
                "the tRNA(Lys) anticodon nuclease (ACNase) PrrC, is shown here "
                "to act as a wobble nucleotide-excising and Zn(++)-responsive "
                "tRNase."
            ),
            "notes": (
                "Davidov and Kaufmann identify RloC as a conserved bacterial "
                "wobble nucleotide-excising, zinc-responsive tRNase related to "
                "PrrC (PMID:18681940 / DOI:10.1111/j.1365-2958.2008.06387.x)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:18681940 to "
            "DOI:10.1111/j.1365-2958.2008.06387.x so definition_source has an "
            "exact matching snippet-backed record-level evidence item while "
            "preserving the PubMed cross-reference in notes (Cycle 6 Stage 5 "
            "remediation of F-C6S4-DEF-SRC-011 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/rnlab_system.yaml": {
        "identifier": "traitmech:000367",
        "finding_id": "F-C6S4-DEF-SRC-012",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1534/genetics.110.121798",
        "predecessor": {
            "reference": "PMID:20980243",
            "notes": (
                "Koga et al. frame RnlA-dependent RNase LS activity as a potential "
                "antagonist of bacteriophage T4 dmd mutants."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1534/genetics.110.121798",
            "snippet": (
                "RNase LS was originally identified as a potential antagonist "
                "of bacteriophage T4 infection. When T4 dmd is defective, RNase "
                "LS activity rapidly increases after T4 infection and cleaves "
                "T4 mRNAs to antagonize T4 reproduction."
            ),
            "notes": (
                "Koga et al. frame RnlA-dependent RNase LS activity as a "
                "potential antagonist of bacteriophage T4 dmd mutants "
                "(PMID:20980243 / DOI:10.1534/genetics.110.121798)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:20980243 to "
            "DOI:10.1534/genetics.110.121798 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while preserving "
            "the PubMed cross-reference in notes (Cycle 6 Stage 5 remediation of "
            "F-C6S4-DEF-SRC-012 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/tagi_system.yaml": {
        "identifier": "traitmech:000513",
        "finding_id": "F-C6S4-DEF-SRC-013",
        "timestamp": CYCLE6_TIMESTAMP,
        "definition_source": "DOI:10.1093/nar/gky781",
        "predecessor": {
            "reference": "PMID:30202937",
            "notes": (
                "Kisiala et al. support TagI as a member of an SRA-HNH "
                "modification-dependent restriction endonuclease family."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1093/nar/gky781",
            "snippet": (
                "TagI belongs to the recently characterized SRA-HNH family of "
                "modification-dependent restriction endonucleases (REases) that "
                "also includes ScoA3IV (Sco5333) and TbiR51I (Tbis1)."
            ),
            "notes": (
                "Kisiala et al. support TagI as a member of an SRA-HNH "
                "modification-dependent restriction endonuclease family "
                "(PMID:30202937 / DOI:10.1093/nar/gky781)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:30202937 to "
            "DOI:10.1093/nar/gky781 so definition_source has an exact matching "
            "snippet-backed record-level evidence item while preserving the "
            "PubMed cross-reference in notes (Cycle 6 Stage 5 remediation of "
            "F-C6S4-DEF-SRC-013 in group "
            "G-C6S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/abia_system.yaml": {
        "identifier": "traitmech:000344",
        "finding_id": "F-C7S4-DEF-SRC-001",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1128/aem.60.4.1129-1136.1994",
        "predecessor": {
            "reference": "PMID:16349225",
            "notes": (
                "Dinsmore and Klaenhammer describe abiA as the former hsp "
                "abortive-infection determinant and connect AbiA activity to inhibition of "
                "phage DNA replication."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1128/aem.60.4.1129-1136.1994",
            "snippet": (
                "The abiA gene (formerly hsp) encodes an abortive phage "
                "infection mechanism which inhibits phage DNA replication."
            ),
            "notes": (
                "Dinsmore and Klaenhammer describe abiA as the former hsp "
                "abortive-infection determinant and connect AbiA activity to "
                "inhibition of phage DNA replication "
                "(PMID:16349225 / DOI:10.1128/aem.60.4.1129-1136.1994)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:16349225 to "
            "DOI:10.1128/aem.60.4.1129-1136.1994 so definition_source has an "
            "exact matching snippet-backed record-level evidence item while "
            "preserving the PubMed cross-reference in notes (Cycle 7 Stage 5 "
            "remediation of F-C7S4-DEF-SRC-001 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/abib_system.yaml": {
        "identifier": "traitmech:000319",
        "finding_id": "F-C7S4-DEF-SRC-002",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1046/j.1365-2958.1996.371896.x",
        "predecessor": {
            "reference": "PMID:8825768",
            "notes": (
                "Parreira et al. place AbiB in the abortive-infection class and show that "
                "it blocks the sensitive lactococcal phage bIL170 on Lactococcus lactis "
                "IL1403."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1046/j.1365-2958.1996.371896.x",
            "snippet": (
                "The abortive infection determinant AbiB prevents growth of "
                "the sensitive phage bIL170, but not of the resistant phage "
                "bIL41, on Lactococcus lactis strain IL1403"
            ),
            "notes": (
                "Parreira et al. place AbiB in the abortive-infection class "
                "and show that it blocks the sensitive lactococcal phage "
                "bIL170 on Lactococcus lactis IL1403 "
                "(PMID:8825768 / DOI:10.1046/j.1365-2958.1996.371896.x)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:8825768 to "
            "DOI:10.1046/j.1365-2958.1996.371896.x so definition_source has "
            "an exact matching snippet-backed record-level evidence item while "
            "preserving the PubMed cross-reference in notes (Cycle 7 Stage 5 "
            "remediation of F-C7S4-DEF-SRC-002 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/abic_system.yaml": {
        "identifier": "traitmech:000320",
        "finding_id": "F-C7S4-DEF-SRC-003",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1128/jb.174.22.7463-7469.1992",
        "predecessor": {
            "reference": "PMID:1429469",
            "notes": (
                "Durmaz et al. subcloned the Prf determinant from the Lactococcus lactis "
                "ME2 conjugative plasmid pTN20."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1128/jb.174.22.7463-7469.1992",
            "snippet": (
                "The genetic determinant for Prf (phage resistance five) was "
                "subcloned from the conjugative plasmid pTN20"
            ),
            "notes": (
                "Durmaz et al. subcloned the Prf determinant from the "
                "Lactococcus lactis ME2 conjugative plasmid pTN20 "
                "(PMID:1429469 / DOI:10.1128/jb.174.22.7463-7469.1992)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:1429469 to "
            "DOI:10.1128/jb.174.22.7463-7469.1992 so definition_source has "
            "an exact matching snippet-backed record-level evidence item while "
            "preserving the PubMed cross-reference in notes (Cycle 7 Stage 5 "
            "remediation of F-C7S4-DEF-SRC-003 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/abid_system.yaml": {
        "identifier": "traitmech:000318",
        "finding_id": "F-C7S4-DEF-SRC-004",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1128/aem.61.5.2023-2026.1995",
        "predecessor": {
            "reference": "PMID:7646042",
            "notes": (
                "McLandsborough et al. cloned the pBF61-derived fragment from Lactococcus "
                "lactis subsp. lactis KR5 and showed that it conferred an Abi phenotype."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1128/aem.61.5.2023-2026.1995",
            "snippet": (
                "A 6.3-kb fragment from pBF61 in Lactococcus lactis subsp. "
                "lactis KR5 was cloned and found to confer an abortive phage "
                "infection (Abi+) phenotype"
            ),
            "notes": (
                "McLandsborough et al. cloned the pBF61-derived fragment from "
                "Lactococcus lactis subsp. lactis KR5 and showed that it "
                "conferred an Abi phenotype "
                "(PMID:7646042 / DOI:10.1128/aem.61.5.2023-2026.1995)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:7646042 to "
            "DOI:10.1128/aem.61.5.2023-2026.1995 so definition_source has an "
            "exact matching snippet-backed record-level evidence item while "
            "preserving the PubMed cross-reference in notes (Cycle 7 Stage 5 "
            "remediation of F-C7S4-DEF-SRC-004 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/abii_system.yaml": {
        "identifier": "traitmech:000316",
        "finding_id": "F-C7S4-DEF-SRC-005",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1016/S0168-1656(97)01692-1",
        "predecessor": {
            "reference": "PMID:9195753",
            "notes": (
                "Su et al. identified plasmid pND852 from Lactococcus lactis M138 as the "
                "source of the abiI-associated phage resistance locus."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1016/S0168-1656(97)01692-1",
            "snippet": (
                "Plasmid pND852 (56 kb) encodes nisin resistance and was "
                "isolated from Lactococcus lactis ssp lactis (L. lactis) M138 "
                "by conjugation to L. lactis LM0230"
            ),
            "notes": (
                "Su et al. identified plasmid pND852 from Lactococcus lactis "
                "M138 as the source of the abiI-associated phage resistance "
                "locus (PMID:9195753 / DOI:10.1016/S0168-1656(97)01692-1)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:9195753 to "
            "DOI:10.1016/S0168-1656(97)01692-1 so definition_source has an "
            "exact matching snippet-backed record-level evidence item while "
            "preserving the PubMed cross-reference in notes (Cycle 7 Stage 5 "
            "remediation of F-C7S4-DEF-SRC-005 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/abir_system.yaml": {
        "identifier": "traitmech:000317",
        "finding_id": "F-C7S4-DEF-SRC-006",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1128/AEM.66.6.2647-2651.2000",
        "predecessor": {
            "reference": "PMID:10831451",
            "notes": (
                "Twomey et al. identify native Lactococcus lactis plasmid pKR223 as the "
                "source of a restriction-modification system and a separate "
                "abortive-infection determinant."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1128/AEM.66.6.2647-2651.2000",
            "snippet": (
                "The native lactococcal plasmid pKR223 encodes two distinct "
                "phage resistance mechanisms, a restriction and modification "
                "(R/M) system designated LlaKR2I and an abortive infection "
                "mechanism (Abi) which affects prolate-headed-phage proliferation"
            ),
            "notes": (
                "Twomey et al. identify native Lactococcus lactis plasmid "
                "pKR223 as the source of a restriction-modification system "
                "and a separate abortive-infection determinant "
                "(PMID:10831451 / DOI:10.1128/AEM.66.6.2647-2651.2000)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:10831451 to "
            "DOI:10.1128/AEM.66.6.2647-2651.2000 so definition_source has an "
            "exact matching snippet-backed record-level evidence item while "
            "preserving the PubMed cross-reference in notes (Cycle 7 Stage 5 "
            "remediation of F-C7S4-DEF-SRC-006 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/abiu_system.yaml": {
        "identifier": "traitmech:000321",
        "finding_id": "F-C7S4-DEF-SRC-007",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1128/AEM.67.11.5225-5232.2001",
        "predecessor": {
            "reference": "PMID:11679349",
            "notes": (
                "Dai et al. identify AbiU as a novel Lactococcus lactis abortive-infection "
                "system."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1128/AEM.67.11.5225-5232.2001",
            "snippet": (
                "This study reports on the identification and "
                "characterization of a novel abortive infection system, "
                "AbiU, from Lactococcus lactis."
            ),
            "notes": (
                "Dai et al. identify AbiU as a novel Lactococcus lactis "
                "abortive-infection system "
                "(PMID:11679349 / DOI:10.1128/AEM.67.11.5225-5232.2001)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:11679349 to "
            "DOI:10.1128/AEM.67.11.5225-5232.2001 so definition_source has an "
            "exact matching snippet-backed record-level evidence item while "
            "preserving the PubMed cross-reference in notes (Cycle 7 Stage 5 "
            "remediation of F-C7S4-DEF-SRC-007 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/lit_system.yaml": {
        "identifier": "traitmech:000363",
        "finding_id": "F-C7S4-DEF-SRC-008",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1021/bi0495026",
        "predecessor": {
            "reference": "PMID:15196039",
            "notes": (
                "Copeland et al. support host Lit as a T4-activated bacteriophage-exclusion "
                "peptidase that cleaves EF-Tu and leads to cell death."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1021/bi0495026",
            "snippet": (
                "Bacteriophage exclusion is a suicide response to viral "
                "infection. In strains of Escherichia coli K-12 infected with "
                "T4 phage this process is mediated by the host-encoded Lit "
                "peptidase. Lit is activated by a unique sequence in the "
                "major head protein of the T4 phage (the Gol sequence) which "
                "then cleaves site-specifically the host translation factor "
                "EF-Tu, ultimately leading to cell death."
            ),
            "notes": (
                "Copeland et al. support host Lit as a T4-activated "
                "bacteriophage-exclusion peptidase that cleaves EF-Tu and "
                "leads to cell death "
                "(PMID:15196039 / DOI:10.1021/bi0495026)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from PMID:15196039 to "
            "DOI:10.1021/bi0495026 so definition_source has an exact matching "
            "snippet-backed record-level evidence item while preserving the "
            "PubMed cross-reference in notes (Cycle 7 Stage 5 remediation of "
            "F-C7S4-DEF-SRC-008 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/card_nlr_endonuclease_system.yaml": {
        "identifier": "traitmech:000550",
        "finding_id": "F-C7S4-DEF-SRC-009",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1101/2023.05.28.542683",
        "predecessor": WEIN_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1101/2023.05.28.542683",
            "snippet": (
                "Here we show that CARD-like domains are present in defense "
                "systems that protect bacteria against phage."
            ),
            "notes": (
                "Wein et al. support bacterial CARD-like domains as parts of "
                "anti-phage defense systems "
                "(https://europepmc.org/article/PPR/PPR668921 / "
                "DOI:10.1101/2023.05.28.542683)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from "
            "https://europepmc.org/article/PPR/PPR668921 to "
            "DOI:10.1101/2023.05.28.542683 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while "
            "preserving the EuropePMC preprint cross-reference in notes "
            "(Cycle 7 Stage 5 remediation of F-C7S4-DEF-SRC-009 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/card_nlr_gasdermin_system.yaml": {
        "identifier": "traitmech:000555",
        "finding_id": "F-C7S4-DEF-SRC-010",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1101/2023.05.28.542683",
        "predecessor": WEIN_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1101/2023.05.28.542683",
            "snippet": (
                "Here we show that CARD-like domains are present in defense "
                "systems that protect bacteria against phage."
            ),
            "notes": (
                "Wein et al. support bacterial CARD-like domains as parts of "
                "anti-phage defense systems "
                "(https://europepmc.org/article/PPR/PPR668921 / "
                "DOI:10.1101/2023.05.28.542683)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from "
            "https://europepmc.org/article/PPR/PPR668921 to "
            "DOI:10.1101/2023.05.28.542683 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while "
            "preserving the EuropePMC preprint cross-reference in notes "
            "(Cycle 7 Stage 5 remediation of F-C7S4-DEF-SRC-010 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/card_nlr_phospho_system.yaml": {
        "identifier": "traitmech:000551",
        "finding_id": "F-C7S4-DEF-SRC-011",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1101/2023.05.28.542683",
        "predecessor": WEIN_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1101/2023.05.28.542683",
            "snippet": (
                "Here we show that CARD-like domains are present in defense "
                "systems that protect bacteria against phage."
            ),
            "notes": (
                "Wein et al. support bacterial CARD-like domains as parts of "
                "anti-phage defense systems "
                "(https://europepmc.org/article/PPR/PPR668921 / "
                "DOI:10.1101/2023.05.28.542683)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from "
            "https://europepmc.org/article/PPR/PPR668921 to "
            "DOI:10.1101/2023.05.28.542683 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while "
            "preserving the EuropePMC preprint cross-reference in notes "
            "(Cycle 7 Stage 5 remediation of F-C7S4-DEF-SRC-011 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/card_nlr_subtilase_system.yaml": {
        "identifier": "traitmech:000553",
        "finding_id": "F-C7S4-DEF-SRC-012",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1101/2023.05.28.542683",
        "predecessor": WEIN_PREDECESSOR,
        "evidence_entry": {
            "reference": "DOI:10.1101/2023.05.28.542683",
            "snippet": (
                "Here we show that CARD-like domains are present in defense "
                "systems that protect bacteria against phage."
            ),
            "notes": (
                "Wein et al. support bacterial CARD-like domains as parts of "
                "anti-phage defense systems "
                "(https://europepmc.org/article/PPR/PPR668921 / "
                "DOI:10.1101/2023.05.28.542683)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from "
            "https://europepmc.org/article/PPR/PPR668921 to "
            "DOI:10.1101/2023.05.28.542683 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while "
            "preserving the EuropePMC preprint cross-reference in notes "
            "(Cycle 7 Stage 5 remediation of F-C7S4-DEF-SRC-012 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/card_nlr_system.yaml": {
        "identifier": "traitmech:000337",
        "finding_id": "F-C7S4-DEF-SRC-013",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1101/2023.05.28.542683",
        "predecessor": {
            "reference": "https://europepmc.org/article/PPR/PPR668921",
            "notes": (
                "The Wein et al. abstract supports CARD-like-domain systems as bacterial "
                "phage-defense systems."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1101/2023.05.28.542683",
            "snippet": (
                "Here we show that CARD-like domains are present in defense "
                "systems that protect bacteria against phage."
            ),
            "notes": (
                "The Wein et al. abstract supports CARD-like-domain systems "
                "as bacterial phage-defense systems "
                "(https://europepmc.org/article/PPR/PPR668921 / "
                "DOI:10.1101/2023.05.28.542683)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from "
            "https://europepmc.org/article/PPR/PPR668921 to "
            "DOI:10.1101/2023.05.28.542683 so definition_source has an exact "
            "matching snippet-backed record-level evidence item while "
            "preserving the EuropePMC preprint cross-reference in notes "
            "(Cycle 7 Stage 5 remediation of F-C7S4-DEF-SRC-013 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/nlr_like_bnacht_system.yaml": {
        "identifier": "traitmech:000408",
        "finding_id": "F-C7S4-DEF-SRC-014",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1016/j.cell.2023.04.015",
        "predecessor": {
            "reference": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10294775/",
            "notes": (
                "Kibby et al. support NACHT-module proteins as bacterial NLR-related "
                "proteins that defend against phages."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1016/j.cell.2023.04.015",
            "snippet": (
                "Here we show that proteins containing a NACHT module, the "
                "central feature of the animal nucleotide-binding domain and "
                "leucine-rich repeat-containing gene family (NLRs), are found "
                "in bacteria and defend against phages."
            ),
            "notes": (
                "Kibby et al. support NACHT-module proteins as bacterial "
                "NLR-related proteins that defend against phages "
                "(https://pmc.ncbi.nlm.nih.gov/articles/PMC10294775/ / "
                "DOI:10.1016/j.cell.2023.04.015)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from "
            "https://pmc.ncbi.nlm.nih.gov/articles/PMC10294775/ to "
            "DOI:10.1016/j.cell.2023.04.015 so definition_source has an "
            "exact matching snippet-backed record-level evidence item while "
            "preserving the PubMed Central cross-reference in notes (Cycle 7 "
            "Stage 5 remediation of F-C7S4-DEF-SRC-014 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/pd_t2_1_system.yaml": {
        "identifier": "traitmech:000476",
        "finding_id": "F-C7S4-DEF-SRC-015",
        "timestamp": CYCLE7_TIMESTAMP,
        "definition_source": "DOI:10.1038/s41564-025-02239-6",
        "predecessor": {
            "reference": "https://pmc.ncbi.nlm.nih.gov/articles/PMC12875140/",
            "notes": (
                "Goedecke et al. report that T7 gp17 and additional tail fiber proteins "
                "activated the previously undescribed PD-T2-1 antiphage system."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1038/s41564-025-02239-6",
            "snippet": (
                "Two phage proteins were further investigated, revealing T7 "
                "gp17 and additional tail fiber proteins activated the "
                "undescribed antiphage system PD-T2\u20131 and identifying "
                "\u03bb gpE major capsid protein activated the antiphage "
                "system Avs8."
            ),
            "notes": (
                "Goedecke et al. report that T7 gp17 and additional tail "
                "fiber proteins activated the previously undescribed PD-T2-1 "
                "antiphage system "
                "(https://pmc.ncbi.nlm.nih.gov/articles/PMC12875140/ / "
                "DOI:10.1038/s41564-025-02239-6)."
            ),
        },
        "changes": (
            "Aligned record-level evidence[0].reference from "
            "https://pmc.ncbi.nlm.nih.gov/articles/PMC12875140/ to "
            "DOI:10.1038/s41564-025-02239-6 so definition_source has an "
            "exact matching snippet-backed record-level evidence item while "
            "preserving the PubMed Central cross-reference in notes (Cycle 7 "
            "Stage 5 remediation of F-C7S4-DEF-SRC-015 in group "
            "G-C7S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    # Cycle 8 Stage 5 remediation (#2002): 12 open findings from Cycle 8 Stage 4
    "data/traits/ecology/biofilm_formation.yaml": {
        "identifier": "traitmech:000053",
        "finding_id": "F-C8S4-DEF-SRC-001",
        "timestamp": CYCLE8_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro.2016.94",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro.2016.94",
            "snippet": (
                "Bacterial biofilms are formed by communities that are embedded "
                "in a self-produced matrix of extracellular polymeric substances (EPS)."
            ),
            "notes": (
                "Flemming et al. describe matrix-enclosed, surface-associated "
                "communities (biofilms) as an emergent, distinct mode of bacterial life."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro.2016.94 "
            "(Flemming et al. 2016, already present on "
            "causal_graphs[0].edges[5].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 8 Stage 5 remediation of "
            "F-C8S4-DEF-SRC-001 in group "
            "G-C8S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/commensalism.yaml": {
        "identifier": "traitmech:000042",
        "finding_id": "F-C8S4-DEF-SRC-002",
        "timestamp": CYCLE8_TIMESTAMP,
        "definition_source": "DOI:10.1038/s41579-021-00550-7",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/s41579-021-00550-7",
            "snippet": (
                "Symbiotic interactions can be neutral, harmful or have beneficial "
                "effects on the host organism. However, growing evidence suggests "
                "that microbial symbionts can evolve rapidly, resulting in drastic "
                "transitions along the parasite-mutualist continuum."
            ),
            "notes": (
                "Drew et al. place commensalism on the parasite-mutualist "
                "continuum as a near-neutral host interaction."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/s41579-021-00550-7 "
            "(Drew et al. 2021, already present on "
            "causal_graphs[0].edges[11].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 8 Stage 5 remediation of "
            "F-C8S4-DEF-SRC-002 in group "
            "G-C8S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/endosymbiosis.yaml": {
        "identifier": "traitmech:000045",
        "finding_id": "F-C8S4-DEF-SRC-003",
        "timestamp": CYCLE8_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro2670",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro2670",
            "snippet": (
                "Since 2006, numerous cases of bacterial symbionts with "
                "extraordinarily small genomes have been reported. These "
                "organisms represent independent lineages from diverse bacterial "
                "groups. They have diminutive gene sets that rival some "
                "mitochondria and chloroplasts in terms of gene numbers and lack "
                "genes that are considered to be essential in other bacteria."
            ),
            "notes": (
                'McCutcheon & Moran, "Extreme genome reduction in symbiotic '
                'bacteria", characterize intracellular endosymbionts and their '
                "diminished genomes."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro2670 "
            "(McCutcheon & Moran 2011, already present on "
            "causal_graphs[0].edges[0].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 8 Stage 5 remediation of "
            "F-C8S4-DEF-SRC-003 in group "
            "G-C8S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/gut_associated.yaml": {
        "identifier": "traitmech:000052",
        "finding_id": "F-C8S4-DEF-SRC-004",
        "timestamp": CYCLE8_TIMESTAMP,
        "definition_source": "DOI:10.1126/science.1104816",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1126/science.1104816",
            "snippet": (
                "The distal human intestine represents an anaerobic bioreactor "
                "programmed with an enormous population of bacteria, dominated by "
                "relatively few divisions that are highly diverse at the "
                "strain/subspecies level. This microbiota and its collective "
                "genomes (microbiome) provide us with genetic and metabolic "
                "attributes we have not been required to evolve on our own, "
                "including the ability to harvest otherwise inaccessible nutrients."
            ),
            "notes": (
                "B\u00e4ckhed et al. characterize the distal intestine as a dense "
                "microbial habitat whose residents provide metabolic capabilities "
                "to the host."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1126/science.1104816 "
            "(B\u00e4ckhed et al. 2005, already present on "
            "causal_graphs[0].edges[8].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 8 Stage 5 remediation of "
            "F-C8S4-DEF-SRC-004 in group "
            "G-C8S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/host_associated.yaml": {
        "identifier": "traitmech:000049",
        "finding_id": "F-C8S4-DEF-SRC-005",
        "timestamp": CYCLE8_TIMESTAMP,
        "definition_source": "DOI:10.1073/pnas.1218525110",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1073/pnas.1218525110",
            "snippet": (
                "This review examines how a growing knowledge of the vast range "
                "of animal-bacterial interactions, whether in shared ecosystems "
                "or intimate symbioses, is fundamentally altering our "
                "understanding of animal biology."
            ),
            "notes": (
                "McFall-Ngai et al. document the ubiquity of host-associated "
                "microbial communities across the animal kingdom."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1073/pnas.1218525110 "
            "(McFall-Ngai et al. 2013, already present on "
            "causal_graphs[0].edges[0].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 8 Stage 5 remediation of "
            "F-C8S4-DEF-SRC-005 in group "
            "G-C8S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/mutualism.yaml": {
        "identifier": "traitmech:000041",
        "finding_id": "F-C8S4-DEF-SRC-006",
        "timestamp": CYCLE8_TIMESTAMP,
        "definition_source": "DOI:10.1073/pnas.1218525110",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1073/pnas.1218525110",
            "snippet": (
                "This review examines how a growing knowledge of the vast range "
                "of animal-bacterial interactions, whether in shared ecosystems "
                "or intimate symbioses, is fundamentally altering our "
                "understanding of animal biology."
            ),
            "notes": (
                "McFall-Ngai et al. document widespread mutually beneficial "
                "host-microbe associations across animals."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1073/pnas.1218525110 "
            "(McFall-Ngai et al. 2013, already present on "
            "causal_graphs[0].edges[5].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 8 Stage 5 remediation of "
            "F-C8S4-DEF-SRC-006 in group "
            "G-C8S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/nitrogen_fixing_symbiosis.yaml": {
        "identifier": "traitmech:000044",
        "finding_id": "F-C8S4-DEF-SRC-007",
        "timestamp": CYCLE8_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro.2017.171",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro.2017.171",
            "snippet": (
                "Rhizobia are some of the best-studied plant microbiota. These "
                "oligotrophic Alphaproteobacteria or Betaproteobacteria form "
                "symbioses with their legume hosts."
            ),
            "notes": (
                "Poole et al. describe the free-living-to-endosymbiont transition "
                "of rhizobia that forms N2-fixing legume root nodules."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro.2017.171 "
            "(Poole et al. 2018, already present on "
            "causal_graphs[0].edges[10].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 8 Stage 5 remediation of "
            "F-C8S4-DEF-SRC-007 in group "
            "G-C8S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/opportunistic_pathogen.yaml": {
        "identifier": "traitmech:000046",
        "finding_id": "F-C8S4-DEF-SRC-008",
        "timestamp": CYCLE8_TIMESTAMP,
        "definition_source": "DOI:10.1016/j.tim.2012.04.005",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1016/j.tim.2012.04.005",
            "snippet": (
                "An increasing number of studies now demonstrate that many "
                "opportunistic pathogens (OPs) do not conform to these "
                "assumptions, with virulence factors maintained instead because "
                "of advantages in non-parasitic contexts."
            ),
            "notes": (
                'Brown, Cornforth & Mideo, "Evolution of virulence in '
                'opportunistic pathogens", support context-dependent virulence '
                "maintained by advantages outside the host."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1016/j.tim.2012.04.005 "
            "(Brown, Cornforth & Mideo 2012, already present on "
            "causal_graphs[0].edges[6].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 8 Stage 5 remediation of "
            "F-C8S4-DEF-SRC-008 in group "
            "G-C8S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/parasitism.yaml": {
        "identifier": "traitmech:000043",
        "finding_id": "F-C8S4-DEF-SRC-009",
        "timestamp": CYCLE8_TIMESTAMP,
        "definition_source": "DOI:10.1038/s41579-021-00550-7",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/s41579-021-00550-7",
            "snippet": (
                "Symbiotic interactions can be neutral, harmful or have beneficial "
                "effects on the host organism. However, growing evidence suggests "
                "that microbial symbionts can evolve rapidly, resulting in drastic "
                "transitions along the parasite-mutualist continuum."
            ),
            "notes": (
                "Drew et al. define parasitism as the harmful pole of the "
                "parasite-mutualist continuum and describe evolutionary "
                "transitions along it."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/s41579-021-00550-7 "
            "(Drew et al. 2021, already present on "
            "causal_graphs[0].edges[10].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 8 Stage 5 remediation of "
            "F-C8S4-DEF-SRC-009 in group "
            "G-C8S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/predatory_bacterium.yaml": {
        "identifier": "traitmech:000054",
        "finding_id": "F-C8S4-DEF-SRC-010",
        "timestamp": CYCLE8_TIMESTAMP,
        "definition_source": "DOI:10.1146/annurev.micro.091208.073346",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1146/annurev.micro.091208.073346",
            "snippet": (
                "Bdellovibrio species are naturally predatory, small, motile, "
                "Deltaproteobacteria that invade the periplasm of other larger "
                "gram-negative bacteria, killing and digesting them."
            ),
            "notes": (
                'Sockett, "Predatory lifestyle of Bdellovibrio bacteriovorus", '
                "describes invasion, killing, and digestion of prey bacteria as "
                "a predatory lifestyle."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1146/annurev.micro.091208.073346 (Sockett 2009, already "
            "present on causal_graphs[0].edges[8].evidence[0]) to record-level "
            "evidence[0] to match definition_source (Cycle 8 Stage 5 remediation "
            "of F-C8S4-DEF-SRC-010 in group "
            "G-C8S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/rhizosphere_association.yaml": {
        "identifier": "traitmech:000051",
        "finding_id": "F-C8S4-DEF-SRC-011",
        "timestamp": CYCLE8_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro3109",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro3109",
            "snippet": (
                "The rhizosphere is the interface between plant roots and soil "
                "where interactions among a myriad of microorganisms and "
                "invertebrates affect biogeochemical cycling, plant growth and "
                "tolerance to biotic and abiotic stress."
            ),
            "notes": (
                'Philippot et al., "Going back to the roots", define the '
                "rhizosphere as a distinct, root-influenced microbial habitat."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro3109 "
            "(Philippot et al. 2013, already present on "
            "causal_graphs[0].edges[0].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 8 Stage 5 remediation of "
            "F-C8S4-DEF-SRC-011 in group "
            "G-C8S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/ecology/symbiosis.yaml": {
        "identifier": "traitmech:000040",
        "finding_id": "F-C8S4-DEF-SRC-012",
        "timestamp": CYCLE8_TIMESTAMP,
        "definition_source": "DOI:10.1073/pnas.1218525110",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1073/pnas.1218525110",
            "snippet": (
                "This review examines how a growing knowledge of the vast range "
                "of animal-bacterial interactions, whether in shared ecosystems "
                "or intimate symbioses, is fundamentally altering our "
                "understanding of animal biology."
            ),
            "notes": (
                'McFall-Ngai et al., "Animals in a bacterial world", supports '
                "persistent host-microbe association (symbiosis) as a pervasive "
                "microbial lifestyle; parent of the "
                "mutualism/commensalism/parasitism sub-variants."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1073/pnas.1218525110 "
            "(McFall-Ngai et al. 2013, already present on "
            "causal_graphs[0].edges[0].evidence[0]) to record-level evidence[0] "
            "to match definition_source (Cycle 8 Stage 5 remediation of "
            "F-C8S4-DEF-SRC-012 in group "
            "G-C8S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    # Cycle 9 Stage 5 remediation (#2002): 9 open findings from Cycle 9 Stage 4
    "data/traits/physiology/antibiotic_resistance.yaml": {
        "identifier": "traitmech:000088",
        "finding_id": "F-C9S4-DEF-SRC-001",
        "timestamp": CYCLE9_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro3380",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro3380",
            "snippet": (
                "This article reviews recent advances in our understanding of the "
                "mechanisms by which bacteria are either intrinsically resistant or "
                "acquire resistance to antibiotics, including the prevention of "
                "access to drug targets, changes in the structure and protection of "
                "antibiotic targets and the direct modification or inactivation of "
                "antibiotics."
            ),
            "notes": (
                "Blair et al. review the molecular mechanisms of antibiotic "
                "resistance (efflux, target alteration, drug inactivation, reduced "
                "uptake)."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro3380 "
            "(Blair et al. 2015, PMID:25435309) to record-level evidence[0] to "
            "match definition_source (Cycle 9 Stage 5 remediation of "
            "F-C9S4-DEF-SRC-001 in group "
            "G-C9S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/physiology/bioluminescence.yaml": {
        "identifier": "traitmech:000085",
        "finding_id": "F-C9S4-DEF-SRC-002",
        "timestamp": CYCLE9_TIMESTAMP,
        "definition_source": "DOI:10.1016/j.csbj.2018.11.003",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1016/j.csbj.2018.11.003",
            "snippet": (
                "In bacteria, the heterodimeric luciferase catalyzes the "
                "monooxygenation of long-chain aliphatic aldehydes to the "
                "corresponding acids utilizing reduced FMN and molecular oxygen. "
                "The energy released as a photon results from an excited state "
                "flavin-4a-hydroxide, emitting light centered around 490 nm."
            ),
            "notes": (
                "Brodl, Winkler & Macheroux review the molecular mechanisms of "
                "bacterial bioluminescence and the luciferase reaction."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1016/j.csbj.2018.11.003 "
            "(Brodl, Winkler & Macheroux 2018, PMID:30546856 / PMC6279958) to "
            "record-level evidence[0] to match definition_source (Cycle 9 Stage 5 "
            "remediation of F-C9S4-DEF-SRC-002 in group "
            "G-C9S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/physiology/chemotaxis.yaml": {
        "identifier": "traitmech:000086",
        "finding_id": "F-C9S4-DEF-SRC-003",
        "timestamp": CYCLE9_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrm1524",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrm1524",
            "snippet": (
                "Bacteria must be able to respond to a changing environment, and "
                "one way to respond is to move. The transduction of sensory signals "
                "alters the concentration of small phosphorylated response "
                "regulators that bind to the rotary flagellar motor and cause "
                "switching."
            ),
            "notes": (
                "Wadhams & Armitage review bacterial chemotaxis as gradient-guided "
                "movement controlled by a histidine-aspartate phosphorelay."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrm1524 "
            "(Wadhams & Armitage 2004, PMID:15573139) to record-level evidence[0] "
            "to match definition_source (Cycle 9 Stage 5 remediation of "
            "F-C9S4-DEF-SRC-003 in group "
            "G-C9S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/physiology/dormancy.yaml": {
        "identifier": "traitmech:000080",
        "finding_id": "F-C9S4-DEF-SRC-004",
        "timestamp": CYCLE9_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro2504",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro2504",
            "snippet": (
                "Dormancy is a bet-hedging strategy used by a wide range of taxa, "
                "including microorganisms. It refers to an organism's ability to "
                "enter a reversible state of low metabolic activity when faced with "
                "unfavourable environmental conditions."
            ),
            "notes": (
                "Lennon & Jones review microbial seed banks and the mechanisms by "
                "which microorganisms enter and exit dormancy; parent of VBNC and "
                "persister sub-variants."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro2504 "
            "(Lennon & Jones 2011, PMID:21233850) to record-level evidence[0] to "
            "match definition_source (Cycle 9 Stage 5 remediation of "
            "F-C9S4-DEF-SRC-004 in group "
            "G-C9S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/physiology/natural_competence.yaml": {
        "identifier": "traitmech:000087",
        "finding_id": "F-C9S4-DEF-SRC-005",
        "timestamp": CYCLE9_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro3199",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro3199",
            "snippet": (
                "Natural bacterial transformation involves the internalization and "
                "chromosomal integration of DNA and has now been documented in ~80 "
                "species. Recent advances have established that phylogenetically "
                "distant species share conserved uptake and processing proteins "
                "but differ in the inducing cues and regulatory mechanisms that are "
                "involved."
            ),
            "notes": (
                "Johnston et al. review the distribution, shared mechanisms, and "
                "control of natural bacterial transformation (competence for DNA "
                "uptake)."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro3199 "
            "(Johnston et al. 2014, PMID:24509783) to record-level evidence[0] to "
            "match definition_source (Cycle 9 Stage 5 remediation of "
            "F-C9S4-DEF-SRC-005 in group "
            "G-C9S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/physiology/persister_cell_formation.yaml": {
        "identifier": "traitmech:000082",
        "finding_id": "F-C9S4-DEF-SRC-006",
        "timestamp": CYCLE9_TIMESTAMP,
        "definition_source": "DOI:10.1146/annurev.micro.112408.134306",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1146/annurev.micro.112408.134306",
            "snippet": (
                "Persisters are dormant variants of regular cells that form "
                "stochastically in microbial populations and are highly tolerant "
                "to antibiotics."
            ),
            "notes": (
                "Lewis reviews persister cells as dormant variants highly tolerant "
                "to antibiotics."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1146/annurev.micro.112408.134306 (Lewis 2010, PMID:20528688) "
            "to record-level evidence[0] to match definition_source (Cycle 9 "
            "Stage 5 remediation of F-C9S4-DEF-SRC-006 in group "
            "G-C9S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/physiology/stress_response.yaml": {
        "identifier": "traitmech:000078",
        "finding_id": "F-C9S4-DEF-SRC-007",
        "timestamp": CYCLE9_TIMESTAMP,
        "definition_source": "DOI:10.1146/annurev-micro-090110-102946",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1146/annurev-micro-090110-102946",
            "snippet": (
                "Under conditions of nutrient deprivation or stress, or as cells "
                "enter stationary phase, Escherichia coli and related bacteria "
                "increase the accumulation of RpoS, a specialized sigma factor. "
                "RpoS-dependent gene expression leads to general stress resistance "
                "of cells."
            ),
            "notes": (
                "Battesti, Majdalani & Gottesman review the RpoS-mediated general "
                "stress response, a broad protective program induced by stress and "
                "stationary phase."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1146/annurev-micro-090110-102946 (Battesti, Majdalani & "
            "Gottesman 2011, PMID:21639793 / PMC7356644) to record-level "
            "evidence[0] to match definition_source (Cycle 9 Stage 5 remediation "
            "of F-C9S4-DEF-SRC-007 in group "
            "G-C9S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/physiology/urease_activity.yaml": {
        "identifier": "traitmech:000077",
        "finding_id": "F-C9S4-DEF-SRC-008",
        "timestamp": CYCLE9_TIMESTAMP,
        "definition_source": "DOI:10.1128/mr.59.3.451-480.1995",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1128/mr.59.3.451-480.1995",
            "snippet": (
                "Urease (urea amidohydrolase; EC 3.5.1.5) catalyzes the hydrolysis "
                "of urea to yield ammonia and carbamate. The latter compound "
                "spontaneously decomposes to yield another molecule of ammonia and "
                "carbonic acid."
            ),
            "notes": (
                "Mobley, Island & Hausinger review the molecular biology of "
                "microbial ureases that hydrolyze urea to ammonia and carbon "
                "dioxide."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1128/mr.59.3.451-480.1995 "
            "(Mobley, Island & Hausinger 1995, PMID:7565414 / PMC239369) to "
            "record-level evidence[0] to match definition_source (Cycle 9 Stage 5 "
            "remediation of F-C9S4-DEF-SRC-008 in group "
            "G-C9S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/physiology/viable_but_nonculturable_state.yaml": {
        "identifier": "traitmech:000081",
        "finding_id": "F-C9S4-DEF-SRC-009",
        "timestamp": CYCLE9_TIMESTAMP,
        "definition_source": "DOI:10.1111/j.1574-6976.2009.00200.x",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1111/j.1574-6976.2009.00200.x",
            "snippet": (
                "Many bacteria, including a variety of important human pathogens, "
                "are known to respond to various environmental stresses by entry "
                "into a novel physiological state, where the cells remain viable, "
                "but are no longer culturable on standard laboratory media. On "
                "resuscitation from this 'viable but nonculturable' (VBNC) state, "
                "the cells regain culturability and the renewed ability to cause "
                "infection."
            ),
            "notes": (
                "Oliver reviews the viable-but-nonculturable state, in which "
                "stressed cells stay viable yet unculturable until resuscitated."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1111/j.1574-6976.2009.00200.x (Oliver 2010, PMID:20059548) to "
            "record-level evidence[0] to match definition_source (Cycle 9 Stage 5 "
            "remediation of F-C9S4-DEF-SRC-009 in group "
            "G-C9S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    # Cycle 10 Stage 5 remediation (#2002): 14 open findings from Cycle 10 Stage 4
    "data/traits/morphology/capsule.yaml": {
        "identifier": "traitmech:000063",
        "finding_id": "F-C10S4-DEF-SRC-001",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1146/annurev.micro.50.1.285",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1146/annurev.micro.50.1.285",
            "snippet": (
                "They can form an amorphous layer of extracellular polysaccharide "
                "(EPS) surrounding the cell that may be further organized into a "
                "distinct structure termed a capsule."
            ),
            "notes": (
                'Roberts, "The biochemistry and genetics of capsular '
                'polysaccharide production in bacteria", treats the capsule as an '
                "organized external polysaccharide layer."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1146/annurev.micro.50.1.285 "
            "(Roberts 1996 Europe PMC abstract, ACT-C10S4-DEF-SRC-001) "
            "to record-level evidence[0] to match definition_source (Cycle 10 Stage 5 "
            "remediation of F-C10S4-DEF-SRC-001 in group "
            "G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/carboxysome.yaml": {
        "identifier": "traitmech:000072",
        "finding_id": "F-C10S4-DEF-SRC-002",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro.2018.10",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro.2018.10",
            "snippet": (
                "Bacterial microcompartments (BMCs) are self-assembling organelles "
                "that consist of an enzymatic core that is encapsulated by a "
                "selectively permeable protein shell. The potential to form BMCs is "
                "widespread and found across the kingdom Bacteria. BMCs have crucial "
                "roles in carbon dioxide fixation in autotrophs and the catabolism "
                "of organic substrates in heterotrophs."
            ),
            "notes": (
                "Kerfeld et al. review bacterial microcompartments; the carboxysome "
                "is the archetypal protein-shelled CO2-fixing microcompartment."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro.2018.10 "
            "(Kerfeld et al. 2018 Europe PMC abstract, ACT-C10S4-DEF-SRC-002) "
            "to record-level evidence[0] to match definition_source (Cycle 10 Stage 5 "
            "remediation of F-C10S4-DEF-SRC-002 in group "
            "G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/gas_vesicle.yaml": {
        "identifier": "traitmech:000070",
        "finding_id": "F-C10S4-DEF-SRC-003",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro2834",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro2834",
            "snippet": (
                "A range of bacteria and archaea produce intracellular gas-filled "
                "proteinaceous structures that function as flotation devices in "
                "order to maintain a suitable depth in the aqueous environment."
            ),
            "notes": (
                "Pfeifer describes gas vesicles as intracellular gas-filled "
                "proteinaceous flotation structures in bacteria and archaea."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro2834 "
            "(Pfeifer 2012 Europe PMC abstract, ACT-C10S4-DEF-SRC-003) "
            "to record-level evidence[0] to match definition_source (Cycle 10 Stage 5 "
            "remediation of F-C10S4-DEF-SRC-003 in group "
            "G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/heterocyst.yaml": {
        "identifier": "traitmech:000073",
        "finding_id": "F-C10S4-DEF-SRC-004",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1101/cshperspect.a000315",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1101/cshperspect.a000315",
            "snippet": (
                "Many multicellular cyanobacteria produce specialized "
                "nitrogen-fixing heterocysts. During diazotrophic growth of the "
                "model organism Anabaena (Nostoc) sp. strain PCC 7120, a regulated "
                "developmental pattern of single heterocysts separated by about 10 "
                "to 20 photosynthetic vegetative cells is maintained along "
                "filaments. Heterocyst structure and metabolic activity function "
                "together to accommodate the oxygen-sensitive process of nitrogen "
                "fixation."
            ),
            "notes": (
                "Kumar, Mella-Herrera & Golden describe heterocysts as "
                "differentiated cells whose structure and metabolism accommodate "
                "oxygen-sensitive nitrogen fixation."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1101/cshperspect.a000315 "
            "(Kumar, Mella-Herrera & Golden 2010 Europe PMC abstract, "
            "ACT-C10S4-DEF-SRC-004) to record-level evidence[0] to match "
            "definition_source (Cycle 10 Stage 5 remediation of F-C10S4-DEF-SRC-004 in "
            "group G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/intracellular_inclusion.yaml": {
        "identifier": "traitmech:000066",
        "finding_id": "F-C10S4-DEF-SRC-005",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1038/s41579-020-0413-0",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/s41579-020-0413-0",
            "snippet": (
                "Advances in imaging technologies have revealed that many bacteria "
                "possess organelles with a proteomically defined lumen and a "
                "macromolecular boundary. Some are bound by a lipid bilayer (such "
                "as thylakoids, magnetosomes and anammoxosomes), whereas others are "
                "defined by a lipid monolayer (such as lipid bodies), a "
                "proteinaceous coat (such as carboxysomes) or have a phase-defined "
                "boundary (such as nucleolus-like compartments)."
            ),
            "notes": (
                'Greening & Lithgow, "Formation and function of bacterial '
                'organelles", establish that bacteria contain diverse '
                "inclusions/organelles (storage granules, gas vesicles, "
                "microcompartments, magnetosomes); parent of the inclusion "
                "sub-variants."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/s41579-020-0413-0 "
            "(Greening & Lithgow 2020 Europe PMC abstract, ACT-C10S4-DEF-SRC-005) "
            "to record-level evidence[0] to match definition_source (Cycle 10 Stage 5 "
            "remediation of F-C10S4-DEF-SRC-005 in group "
            "G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/magnetosome.yaml": {
        "identifier": "traitmech:000071",
        "finding_id": "F-C10S4-DEF-SRC-006",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro.2016.99",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro.2016.99",
            "snippet": (
                "Magnetotactic bacteria derive their magnetic orientation from "
                "magnetosomes, which are unique organelles that contain "
                "nanometre-sized crystals of magnetic iron minerals."
            ),
            "notes": (
                "Uebe & Sch\u00fcler review magnetosome biogenesis as the formation "
                "of membrane-bounded magnetic-mineral organelles in magnetotactic "
                "bacteria."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro.2016.99 "
            "(Uebe & Sch\u00fcler 2016 Europe PMC abstract, ACT-C10S4-DEF-SRC-006) "
            "to record-level evidence[0] to match definition_source (Cycle 10 Stage 5 "
            "remediation of F-C10S4-DEF-SRC-006 in group "
            "G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/mycelial_growth.yaml": {
        "identifier": "traitmech:000074",
        "finding_id": "F-C10S4-DEF-SRC-007",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro1968",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro1968",
            "snippet": (
                "Not only are the bacterial cytoskeleton and the machineries for "
                "cell-wall assembly, cell division and chromosome segregation "
                "reorganized during sporulation, but the developmental programme of "
                "these fascinating organisms also has many unusual elements, "
                "including the formation of a sporulating aerial mycelium and the "
                "production of a surfactant peptide and a hydrophobic sheath that "
                "allow cells to escape from the surface tension of the growth "
                "medium."
            ),
            "notes": (
                "Fl\u00e4rdh & Buttner describe Streptomyces growth as a branching "
                "hyphal mycelium with subsequent morphological differentiation."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro1968 "
            "(Fl\u00e4rdh & Buttner 2009 Europe PMC abstract, ACT-C10S4-DEF-SRC-007) "
            "to record-level evidence[0] to match definition_source (Cycle 10 Stage 5 "
            "remediation of F-C10S4-DEF-SRC-007 in group "
            "G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/polyhydroxyalkanoate_granule.yaml": {
        "identifier": "traitmech:000067",
        "finding_id": "F-C10S4-DEF-SRC-008",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1128/mr.54.4.450-472.1990",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1128/mr.54.4.450-472.1990",
            "snippet": (
                "Polyhydroxyalkanoates (PHAs), of which polyhydroxybutyrate (PHB) "
                "is the most abundant, are bacterial carbon and energy reserve "
                "materials of widespread occurrence. They are composed of "
                "3-hydroxyacid monomer units and exist as a small number of "
                "cytoplasmic granules per cell."
            ),
            "notes": (
                "Anderson & Dawes describe polyhydroxyalkanoates (chiefly PHB) as "
                "carbon/energy reserves stored as cytoplasmic granules."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1128/mr.54.4.450-472.1990 "
            "(Anderson & Dawes 1990 Europe PMC abstract, ACT-C10S4-DEF-SRC-008) "
            "to record-level evidence[0] to match definition_source (Cycle 10 Stage 5 "
            "remediation of F-C10S4-DEF-SRC-008 in group "
            "G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/polyphosphate_granule.yaml": {
        "identifier": "traitmech:000068",
        "finding_id": "F-C10S4-DEF-SRC-009",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1146/annurev.biochem.77.083007.093039",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1146/annurev.biochem.77.083007.093039",
            "snippet": (
                "Inorganic polyphosphate (Poly P) is a polymer of tens to hundreds "
                'of phosphate residues linked by "high-energy" phosphoanhydride '
                "bonds as in ATP. Found in abundance in all cells in nature, it is "
                "unique in its likely role in the origin and survival of species."
            ),
            "notes": (
                "Rao, G\u00f3mez-Garc\u00eda & Kornberg review inorganic polyphosphate, "
                "accumulated as granules, as a phosphate/energy reserve essential "
                "for growth and survival."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1146/annurev.biochem.77.083007.093039 (Rao, G\u00f3mez-Garc\u00eda & "
            "Kornberg 2009 Europe PMC abstract, ACT-C10S4-DEF-SRC-009) to record-level "
            "evidence[0] to match definition_source (Cycle 10 Stage 5 remediation of "
            "F-C10S4-DEF-SRC-009 in group "
            "G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/prosthecate.yaml": {
        "identifier": "traitmech:000065",
        "finding_id": "F-C10S4-DEF-SRC-010",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1111/j.1365-2958.2007.05633.x",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1111/j.1365-2958.2007.05633.x",
            "snippet": (
                "One remarkable example of bacterial morphogenesis is the "
                "elaboration of long, tubular extensions of the cell envelope of "
                "certain aquatic bacteria. These appendages (also called prosthecae "
                "or stalks) possess features that make them particularly amenable "
                "models for experiments designed to uncover general principles of "
                "cell morphogenesis and of cell shape function."
            ),
            "notes": (
                "Wagner & Brun describe the Caulobacter stalk (prostheca) as a "
                "cell-envelope extension and a specialized form of cell elongation "
                "aiding nutrient uptake."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1111/j.1365-2958.2007.05633.x (Wagner & Brun 2007 Europe PMC "
            "abstract, ACT-C10S4-DEF-SRC-010) to record-level evidence[0] to match "
            "definition_source (Cycle 10 Stage 5 remediation of F-C10S4-DEF-SRC-010 in "
            "group G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/s_layer.yaml": {
        "identifier": "traitmech:000064",
        "finding_id": "F-C10S4-DEF-SRC-011",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro3213",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro3213",
            "snippet": (
                "The outer surface of many archaea and bacteria is coated with a "
                "proteinaceous surface layer (known as an S-layer), which is formed "
                "by the self-assembly of monomeric proteins into a regularly "
                "spaced, two-dimensional array."
            ),
            "notes": (
                "Fagan & Fairweather describe the S-layer as a self-assembled, "
                "regularly spaced two-dimensional protein array coating the cell "
                "surface."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro3213 "
            "(Fagan & Fairweather 2014 Europe PMC abstract, ACT-C10S4-DEF-SRC-011) "
            "to record-level evidence[0] to match definition_source (Cycle 10 Stage 5 "
            "remediation of F-C10S4-DEF-SRC-011 in group "
            "G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/sulfur_globule.yaml": {
        "identifier": "traitmech:000069",
        "finding_id": "F-C10S4-DEF-SRC-012",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1016/S0065-2911(08)00002-7",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1016/S0065-2911(08)00002-7",
            "snippet": (
                "Phototrophic sulfur bacteria are characterized by oxidizing "
                "various inorganic sulfur compounds for use as electron donors in "
                "carbon dioxide fixation during anoxygenic photosynthetic growth. "
                "These bacteria are divided into the purple sulfur bacteria (PSB) "
                "and the green sulfur bacteria (GSB). They utilize various "
                "combinations of sulfide, elemental sulfur, and thiosulfate and "
                "sometimes also ferrous iron and hydrogen as electron donors."
            ),
            "notes": (
                "Frigaard & Dahl describe sulfur globules as sulfur-storage "
                "inclusions formed during oxidative sulfur metabolism in "
                "phototrophic sulfur bacteria."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1016/S0065-2911(08)00002-7 (Frigaard & Dahl 2008 Europe PMC "
            "abstract, ACT-C10S4-DEF-SRC-012) to record-level evidence[0] to match "
            "definition_source (Cycle 10 Stage 5 remediation of F-C10S4-DEF-SRC-012 in "
            "group G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/swarming_motility.yaml": {
        "identifier": "traitmech:000062",
        "finding_id": "F-C10S4-DEF-SRC-013",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro2405",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro2405",
            "snippet": (
                "Here, I review the requirements that define swarming motility in "
                "diverse bacterial model systems, including an increase in the "
                "number of flagella per cell, the secretion of a surfactant to "
                "reduce surface tension and allow spreading, and movement in "
                "multicellular groups rather than as individuals."
            ),
            "notes": (
                'Kearns, "A field guide to bacterial swarming motility", defines '
                "swarming via increased flagella per cell, surfactant secretion, "
                "and movement in multicellular groups."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro2405 "
            "(Kearns 2010 Europe PMC abstract, ACT-C10S4-DEF-SRC-013) "
            "to record-level evidence[0] to match definition_source (Cycle 10 Stage 5 "
            "remediation of F-C10S4-DEF-SRC-013 in group "
            "G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/morphology/twitching_motility.yaml": {
        "identifier": "traitmech:000061",
        "finding_id": "F-C10S4-DEF-SRC-014",
        "timestamp": CYCLE10_TIMESTAMP,
        "definition_source": "DOI:10.1146/annurev.micro.56.012302.160938",
        "predecessor": {"snippet": None},
        "evidence_entry": {
            "reference": "DOI:10.1146/annurev.micro.56.012302.160938",
            "snippet": (
                "Twitching motility is a flagella-independent form of bacterial "
                "translocation over moist surfaces. It occurs by the extension, "
                "tethering, and then retraction of polar type IV pili, which "
                "operate in a manner similar to a grappling hook."
            ),
            "notes": (
                'Mattick, "Type IV pili and twitching motility", describes '
                "twitching as type-IV-pilus-driven surface translocation operating "
                "like a grappling hook."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1146/annurev.micro.56.012302.160938 (Mattick 2002 Europe PMC "
            "abstract, ACT-C10S4-DEF-SRC-014) to record-level evidence[0] to match "
            "definition_source (Cycle 10 Stage 5 remediation of F-C10S4-DEF-SRC-014 in "
            "group G-C10S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/codon_usage_bias.yaml": {
        "identifier": "traitmech:000096",
        "finding_id": "F-C11S4-DEF-SRC-001",
        "timestamp": CYCLE11_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrg2899",
        "baseline_defect": "MISSING_SNIPPET",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Plotkin & Kudla review the causes and consequences of synonymous codon "
                "bias."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1038/nrg2899",
            "snippet": (
                "Despite their name, synonymous mutations have significant "
                "consequences for cellular processes in all taxa. As a result, an "
                "understanding of codon bias is central to fields as diverse as "
                "molecular evolution and biotechnology."
            ),
            "notes": (
                "Plotkin & Kudla review synonymous codon bias and its causes and "
                "cellular consequences."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrg2899 "
            "(Plotkin & Kudla 2011 Europe PMC abstract, ACT-C11S4-DEF-SRC-001) "
            "to record-level evidence[0] to match definition_source (Cycle 11 "
            "Stage 5 remediation of F-C11S4-DEF-SRC-001 in group "
            "G-C11S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/crispr_cas_system.yaml": {
        "identifier": "traitmech:000094",
        "finding_id": "F-C11S4-DEF-SRC-002",
        "timestamp": CYCLE11_TIMESTAMP,
        "definition_source": "DOI:10.1038/s41579-019-0299-x",
        "baseline_defect": "MISSING_SNIPPET",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Makarova et al. present an evolutionary classification of CRISPR-Cas "
                "systems into two classes, six types, and many subtypes."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1038/s41579-019-0299-x",
            "snippet": (
                "The number and diversity of known CRISPR-Cas systems have "
                "substantially increased in recent years. Here, we provide an "
                "updated evolutionary classification of CRISPR-Cas systems and "
                "cas genes, with an emphasis on the major developments that have "
                "occurred since the publication of the latest classification, in "
                "2015. The new classification includes 2 classes, 6 types and 33 "
                "subtypes, compared with 5 types and 16 subtypes in 2015."
            ),
            "notes": (
                "Makarova et al. present an updated evolutionary classification "
                "of CRISPR-Cas systems into two classes, six types, and 33 "
                "subtypes."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1038/s41579-019-0299-x (Makarova et al. 2020 Europe PMC "
            "abstract, ACT-C11S4-DEF-SRC-002) to record-level evidence[0] to "
            "match definition_source (Cycle 11 Stage 5 remediation of "
            "F-C11S4-DEF-SRC-002 in group "
            "G-C11S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/gc_skew.yaml": {
        "identifier": "traitmech:000097",
        "finding_id": "F-C11S4-DEF-SRC-003",
        "timestamp": CYCLE11_TIMESTAMP,
        "definition_source": "DOI:10.1093/oxfordjournals.molbev.a025626",
        "baseline_defect": "MISSING_SNIPPET",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Lobry first described asymmetric substitution patterns between the two DNA "
                "strands of bacteria, the basis of GC skew that marks replication "
                "boundaries."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1093/oxfordjournals.molbev.a025626",
            "snippet": (
                "There was a departure from intrastrand equifrequency between A "
                "and T or between C and G, showing that the substitution patterns "
                "of the two strands of DNA were asymmetric. The positions of the "
                "boundaries between these compartments were found to coincide "
                "with the origin and terminus of chromosome replication, and "
                "there were more A-T and C-G deviations in intergenic regions and "
                "third codon positions, suggesting that a mutational bias was "
                "responsible for this asymmetry."
            ),
            "notes": (
                "Lobry shows that prokaryotic chromosome strands can depart from "
                "A/T and C/G equifrequency around the replication origin and "
                "terminus."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1093/oxfordjournals.molbev.a025626 (Lobry 1996 Europe PMC "
            "abstract, ACT-C11S4-DEF-SRC-003) to record-level evidence[0] to "
            "match definition_source (Cycle 11 Stage 5 remediation of "
            "F-C11S4-DEF-SRC-003 in group "
            "G-C11S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/genome_size.yaml": {
        "identifier": "traitmech:000098",
        "finding_id": "F-C11S4-DEF-SRC-004",
        "timestamp": CYCLE11_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro3331",
        "baseline_defect": "MISSING_SNIPPET",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Batut et al. review reductive genome evolution, linking genome size to "
                "population size and lifestyle across prokaryotes."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro3331",
            "snippet": (
                "Bacterial genomes show substantial variations in size. The "
                "smallest bacterial genomes are those of endocellular symbionts "
                "of eukaryotic hosts, which have undergone massive genome "
                "reduction and show patterns that are consistent with the "
                "degenerative processes that are predicted to occur in species "
                "with small effective population sizes. However, similar genome "
                "reduction is found in some free-living marine cyanobacteria that "
                "are characterized by extremely large populations."
            ),
            "notes": (
                "Batut et al. discuss hypotheses for bacterial genome reduction, "
                "contrasting endocellular symbionts with free-living marine "
                "cyanobacteria."
            ),
        },
        "note_correction": {
            "previous_notes": (
                "Batut et al. review the evolutionary processes that drive large "
                "bacterial genome-size variation and genome reduction."
            ),
            "changes": (
                "Describe genome reduction hypotheses without attributing a cause to "
                "the observed variation in genome size."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro3331 "
            "(Batut et al. 2014 Europe PMC abstract, ACT-C11S4-DEF-SRC-004) "
            "to record-level evidence[0] to match definition_source (Cycle 11 "
            "Stage 5 remediation of F-C11S4-DEF-SRC-004 in group "
            "G-C11S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/mobile_genetic_element.yaml": {
        "identifier": "traitmech:000089",
        "finding_id": "F-C11S4-DEF-SRC-005",
        "timestamp": CYCLE11_TIMESTAMP,
        "definition_source": "DOI:10.1038/nrmicro1235",
        "baseline_defect": "MISSING_SNIPPET",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Frost et al. review mobile genetic elements as the agents of horizontal "
                "gene transfer and genome plasticity; parent of the plasmid, prophage, "
                "transposable- element, and genomic-island sub-variants."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1038/nrmicro1235",
            "snippet": (
                "Horizontal genomics is a new field in prokaryotic biology that "
                "is focused on the analysis of DNA sequences in prokaryotic "
                "chromosomes that seem to have originated from other prokaryotes "
                "or eukaryotes. However, it is equally important to understand "
                "the agents that effect DNA movement: plasmids, bacteriophages "
                "and transposons."
            ),
            "notes": (
                "Frost et al. identify plasmids, bacteriophages, and transposons as "
                "agents of horizontal DNA movement in prokaryotes."
            ),
        },
        "note_correction": {
            "previous_notes": (
                "Frost et al. identify plasmids, bacteriophages, and transposons as the "
                "principal agents of horizontal DNA movement in prokaryotes."
            ),
            "changes": (
                "List the three agents of DNA movement named in the excerpt without "
                "ranking them."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1038/nrmicro1235 "
            "(Frost et al. 2005 Europe PMC abstract, ACT-C11S4-DEF-SRC-005) "
            "to record-level evidence[0] to match definition_source (Cycle 11 "
            "Stage 5 remediation of F-C11S4-DEF-SRC-005 in group "
            "G-C11S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/pangenome_openness.yaml": {
        "identifier": "traitmech:000102",
        "finding_id": "F-C11S4-DEF-SRC-006",
        "timestamp": CYCLE11_TIMESTAMP,
        "definition_source": "DOI:10.1073/pnas.0506758102",
        "baseline_defect": "MISSING_SNIPPET",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Tettelin et al. introduced the microbial pan-genome concept, "
                "distinguishing core and dispensable genes and open versus closed "
                "pangenomes."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1073/pnas.0506758102",
            "snippet": (
                "Analysis of these genomes and those available in databases "
                "showed that the S. agalactiae species can be described by a "
                "pan-genome consisting of a core genome shared by all isolates, "
                "accounting for approximately 80% of any single genome, plus a "
                "dispensable genome consisting of partially shared and "
                "strain-specific genes. Mathematical extrapolation of the data "
                "suggests that the gene reservoir available for inclusion in the "
                "S. agalactiae pan-genome is vast and that unique genes will "
                "continue to be identified even after sequencing hundreds of "
                "genomes."
            ),
            "notes": (
                "Tettelin et al. project that additional Streptococcus agalactiae "
                "genomes will continue to reveal unique genes, consistent with an open "
                "pan-genome."
            ),
        },
        "note_correction": {
            "previous_notes": (
                "Tettelin et al. introduce an open Streptococcus agalactiae pan-genome "
                "whose accessory gene reservoir remains unsaturated as genomes are "
                "sampled."
            ),
            "changes": (
                "Identify continued discovery of unique genes as a projection from the "
                "sampled S. agalactiae genomes."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1073/pnas.0506758102 (Tettelin et al. 2005 Europe PMC "
            "abstract, ACT-C11S4-DEF-SRC-006) to record-level evidence[0] to "
            "match definition_source (Cycle 11 Stage 5 remediation of "
            "F-C11S4-DEF-SRC-006 in group "
            "G-C11S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/plasmid_carriage.yaml": {
        "identifier": "traitmech:000090",
        "finding_id": "F-C11S4-DEF-SRC-007",
        "timestamp": CYCLE11_TIMESTAMP,
        "definition_source": "DOI:10.1128/MMBR.00020-10",
        "baseline_defect": "MISSING_SNIPPET",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Smillie et al. review plasmid mobility, classifying conjugative and "
                "mobilizable plasmids as key vectors of horizontal gene transfer."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1128/MMBR.00020-10",
            "snippet": (
                "Plasmids are key vectors of horizontal gene transfer and "
                "essential genetic engineering tools. They code for genes "
                "involved in many aspects of microbial biology, including "
                "detoxication, virulence, ecological interactions, and antibiotic "
                "resistance."
            ),
            "notes": (
                "Smillie et al. review plasmids as vectors of horizontal gene "
                "transfer that carry ecologically important accessory genes."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1128/MMBR.00020-10 "
            "(Smillie et al. 2010 Europe PMC abstract, ACT-C11S4-DEF-SRC-007) "
            "to record-level evidence[0] to match definition_source (Cycle 11 "
            "Stage 5 remediation of F-C11S4-DEF-SRC-007 in group "
            "G-C11S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/ploidy.yaml": {
        "identifier": "traitmech:000100",
        "finding_id": "F-C11S4-DEF-SRC-008",
        "timestamp": CYCLE11_TIMESTAMP,
        "definition_source": "DOI:10.1159/000368855",
        "baseline_defect": "MISSING_SNIPPET",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Soppa reviews polyploidy in archaea and bacteria and its links to "
                "desiccation resistance, giant cell size, and long-term survival."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1159/000368855",
            "snippet": (
                "During recent years, it has become clear that many species of "
                "archaea and bacteria are polyploid and contain more than 10 "
                "copies of their chromosome."
            ),
            "notes": (
                "Soppa reviews archaeal and bacterial polyploidy, including "
                "species with more than 10 chromosome copies."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1159/000368855 "
            "(Soppa 2014 Europe PMC abstract, ACT-C11S4-DEF-SRC-008) "
            "to record-level evidence[0] to match definition_source (Cycle 11 "
            "Stage 5 remediation of F-C11S4-DEF-SRC-008 in group "
            "G-C11S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/prophage.yaml": {
        "identifier": "traitmech:000091",
        "finding_id": "F-C11S4-DEF-SRC-009",
        "timestamp": CYCLE11_TIMESTAMP,
        "definition_source": "DOI:10.1128/MMBR.67.2.238-276.2003",
        "baseline_defect": "MISSING_SNIPPET",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Canchaya et al. review prophage genomics, showing most sequenced bacterial "
                "genomes carry prophage sequences."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1128/MMBR.67.2.238-276.2003",
            "snippet": (
                "The majority of the bacterial genome sequences deposited in the "
                "National Center for Biotechnology Information database contain "
                "prophage sequences. Analysis of the prophages suggested that "
                "after being integrated into bacterial genomes, they undergo a "
                "complex decay process consisting of inactivating point "
                "mutations, genome rearrangements, modular exchanges, invasion "
                "by further mobile DNA elements, and massive DNA deletion."
            ),
            "notes": (
                "Canchaya et al. review prophage integration into bacterial "
                "genomes and subsequent mutational decay and rearrangement."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1128/MMBR.67.2.238-276.2003 (Canchaya et al. 2003 Europe "
            "PMC abstract, ACT-C11S4-DEF-SRC-009) to record-level evidence[0] "
            "to match definition_source (Cycle 11 Stage 5 remediation of "
            "F-C11S4-DEF-SRC-009 in group "
            "G-C11S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/restriction_modification_system.yaml": {
        "identifier": "traitmech:000095",
        "finding_id": "F-C11S4-DEF-SRC-010",
        "timestamp": CYCLE11_TIMESTAMP,
        "definition_source": "DOI:10.1128/MMBR.00044-12",
        "baseline_defect": "MISSING_SNIPPET",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Vasu & Nagaraja review restriction-modification systems and their defense "
                "and additional cellular functions."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1128/MMBR.00044-12",
            "snippet": (
                "Restriction-modification (R-M) systems are ubiquitous and are "
                "often considered primitive immune systems in bacteria. Their "
                "diversity and prevalence across the prokaryotic kingdom are an "
                "indication of their success as a defense mechanism against "
                "invading genomes."
            ),
            "notes": (
                "Vasu & Nagaraja review the prevalence, diversity, and defensive "
                "role of bacterial restriction-modification systems."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1128/MMBR.00044-12 "
            "(Vasu & Nagaraja 2013 Europe PMC abstract, ACT-C11S4-DEF-SRC-010) "
            "to record-level evidence[0] to match definition_source (Cycle 11 "
            "Stage 5 remediation of F-C11S4-DEF-SRC-010 in group "
            "G-C11S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/rrna_operon_copy_number.yaml": {
        "identifier": "traitmech:000101",
        "finding_id": "F-C11S4-DEF-SRC-011",
        "timestamp": CYCLE11_TIMESTAMP,
        "definition_source": "DOI:10.1128/AEM.66.4.1328-1333.2000",
        "baseline_defect": "MISSING_SNIPPET",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Klappenbach, Dunbar & Schmidt show rRNA operon copy number reflects "
                "ecological strategies, with fast responders carrying more copies."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1128/AEM.66.4.1328-1333.2000",
            "snippet": (
                "Although natural selection appears to favor the elimination of "
                "gene redundancy in prokaryotes, multiple copies of each "
                "rRNA-encoding gene are common on bacterial chromosomes. Despite "
                "this conspicuous deviation from single-copy genes, no phenotype "
                "has been consistently associated with rRNA gene copy number. We "
                "found that the number of rRNA genes correlates with the rate at "
                "which phylogenetically diverse bacteria respond to resource "
                "availability."
            ),
            "notes": (
                "Klappenbach, Dunbar & Schmidt link bacterial rRNA operon copy "
                "number with ecological response to resource availability."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from "
            "DOI:10.1128/AEM.66.4.1328-1333.2000 (Klappenbach, Dunbar & Schmidt "
            "2000 Europe PMC abstract, ACT-C11S4-DEF-SRC-011) to record-level "
            "evidence[0] to match definition_source (Cycle 11 Stage 5 "
            "remediation of F-C11S4-DEF-SRC-011 in group "
            "G-C11S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
    "data/traits/genomics/transposable_element.yaml": {
        "identifier": "traitmech:000092",
        "finding_id": "F-C11S4-DEF-SRC-012",
        "timestamp": CYCLE11_TIMESTAMP,
        "definition_source": "DOI:10.1111/1574-6976.12067",
        "baseline_defect": "MISSING_SNIPPET",
        "predecessor": {
            "snippet": None,
            "notes": (
                "Siguier, Gourbeyre & Chandler review bacterial insertion sequences and "
                "their genomic impact and diversity."
            ),
        },
        "evidence_entry": {
            "reference": "DOI:10.1111/1574-6976.12067",
            "snippet": (
                "Insertion sequences (ISs), arguably the smallest and most "
                "numerous autonomous transposable elements (TEs), are important "
                "players in shaping their host genomes."
            ),
            "notes": (
                "Siguier, Gourbeyre & Chandler review insertion sequences as "
                "small autonomous transposable elements that shape prokaryotic "
                "genomes."
            ),
        },
        "changes": (
            "Added verified verbatim snippet from DOI:10.1111/1574-6976.12067 "
            "(Siguier, Gourbeyre & Chandler 2014 Europe PMC abstract, "
            "ACT-C11S4-DEF-SRC-012) to record-level evidence[0] to match "
            "definition_source (Cycle 11 Stage 5 remediation of "
            "F-C11S4-DEF-SRC-012 in group "
            "G-C11S4-RECORD-LEVEL-DEFINITION-SOURCE-SNIPPETS, issue #2002)."
        ),
    },
}


def load_do_not_work(path: Path = DO_NOT_WORK_PATH) -> set[str]:
    """Return relative paths listed in DO_NOT_WORK.md."""
    excluded: set[str] = set()
    if not path.exists():
        return excluded
    for line in path.read_text(encoding="utf-8").splitlines():
        if "data/traits/" in line:
            for token in line.replace("`", " ").split():
                if token.startswith("data/traits/") and token.endswith(".yaml"):
                    excluded.add(token)
    return excluded


def apply_remediation_to_doc(doc: dict[str, Any], spec: dict[str, Any]) -> bool:
    """Ensure the specified definition_source evidence entry is present on doc."""
    if doc.get("identifier") != spec["identifier"]:
        raise ValueError(f"Identifier mismatch: {doc.get('identifier')} != {spec['identifier']}")
    if doc.get("definition_source") != spec["definition_source"]:
        raise ValueError(
            f"definition_source mismatch on {spec['identifier']}: "
            f"{doc.get('definition_source')} != {spec['definition_source']}"
        )

    evidence = list(doc.get("evidence") or [])
    desired = spec["evidence_entry"]
    predecessor = spec["predecessor"]
    index = spec.get("evidence_index", 0)
    matches = [
        i for i, entry in enumerate(evidence) if entry.get("reference") == desired["reference"]
    ]
    if len(matches) == 1 and evidence[matches[0]] == desired:
        if predecessor is None or matches[0] == index:
            return False

    # The three follow-up edits also accept the exact submitted quotation,
    # original note and original final event. A later review blocks this route.
    original_event = {
        "curator": CURATOR,
        "action": ACTION,
        "changes": spec["changes"],
        "llm_assisted": True,
        "timestamp": spec["timestamp"],
    }
    correction = spec.get("note_correction")
    submitted = (
        correction is not None
        and matches == [index]
        and evidence[index] == {**desired, "notes": correction["previous_notes"]}
        and (doc.get("curation_history") or [])[-1:] == [original_event]
    )

    # Several historical records have multiple entries at the old reference.
    # Only the reviewed slot may change, and the new reference must be unique.
    if predecessor is None:
        ready = not matches
    else:
        expected = {
            k: v for k, v in (desired | predecessor).items() if v is not None
        }
        same_ref = expected["reference"] == desired["reference"]
        ready = (
            matches == ([index] if same_ref else [])
            and index < len(evidence)
            and evidence[index] == expected
        )
    if not ready and not submitted:
        raise ValueError(
            f"Evidence drift on {spec['identifier']} ({spec['finding_id']}): "
            f"expected the reviewed predecessor or result for {desired['reference']}"
        )

    # A later edit can also restore the exact old wording or remove an insertion.
    # Do not reapply a historical change or overwrite its event in that case.
    timestamp = NOTE_TIMESTAMP if submitted else spec["timestamp"]
    cutoff = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    for event in doc.get("curation_history") or []:
        stamp = datetime.fromisoformat(str(event["timestamp"]).replace("Z", "+00:00"))
        if stamp.tzinfo is None or stamp >= cutoff:
            raise ValueError(
                f"History drift on {spec['identifier']} ({spec['finding_id']}): "
                f"cannot establish that event {event['timestamp']} predates {timestamp}"
            )

    if predecessor is None:
        evidence.append(copy.deepcopy(desired))
    else:
        evidence[index] = copy.deepcopy(desired)
    doc["evidence"] = evidence
    if not submitted:
        record_curation_event(doc, **original_event)
    if correction:
        record_curation_event(
            doc,
            curator="codex",
            action=NOTE_ACTION,
            changes=correction["changes"],
            llm_assisted=True,
            timestamp=NOTE_TIMESTAMP,
        )
    return True


def _read_baseline(path: Path) -> tuple[bytes, list[str], list[tuple[dict[str, str], list[str]]]]:
    """Validate every row and retain its original text, including line endings."""
    with path.open(encoding="utf-8", newline="") as stream:
        lines = stream.readlines()
    reader = csv.reader(lines, delimiter="\t", strict=True)
    try:
        if next(reader, None) != aes.FIELDNAMES:
            raise ValueError("Invalid evidence baseline header")
        # Save physical spans too. A quoted field may occupy several lines.
        start = reader.line_num
        header = lines[:start]
        rows = []
        for fields in reader:
            if len(fields) != len(aes.FIELDNAMES):
                raise ValueError(f"Wrong column count in baseline at line {start + 1}")
            row = dict(zip(aes.FIELDNAMES, fields, strict=True))
            rows.append((row, lines[start:reader.line_num]))
            start = reader.line_num
    except csv.Error as exc:
        raise ValueError(f"Invalid baseline at line {reader.line_num}: {exc}") from exc

    return "".join(lines).encode("utf-8"), header, rows


def _baseline_plan(repo_root: Path, documents: dict[Path, dict]) -> tuple[int, bytes, bytes]:
    """Subtract only resolved Cycle 11 findings, preserving the frozen rows verbatim."""
    expected, output, rows = _read_baseline(repo_root / EVIDENCE_SNIPPET_BASELINE_REL)
    findings = aes.audit(repo_root=repo_root, overrides=documents)
    # The reviewed specifications bound what may be deleted. Only the audit
    # determines which occurrences are still needed, including repeat citations.
    targets = {
        (name, "evidence[]", spec["baseline_defect"]): aes.missing_snippet_detail(
            spec["evidence_entry"]["reference"]
        )
        for name, spec in REMEDIATION_SPECS.items()
        if "baseline_defect" in spec
    }
    # Ignore positions that may have moved, but match severity and detail exactly.
    needed = Counter(
        (aes._key(row), row["severity"], row["detail"])
        for row in findings if aes._key(row) in targets
    )
    kept = []
    removed = set()
    for row, original in rows:
        key = aes._key(row)
        if key in targets:
            identity = (key, row["severity"], row["detail"])
            if needed[identity]:
                needed[identity] -= 1
            elif row["detail"] == targets[key]:
                if key in removed:
                    raise ValueError(f"Duplicate baseline finding for {key[0]}")
                removed.add(key)
                continue
            elif not re.fullmatch(r"reference=\S+ has no snippet", row["detail"]):
                raise ValueError(f"Ambiguous baseline finding for {key[0]}")
        kept.append(row)
        output.extend(original)

    for (key, _, detail), count in needed.items():
        if count:
            raise ValueError(f"Evidence baseline needs {count} more row(s) for {key[0]}: {detail}")
    uncovered = aes.compare(findings, aes.baseline_from_rows(kept))
    if uncovered:
        raise ValueError(f"Evidence baseline does not cover {uncovered[0]}")
    return len(removed), expected, "".join(output).encode("utf-8")


def _check_baseline(path: Path, expected: bytes) -> None:
    if not path.is_file() or path.read_bytes() != expected:
        raise ValueError("Evidence baseline changed during replay. Run a fresh audit and retry.")


def _replace_baseline(path: Path, expected: bytes, content: bytes) -> None:
    """Publish the prepared bytes by same-directory atomic replacement."""
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temp = Path(stream.name)
            stream.write(content)
        temp.chmod(path.stat().st_mode)
        _check_baseline(path, expected)
        temp.replace(path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def prune_evidence_snippet_baseline(
    repo_root: Path = REPO_ROOT,
    *,
    apply: bool = False,
) -> int:
    """Check or prune the baseline against the current records alone."""
    pruned, expected, content = _baseline_plan(repo_root, {})
    if apply and pruned:
        _replace_baseline(repo_root / EVIDENCE_SNIPPET_BASELINE_REL, expected, content)
    return pruned


def process_all(
    repo_root: Path = REPO_ROOT,
    *,
    apply: bool = False,
    require_baseline: bool = False,
    verbose: bool = False,
) -> tuple[int, int]:
    """Process all Stage 5 remediation targets. Returns (findings_resolved, files_updated)."""
    excluded = load_do_not_work(repo_root / "DO_NOT_WORK.md")
    documents = {}
    pending = []
    for rel_path, spec in sorted(REMEDIATION_SPECS.items()):
        if rel_path in excluded:
            raise ValueError(f"Refusing to touch DO_NOT_WORK.md excluded file: {rel_path}")
        path = repo_root / rel_path
        if not path.is_file():
            raise FileNotFoundError(f"Missing target file: {path}")
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        if apply_remediation_to_doc(doc, spec):
            errors = validate_trait(doc)
            if errors:
                raise ValidationFailedError(path, errors)
            # Audit exactly what the canonical writer will emit.
            doc = yaml.safe_load(emit_trait_yaml(doc))
            pending.append(path)
        documents[path] = doc

    baseline = repo_root / EVIDENCE_SNIPPET_BASELINE_REL
    pruned = 0
    expected = None
    if require_baseline or baseline.is_file():
        pruned, expected, content = _baseline_plan(repo_root, documents)
    if apply:
        if expected is not None:
            _check_baseline(baseline, expected)
        for path in pending:
            write_validated_trait(documents[path], path)
        if pruned:
            _replace_baseline(baseline, expected, content)
        elif pending and expected is not None:
            _check_baseline(baseline, expected)

    if verbose:
        mode = "APPLIED" if apply else "DRY-RUN"
        print(
            f"[{mode}] Stage 4 open findings resolved: {len(documents)}; "
            f"files updated: {len(pending)}; baseline rows pruned: {pruned}"
        )
    return len(documents), len(pending)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Write changes to data/traits/ via write_validated_trait (default: dry-run).",
    )
    args = parser.parse_args(argv)
    process_all(apply=args.apply, require_baseline=True, verbose=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
