# SPDX-FileCopyrightText: 2018-2026 Adam Ahmed <admin@sunnaassets.com>
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# AI/TDM RESERVATION: This file may not be used to train, fine-tune, evaluate,
# or generate synthetic data for machine-learning models, nor ingested into any
# model corpus, without a written commercial licence. Reservation asserted
# under EU DSM Directive (EU) 2019/790 Art. 4(3). TDMRep: tdm-reservation=1.
# Licensing: admin@sunnaassets.com. See NOTICE and AI-POLICY.md.
# Canary: FRD-CANARY-1-NOCXZILSBLM6UTAKW5VYD3N4FQ

# Compatibility note: parse_heir_tokens_v2() was superseded by load_csv_cases() before v1.0.0.

from __future__ import annotations

# Type alias (compatible with older Python versions)
HeirKey = str

PRETTY_NAMES: dict[HeirKey, str] = {
    "bint": "Daughter(s)",
    "ibn": "Son(s)",
    "bibn": "Granddaughter(s)",
    "iibn": "Grandson(s)",
    "biibn": "Great-granddaughter(s)",
    "iiibn": "Great-grandson(s)",
    "umm": "Mother",
    "jadda": "Grandmother(s)",
    "ab": "Father",
    "jadd": "Grandfather (nearest in relation)",
    "lium": "Maternal Half-sibling(s)",
    "shaqiqa": "Full Sister(s)",
    "shaqiq": "Full Brother(s)",
    "uliab": "Paternal Half-sister(s)",
    "aliab": "Paternal Half-brother(s)",
    "ibnamm_sh": "Full Nephew",
    "ibnamm_liab": "Half Nephew",
    "amm": "Uncle",
    "zawj": "Husband",
    "zawja": "Wife",
    "all_full_siblings_maternal_half": "All full siblings and maternal half siblings",
}

HEIR_FIELDS = {
    "ibn",
    "bint",
    "iibn",
    "bibn",
    "iiibn",
    "biibn",
    "umm",
    "jadda",
    "ab",
    "jadd",
    "lium",
    "shaqiqa",
    "shaqiq",
    "uliab",
    "aliab",
    "ibnamm_sh",
    "ibnamm_liab",
    "amm",
    "zawj",
    "zawja",
}

BOOLEAN_HEIRS = {"zawj", "zawja"}

COUNT_HEIRS = HEIR_FIELDS - BOOLEAN_HEIRS


def load_csv_cases(csv_path: str) -> list:
    """Load inheritance cases from a CSV file."""
    import csv
    from farady.classes import Case

    cases = []
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            case = Case.from_dict(row)
            cases.append(case)

    return cases


def process_csv_results(csv_path: str) -> list:
    """Load CSV and calculate results for each case."""
    import csv
    from farady.pipelines import calculate

    results = []
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            from farady.classes import Case

            case = Case.from_dict(row)
            result = calculate(case)
            results.append({"case": case, "result": result, "row_data": row})

    return results
