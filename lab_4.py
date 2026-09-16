def covers(h, x):
    """Checks if hypothesis h covers instance x."""
    for i in range(len(h)):
        if h[i] != '?' and h[i] != 'Φ' and h[i] != x[i]:
            return False
        if h[i] == 'Φ':
            return False # 'Φ' covers nothing
    return True

def more_general_or_equal(h1, h2):
    """Checks if h1 is more general than or equal to h2."""
    for i in range(len(h1)):
        if h1[i] != '?' and h1[i] != h2[i]:
            return False
    return True

def candidate_elimination():
    # Training dataset provided in the problem statement
    # Each row is: [Sky, AirTemp, Humidity, Wind, EnjoySport]
    dataset = [
        ['Sunny', 'Warm', 'Normal', 'Strong', 'Yes'],
        ['Sunny', 'Warm', 'High', 'Strong', 'Yes'],
        ['Rainy', 'Cold', 'High', 'Strong', 'No'],
        ['Sunny', 'Warm', 'High', 'Weak', 'Yes']
    ]

    # Number of attributes (excluding the target column)
    n_attributes = len(dataset[0]) - 1

    # Initialization
    S = ['Φ'] * n_attributes
    G = [['?'] * n_attributes]

    print("Experiment Title: Implementation of Candidate Elimination Algorithm")
    print("=" * 70)
    print("Initialization:")
    print(f"S_0 = {S}")
    print(f"G_0 = {G}")
    print("-" * 70)

    # Process each instance
    for step, instance in enumerate(dataset):
        x = instance[:-1]
        target = instance[-1]

        if target == 'Yes':
            # Minimal generalization of S to cover x
            for i in range(n_attributes):
                if S[i] == 'Φ':
                    S[i] = x[i]
                elif S[i] != x[i]:
                    S[i] = '?'

            # Prune members from G that are inconsistent with S/x
            # (If it doesn't cover the positive instance, it's inconsistent)
            G = [g for g in G if covers(g, x)]

        elif target == 'No':
            # Minimal specialization of G to exclude x
            new_G = []
            for g in G:
                if covers(g, x):
                    # Specialize g by replacing '?' with specific values from S
                    for i in range(n_attributes):
                        if g[i] == '?':
                            # To keep the hypothesis consistent with S, we must use the value from S
                            # It must not be '?', 'Φ', and must be different from the negative example's attribute
                            if S[i] != '?' and S[i] != 'Φ' and S[i] != x[i]:
                                h = g.copy()
                                h[i] = S[i]
                                new_G.append(h)
                else:
                    new_G.append(g)
            G = new_G

            # Prune members from G that are inconsistent 
            # (Remove any hypothesis that is less general than another hypothesis in G)
            unique_G = []
            for g in G:
                if g not in unique_G:
                    unique_G.append(g)
            
            minimal_G = []
            for g in unique_G:
                is_minimal = True
                for g2 in unique_G:
                    if g != g2 and more_general_or_equal(g2, g):
                        is_minimal = False
                        break
                if is_minimal:
                    minimal_G.append(g)
            G = minimal_G

        print(f"Step {step + 1} (Processing Instance D{step + 1}: {instance})")
        print(f"S_{step + 1} = {S}")
        print(f"G_{step + 1} = {G}")
        print("-" * 70)

    print("Final Version Space:")
    print(f"S_final = {S}")
    print(f"G_final = {G}")

if __name__ == "__main__":
    candidate_elimination()