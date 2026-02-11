# Core - Understaffing Prediction (Django)

A Django web application that predicts whether a hospital shift is understaffed using a machine learning model.

## Features

- Basic web pages: home, sign, login, and prediction form
- JSON API endpoint for understaffing prediction
- Django management command to train a model from CSV data
- SQLite database for local development

## Tech Stack

- Python 3.10+
- Django 5.x
- pandas
- scikit-learn
- joblib

## Project Structure

```text
core/
|- core/
|  |- settings.py
|  |- urls.py
|  |- savedModels/
|- nome/
|  |- views.py
|  |- models.py
|  |- templates/
|- management/
|  |- commands/
|     |- train_model.py
|- manage.py
|- understaffing_dataset.csv
|- db.sqlite3
```

## Setup

1. Clone the repository and move into the project directory.
2. Create and activate a virtual environment.
3. Install dependencies.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install django pandas scikit-learn joblib
```

## Run the Project

```powershell
python manage.py migrate
python manage.py runserver
```

Open: `http://127.0.0.1:8000/`

## Routes

- `/` -> Home page
- `/sign/` -> Sign page
- `/login/` -> Login page
- `/predict/` -> Prediction UI page
- `/predict-understaffed/` -> Prediction API endpoint

## API Usage

### Endpoint

`POST /predict-understaffed/`

### Request Body

```json
{
  "scheduled_shifts": 12,
  "emergencies_count": 4,
  "patient_count": 40
}
```

### Example Response

```json
{
  "prediction": 1
}
```

## Train the ML Model

Use the custom management command:

```powershell
python manage.py train_model
```

This command reads `understaffing_dataset.csv` from the project root and writes `model.pkl` to the project root.

## Important Notes

- Current API view expects model at: `core/savedModels/model.joblib`.
- Current training command writes model to: `model.pkl`.

If prediction returns `Model file missing`, either:

1. Update `MODEL_PATH` in `nome/views.py` to `model.pkl`, or
2. Save the trained model at `core/savedModels/model.joblib`.

Also, the prediction page JavaScript currently posts to `/ml/` while your API route is `/predict-understaffed/`. Update the frontend fetch URL in `nome/templates/predict.html` if needed.

## Git

If not already pushed:

```powershell
git add .
git commit -m "Add project README"
git push
```
