from src.validator import load_data, compare_data, generate_report, validate_inputs
import sys
import os

def main():
    import sys

    if len(sys.argv) < 4:
        print("Usage:")
        print("python3 main.py <source_file> <target_file> <key_column> [columns_to_compare]")
        return

    source_file = sys.argv[1]
    target_file = sys.argv[2]
    key_column = sys.argv[3]


    if not os.path.exists(source_file):
        print(f"❌ Source file not found: {source_file}")
        return

    if not os.path.exists(target_file):
        print(f"❌ Target file not found: {target_file}")
        return

    if len(sys.argv) >= 5:
        columns_to_compare = sys.argv[4].split(",")
    else:
        columns_to_compare = None

    source, target = load_data(source_file, target_file)

    print("\nSource Columns:", list(source.columns))
    print("Target Columns:", list(target.columns))

    # Validate before comparing
    is_valid = validate_inputs(source, target, key_column, columns_to_compare)
    if not is_valid:
        return

    mismatches, missing_target, missing_source = compare_data(
        source,
        target,
        key=key_column,
        columns_to_compare=columns_to_compare
    )


    # Compare
    mismatches, missing_target, missing_source = compare_data(
        source,
        target,
        key=key_column,
        columns_to_compare=columns_to_compare
    )

    # Generate report
    generate_report(mismatches, missing_target, missing_source, source, target)

if __name__ == "__main__":
    main()