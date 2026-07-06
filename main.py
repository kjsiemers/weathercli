def main():
    import requests
    import json
    # create inputs here
    appid = "820402e6505f371620e8893026b38bae"
    #url_city = "https://api.openweathermap.org/geo"
    # Jackson, MI for testing:
    lat = "42.2465036"
    lon = "-84.4016963" 
    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={appid}"
    req = requests.get(url)
    #print(f"Here is the text form:\n{req.text}\n")
    print(f"Here is the json form:\n{req.json()}")
    line = req.json()
    coord_dict = line['coord']
    print(f"Coord is: {coord_dict}")
    print(f"Weather is: {line['weather']}\n")
    print(f"Weather is: {line['weather'][0]['main']}, {line['weather'][0]['description']}.\n")
    temp_dict = line['main']
    print(f"Temp_dict is: {temp_dict}\n")
    # need code to round floats here:
    temp_rounded = round(temp_dict['temp']-273.15, 1)
    temp_fahrenheit = round((temp_dict['temp']-273.15)*(9/5)+32, 1)
    print(f"Current temperature is {temp_rounded} C / {temp_fahrenheit} F.\n")

if __name__ == "__main__":
    main()
