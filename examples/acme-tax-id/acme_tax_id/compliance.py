# SPDX-License-Identifier: MIT
"""The tax number check Celerp calls for the `zz-vat` identity scheme."""
import re


def check_number(scheme: str, number: str) -> str | None:
    """None when the number is well formed, or the message shown to the person
    who entered it. A zz-vat number is the letters ZZ and nine digits."""
    if re.fullmatch(r"ZZ\d{9}", re.sub(r"[\s-]", "", number).upper()):
        return None
    return "A zz-vat number is ZZ followed by 9 digits"
