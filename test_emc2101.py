
import board
import adafruit_emc2101

# Initialise I2C
i2c = board.I2C()

# Initialise EMC2101
emc = adafruit_emc2101.EMC2101(i2c)

print("EMC2101 detected successfully!")

# Read internal temperature
print("Internal temperature:", emc.internal_temperature, "°C")

print("EMC2101 test completed!")
