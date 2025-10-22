from ppadb.client import Client as AdbClient
import time


client = AdbClient(host="127.0.0.1", port=5037)


devices = client.devices()

if not devices:
    print("No devices connected")
    exit()

device = devices[0]
print(f"Connected to {device}")


def volume_up():
    print("Increasing volume...")
    device.shell("input keyevent 24")

def volume_down():
    print("Decreasing volume...")
    device.shell("input keyevent 25")
    device.shell("input keyevent 25")
    device.shell("input keyevent 25")
    device.shell("input keyevent 25")
    device.shell("input keyevent 25")

    device.shell("input keyevent 25")
    device.shell("input keyevent 25")

def mute_volume():
    print("Muting volume...")
    device.shell("input keyevent 164")


time.sleep(1)
volume_up()
time.sleep(1)
volume_down()
time.sleep(1)
mute_volume()
