[![Linux](https://github.com/Finnegans-Technologies/finnegans-setuptools-utils/actions/workflows/linux-build.yml/badge.svg?branch=main)](https://github.com/Finnegans-Technologies/finnegans-setuptools-utils/actions/workflows/linux-build.yml)
[![Coverage](https://img.shields.io/badge/Coverage-To%20be%20done-red)]()
[![Tests](https://img.shields.io/badge/Tests-To%20be%20done-green)]()

# About the repository

This repository contains universal template of a modern, setuptools-based Python package providing basic development features ready to be used. This includes `pyproject.toml` package description specifying:

- basic package information and credentials,
- dependencies listing to be used by PIP when installing a package,
- listings of development-only dependencies providing tools for testing, linting and documentation generation,
- configuration for common linters (`flake8`, `pylint`, `pyright`) and target test framework (`pytest`),
- example of package's entrypoints usage.

## How to use

First you need to update the boilerplate to actually describe your planned package. Open `pyproject.toml` and update package name, description, authors info, etc. You can also make list of the dependencies (`[project.dependencies]`) empty or specify the dependencies you use in you code if you already know them. Next remove unused entrypoints from the end of the file or add new ones if you need them. Based on your package's name you will need to change values of the `[tool.setuptools.dynamic.version.attr]` entry and value of the `--cov` argument in the `[tool.pytest.ini_options.addopts]` entry as well as entrypoints paths.

Secondly open `src/` directory and rename `pypackage_template` directory to the one associated with your package. Replace dashes with underscores (e.g. `my-package` will turn into `my_package`). Then you will need to update this name in the import used in:

- `docs/conf.py`,
- `tests/basic_test.py`

### Installing the package

> [!NOTE]
> Remember to use local virtual-environment created with `python -m ./.venv` and activated with `. ./.venv/Scripts/Activate.ps1` every time you open a new terminal!

Package with some standard structure (which the `pypackage-template` conforms to) can be just installed with `pip` manager. Just type (all commands will assume that your current working directory in the terminal is a root directory of the package):

```bash
pip install .
```

This will build you package, bundle it into some temporary `.zip` file (called `wheel`) and install it in the local virtual environment's cache. If you've got some entrypoints defined, they will be generated as executables in `.venv/Scripts` directory so that you will be able to run them after installation.

In such a scenario, your source code will be copied into the cache. If you run your program and find some bug, you will need to fix your original sources and install the package again. Moreover, any exceptions that your program will raise will report paths to the files in the cache and not your original files. This is not very convenient. To avoid this, you can install package in so called *editable* mode. The local cache will be updated with package metadata, but the actual source code the virtual environment imports (e.g. when running your entrypoints) will use your original sources. This way you can edit your program in-place and rerun it without repeated installation. To install package in the editable mode just add `-e` option to your installation command:

```bash
pip install -e .
```

### Building the package distribution

Python packages can be distributed in two forms:

- source distribution (`sdist`): contains most of the original files including `setup.py` and `pyproject.toml` enabling end-users to rebuild the package when needed (they may want e.g. to **compile** the code from textual Python scripts to binary format to make thing more efficient).
- binary distribution (`wheel`) contains only core source code files with some automatically generated metadata files. This is universal, lightweight distribution format that everybody can easily use as it usually contains textual sources (although it may come also as set of precompiled binaries) but it does not enable end-user to rebuild the package.

To build you package use standard `build` app that can be installed with pip using `pip install build`. Just type:

```bash
python -m build [--sdist/--wheel] .
```

and the distribution will be built to the `dist/` directory. You can specify other output directory with `--outdir` option. Type `python -m build --help` to see more options available.

> [!NOTE]
> `--help` option is one of the conventional CLI options that most of the command-line apps. It is usually available also as abbreviated `-h`. When you use any CLI remember to type `<app> -h` anytime you're in doubt how to call the app correctly or whether it provides some optional arguments that you're interested in.

### Linting your code

Linters are applications that statically analyze your source code (i.e. without running them, in contrast to the dynamic analysis tools) looking for common types and bad practices that can introduce potential bugs.  The package is preconfigured to be used with three such tools:

- `flake8`: "syling" linter looking for inhomogeneities in you coding style. These will usually not introduce any bugs but may make your code less readible. Be carefull, `flake8` is rather conservative and you may find situations when you find coding style they suggest ugly. You can always supress linter's warning with a `# noqa: <code>` comment in your code.
- `pylint`: probably the most feature-ritch linter in the field. Looks for all kinds of things to improve in your code including actually dangerous code that will likely break something, or stylistic mistakes. Always make you code scored `10.0/10.0` by the `pylint`. It will save you a lot of debugging. Sometimes you may need to suppress some pylint's warnings as they are so-called **false-positive** (reported but not really dangerous). You can it with inline `# pyling: disable=<warning-code>` comment.
- `pyright`: Python is a *dynamically typed* language. It means that entities (mainly variables, but it refers to basically all potential entities) have no type predefined before the program runs. Python dynamically determines types of the entities based on what the program actually does. As the types system is something that helps programmers reasoning about the code (is my `name` variable a string? Oh yes, it is. I should not assign an `int` to it.) this makes debugging a little bit harder than in case of statically-typed languages, when the code cannot be started (or even built) if you mess up types relations. `pyright` is a static analysis tool that reads you source files and tries to *deduce* what was your typing intention toward particular entities and then checks, whether operations you perform on them (assuming deduced type) make sense. You can help `pyright` deducing the types by so called types annotations. They do not change semantics of your code but:

  1. they will help your static analysis tools,
  2. they will make you code better documented,

so use them where possible. To suppress `pyright` warning use `# pyright: ignore[<warning-code>]` inline comments. This is an example code annotation:

```python

# Typing module provides some generic "type hint" that you use in your code annotations
import typing

def unannotated_function(
    param1,
    param2,
):
    print('This function is a poorly written function without types annotations')
    return 'I\'m bad'

def annotated_function(
    param1: str,
    param2: typing.Optional[typing.Iterable[int]],
) -> str:

    print('This function is a well written function with types annotations')
    return 'I\'m good'
```

To run static analysis tools on your code you first need to install them. You can do it with pip's `--group` option as the linters are already listed in the `pyproject.toml` as `lint` development dependencies. Type

```bash
pip install --group lint
```

Make sure you pip is at least `25` version because this the one introducing `--group` argument support. If needed, update it using `pip install -U pip`.

You can run linters passing path to your sources directory

```bash
flake8 src/
pylint src/
pyright src/
```

The template makes some bad things in the source code so that all linters will raise some warning that you can either ignore or fix.


### Testing code

Code testing should be you best friend. The code is not really implemented if it has no associated test that covers their functionality. Tests are usually sets of simple usecases of your code when you check (bye means of so-called boolean **assertions** whether some conditions are held). Running large sets of tests (called test suites) is not a trivial task. In what order you run them? Can some test fail without failing the whole process? If some test fails is it sensible to continue testing? This is why **test frameworks** has been designed. These are sets of CLI utilities associated with complementary APIs that help you manage your tests suites. The most popular test framework in Python world is `pytest`. This is also the once for which the package has been preconfigured. To run your tests install needed dependencies with

```bash
pip install --group test
```

and run

```bash
pytest tests/ --cov=src/ --cov-report=term --cov-report=html
```

This will execute all files in the (`tests/`) directory starting with `test_` prefix and look for tests failures. The additional arguments passed to the `pytest` call will also make the framework generate so-called **coverage report**: quantitative summary of the code lines your tests are actually testing. Try to cover all of your code with test cases. `--cov-report=term` will make `pytets` generate an ASCII table in the terminal output that summarizes part of the code being covered, while `--cov-report=html` will trigger generation of the rich HTML output which will show exact code lines that are not covered by test cases. You can inspect it by opening `<your-package-dir>/htmlcov/index.html` file in your browser.

### Documentation build

Most people do not write documentation for their code explaining how to actually use it, install it, deploy it. This is mainly because they imagine that the process requires a lot of hustle with setting up proper documentation generation tools. And indeed, in some languages, this is the case. But Python has actually an excellent tooling. The most popular documentation generator is `Sphinx` (actually you can write any documentation using Sphinx, not only for Python packages). You write documentation in textual files using [reStructuredText](https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html) format and the Sphinx generated beautiful HTML pages with all good stuff like search engines, text formatting, etc.1. Setting up Sphinx is quite easy if you do it second or third time. But for the first time it requires going through the Sphinx documentation itself to guide you on particular values of the documentation config file (see `docs/conf.py`). For this reason such a basic configuration has been provided along with the template. Inspect content of the `docs/` directory for more details. To build the documentation, run:

```bash

# Install documentation dependencies
pip install --group docs

# Generate documentation
sphinx-build -b html docs/ docs/_build/html/
```

You can open index (i.e. root page of the documentation) in your browser using `<path-to-your-package>/docs/_build/html/index.html` path.

### CI/CD

All commands described above are designed to be run regularly to assert proper quality of package you're implementing. Running them by hand time after time may be quite tedious. You can forget to do so before committing the changes or just make some backlog in the warning cleanup that will discourage you from fixing things up. This is where CI/CD idea comes in. Continuous Integration/Continuous Development is an idea of running all such basic software-quality tools every time you commit your changes automatically using external server. Hosting your projects on GitHub and making it public you can use Microsoft's server to run your CI/CD routines in an isolated, contenerized environment. The package template comes with one such routine (called **workflow**) that packages, lints, tests and generates documentation for your package in the Linux environment. You can write your own workflow routines if you want some things around you project to happen automatically as you develop the code. After pushing any changes to the remote server, go to the GitHub and check `Actions` tab in your repository page (you may need to explicitly enable actions support in the `Settings` tab). Every commit to the `main` or `develop` branch should result in a one workflow being run. It will complete in a few minutes informing you on whether all steps succeeded or some of the failed.

### Where I put my code?

Actual code goes into the `src/<package-name>` folder, tests go in the `tests/` directory and the documentation goes in the `docs/src/` directory. Most of the time you should not need to modify other files in the template.
