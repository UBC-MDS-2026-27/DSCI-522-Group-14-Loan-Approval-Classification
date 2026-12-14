# Group 14 Milestone 3: Predicting Home Loan Approvals Given An Applicant Financial And Application Details
**Authors**: Reina Cheng Hwai, Edmund Yong, and Joyce Lin

**Link to the report:** [DSCI-522-Group-14-Loan-Approval-Classification](https://ubc-mds-2026-27.github.io/DSCI-522-Group-14-Loan-Approval-Classification/)

## Summary
The goal of this data analysis project is to predict home loan approval outcomes using applicant information and evaluate the effectiveness of a machine learning classification model. Using the train dataset from the [Finance Loan Approval Prediction Data]( https://www.kaggle.com/datasets/krishnaraj30/finance-loan-approval-prediction-data?select=train.csv) on Kaggle, we fit a logistic regression model and compare its performance against a majority-class baseline using accuracy, F1 score, and ROC AUC. Our findings show that logistic regression outperforms the baseline, but despite its relatively high overall accuracy, the model performs poorly at identifying rejected applications. This analysis highlights the importance of evaluating classification models beyond overall accuracy, particularly when working with imbalanced datasets, and suggests that further improvements are needed before such a model could be considered for real-world lending decisions.

## Report

The final report can be found [here](https://ubc-mds-2026-27.github.io/DSCI-522-Group-14-Loan-Approval-Classification/) (HTML) or as a [PDF](https://ubc-mds-2026-27.github.io/DSCI-522-Group-14-Loan-Approval-Classification/loan_classification_report.pdf).

## Usage

We run the analysis in a Docker container so that everyone uses
the same software and package versions, ensuring reproducibility
across different operating systems. The image is published on Docker Hub at [https://hub.docker.com/r/paihwai22/dsci-522-group-14-loan-approval-classification](https://hub.docker.com/r/paihwai22/dsci-522-group-14-loan-approval-classification).

### Setup

First, install and launch [Docker](https://www.docker.com/get-started/). Then clone this repository and move into it:

```bash
git clone https://github.com/UBC-MDS-2026-27/DSCI-522-Group-14-Loan-Approval-Classification.git
cd DSCI-522-Group-14-Loan-Approval-Classification
```

Run all the commands below from the root of this repository.

### 1. Make an SSH key and set up Git

If you do not have an SSH key yet, create one and press Enter
at each question:

```bash
ssh-keygen -t ed25519
```

The container lets you log in with this key.
If you skip this step, Docker may create a folder named
`~/.ssh/id_ed25519.pub` instead, preventing SSH connections
until the folder is removed and the key is created.

The container also uses your Git settings.
Check that Git knows your name and email:

```bash
git config --global user.name
git config --global user.email
```

If these commands return nothing, configure your name and email:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

### 2. Download the Docker image

```bash
docker compose pull
```

### 3. Run the analysis

A `Makefile` runs the whole analysis with one command, inside the container:

``` bash
docker compose run --rm analysis-env make all
```

This downloads the data from Kaggle (so you need an internet connection),
validates the data and splits them into training and test sets, makes the figures,
fits and evaluates the classifier, and renders the report to
`analysis/loan_classification_report.html` and
`analysis/loan_classification_report.pdf`.
Finally, it publishes the report by copying both files to `docs/`,
which GitHub Pages serves.
Because of `--rm`, the container is removed by itself
when the command finishes, so there is nothing to stop afterwards.

Make only reruns the steps whose input data or scripts have changed.
If you run `make all` again without changing anything,
it says `Nothing to be done for 'all'`.
If you edit `scripts/eda.py`, for example,
it only makes the figure again, then renders and publishes the report.

### 4. Start again from scratch

To delete everything the analysis made
(the data, the results and the rendered report), run:

``` bash
docker compose run --rm analysis-env make clean
```

Then `make all` runs every step again.
`make clean` keeps the published report in `docs/`, which the next `make all` replaces.

### 5. Run the tests

The functions in `src/` that the scripts use are tested with `pytest`.
To run the tests in the container, from the root of this repository, run:

``` bash
docker compose run --rm analysis-env uv run python -m pytest
```

Each test file in `tests/` tests one function.


## Contributing
Want to change the analysis, add a package, or update the published report?
See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Dependencies

- [Git](https://git-scm.com/)
- [Docker](https://www.docker.com/)

The Docker image is built from the project's
[`Dockerfile`](Dockerfile) and provides the software
required to reproduce the analysis, including Python,
uv, and Quarto.

Python package dependencies are listed in
[`pyproject.toml`](pyproject.toml), with exact versions
recorded in [`uv.lock`](uv.lock).

## Licenses
 This software is dual-licensed under the MIT License and the CC BY-NC-ND 4.0 License

## AI Use Statement
Generative AI tools, such as ChatGPT and Claude, were used in this project. AI usage is disclosed in all documents that had assistance. Examples of AI usage include debugging code, answering basic programming questions, explaining general concepts, and proofreading written work.

Examples of prompts include:
- Help me understand why this Python code produced an error?
- What is the difference between predict() and predict_proba()?
- Please proofread this paragraph for grammar and clarity.

## AI Declaration
ChatGPT was used to proofread and restructure this README.md file, assist with drafting the Docker-based analysis instructions, and provide suggestions for improving clarity and wording.

## REFERENCES
This project and its documentation were developed following the instructions and recommended workflows presented in the following resources:
- Sheng, K., Foris, B., Weary, D., & von Keyserlingk, M. (n.d.). moo4feed [Computer software]. GitHub. [https://github.com/skysheng7/moo4feed](https://github.com/skysheng7/moo4feed)
- UBC Master of Data Science. (n.d.). *DSCI 522 project template: Breast cancer predictor* (Version 2.0.0) [Computer software]. GitHub. [https://github.com/UBC-MDS/DSCI_522_project-template-breast-cancer-predictor/tree/2.0.0](https://github.com/UBC-MDS/DSCI_522_project-template-breast-cancer-predictor/tree/2.0.0)
- University of British Columbia, Master of Data Science Program. (n.d.). Milestone 1. DSCI 522: Data Science Workflows (Students). [https://ubc-mds.github.io/DSCI_522_dsci-workflows_students/assignments/milestone1.html](https://ubc-mds.github.io/DSCI_522_dsci-workflows_students/assignments/milestone1.html)
- University of British Columbia, Master of Data Science Program. (n.d.). Milestone 3. DSCI 522: Data Science Workflows (Students). [https://ubc-mds.github.io/DSCI_522_dsci-workflows_students/assignments/milestone3.html](https://ubc-mds.github.io/DSCI_522_dsci-workflows_students/assignments/milestone3.html)
- University of British Columbia, Master of Data Science Program. (n.d.). Data validation: Python (Pandera). *Reproducible and Trustworthy Workflows for Data Science*. [https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pandera.html](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation-python-pandera.html)
