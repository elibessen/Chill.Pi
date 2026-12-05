import board
import adafruit_emc2101

i2c = board.I2C();
emc = adafruit_emc2101.EMC2101(i2c)

def get_temperature():
    return emc.internal_temperature 