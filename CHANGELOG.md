# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [v3.0] - 2026-12-14

### Fixes

-   **TA, Milestone 1:** Abstract/Summary should discuss the importance of findings 
    Added project importance and clarification that causation cannot be drawn from the conclusions. ([Issue #77](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/77)) 
-   **TA, Milestone 1:** Introduction should disccuss the importance of findings, clarify the question, cite claims, clarify that target variable can only be "associated" with selected features.
    Changed introductory paragraph to remove un-cited claim. Added a different citation, expounded on the importance of this study, explicitly elaborated on the question, and clarified how the target variable may be associated with some training features.  ([Issue #78](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/78)) 
-   **TA, Milestone 1:** Update username to full name and remove file name from Data and README.
    Found dataset creator's full name and updated in citation, and Data portion of the Analysis. Changed "train.csv" to train dataset. ([Issue #80](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/80)) 
-   **Peer review (reviewer: @NiroshanB, @vaibhavshharma):** Authors have no affiliations in YAML header.
    Added affiliations underneath authors' names in the YAML header in report(NiroshanB [Issue #10](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/10#issuecomment-7509367571), vaibhavshharma [Issue #10](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/10#issuecomment-7540513024), [Issue #79](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/79))
- **TA, Milestone 1:** The key findings of logistic regression metrics were not presented in the Discussion. Added key findings of logistic regression. ([Pull Request #82](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/82))
- **TA, Milestone 1:** Discussion did not tie back to the origin question. Tied discussion back to whether the model can accurately predict home loan approvals. ([Pull Request #82](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/82))
- **TA, Milestone 1:** Discussion was missing the features associated with loan approval/rejection. Mentioned the features that are associated with loan approval/rejection. ([Pull Request #82](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/82))
- **TA, Milestone 1:** Contractions (it's, can't, don't, etc.) are used throughout the report. Expanded contractions throughout the report. ([Pull Request #82](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/82))
- **Peer review (reviewer: @MilanBert):** Model file was present in both `results/` and `results/models/`. Removed unused model file from `results/`. ([Pull Request #82](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/82))
- **Peer review (reviewer: @NiroshanB):** In the Model section of the report, several in-text software citations aren't listed in the References section. Added missing references to References section. ([Pull Request #82](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/82))
- **Peer review (reviewer: @vaibhavshharma):** In `scripts/fit_classifier.py`, the script does not create the `results/` directory before writing `model_cross_val_comparison.csv`. Added sanity check directory creation before writing `model_cross_val_comparison.csv` and moved `model_cross_val_comparison.csv` to the correct folder. ([Pull Request #82](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/82))
- **Peer review (reviewer: @vaibhavshharma):** In `scripts/fit_classifier.py`, the script does not control the output path of `model_cross_val_comparison.csv`. Added a CLI option to specify output path. ([Pull Request #82](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/82))
- **Peer review (reviewer: @MilanBert):** PDF generation fails due to LaTeX not being installed. Updated `README.md`'s PDF generation to use typst instead of pdf. ([Pull Request #82](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/82))
- **TA, Milestone 1:** Dropping gender and marital status was not explained in the Methods. Added a paragraph to the Data section explaining why `Gender` and `Married` were not used as predictors, with a citation to the Equal Credit Opportunity Act. ([Issue #87](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/87))
- **TA, Milestone 1:** Narration of methods and method choices was not clear enough. Added a paragraph to the Model section describing the preprocessing steps for each type of feature. ([Issue #90](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/90))
- **TA, Milestone 1:** Narration of methods and method choices was not clear enough. Explained why we used logistic regression instead of linear regression and added the model settings and CV setup to the Model section. ([Issue #93](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/93))
- **Peer review (reviewer: @Stevenm19):** No unit tests for the `prepare()` function. Moved `prepare()` into `src/engineer_features.py` and added tests in `tests/test_engineer_features.py`. (Stevenm19 [Issue #10](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/10#issuecomment-7498877288), [Pull Request #99](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/99))
- **Peer review (reviewer: @vaibhavshharma):** The Atodaria and Pentar (2024) reference did not have a journal or DOI. Replaced this citation in the Model section with James et al. (2021) and Zhang (2024). (vaibhavshharma [Issue #10](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/10#issuecomment-7540513024), [Issue #93](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/93))


### Added

- A `Makefile` that runs the whole analysis, renders the report and publishes it with `make all`,
    and deletes what it made with `make clean`.
- New function in `src/cross_validate_models.py` with corresponding pytest tests in `tests/test_cross_validate_models.py`
- **Milestone 4 task:** [Pull Request #98](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/98)
    - Added a reusable `summarize_column_info()` function to summarize column data types and missing values.
    - Added unit tests for `summarize_column_info()`.
    - Added table and figure captions, cross-references, and bibliographic citations to the report.
    - Added a table of contents to the PDF report.
    - New function in `src/engineer_features.py` with corresponding pytest tests in `tests/test_engineer_features.py`
- Renamed `MakeFile` to `Makefile` so `make all` works in the container ([Pull Request #101](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/101))
    

### Changed
- **Milestone 4 task:** [Pull Request #98](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/pull/98)
    - Refactored the EDA script to use the reusable summary function.
    - Updated Makefile dependencies.
    - Replaced hard-coded values with dynamically generated counts.
    - Updated author affiliations.
    - Improved HTML and PDF report formatting.
    