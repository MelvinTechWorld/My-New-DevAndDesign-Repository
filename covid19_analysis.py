covid_data = {
    "countries": {
        "Nigeria": {
            "population": 5000000,
            "total_cases": 250000,
            "active_cases": 16500,
            "deaths": 3500,
            "recoveries": 230000,
            "testing": 1200000,
            "vaccination": {
                "first_dose": 3500000,
                "fully_vaccinated": 3200000,
                "boosters": 1800000
            },
            "monthly_cases": {
                "Jan": 45000,
                "Feb": 32000,
                "Mar": 25000,
                "Apr": 18000,
                "May": 15000,
                "Jun": 10000
            }
        },
        "Ghana": {
            "population": 8000000,
            "total_cases": 420000,
            "active_cases": 23800,
            "deaths": 6200,
            "recoveries": 390000,
            "testing": 1900000,
            "vaccination": {
                "first_dose": 5100000,
                "fully_vaccinated": 4800000,
                "boosters": 2500000
            },
            "monthly_cases": {
                "Jan": 80000,
                "Feb": 65000,
                "Mar": 40000,
                "Apr": 25000,
                "May": 12000,
                "Jun": 8000
            }
        },
        "England": {
            "population": 3000000,
            "total_cases": 180000,
            "active_cases": 5900,
            "deaths": 2100,
            "recoveries": 172000,
            "testing": 950000,
            "vaccination": {
                "first_dose": 2100000,
                "fully_vaccinated": 1950000,
                "boosters": 900000
            },
            "monthly_cases": {
                "Jan": 35000,
                "Feb": 30000,
                "Mar": 20000,
                "Apr": 12000,
                "May": 8000,
                "Jun": 5000
            }
        },
        "Kenya": {
            "population": 6500000,
            "total_cases": 350000,
            "active_cases": 15200,
            "deaths": 4800,
            "recoveries": 330000,
            "testing": 1600000,
            "vaccination": {
                "first_dose": 3900000,
                "fully_vaccinated": 3500000,
                "boosters": 1600000
            },
            "monthly_cases": {
                "Jan": 70000,
                "Feb": 50000,
                "Mar": 35000,
                "Apr": 20000,
                "May": 10000,
                "Jun": 5000
            }
        }
    },
    "global": {
        "total_cases": 1200000,
        "active_cases": 61400,
        "total_deaths": 16600,
        "total_recoveries": 1122000,
        "total_vaccines_distributed": 25000000
    },
    "variants": {
        "Alpha": {"first_detected": "Sep 2020", "transmissibility": "Medium"},
        "Beta": {"first_detected": "Oct 2020", "transmissibility": "Medium"},
        "Delta": {"first_detected": "Dec 2020", "transmissibility": "High"},
        "Omicron": {"first_detected": "Nov 2021", "transmissibility": "Very High"}
    }
}

countries = covid_data["countries"]

print("\n===== COVID-19 DATA ANALYSIS =====\n")

# 1) Find the country with the highest number of active cases
highest_active_country = max(countries, key=lambda c: countries[c]["active_cases"])
print("1) Country with highest active cases:", highest_active_country)

# 2) Ratio of active cases to population for each country
active_to_population_ratio = {}
for country, data in countries.items():
    active_to_population_ratio[country] = data["active_cases"] / data["population"]

print("\n2) Active cases to population ratio:")
for country, ratio in active_to_population_ratio.items():
    print(f"{country}: {ratio:.6f}")

# 3) Country with highest recovery rate (recoveries/total_cases)
recovery_rates = {}
for country, data in countries.items():
    recovery_rates[country] = data["recoveries"] / data["total_cases"]

highest_recovery_country = max(recovery_rates, key=recovery_rates.get)
print("\n3) Country with highest recovery rate:", highest_recovery_country)

# 4) Active cases as a percentage of population
active_percentage = {}
for country, data in countries.items():
    active_percentage[country] = (data["active_cases"] / data["population"]) * 100

print("\n4) Active cases as % of population:")
for country, percent in active_percentage.items():
    print(f"{country}: {percent:.4f}%")

# 5) New dictionary for countries with > 20,000 active cases
above_20000_active = {}
for country, data in countries.items():
    if data["active_cases"] > 20000:
        above_20000_active[country] = data["active_cases"]

print("\n5) Countries with more than 20,000 active cases:", above_20000_active)

# 6) Total active cases across all countries
total_active_all = sum(data["active_cases"] for data in countries.values())
print("\n6) Total active cases across all countries:", total_active_all)

# 7) Add 'cases_per_million' to each country based on total_cases
for country, data in countries.items():
    data["cases_per_million"] = (data["total_cases"] / data["population"]) * 1_000_000

print("\n7) Added 'cases_per_million' for each country:")
for country, data in countries.items():
    print(f"{country}: {data['cases_per_million']:.2f}")

# 8) Using user input, update active cases for a specific country and recalculate global total
country_name = input("\n8) Enter country to update active cases (Nigeria/Ghana/England/Kenya): ").strip()

if country_name in countries:
    new_active = int(input(f"Enter new active cases for {country_name}: "))
    countries[country_name]["active_cases"] = new_active

    new_global_total_active = sum(data["active_cases"] for data in countries.values())
    covid_data["global"]["active_cases"] = new_global_total_active

    print(f"✅ Updated {country_name}'s active cases to {new_active}")
    print("✅ New global active cases total:", covid_data["global"]["active_cases"])
else:
    print("❌ Country not found. No updates made.")

# 9) Percentage of global active cases each country represents
global_active = sum(data["active_cases"] for data in countries.values())

country_global_percentage = {}
for country, data in countries.items():
    country_global_percentage[country] = (data["active_cases"] / global_active) * 100

print("\n9) Percentage of global active cases per country:")
for country, percent in country_global_percentage.items():
    print(f"{country}: {percent:.2f}%")
