import sys

sys.path.insert(0, "/foss/tools/vacask/lib/vacask/python")
from rawfile import rawread

data = rawread("tran1.raw").get()

print("Analysis:", getattr(data, "plotname", "transient"))
print("Variables:", data.names)
print("Total data points:", data.data.shape[0])

indices = sorted({0, data.data.shape[0] // 2, data.data.shape[0] - 1})

for row in indices:
    print(f"\nData point: {row}")
    for column, name in enumerate(data.names):
        print(f"{name} = {data.data[row, column]}")
