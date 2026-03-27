import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_synthetic_data(num_patients=1000, num_diseases=50, num_medications=100):
    """
    Generate synthetic health data for Secure HealthGraph.
    Creates patients, diseases, medications, and relationships.
    """
    np.random.seed(42)
    random.seed(42)

    # Generate patients
    patients = []
    for i in range(num_patients):
        age = np.random.normal(50, 15)
        age = max(18, min(100, int(age)))
        gender = random.choice(['M', 'F'])
        patients.append({
            'patient_id': f'P{i:04d}',
            'age': age,
            'gender': gender,
            'admission_date': datetime.now() - timedelta(days=random.randint(0, 365*2)),
            'discharge_date': None,
            'risk_score': random.random()  # 0-1, higher means higher risk
        })

    # Generate diseases
    diseases = []
    disease_names = [
        'Hypertension', 'Diabetes', 'Heart Disease', 'Cancer', 'Asthma',
        'Arthritis', 'Depression', 'Anxiety', 'Stroke', 'Kidney Disease',
        'Liver Disease', 'Pneumonia', 'COPD', 'Alzheimer', 'Parkinson',
        'Obesity', 'Anemia', 'Thyroid Disorder', 'Migraine', 'Osteoporosis'
    ]
    for i in range(num_diseases):
        diseases.append({
            'disease_id': f'D{i:03d}',
            'name': random.choice(disease_names) + f' Type {i%5}',
            'severity': random.randint(1, 5),
            'category': random.choice(['Cardiovascular', 'Respiratory', 'Metabolic', 'Neurological', 'Mental Health'])
        })

    # Generate medications
    medications = []
    med_names = [
        'Aspirin', 'Metformin', 'Lisinopril', 'Simvastatin', 'Omeprazole',
        'Amoxicillin', 'Prednisone', 'Warfarin', 'Insulin', 'Albuterol',
        'Ibuprofen', 'Acetaminophen', 'Furosemide', 'Metoprolol', 'Amlodipine'
    ]
    for i in range(num_medications):
        medications.append({
            'medication_id': f'M{i:03d}',
            'name': random.choice(med_names) + f' {i%10}',
            'dosage': f'{random.randint(10, 500)}mg',
            'frequency': random.choice(['Once daily', 'Twice daily', 'Three times daily', 'As needed'])
        })

    # Generate patient-disease relationships
    patient_diseases = []
    for patient in patients:
        num_diseases_patient = random.randint(0, 3)
        selected_diseases = random.sample(diseases, num_diseases_patient)
        for disease in selected_diseases:
            patient_diseases.append({
                'patient_id': patient['patient_id'],
                'disease_id': disease['disease_id'],
                'diagnosis_date': patient['admission_date'] - timedelta(days=random.randint(0, 365)),
                'status': random.choice(['Active', 'Resolved', 'Chronic'])
            })

    # Generate patient-medication relationships
    patient_medications = []
    for patient in patients:
        num_meds = random.randint(0, 5)
        selected_meds = random.sample(medications, num_meds)
        for med in selected_meds:
            patient_medications.append({
                'patient_id': patient['patient_id'],
                'medication_id': med['medication_id'],
                'prescribed_date': patient['admission_date'],
                'duration_days': random.randint(7, 365)
            })

    # Save to CSV files
    pd.DataFrame(patients).to_csv('patients.csv', index=False)
    pd.DataFrame(diseases).to_csv('diseases.csv', index=False)
    pd.DataFrame(medications).to_csv('medications.csv', index=False)
    pd.DataFrame(patient_diseases).to_csv('patient_diseases.csv', index=False)
    pd.DataFrame(patient_medications).to_csv('patient_medications.csv', index=False)

    print(f"Generated {len(patients)} patients, {len(diseases)} diseases, {len(medications)} medications")
    print(f"Patient-disease relationships: {len(patient_diseases)}")
    print(f"Patient-medication relationships: {len(patient_medications)}")

if __name__ == "__main__":
    generate_synthetic_data()
