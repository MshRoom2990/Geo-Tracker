from argparse import ArgumentParser as AP
from modules import BasicGeoRetrieval, Utils

class App:

    def __init__(self):
        self.AUTHOR = "MshRoom2990"
        self.VERSION = "1.0"
        self.NAME = "GeoLock"
        self.DESCRIPTION = "A simple geolocation-based access control application."

    def return_banner(self):
        banner = f"""
        +++ {self.NAME} - Version {self.VERSION}\n
        +++ {self.DESCRIPTION}
        """

        return banner

def main():
    par = AP("python3 gl.py -t <target_ip> [options]", conflict_handler='resolve')
    par.add_argument("-t", "--target", help="Target IP address")
    par.add_argument("-s", "--single", help="Get a single data source from the target IP address")
    par.add_argument("-to", "--timeout", metavar="", type=int, default=5, help="Timeout for the request (default: 5 seconds)")
    par.add_argument("-b", "--banner", action="store_true", help="Display application banner")

    geo = par.add_argument_group("Basic Geographic data sources")
    geo.add_argument("--all", action="store_true", help="Get all available geographic data for the target")
    geo.add_argument("-i", "--ip", action="store_true", help="Get the IP address of the target")
    geo.add_argument("-l", "--location", action="store_true", help="Get the location of the target")
    geo.add_argument("-o", "--org", action="store_true", help="Get the organization of the target")
    geo.add_argument("-c", "--country", action="store_true", help="Get the country of the target")
    geo.add_argument("-r", "--region", action="store_true", help="Get the region of the target")

    args = par.parse_args()

    if args.banner:
        print(App().return_banner())

    if not args.target:
        Utils.printe("Target IP address is required.")
        exit(1)
    else:
        if args.all:
            BasicGeoRetrieval(args.target, args.timeout).get_geo_data()
        else:
            if args.ip:
                BasicGeoRetrieval(args.target, args.timeout).get_single_geo_source("ip")
            if args.location:
                BasicGeoRetrieval(args.target, args.timeout).get_single_geo_source("loc")
            if args.org:
                BasicGeoRetrieval(args.target, args.timeout).get_single_geo_source("org")
            if args.country:
                BasicGeoRetrieval(args.target, args.timeout).get_single_geo_source("country")
            if args.region:
                BasicGeoRetrieval(args.target, args.timeout).get_single_geo_source("region")

    if args.single:
        if args.target:
            BasicGeoRetrieval(args.target, args.timeout).get_single_geo_source(args.single)
        else:
            Utils.printe("Target IP address is required for single data source retrieval.")
            exit(1)

if __name__ == "__main__":
    main()