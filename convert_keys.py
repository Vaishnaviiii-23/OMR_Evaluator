import json, csv, os

def load_key_csv(path):
    matrix = []
    with open(path) as f:
        reader = csv.reader(f)
        for row in reader:
            # Convert row of "1"/"0" into list of ints
            matrix.append([1 if col.strip() == '1' else 0 for col in row])
    return matrix

def convert_keys():
    os.makedirs("data", exist_ok=True)

    for name in ["setA", "setB"]:
        csv_path = os.path.join("data", f"key_{name}.csv")
        json_path = os.path.join("data", f"key_{name}.json")
        if os.path.exists(csv_path):
            print(f"Converting {csv_path} -> {json_path}")
            matrix = load_key_csv(csv_path)
            with open(json_path, "w") as f:
                json.dump(matrix, f)
        else:
            print(f"Warning: {csv_path} not found. Skipping.")

if __name__ == "__main__":
    convert_keys()
