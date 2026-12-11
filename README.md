# University Admit Eligibility Predictor

Predicts a student's chance of graduate admission from GRE, TOEFL, CGPA and
research experience, using the Admission_Predict dataset. A scikit-learn model
is trained in the notebook and served by a small Flask app with a form.

| | |
| --- | --- |
| **What it is** | Regression on admission chance, then a two-page Flask front end that turns a profile into a prediction. |
| **Data** | `Admission_Predict.csv`, 500 rows of GRE, TOEFL, university rating, SOP, LOR, CGPA and research. |
| **Stack** | Python, pandas, scikit-learn, Flask. |
| **How to run** | `pip install pandas scikit-learn flask` then `python app.py`, open the printed URL and submit the form. |

Students are often worried about their chances of admission to University. The aim of this project is to help students in shortlisting universities with their profiles. The predicted output gives them a fair idea about their admission chances in a particular university. This analysis should also help students who are currently preparing or will be preparing to get a better idea.
