# Makefile for the Loan Approval Classification analysis.
#
# Run it inside the container, from the root of this repository:
#     docker compose run --rm analysis-env make all
# Each rule names the file it makes (the target), the files it needs
# (the input data, the script and the functions in src/ that the script uses),
# and the command that makes it. Make only reruns a command when the target
# is missing, or older than one of the files it needs.
# The commands start with `uv run`, because the container's Dockerfile doesn't
# put the uv environment (/opt/venv) first on the PATH.

# These targets are names for groups of steps, not files
.PHONY : all clean publish

# Run the whole analysis, render the report and publish it to docs/.
# It is the first target, so plain `make` runs it too.
all : publish

# 1. Download the Finance Loan Approval Prediction dataset from Kaggle
# and extract it in data/raw/. We only use train.csv from it.
data/raw/train.csv data/raw/test.csv &: scripts/download_data.py
	uv run python scripts/download_data.py \
		--url https://www.kaggle.com/datasets/krishnaraj30/finance-loan-approval-prediction-data \
		--write-to data/raw

# 2. Exploratory data analysis
# One command makes all four files, so all are targets.
results/tables/info_statistics.csv results/tables/summary_statistics.csv results/tables/missing_values.csv results/tables/sample_observations.csv : scripts/eda.py data/raw/train.csv src/summarize_column_info.py
	uv run python scripts/eda.py \
		--training-data data/raw/train.csv \
		--table-to results/tables

# 3. Validate the raw data, and split it into a training set and a test set.
# One command makes both files, so both are targets. It also cleans the data
# and adds the engineered features with src/engineer_features.py.
data/processed/loan_train.csv data/processed/loan_test.csv : scripts/validate_split_data.py data/raw/train.csv src/engineer_features.py
	uv run python scripts/validate_split_data.py \
		--raw-data data/raw/train.csv \
		--data-to data/processed \
		--seed 123

# 4. Fit the classifier on the training data. Saves the
# fitted model and a table of the cross-validation results.
results/models/home_loan_prediction_classifier.pickle results/tables/model_cross_val_comparison.csv : scripts/fit_classifier.py data/processed/loan_train.csv src/cross_validate_models.py
	uv run python scripts/fit_classifier.py \
		--dataset data/processed/loan_train.csv \
		--model-to results/models \
		--table-to results/tables

# 5. Evaluate the fitted model on the test data.
results/tables/test_scores.csv results/tables/confusion_matrix.csv results/figures/coefficients.png results/figures/confusion_matrix.png results/figures/roc_curve.png : scripts/evaluate_classifier.py \
	data/processed/loan_train.csv \
	data/processed/loan_test.csv \
	results/models/home_loan_prediction_classifier.pickle
	uv run python scripts/evaluate_classifier.py \
		--training-data data/processed/loan_train.csv \
		--test-data data/processed/loan_test.csv \
		--model-from results/models/home_loan_prediction_classifier.pickle \
		--figure-to results/figures \
		--table-to results/tables \
		--seed 123

# 6. Render the report to HTML and PDF (the formats in _quarto.yml).
# It depends on everything it reads: its source, its references, the Quarto
# settings, the figures and tables, and the data (for the sample sizes).
analysis/loan_classification_report.html analysis/loan_classification_report.pdf : analysis/loan_classification_report.qmd \
    analysis/references.bib \
	_quarto.yml \
    results/tables/test_scores.csv \
    results/tables/confusion_matrix.csv \
	results/figures/coefficients.png \
	results/figures/confusion_matrix.png \
	results/figures/roc_curve.png \
	results/tables/info_statistics.csv \
	results/tables/summary_statistics.csv \
	results/tables/missing_values.csv \
	results/tables/sample_observations.csv \
	results/tables/model_cross_val_comparison.csv \
    data/raw/train.csv \
	data/raw/test.csv \
	data/processed/loan_train.csv \
	data/processed/loan_test.csv
	uv run quarto render analysis/loan_classification_report.qmd

# 7. Publish the report on GitHub Pages, which serves the docs/ folder:
# copy the rendered report to docs/index.html, and the PDF next to it.
# The .nojekyll file tells GitHub Pages to serve the files as they are.
# Commit and push docs/ after this runs.
publish : docs/index.html docs/loan_classification_report.pdf

docs/index.html : analysis/loan_classification_report.html
	mkdir -p docs
	cp analysis/loan_classification_report.html docs/index.html
	touch docs/.nojekyll

docs/loan_classification_report.pdf : analysis/loan_classification_report.pdf
	mkdir -p docs
	cp analysis/loan_classification_report.pdf docs/loan_classification_report.pdf

# Delete everything the pipeline made, so `make all` starts from scratch.
# It keeps docs/, because GitHub Pages serves the published report from it:
# `make all` replaces the files there.
clean :
	rm -rf data/raw data/processed
	rm -rf results
	rm -f analysis/loan_classification_report.html
	rm -f analysis/loan_classification_report.pdf
