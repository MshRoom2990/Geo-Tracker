# Geo-Tracker
Python script that probes geographical details based on IP address

# Usage
```bash
python3 geo.py -t <target_ip> [options]
```
```bash
options:
  -h, --help           show this help message and exit
  -t, --target TARGET  Target IP address
  -s, --single SINGLE  Get a single data source from the target IP address
  -to, --timeout       Timeout for the request (default: 5 seconds)
  -b, --banner         Display application banner

Basic Geographic data sources:
  --all                Get all available geographic data for the target
  -i, --ip             Get the IP address of the target
  -l, --location       Get the location of the target
  -o, --org            Get the organization of the target
  -c, --country        Get the country of the target
  -r, --region         Get the region of the target
  ```

  # Notes
  - Use "-s" to get a singular geo data source. This parameter works in conjunction with the Basic Geo data source parameters.
