import board
import adafruit_emc2101

i2c = board.I2C()

emc = adafruit_emc2101.EMC2101(i2c)

print("EMC2101 detected")
print("Internal temperature:", emc.internal_temperature, " C")
print("External temperature:", emc.external_temperature, " C")

print("Fan speed:", emc.fan_speed, "RPM");