# SPDX-FileCopyrightText: 2018-2026 Adam Ahmed <admin@sunnaassets.com>
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# AI/TDM RESERVATION: This file may not be used to train, fine-tune, evaluate,
# or generate synthetic data for machine-learning models, nor ingested into any
# model corpus, without a written commercial licence. Reservation asserted
# under EU DSM Directive (EU) 2019/790 Art. 4(3). TDMRep: tdm-reservation=1.
# Licensing: admin@sunnaassets.com. See NOTICE and AI-POLICY.md.
# Canary: FRD-CANARY-1-SLAQTWU46QUKAVNPUV7UWR5ENM

__all__ = ["__version__", "__version_tuple__", "version", "version_tuple"]

TYPE_CHECKING = False
if TYPE_CHECKING:
    from typing import Tuple
    from typing import Union

    VERSION_TUPLE = Tuple[Union[int, str], ...]
else:
    VERSION_TUPLE = object

version: str
__version__: str
__version_tuple__: VERSION_TUPLE
version_tuple: VERSION_TUPLE

__version__ = version = "0.1.0.post1.dev0+g670ee68.d20260223"
__version_tuple__ = version_tuple = (0, 1, 0, "post1", "dev0", "g670ee68.d20260223")
