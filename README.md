# Artifact Appendix

Paper title: **Examining User Interaction with Privacy Controls on LLM-Based Conversational Agents**

Artifacts HotCRP Id: #28

Requested badge(s): Available, Functional, Reproduced.

## Description

This artifact accompanies the current anonymized manuscript, *Examining User Interaction with Privacy Controls on LLM-Based Conversational Agents*. It contains survey data from 283 participants, descriptive analysis and visualization code, and generalized estimating equation (GEE) models for the paper's study of privacy controls on ChatGPT, Gemini, and Claude. The manuscript's survey instrument and ground-truth descriptions provide context for the variables and analyses.

The artifact directory contains:

- `data/raw.csv`: the supplied anonymous survey analysis data, including platform, demographic, survey-answer, findability, and anonymization-label fields.
- `descriptive.ipynb`: descriptive statistics and figures for the four research questions, participant characteristics, and the knowledge-gap sensitivity analysis.
- `gee_raw.ipynb`: preprocessing from `raw.csv` to six item-level model datasets.
- `data/*_gee.csv`: the six supplied model datasets, which the preprocessing notebook regenerates.
- `gee_regression.ipynb` and `gee_regression_model.py`: GEE model fitting, diagnostics, and formatted regression tables.

### Security/Privacy Issues and Ethical Concerns

We remove all survey metadata and provide only participants' answers, ensuring that no sensitive data is disclosed.

## Basic Requirements

No special hardware requirements (can run on a local laptop).

### Software Requirements

We ran this artifact on macOS using Python 3.8.11. Linux and Windows may also work with a compatible Python environment, although they have not been tested. We recommend installing Python with [pyenv](https://github.com/pyenv/pyenv) and running the notebooks in [VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) or Jupyter Notebook.

### Estimated Time and Storage Consumption

The survey data in `data/raw.csv` is approximately 301 KB, and the six GEE model input files in `data/` are approximately 1.02 MB combined. Running the notebooks should complete within a few minutes.

## Environment

### Accessibility

The artifact is available on GitHub at a specific commit.

### Set Up the Environment

We use Python 3.8.11 and recommend installing it with [pyenv](https://github.com/pyenv/pyenv). On macOS, the following commands install pyenv and configure it for Zsh:

```bash
brew update
brew install pyenv
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.zshrc
echo '[[ -d $PYENV_ROOT/bin ]] && export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.zshrc
echo 'eval "$(pyenv init - zsh)"' >> ~/.zshrc
exec "$SHELL"
pyenv install 3.8.11
```

Download or clone the artifact, open a terminal in the repository root, and select Python 3.8.11:

```bash
pyenv local 3.8.11
```

For Linux installation and other shells, follow the [pyenv installation and shell setup instructions](https://github.com/pyenv/pyenv#installation). On Windows, use a compatible Python 3.8.11 installation.

### Testing the Environment

From the repository root, create a virtual environment and install the required packages:

```bash
python -m venv artifact_venv
source artifact_venv/bin/activate
pip install -r requirements.txt
```

Open this directory in VS Code. Select `artifact_venv` as the Python kernel for each notebook. To check the setup, run the first code cell of `descriptive.ipynb`; it should print `Number of participants: 283`.

## Artifact Evaluation

After setting the Python kernel, click **Restart & Run All** for each notebook in this order:

1. `descriptive.ipynb`
2. `gee_raw.ipynb`
3. `gee_regression.ipynb`

Run cells from top to bottom to reproduce tables and plots in the paper. The preprocessing notebook, `gee_raw.ipynb`, creates the inputs for `gee_regression.ipynb`.

### Main Results and Claims

The notebooks reproduce the results in Section 4 of the paper using the supplied data and annotations, subject to the limitation below.

1. **Awareness, preferences, and knowledge (RQ1; Section 4.1).** We reproduce Figures 1-4 and the related Figures 8-9 in the appendix.
2. **Findability (RQ2; Section 4.2).** We reproduce Figure 5.
3. **Engagement (RQ3; Section 4.3).** We reproduce Figure 6 and the related Figures 10-12 in the appendix.
4. **Anonymization (RQ4; Section 4.4).** We reproduce the results and the related Figures 13-16 in the appendix.
5. **Demographic, platform, and usage associations (Section 4.5).** We reproduce the regression results in Tables 11–16 in the appendix. The notebooks also reproduce the sensitivity analysis in Figure 7 and Table 17.

## Limitations

The artifact uses the supplied annotations but does not reproduce the manual annotation process in which two annotators reached agreement. This includes the anonymization labels for each response and the determination of whether a participant provided a wrong UI path to a privacy setting in the findability analysis. The anonymization labels are included in `data/raw.csv`; the manually reviewed wrong-path counts are embedded in `descriptive.ipynb`.
