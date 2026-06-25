import pandas as pd
from datetime import datetime



def load_data(source_path, target_path):
    source = pd.read_csv(source_path)
    target = pd.read_csv(target_path)
    return source, target

def validate_inputs(source, target, key, columns_to_compare):
    errors = []

    # ✅ Check key column exists
    if key not in source.columns:
        errors.append(f"Key column '{key}' not found in SOURCE file")
    if key not in target.columns:
        errors.append(f"Key column '{key}' not found in TARGET file")

    # ✅ Check comparison columns exist
    if columns_to_compare:
        for col in columns_to_compare:
            if col not in source.columns:
                errors.append(f"Column '{col}' not found in SOURCE file")
            if col not in target.columns:
                errors.append(f"Column '{col}' not found in TARGET file")

    # ✅ If any errors → stop execution
    if errors:
        print("\n❌ INPUT VALIDATION FAILED:")
        for err in errors:
            print(f"- {err}")
        return False

    return True


def compare_data(source, target, key, columns_to_compare=None):
    # If no columns specified, compare all except key
    if columns_to_compare is None:
        columns_to_compare = [col for col in source.columns if col != key]

    # Merge datasets
    merged = source.merge(
        target,
        on=key,
        how='outer',
        suffixes=('_source', '_target'),
        indicator=True
    )

    mismatches = []
    missing_in_target = []
    missing_in_source = []

    for _, row in merged.iterrows():
        if row['_merge'] == 'left_only':
            missing_in_target.append(row[key])
        elif row['_merge'] == 'right_only':
            missing_in_source.append(row[key])
        else:
            for col in columns_to_compare:
                source_val = row.get(f"{col}_source")
                target_val = row.get(f"{col}_target")

                # Handle NaNs safely
                if str(source_val) != str(target_val):
                    mismatches.append({
                        "id": row[key],
                        "column": col,
                        "source": source_val,
                        "target": target_val
                    })

    return mismatches, missing_in_target, missing_in_source


def generate_report(mismatches, missing_in_target, missing_in_source, source, target):
    df_mismatches = pd.DataFrame(mismatches)
    df_missing_target = pd.DataFrame(missing_in_target, columns=["missing_in_target_ids"])
    df_missing_source = pd.DataFrame(missing_in_source, columns=["missing_in_source_ids"])

    total_source_records = len(source)
    total_target_records = len(target)
    mismatch_count = len(mismatches)
    missing_target_count = len(missing_in_target)
    missing_source_count = len(missing_in_source)

    status = "Passed" if mismatch_count == 0 and missing_target_count == 0 and missing_source_count == 0 else "Issues Found"

    summary = pd.DataFrame({
        "metric": [
            "total_source_records",
            "total_target_records",
            "mismatches",
            "missing_in_target",
            "missing_in_source",
            "validation_status"
        ],
        "value": [
            total_source_records,
            total_target_records,
            mismatch_count,
            missing_target_count,
            missing_source_count,
            status
        ]
    })

    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    output_path = f"output/validation_report_{timestamp}.xlsx"

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        summary.to_excel(writer, sheet_name="Summary", index=False)
        df_mismatches.to_excel(writer, sheet_name="Mismatches", index=False)
        df_missing_target.to_excel(writer, sheet_name="Missing_in_Target", index=False)
        df_missing_source.to_excel(writer, sheet_name="Missing_in_Source", index=False)

    print(f"\nReport generated: {output_path}")