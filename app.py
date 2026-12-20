import time
from backend import ChillPiBackend

controller = ChillPiBackend()

controller.set_fan_speed(100)

print("Chill.Pi started.")
print("Press Ctrl+C to stop.\n")

try:
    while True:
        status = controller.get_status()

        print("-----------------------------")
        print(f"Internal temperature: {status['internal_temperature']} °C")

        if status["external_temperature"] is not None:
            print(f"External temperature: {status['external_temperature']} °C")
        else:
            print("External temperature: Unavailable")

        print(f"Fan RPM: {status['fan_rpm']}")
        print(f"Fan speed: {status['fan_duty']}%")

        time.sleep(2)

except KeyboardInterrupt:
    print("\nChill.Pi stopped.")