def classify_density(density: float) -> str:
    if density < 1500:
        return "Low Density (Suburban / Sprawling)"
    elif density < 4000:
        return "Moderate Density (Balanced Urban)"
    elif density < 8000:
        return "High Density (Compact City)"
    else:
        return "Very High Density (Metropolis Core)"


def project_urbanization(
    population: int,
    annual_growth_rate: float,
    area_km2: float,
    years: int,
    avg_household_size: float = 3.5,
    daily_trips_per_person: float = 1.8,
) -> dict:
    rate = annual_growth_rate / 100.0
    projected_pop = round(population * ((1 + rate) ** years))
    pop_increase = projected_pop - population
    current_density = population / area_km2
    projected_density = projected_pop / area_km2

    new_housing_units = round(pop_increase / avg_household_size)
    extra_daily_trips = round(pop_increase * daily_trips_per_person)

    return {
        "years": years,
        "current_pop": population,
        "projected_pop": projected_pop,
        "pop_increase": pop_increase,
        "area_km2": area_km2,
        "current_density": round(current_density, 1),
        "projected_density": round(projected_density, 1),
        "density_category": classify_density(projected_density),
        "new_housing_units": new_housing_units,
        "extra_daily_trips": extra_daily_trips,
    }


def main():
    print("=== Urban Growth & Density Analyzer ===")
    try:
        population = int(input("Current city population (e.g., 500000): "))
        growth_rate = float(input("Annual urban growth rate % (e.g., 2.5): "))
        area_km2 = float(input("City land area in km² (e.g., 120): "))
        years = int(input("Projection period in years (e.g., 10): "))

        if population <= 0 or area_km2 <= 0 or years < 0:
            print("Error: Population and area must be positive numbers.")
            return

        result = project_urbanization(population, growth_rate, area_km2, years)

        print(f"\n--- Urbanization Projection Report ({result['years']} Years) ---")
        print(f"Current Population  : {result['current_pop']:,}")
        print(
            f"Projected Population: {result['projected_pop']:,} (+{result['pop_increase']:,})"
        )
        print(f"Urban Area          : {result['area_km2']} km²")
        print(f"Current Density     : {result['current_density']:,} people/km²")
        print(
            f"Projected Density   : {result['projected_density']:,} people/km² [{result['density_category']}]"
        )
        print(f"Est. New Housing    : ~{result['new_housing_units']:,} units")
        print(f"Est. Extra Transit  : ~{result['extra_daily_trips']:,} daily trips")

    except ValueError:
        print("Invalid input. Please enter numeric values.")


if __name__ == "__main__":
    main()
