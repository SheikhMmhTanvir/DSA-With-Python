import folium

map = folium.Map(location=[22.3569, 91.7832], zoom_start=15)

for loc in [{"lat": 22.3569, "lon": 91.7832}]:  # Replace with server data
    folium.Marker([loc["lat"], loc["lon"]]).add_to(map)

map.save("map.html")