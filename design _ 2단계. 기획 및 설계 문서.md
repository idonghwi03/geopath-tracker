# 🗺️ GeoPath Tracker - 기획 및 설계 문서

## 📌 프로젝트 개요

GeoPath Tracker는 사용자가 입력한 출발지와 도착지를 기반으로 실제 도로 거리와 예상 이동 시간을 분석하는 공간정보 기반 Python 프로그램이다.

---

# 1️⃣ 기능 목록

## MUST (반드시)

* 출발지 입력받기
* 도착지 입력받기
* 장소명을 좌표로 변환하기
* 실제 도로 거리 계산하기
* 예상 이동 시간 출력하기

## NICE (있으면 좋음)

* 이동 수단 선택 기능 (도보/자동차)
* 검색 기록 저장 기능
* 최근 검색 결과 다시 보기

## LATER (시간이 남으면)

* 지도 시각화
* GPS 현재 위치 자동 불러오기
* 경로 정보 출력

---

# 2️⃣ 데이터 구조 설계

## 출발지 정보

출발지 정보를 저장하는 딕셔너리

* name : 장소명
* lat : 위도
* lon : 경도

```python
start_location = {
    "name": "경북대학교",
    "lat": 35.888,
    "lon": 128.611
}
```

## 도착지 정보

도착지 정보를 저장하는 딕셔너리

* name : 장소명
* lat : 위도
* lon : 경도

```python
end_location = {
    "name": "동대구역",
    "lat": 35.877,
    "lon": 128.628
}
```

## 검색 기록

검색 결과를 저장하는 리스트

* start : 출발지
* end : 도착지
* distance : 이동 거리(km)
* time : 예상 이동 시간(분)

```python
search_history = [
    {
        "start": "경북대학교",
        "end": "동대구역",
        "distance": 4.8,
        "time": 12
    }
]
```

---

# 3️⃣ 함수 설계 (의사코드)

## search_location()

```python
def search_location(place_name):
    # 1. 장소명을 입력받는다
    # 2. 지도 API를 통해 좌표를 검색한다
    # 3. 위도와 경도를 반환한다
```

## calculate_distance()

```python
def calculate_distance(start, end):
    # 1. 출발지와 도착지 좌표를 입력받는다
    # 2. 실제 도로 거리를 계산한다
    # 3. 거리 값을 반환한다
```

## calculate_time()

```python
def calculate_time(distance):
    # 1. 거리 값을 입력받는다
    # 2. 예상 이동 시간을 계산한다
    # 3. 결과를 반환한다
```

## save_history()

```python
def save_history(result):
    # 1. 계산 결과를 저장한다
```

## show_result()

```python
def show_result():
    # 1. 거리와 시간을 출력한다
```

---

# 4️⃣ 화면 흐름 설계

```text
프로그램 시작
      ↓
출발지 입력
      ↓
도착지 입력
      ↓
거리 계산 버튼 클릭
      ↓
좌표 검색
      ↓
거리 계산
      ↓
예상 이동 시간 계산
      ↓
결과 출력
      ↓
종료 또는 재검색
```
