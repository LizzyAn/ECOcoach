class EnergyCalculator:
    def estimate_savings(self, household_size: int) -> dict:
        """Estimate potential energy savings"""
        base_kwh = household_size * 300  # 300 kWh per person per month
        potential_savings = base_kwh * 0.15  # 15% reduction potential
        
        return {
            "current_kwh_per_month": base_kwh,
            "potential_savings_kwh": potential_savings,
            "cost_savings_usd": potential_savings * 0.13,  # $0.13 per kWh
            "co2e_avoided_kg": potential_savings * 0.92  # 0.92 kg CO2e per kWh
        }

class TransportCalculator:
    EMISSIONS_FACTORS = {
        "car": 0.411,  # kg CO2e per mile
        "bus": 0.089,
        "train": 0.041,
        "bike": 0,
        "walk": 0
    }
    
    def calculate_emissions(self, mode: str, distance: float) -> dict:
        """Calculate weekly transport emissions"""
        factor = self.EMISSIONS_FACTORS.get(mode.lower(), 0.411)
        daily_emissions = distance * factor * 2  # Round trip
        weekly_emissions = daily_emissions * 5  # Work days
        
        return {
            "mode": mode,
            "distance_miles": distance,
            "co2e_kg_per_day": daily_emissions,
            "co2e_kg_per_week": weekly_emissions,
            "co2e_kg_per_month": weekly_emissions * 4
        }