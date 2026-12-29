import requests
import ipaddress

def lookup_ip(ip):
    try:
        url = f"http://ip-api.com/json/{ip}?fields=status,message,continent,country,regionName,city,lat,lon,timezone,isp,query,offset,currency,hosting,proxy,mobile"
        response = requests.get(url, timeout=5)
        data = response.json()

        if data["status"] != "success":
            print("Error:", data.get("message", "Unknown error"))
            return

        print("\nResult:")
        print(f"  IP-Address: {data['query']}")
        print(f"  Continent:  {data.get('continent', '–')}")
        print(f"  Country:    {data.get('country', '–')}")
        print(f"  Region:     {data.get('regionName', '–')}")
        print(f"  City:       {data.get('city', '–')}")
        print(f"  Lat:        {data.get('lat', '-')}")
        print(f"  Lon:        {data.get('lon', '-')}\n")
        print(f"  Timezone:   {data.get('timezone', '-')}")
        print(f"  Offset:     {data.get('offset', '-')}")
        print(f"  Currency:   {data.get('currency', '-')}")
        print(f"  ISP:        {data.get('isp', '–')}\n")
        print(f"  Hosting:    {data.get('hosting', '–')}")
        print(f"  Proxy:      {data.get('proxy', '–')}")
        print(f"  Mobile:     {data.get('mobile', '–')}")

    except Exception as e:
        print("Error while retrieving. ", e)

if __name__ == "__main__":
    ip = input("Enter a public IP: ").strip()
    try:
        ip_obj = ipaddress.ip_address(ip)
        if ip_obj.is_private:
            print("Error. Dont enter a local IP, enter a public IP")
        else:
            lookup_ip(ip)
    except ValueError:
        print("Error. Invalid IP")
