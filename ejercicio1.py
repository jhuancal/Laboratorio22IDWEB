import requests

def main():
    params = {"curso": "python", "semestre": "2025"}
    r = requests.get("https://httpbin.org/get", params=params)

    if r.status_code != 200:
        print("Error:", r.status_code)
        return

    data = r.json()
    print("IP:", data.get("origin"))
    print("\nHeaders:")
    for k, v in data.get("headers", {}).items():
        print(f"  {k}: {v}")
    print("\nArgs:")
    for k, v in data.get("args", {}).items():
        print(f"  {k}={v}")

if __name__ == "__main__":
    main()


    