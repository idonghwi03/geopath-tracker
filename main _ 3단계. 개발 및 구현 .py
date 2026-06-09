import tkinter as tk
import requests

# OpenRouteService API Key 입력
API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6IjExZTU4YTJjMTllNTQ1YzU5MDVhN2NkMmVkNGFkOWQ2IiwiaCI6Im11cm11cjY0In0="


# 장소명 → 좌표 변환
def search_location(place_name):

    url = "https://api.openrouteservice.org/geocode/search"

    params = {
        "api_key": API_KEY,
        "text": place_name,
        "size": 1
    }

    response = requests.get(url, params=params)

    data = response.json()

    if len(data["features"]) == 0:
        return None

    lon, lat = data["features"][0]["geometry"]["coordinates"]

    return lat, lon


# 거리 계산
def calculate():

    start = start_entry.get()
    end = end_entry.get()

    if start == "" or end == "":
        result_label.config(
            text="출발지와 도착지를 모두 입력해주세요."
        )
        return

    start_coord = search_location(start)
    end_coord = search_location(end)

    if start_coord is None or end_coord is None:
        result_label.config(
            text="장소를 찾을 수 없습니다."
        )
        return

    start_lat, start_lon = start_coord
    end_lat, end_lon = end_coord

    url = "https://api.openrouteservice.org/v2/directions/driving-car"

    headers = {
        "Authorization": API_KEY,
        "Content-Type": "application/json"
    }

    body = {
        "coordinates": [
            [start_lon, start_lat],
            [end_lon, end_lat]
        ]
    }

    response = requests.post(
        url,
        json=body,
        headers=headers
    )

    data = response.json()

    distance = data["routes"][0]["summary"]["distance"] / 1000
    duration = data["routes"][0]["summary"]["duration"] / 60

    result_label.config(
        text=f"""
출발지 : {start}
도착지 : {end}

실제 거리 : {distance:.2f} km
예상 시간 : {duration:.1f} 분
"""
    )


# GUI 생성
window = tk.Tk()

window.title("GeoPath Tracker")
window.geometry("600x400")

title_label = tk.Label(
    window,
    text="GeoPath Tracker",
    font=("맑은 고딕", 20)
)
title_label.pack(pady=10)

start_label = tk.Label(
    window,
    text="출발지"
)
start_label.pack()

start_entry = tk.Entry(
    window,
    width=50
)
start_entry.pack()

end_label = tk.Label(
    window,
    text="도착지"
)
end_label.pack()

end_entry = tk.Entry(
    window,
    width=50
)
end_entry.pack()

calculate_button = tk.Button(
    window,
    text="거리 계산",
    command=calculate
)
calculate_button.pack(pady=15)

result_label = tk.Label(
    window,
    text="",
    justify="left"
)
result_label.pack(pady=20)

window.mainloop()