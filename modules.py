import json, sys
from unittest import case
from urllib.request import urlopen

class Utils:
    # Lets see what platform the user uses. If win32 is returned then, we don't add color
    OS = sys.platform

    GREEN = "\033[32m" if str(OS).lower() != "win32" else ""
    RED = "\033[31m" if str(OS).lower() != "win32" else ""
    YELLOW = "\033[33m" if str(OS).lower() != "win32" else ""
    BLUE = "\033[34m" if str(OS).lower() != "win32" else ""
    WHITE = "\033[37m" if str(OS).lower() != "win32" else ""
    RESET = "\033[0m" if str(OS).lower() != "win32" else ""

    @staticmethod
    def printc(*messages):
        for message in messages:
            print(message if message else "E >> No string...")

    @staticmethod
    def printe(*errors):
        for error in errors:
            Utils.printc(f"{Utils.RED}[E]: {Utils.WHITE}{error}{Utils.RESET}")

class BasicGeoRetrieval:

    def __init__(self, ip_address: str, timeout: int = 5):
        self.addr = ip_address
        self.to = timeout

    # Get the geo data from the ipinfo.io API and print it to the console.
    def get_geo_data(self):
        try:
            resp = urlopen(f"https://ipinfo.io/{self.addr}/json", timeout=self.to)
            js = json.load(resp)

            Utils.printc(f"{Utils.GREEN}++ {Utils.WHITE}IP Address: {js.get('ip')}")
            Utils.printc(f"{Utils.GREEN}++ {Utils.WHITE}Location: {js.get('loc')}")
            Utils.printc(f"{Utils.GREEN}++ {Utils.WHITE}Organization: {js.get('org')}")
            Utils.printc(f"{Utils.GREEN}++ {Utils.WHITE}Country: {js.get('country')}")
            Utils.printc(f"{Utils.GREEN}++ {Utils.WHITE}Region: {js.get('region')}")
            Utils.printc(f"{Utils.GREEN}++ {Utils.WHITE}City: {js.get('city')}")

        except Exception as e:
            Utils.printe(str(e))

    # Get a single geo data source from the ipinfo.io API and print it to the console.
    def get_single_geo_source(self, source: str):
        try:
            resp = urlopen(f"https://ipinfo.io/{self.addr}/json", timeout=self.to)
            data = json.load(resp)

            if source in data:
                Utils.printc(f"{Utils.GREEN}++ {Utils.WHITE}{source}: {data.get(str(source).lower())}")

        except Exception as e:
            Utils.printe(str(e))
            exit(1)
            
                