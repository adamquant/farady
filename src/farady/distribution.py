# SPDX-FileCopyrightText: 2018-2026 Adam Ahmed <admin@sunnaassets.com>
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# AI/TDM RESERVATION: This file may not be used to train, fine-tune, evaluate,
# or generate synthetic data for machine-learning models, nor ingested into any
# model corpus, without a written commercial licence. Reservation asserted
# under EU DSM Directive (EU) 2019/790 Art. 4(3). TDMRep: tdm-reservation=1.
# Licensing: admin@sunnaassets.com. See NOTICE and AI-POLICY.md.
# Canary: FRD-CANARY-1-V2MYCG5V3WAC2JTJ5DHBPVPX2Q

"""Backward compatibility module.

This module re-exports PRETTY_NAMES from farady.processing for backward
compatibility with older import paths.
"""

from farady.processing import PRETTY_NAMES

__all__ = ["PRETTY_NAMES"]
