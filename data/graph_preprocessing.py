import pandas as pd
import torch
from torch_geometric.data import Data
import numpy as np

def create_graph_data():
    """
    Create heterogeneous graph from synthetic health data.
    Nodes: Patients, Diseases, Medications
    Edges: Patient-Disease, Patient-Medication
    """
    # Load data
    patients_df = pd.read_csv('patients.csv')
    diseases_df = pd.read_csv('diseases.csv')
    medications_df = pd.read_csv('medications.csv')
    patient_diseases_df = pd.read_csv('patient_diseases.csv')
    patient_medications_df = pd.read_csv('patient_medications.csv')

    # Create node mappings
    patient_id_to_idx = {pid: idx for idx, pid in enumerate(patients_df['patient_id'])}
    disease_id_to_idx = {did: idx for idx, did in enumerate(diseases_df['disease_id'])}
    medication_id_to_idx = {mid: idx for idx, mid in enumerate(medications_df['medication_id'])}

    # Node features - all features to same dimension (6)
    # Patient features: age, gender (one-hot), risk_score, padding
    patient_features = []
    for _, row in patients_df.iterrows():
        age_norm = row['age'] / 100.0  # normalize age
        gender_onehot = [1, 0] if row['gender'] == 'M' else [0, 1]
        risk_score = row['risk_score']
        patient_features.append([age_norm] + gender_onehot + [risk_score, 0.0, 0.0])  # pad to 6 dims
    patient_features = torch.tensor(patient_features, dtype=torch.float)

    # Disease features: severity, category (one-hot)
    category_mapping = {'Cardiovascular': 0, 'Respiratory': 1, 'Metabolic': 2, 'Neurological': 3, 'Mental Health': 4}
    disease_features = []
    for _, row in diseases_df.iterrows():
        severity_norm = row['severity'] / 5.0
        category_onehot = [0] * 5
        category_onehot[category_mapping[row['category']]] = 1
        disease_features.append([severity_norm] + category_onehot)  # 1 + 5 = 6 dims
    disease_features = torch.tensor(disease_features, dtype=torch.float)

    # Medication features: dosage (numeric), frequency (one-hot)
    frequency_mapping = {'Once daily': 0, 'Twice daily': 1, 'Three times daily': 2, 'As needed': 3}
    medication_features = []
    for _, row in medications_df.iterrows():
        dosage = int(row['dosage'].replace('mg', '')) / 500.0  # normalize
        freq_onehot = [0] * 4
        freq_onehot[frequency_mapping[row['frequency']]] = 1
        medication_features.append([dosage] + freq_onehot + [0.0])  # 1 + 4 + 1 = 6 dims
    medication_features = torch.tensor(medication_features, dtype=torch.float)

    # Create edges
    # Patient-Disease edges
    patient_disease_edges = []
    for _, row in patient_diseases_df.iterrows():
        p_idx = patient_id_to_idx[row['patient_id']]
        d_idx = disease_id_to_idx[row['disease_id']]
        patient_disease_edges.append([p_idx, d_idx])
        patient_disease_edges.append([d_idx, p_idx])  # bidirectional

    # Patient-Medication edges
    patient_medication_edges = []
    for _, row in patient_medications_df.iterrows():
        p_idx = patient_id_to_idx[row['patient_id']]
        m_idx = medication_id_to_idx[row['medication_id']]
        patient_medication_edges.append([p_idx, m_idx])
        patient_medication_edges.append([m_idx, p_idx])  # bidirectional

    # Combine all edges
    all_edges = patient_disease_edges + patient_medication_edges
    edge_index = torch.tensor(all_edges, dtype=torch.long).t().contiguous()

    # Node types (for heterogeneous graph)
    num_patients = len(patients_df)
    num_diseases = len(diseases_df)
    num_medications = len(medications_df)

    # Combine node features
    x = torch.cat([patient_features, disease_features, medication_features], dim=0)

    # Labels: for patients, use risk_score as binary label (high risk if > 0.5)
    labels = torch.zeros(num_patients + num_diseases + num_medications, dtype=torch.long)
    for i, row in patients_df.iterrows():
        labels[i] = 1 if row['risk_score'] > 0.5 else 0

    # Create PyG Data object
    data = Data(x=x, edge_index=edge_index, y=labels)

    # Save processed data
    torch.save(data, 'health_graph.pt')
    print(f"Graph created with {data.num_nodes} nodes and {data.num_edges} edges")
    print(f"Node feature dimension: {data.x.shape[1]}")

    return data

if __name__ == "__main__":
    create_graph_data()
