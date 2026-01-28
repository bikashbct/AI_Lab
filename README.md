AI Lab - Iris Species Predictor
===============================

Interactive Streamlit app that predicts iris flower species from four numeric measurements. A pre-trained scikit-learn model is bundled via `model.joblib`, and the app exposes a small form to collect inputs and return the predicted class.

Project structure
- deploy.py - Streamlit UI that loads `model.joblib` and performs predictions.
- iris.csv - Reference iris dataset used for training and validation.
- model.joblib - Serialized scikit-learn classifier.
- file.ipynb - Notebook for experimentation/training (not required to run the app).
- pyproject.toml - Project metadata and dependencies.

Prerequisites
- Python 3.14 or later.
- pip or another PEP 517 installer.

Setup
1) Create and activate a virtual environment.
2) Install dependencies from the project root:

```bash
pip install .
```

Running the app
From the project root, start Streamlit:

```bash
streamlit run deploy.py
```

Then open the displayed local URL, enter Sepal Length, Sepal Width, Petal Length, and Petal Width, and click **Predict**. The app will output the predicted iris species.

Notes
- The packaged model expects the four features in the order shown in the form.
- To retrain, use the iris dataset in `iris.csv` within `file.ipynb` (or your own script), then overwrite `model.joblib` with the new artifact.
