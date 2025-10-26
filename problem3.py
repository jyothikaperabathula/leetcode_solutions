#Given a valid (IPv4) IP address, return a defanged version of that IP address.
#A defanged IP address replaces every period "." with "[.]".
def defangIpaddress(address):
    return address.replace('.',"[.]")
print(defangIpaddress("1.1.1.1"))
print(defangIpaddress("255.100.50.0"))