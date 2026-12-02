# Contributing

Thank you for improving the Electromagnetics practicals repository.

## Before changing an experiment

- Keep each exercise focused on one electromagnetic-field concept.
- Preserve the original exercise file unless a separately reviewed correction is needed.
- State the quantities, units, assumptions and input values used by the script.
- Do not add calculated output, plots or claims unless they can be reproduced from the committed source.
- Avoid committing personal data, credentials or machine-specific paths.

## Local checks

From the repository root, run:

```bash
python -m unittest discover -s tests -v
python scripts/check_repository.py
```

These checks verify the repository structure, UTF-8 Scilab source files and relative Markdown links. They do **not** execute Scilab or validate numerical results.

## Scilab validation

For a change to an experiment:

1. Open the `.sci` file in Scilab (the README recommends Scilab 6.x).
2. Run the complete script in the Scilab environment.
3. Check the output units, plotted axes and representative values against the stated equations.
4. Record the Scilab version and the exact experiment file tested in the pull request.
5. State clearly if execution or numerical verification was not performed.

## Pull requests

Describe the experiment or documentation affected, the reason for the change, and the checks performed. Include screenshots only when they add reproducible technical evidence. Be explicit about any remaining limitations.
