class MetricsCalculator:
    @staticmethod
    def calculate_total_impact(actions: list) -> dict:
        """Calculate total environmental impact"""
        total_co2e = sum(a.get("impact_co2e", 0) for a in actions)
        total_kwh = sum(a.get("impact_kwh", 0) for a in actions)
        
        return {
            "total_co2e_saved_kg": round(total_co2e, 2),
            "total_kwh_saved": round(total_kwh, 2),
            "equivalent_trees": round(total_co2e / 21, 1),  # 21 kg CO2 per tree/year
            "equivalent_miles_not_driven": round(total_co2e / 0.411, 0)
        }
    
    @staticmethod
    def calculate_acceptance_rate(actions: list) -> float:
        """Calculate suggestion acceptance rate"""
        if not actions:
            return 0.0
        accepted = sum(1 for a in actions if a.get("accepted", False))
        return round((accepted / len(actions)) * 100, 1)