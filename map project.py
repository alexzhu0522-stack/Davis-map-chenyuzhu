import folium

fig = folium.Figure(width=800, height=600)
m = folium.Map(
    location=[38.5434, -121.7413],
    zoom_start=14,
    tiles="https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer/tile/{z}/{y}/{x}",
    attr="US Geological Survey"
)
fig.add_child(m)

folium.Marker(
    [38.5434, -121.7413],
    popup="Philz Coffee",
    tooltip="Philz Coffee",
).add_to(m)

# Add your other two restaurants the same way, with their own coordinates.
folium.Marker(
    [38.54635, -121.73960],
    popup="Good Friends Hawaiian Poke",
    tooltip="Good Friends Hawaiian Poke",
).add_to(m)

folium.Marker(
    [38.5598886, -121.7569803],
    popup="Taqueria Guadalajara",
    tooltip="Taqueria Guadalajara",
).add_to(m)
fig.save("map.html")
html = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Davis restaurants</title>
</head>
<body>
  <h1>Three restaurants I like in Davis</h1>
  <iframe src="map.html" width="800" height="600" style="border:0;"></iframe>
</body>
</html>
"""
with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)