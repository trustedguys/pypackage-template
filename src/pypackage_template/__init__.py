"""
:author:     Krzysztof Pierczyk (krzysztof.pierczyk@gmail.com)
:maintainer: Krzysztof Pierczyk (krzysztof.pierczyk@gmail.com)
:date:       Monday, 25th August 2025 9:54:16 am
:modified:   Monday, 25th August 2025 9:54:16 am by Krzysztof Pierczyk (krzysztof.pierczyk@gmail.com)
:copyright:  TrustedGuys © 2025
"""

# ============================================================= Imports ============================================================ #

# Standard imports
import typing

# ================================================================================================================================== #

# __init__.py for the top-level directory should, by convention, define __version_ variable
__version__ = '0.0.0'

# ========================================================== cool_function ========================================================= #

# ... but can also define some cool functions
def cool_function(
    param1: typing.Iterable[int],
    param2: typing.Optional[str] = None, # Type annotations are not required by Python, but use them whenever possible
) -> typing.Optional[str]:

    """Each entity you write can have a `docstring` describing its purpose and usage. Initial lines
    are a brief summary of the entity.

    On the other hand, lines after a break are a more detailed description of the entity,

    Paramaters
    ----------
    param1: Iterable[int]
        There are a few conventions on how to document parameters. I like this one which origins from
        NumPy documentation style. The most common documentation generator for Python - Sphinx - know how
        to parse it and automatically generate documentation from your APIs
    param2
        Hinting a type of the parameter is also a good practice. On the other hand, if you already have
        type annotations in actual code, it may be redundant. There are some Sphinx extentions, e.g. `autoapi`
        that can automatically extract type annotations from the code and add them to the documentation so
        that you can skip them in the docstring like in case of `param2` here.

    Returns
    -------
    Optional[str]
        Return values don't have names, so the entry always starts with the type of the return value even
        if you've already hinted it in the function signature. Quite a pain, but it's the convention.

    Raises
    ------
    ValueError
        If your API raises some exceptions, it's a good practice to document them as well.
    """

    if param1 is None or len(param1) == 0:
        raise ValueError("`param1` cannot be None or empty!")

    if param2 is None:
        return str(sum(param1))

    return None

# ================================================================================================================================== #
