import numpy as np
import matplotlib.pyplot as plt
import csv

# 1. Trapezoidal membership function
def trapezoid(x, a, b, c, d):
    if x < a or x > d:
        return 0.0

    if a <= x <= b:
        if a == b:
            return 1.0
        return (x - a) / (b - a)

    if b < x <= c:
        return 1.0

    if c < x <= d:
        if c == d:
            return 1.0
        return (d - x) / (d - c)

    return 0.0


# 2. Triangular membership function
def triangle(x, a, b, c):
    if x < a or x > c:
        return 0.0

    if x == b:
        return 1.0

    if x < b:
        return (x - a) / (b - a)

    return (c - x) / (c - b)


# 3. Temperature membership functions
def temperature_membership(T):
    return {
        "Low": trapezoid(T, 0, 0, 10, 20),
        "Medium": triangle(T, 10, 20, 30),
        "High": trapezoid(T, 20, 30, 40, 40)
    }


# 4. Humidity membership functions
def humidity_membership(H):
    return {
        "Low": trapezoid(H, 0, 0, 25, 50),
        "Medium": triangle(H, 25, 50, 75),
        "High": trapezoid(H, 50, 75, 100, 100)
    }


# 5. Output membership functions
def output_membership(u):
    return {
        "Low": trapezoid(u, 0, 0, 25, 50),
        "Medium": triangle(u, 25, 50, 75),
        "High": trapezoid(u, 50, 75, 100, 100)
    }


# 6. Nine rules: T, H, output
rules = [
    ("Low", "Low", "Low"),
    ("Low", "Medium", "Low"),
    ("Low", "High", "Medium"),
    ("Medium", "Low", "Low"),
    ("Medium", "Medium", "Medium"),
    ("Medium", "High", "High"),
    ("High", "Low", "Medium"),
    ("High", "Medium", "High"),
    ("High", "High", "High")
]


# 7. Mamdani inference and centroid
def calculate_fan_speed(T, H):
    temp = temperature_membership(T)
    humidity = humidity_membership(H)

    activations = []

    # Rule activation: AND = MIN
    for t_set, h_set, output_set in rules:
        alpha = min(temp[t_set], humidity[h_set])
        activations.append((alpha, output_set))

    numerator = 0.0
    denominator = 0.0

    # Output grid: 0 to 100, step 1%
    for u in range(101):
        output_sets = output_membership(u)
        aggregated = 0.0

        # Implication = MIN, Aggregation = MAX
        for alpha, output_set in activations:
            clipped = min(alpha, output_sets[output_set])
            aggregated = max(aggregated, clipped)

        numerator += u * aggregated
        denominator += aggregated

    if denominator == 0:
        return 0.0

    return numerator / denominator


# 8. Selected simulation cases
test_cases = [
    (0, 0),
    (15, 37.5),
    (25, 60),
    (25, 62.5),
    (40, 100),
    (24, 55)
]

# Export input-output results to CSV
with open("simulation_table.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Temperature (°C)",
        "Relative Humidity (%)",
        "Fan-speed command (%)"
    ])

    for T, H in test_cases:
        u = calculate_fan_speed(T, H)
        writer.writerow([T, H, round(u, 2)])

        print(
            "T =", T,
            "H =", H,
            "u =", round(u, 2), "%"
        )


# 9. Figure 4.2: Output versus temperature
T_values = np.arange(0, 41, 1)
fixed_humidity = [20, 50, 80]

plt.figure(figsize=(9, 5))

for H in fixed_humidity:
    fan_values = [
        calculate_fan_speed(T, H)
        for T in T_values
    ]

    plt.plot(
        T_values,
        fan_values,
        label=f"H = {H}%"
    )

plt.xlabel("Temperature T (°C)")
plt.ylabel("Fan-speed command u (%)")
plt.title("Fan-speed command versus temperature")
plt.xlim(0, 40)
plt.ylim(0, 100)
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("Figure_4_2.png", dpi=300)
plt.show()


# 10. Figure 4.3: 3D output surface
H_values = np.arange(0, 101, 1)
T_grid, H_grid = np.meshgrid(T_values, H_values)

U_grid = np.zeros(T_grid.shape)

for i in range(len(H_values)):
    for j in range(len(T_values)):
        U_grid[i, j] = calculate_fan_speed(
            T_grid[i, j],
            H_grid[i, j]
        )

fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection="3d")

surface = ax.plot_surface(
    T_grid,
    H_grid,
    U_grid,
    cmap="viridis",
    edgecolor="none"
)

ax.set_xlabel("Temperature T (°C)")
ax.set_ylabel("Relative humidity H (%)")
ax.set_zlabel("Fan-speed command u (%)")

ax.set_title("Mamdani fan-speed output surface")

fig.colorbar(
    surface,
    ax=ax,
    shrink=0.6,
    label="Fan-speed command (%)"
)

plt.tight_layout()
plt.savefig("Figure_4_3.png", dpi=300)
plt.show()
