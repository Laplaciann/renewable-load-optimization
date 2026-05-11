from backend.models.battery import BatteryConfig, Battery


battery = Battery(
    BatteryConfig(
        capacity_mwh=300,
        max_charge_mw=50,
        max_discharge_mw=50,
        initial_soc=100
    )
)

print("Initial SOC:", battery.get_soc())

# normal charge
battery.charge(40)
print("After charging 40 MW for 1h:", battery.get_soc())

# normal discharge
battery.discharge(30)
print("After discharging 30 MW for 1h:", battery.get_soc())

# max-rate limited charge
battery.charge(1000)
print("After attempting 1000 MW charge:", battery.get_soc())

# discharge repeatedly until empty
for _ in range(10):
    battery.discharge(50)

print("After repeated discharge:", battery.get_soc())
