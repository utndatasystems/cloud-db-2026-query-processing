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
    # TODO: Implement the query and return a data frame with the result.
    # select fuel_type,
    #        count(*) as vehicle_count,
    #        round(avg(passengers), 1) as avg_passengers
    # from dmv
    # group by fuel_type
    # order by fuel_type;
    res = {}
    for fuel_type, passengers in df[["fuel_type", "passengers"]].itertuples(
        index=False
    ):
        if not fuel_type in res:
            # non-null passenger vehicle count, total passenger count, total vehicle count
            res[fuel_type] = [0, 0, 0]

        res[fuel_type][2] += 1
        if pd.notna(passengers):
            res[fuel_type][0] += 1
            res[fuel_type][1] = res[fuel_type][1] + passengers

    for key in res:
        if res[key][0] != 0:
            res[key][1] = round(res[key][1] / res[key][0], 1)
        else:
            res[key][1] = float("nan")

    result = pd.DataFrame(
        [
            (fuel_type, vehicle_count, avg_passengers)
            for fuel_type, (_, avg_passengers, vehicle_count) in res.items()
        ],
        columns=["fuel_type", "vehicle_count", "avg_passengers"],
    )

    return result.sort_values("fuel_type").reset_index(drop=True)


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
