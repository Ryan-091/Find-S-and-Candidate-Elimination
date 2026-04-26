import numpy as np
import pandas as pd

# ─────────────────────────────────────────
# Dataset
# ─────────────────────────────────────────
def get_data():
    data = [
        ['High',   'High',   'Yes', 'Strong', 'Strong', 'Good', 'Yes'],
        ['High',   'High',   'No',  'Strong', 'Weak',   'Good', 'Yes'],
        ['Medium', 'Low',    'No',  'Weak',   'Weak',   'Poor', 'No' ],
        ['High',   'Medium', 'Yes', 'Strong', 'Strong', 'Good', 'Yes'],
        ['Low',    'Low',    'No',  'Weak',   'Weak',   'Poor', 'No' ],
        ['High',   'High',   'Yes', 'Weak',   'Strong', 'Good', 'Yes'],
    ]
    attributes = ['GPA', 'Test Score', 'Experience', 'Letters', 'SOP', 'Interview']
    df = pd.DataFrame(data, columns=attributes + ['Admit'])
    return df

# ─────────────────────────────────────────
# Find-S Algorithm
# ─────────────────────────────────────────
def find_s(df):
    concepts = np.array(df.iloc[:, :-1])   # all columns except target
    target   = np.array(df.iloc[:, -1])    # last column = target

    # Start with the most specific hypothesis (all zeros)
    hypothesis = ['0'] * concepts.shape[1]
    print("\n=== Find-S Algorithm ===")
    print(f"Initial hypothesis : {hypothesis}\n")

    for i, example in enumerate(concepts):
        if target[i] == 'Yes':            # only positive examples
            for j in range(len(hypothesis)):
                if hypothesis[j] == '0':  # first positive example
                    hypothesis[j] = example[j]
                elif hypothesis[j] != example[j]:
                    hypothesis[j] = '?'   # generalise
            print(f"After D{i+1} (positive): {hypothesis}")
        else:
            print(f"After D{i+1} (negative): ignored")

    print(f"\nFinal Specific Hypothesis (S): {hypothesis}")
    return hypothesis

# ─────────────────────────────────────────
# Candidate Elimination Algorithm
# ─────────────────────────────────────────
def candidate_elimination(df):
    concepts = np.array(df.iloc[:, :-1])
    target   = np.array(df.iloc[:, -1])
    n_attrs  = concepts.shape[1]

    # S = most specific; G = most general
    S = ['0'] * n_attrs
    G = [['?'] * n_attrs]

    print("\n=== Candidate Elimination Algorithm ===")
    print(f"Initial S : {S}")
    print(f"Initial G : {G}\n")

    for i, example in enumerate(concepts):
        label = target[i]

        if label == 'Yes':
            # ── Positive example ──────────────────────
            # Remove any g in G that does NOT cover this example
            G = [g for g in G if all(
                g[k] == '?' or g[k] == example[k] for k in range(n_attrs)
            )]
            # Generalise S to cover this example
            for k in range(n_attrs):
                if S[k] == '0':
                    S[k] = example[k]
                elif S[k] != example[k]:
                    S[k] = '?'

        else:
            # ── Negative example ──────────────────────
            # Remove any s in S that covers this example (shouldn't happen with correct S)
            # Specialise G to exclude this example
            new_G = []
            for g in G:
                for k in range(n_attrs):
                    if g[k] == '?':
                        # Try specialising attribute k
                        if S[k] != '0' and S[k] != example[k]:
                            candidate = g.copy()
                            candidate[k] = S[k]
                            # Keep only if it still covers S
                            if all(
                                candidate[m] == '?' or candidate[m] == S[m]
                                for m in range(n_attrs) if S[m] != '0'
                            ):
                                if candidate not in new_G:
                                    new_G.append(candidate)
            G = new_G if new_G else G

        print(f"After D{i+1} ({'positive' if label == 'Yes' else 'negative'}):")
        print(f"  S = {S}")
        print(f"  G = {G}")

    print(f"\nFinal Specific Hypothesis   (S) : {S}")
    print(f"Final General Hypotheses    (G) :")
    for g in G:
        print(f"   {g}")

    return S, G

# ─────────────────────────────────────────
# Main
# ─────────────────────────────────────────
if __name__ == "__main__":
    df = get_data()

    print("=== University Admission Dataset ===")
    print(df.to_string(index=False))

    find_s(df)
    candidate_elimination(df)
