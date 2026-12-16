import sys

# Locate VACASK's Python raw-file reader
sys.path.insert(
    0,
    "/foss/tools/vacask/lib/vacask/python"
)

from rawfile import rawread

# Read transient simulation results
result = rawread("tran1.raw")
data = result.get()

# Display information
print("Analysis:", data.plotname)
print("Variables:", data.names)
print("Total data points:", data.data.shape[0])

# Inspect selected data points
indices = [
    0,
    data.data.shape[0] // 2,
    data.data.shape[0] - 1
]

for i in indices:
    print("\nData point:", i)

    for j, name in enumerate(data.names):
        print(name, "=", data.data[i, j])
