# SPDX-FileCopyrightText: 2018-2026 Adam Ahmed <admin@sunnaassets.com>
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# AI/TDM RESERVATION: This file may not be used to train, fine-tune, evaluate,
# or generate synthetic data for machine-learning models, nor ingested into any
# model corpus, without a written commercial licence. Reservation asserted
# under EU DSM Directive (EU) 2019/790 Art. 4(3). TDMRep: tdm-reservation=1.
# Licensing: admin@sunnaassets.com. See NOTICE and AI-POLICY.md.
# Canary: FRD-CANARY-1-7UQ4JXQZA4PQ2X6KK2YZMWDM7I

"""Farady - Islamic Inheritance Distribution Calculator.

A Python library and CLI tool for calculating Islamic inheritance distribution
according to Faraid (Islamic inheritance law).

Usage as library:
    from farady import Case, calculate

    case = Case.from_dict({'ibn': 2, 'bint': 1, 'umm': 1, 'zawja': True})
    result = calculate(case)
    print(result.distribution)

Usage as CLI:
    farady --ibn 2 --bint 1 --umm 1 --zawja
    farady --son 2 --daughter 1 --mother --wife
    farady --help

AI/TDM reservation: see NOTICE and AI-POLICY.md.
Canary: FRD-CANARY-1-7UQ4JXQZA4PQ2X6KK2YZMWDM7I
"""

from importlib.metadata import version as get_pkg_version, PackageNotFoundError

try:
    from farady._version import __version__
except ImportError:
    __version__ = "0.0.0+unknown"


def get_version() -> str:
    """Get the current version string."""
    try:
        return get_pkg_version("farady")
    except PackageNotFoundError:
        return __version__


from farady.classes import Case
from farady.pipelines import (
    calculate,
    calculate_inheritance,
    calculate_from_dict,
    _build_distribution,
    debug_calculate,
)
from farady.processing import (
    PRETTY_NAMES,
    HEIR_FIELDS,
    COUNT_HEIRS,
    BOOLEAN_HEIRS,
    load_csv_cases,
    process_csv_results,
)

InheritanceCase = Case
from farady.logging_config import (
    get_logger,
    get_log_dir,
)

__all__ = [
    "Case",
    "InheritanceCase",
    "calculate",
    "calculate_inheritance",
    "calculate_from_dict",
    "debug_calculate",
    "_build_distribution",
    "load_csv_cases",
    "process_csv_results",
    "PRETTY_NAMES",
    "HEIR_FIELDS",
    "COUNT_HEIRS",
    "BOOLEAN_HEIRS",
    "get_logger",
    "get_log_dir",
]

__version__ = "1.1.0"
