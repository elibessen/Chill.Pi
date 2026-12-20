import board
from adafruit_emc2101 import EMC2101

class ChillPiBackend:
    def __init__(self):
        self.i2c = board.I2C()
        self.emc = EMC2101(self.i2c)
        self.fan_duty = 0

    def get_status(self):
        internal_temperature = self.emc.internal_temperature

        try:
            external_temperature = self.emc.external_temperature
        except RuntimeError:
            external_temperature = None

        fan_rpm = self.emc.fan_speed

        return {
            "internal_temperature": internal_temperature,
            "external_temperature": external_temperature,
            "fan_rpm": round(fan_rpm),
            "fan_duty": self.fan_duty
        }

    def set_fan_speed(self, speed):
        if not isinstance(speed, (int, float)) or isinstance(speed, bool):
            raise TypeError("Fan speed must be a number")
        if not 0 <= speed <= 100:
            raise ValueError("Fan speed must be between 0 and 100")
        
        self.emc.manual_fan_speed = speed
        self.fan_duty = speed

        return self.fan_duty

if __name__ == "__main__":
    backend = ChillPIBackend()

    print("Chill.Pi hardware backend initialised")

    try:
        while True:
            print(backend.get_status())
            import time
            time.sleep(2)

    except KeyboardInterrupt:
        print("\nMonitoring stopped")