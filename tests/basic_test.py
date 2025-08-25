"""
:author:     Krzysztof Pierczyk (krzysztof.pierczyk@gmail.com)
:maintainer: Krzysztof Pierczyk (krzysztof.pierczyk@gmail.com)
:date:       Monday, 25th August 2025 9:54:16 am
:modified:   Monday, 25th August 2025 9:54:16 am by Krzysztof Pierczyk (krzysztof.pierczyk@gmail.com)
:copyright:  TrustedGuys © 2025
"""

# ============================================================ Imports ============================================================= #

# External imports
import pytest
# Local imports
from pypackage_template import cool_function

# ============================================================== test ============================================================== #

def test_cool_function():

    assert cool_function([1, 2, 3]) == '6'
    assert cool_function([1, 2, 3], param2 = 'test') == '6-test' # Will fail, result is None

    with pytest.raises(ValueError):
        cool_function([])

# ================================================================================================================================== #
