# Changelog

### Team Guidelines
List every fix in a CHANGELOG.md: 
- the feedback, 
- who gave it (TA, which milestone, or peer review), 
- what you changed, and 
- a link to the evidence (a pull request, commit, issue or lines of code). 

The TAs mark your fixes from this file, so a fix that isn’t listed there doesn’t count.

### Examples
-   **TA, Milestone 2:** the README didn't say how to pull the image.
    Added the `docker compose pull` step. ([#41](https://github.com/<org>/<repo>/pull/41))
-   **Peer review (reviewer: @their-username):** figure 2 had no axis labels.
    Labelled both axes in `scripts/eda.py`. ([#45](https://github.com/<org>/<repo>/pull/45))

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [v3.0] - 2026-12-09

### Fixes

-   **Milestone 4: Create CHANGELOG.md** Create CHANGELOG.md to document all changes
    Added `docker compose pull` step. ([#73](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/73))
-   **TA, Milestone 1:** Abstract/Summary should disccuss the importance of findings 
    Added project importance and clarification that causation cannot be drawn from the conclusions. ([#77](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/77)) 
-   **TA, Milestone 1:** Introduction should disccuss the importance of findings, clarify the question, cite claims, clarify that target variable can only be "associated" with selected features.
    Changed introductory paragraph to remove un-cited claim. Added a different citation, expounded on the importance of this study, explicitly elaborated on the question, and clarified how the target variable may be associated with some training features.  ([#78](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/78)) 
-   **TA, Milestone 1:** Update username to full name and remove file name from Data and README.
    Found dataset creator's full name and updated in citation, and Data portion of the Analysis. Changed "train.csv" to train dataset. ([#80](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/80)) 
-   **Peer review (reviewer: @NiroshanB, @vaibhavshharma):** Authors have no affiliations in YAML header.
    Added affiliations underneath authors' names in the YAML header in report(NiroshanB [#10](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/10#issuecomment-7509367571), vaibhavshharma [#10](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/10#issuecomment-7540513024), Issue [#79](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification/issues/79))



### Added

- Improve French translation.
- Improve Dutch translation.


### Changed

- Upgrade dependencies: Ruby 3.2.1, Middleman, etc.

### Removed

- Unused normalize.css file.
- Identical links assigned in each translation file.
- Duplicate index file for the english version.
