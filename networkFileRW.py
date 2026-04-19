# networkFileRW.py

# try importing json module
try:
    import json
except ImportError:
    print("JSON module not found")
    exit()

# constants
ROUTER_FILE = "equip_r.txt"
SWITCH_FILE = "equip_s.txt"
UPDATED_FILE = "updated.txt"
INVALID_FILE = "invalid.txt"


# function to validate IP address
def valid_ip(ip):

    parts = ip.split(".")

    if len(parts) != 4:
        return False

    for part in parts:
        if not part.isdigit():
            return False
        if int(part) < 0 or int(part) > 255:
            return False

    return True


# read router data
with open(ROUTER_FILE, "r") as file:
    routers = json.load(file)

# read switch data
with open(SWITCH_FILE, "r") as file:
    switches = json.load(file)

# combine dictionaries
network = {}
network.update(routers)
network.update(switches)

invalidIPAddresses = []
devicesUpdated = 0


print("\nNetwork Equipment Inventory\n")
print("equipment name\tIP address")

for device in network:
    print(device + "\t\t" + network[device])


while True:

    device = input("\nWhich device would you like to update (enter x to quit)? ")

    if device == "x":
        break

    if device not in network:
        print("That device is not in the network inventory.")
        continue

    while True:

        newIP = input("What is the new IP address (111.111.111.111) ")

        if valid_ip(newIP):
            network[device] = newIP
            devicesUpdated += 1
            print(device + " was updated; the new IP address is " + newIP)
            break

        else:
            print("Sorry, that is not a valid IP address")
            invalidIPAddresses.append(newIP)


# write updated dictionary to file
with open(UPDATED_FILE, "w") as file:
    json.dump(network, file)


# write invalid addresses to file
with open(INVALID_FILE, "w") as file:
    json.dump(invalidIPAddresses, file)


print("\nSummary:\n")
print("Number of devices updated:", devicesUpdated)
print("Number of invalid addresses attempted:", len(invalidIPAddresses))
