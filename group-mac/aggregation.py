import pandas as pd
import time


def validate(actual_result):
    expected_result = pd.read_csv("dmv_fuel_type_passengers_expected.csv")
    if not actual_result.equals(expected_result):
        print("EXPECTED:\n===")
        print(expected_result)
        print("===\nACTUAL:\n===")
        print(actual_result)
        print("===")
        return False
    return True


def query(df):
    groups = {}
    missing_fuel = object()

    for fuel_type, passengers in df[["fuel_type", "passengers"]].itertuples(
        index=False, name=None
    ):
        key = missing_fuel if pd.isna(fuel_type) else fuel_type

        # [vehicle_count, passenger_sum, non-null_passenger_count]
        stats = groups.get(key)
        if stats is None:
            stats = [0, 0, 0]
            groups[key] = stats

        stats[0] += 1
        if pd.notna(passengers):
            stats[1] += passengers
            stats[2] += 1

    rows = []
    for fuel_type, (vehicle_count, passenger_sum, passenger_count) in groups.items():
        avg = (
            round(passenger_sum / passenger_count, 1)
            if passenger_count
            else float("nan")
        )
        rows.append(
            (
                float("nan") if fuel_type is missing_fuel else fuel_type,
                vehicle_count,
                avg,
            )
        )

    result = (
        pd.DataFrame(rows, columns=["fuel_type", "vehicle_count", "avg_passengers"])
        .sort_values("fuel_type")
        .reset_index(drop=True)
    )
    return result


# Read data
df = pd.read_csv("dmv_fuel_type_passengers.csv")

# Run query (data is loaded before, everything else needs to be timed)
start = time.perf_counter()
result = query(df)
end = time.perf_counter()

# Validate result and print time
if validate(result):
    print(f"Result: {(end - start) * 1e3} ms")
else:
    print("Result: Error")
