# SPDX-License-Identifier: MIT
"""acme-tax-id - the smallest tax compliance module.

It fills the `tax_compliance` slot with one entry: a check of the tax number
format for the identity scheme `zz-vat`. Celerp asks it whenever a company that
uses this module saves a tax number under that scheme.
"""

PLUGIN_MANIFEST = {
    "name": "acme-tax-id",
    "version": "0.1.0",
    "display_name": "Acme tax number check",
    "description": "Checks the format of zz-vat tax numbers.",
    "license": "MIT",
    "author": "Acme",
    "slots": {
        # kind says what the entry provides, key which scheme, return or
        # operation it is for, and handler names the code: "package.module:name".
        "tax_compliance": [
            {"kind": "id_validator", "key": "zz-vat", "handler": "acme_tax_id.compliance:check_number"},
        ],
    },
}
