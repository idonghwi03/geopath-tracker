# 🌍 GeoPath Tracker

## 무엇을 하는 프로그램인가요?

GeoPath Tracker는 사용자가 입력한 출발지와 도착지를 기반으로 실제 도로 거리와 예상 이동 시간을 분석하는 Python 프로그램입니다.

OpenRouteService API와 Geopy 라이브러리를 활용하여 장소명을 좌표로 변환하고, 두 지점 사이의 실제 이동 거리와 예상 소요 시간을 계산합니다. 사용자는 GUI 환경에서 간단하게 출발지와 도착지를 입력하여 결과를 확인할 수 있습니다.

---

## 실행 방법

### 1. Python 3.10 이상 설치

Python이 설치되어 있지 않다면 Python 공식 홈페이지에서 설치합니다.

### 2. 필요한 라이브러리 설치

```bash
pip install requests
pip install geopy
```

### 3. OpenRouteService API Key 발급

이 프로그램은 OpenRouteService API를 사용합니다.

1. OpenRouteService 홈페이지에 접속합니다.
2. 회원가입 및 로그인합니다.
3. Dashboard에서 API Key를 생성합니다.
4. 발급받은 API Key를 복사합니다.

OpenRouteService 홈페이지

https://openrouteservice.org/

### 4. API Key 입력

코드의 API_KEY 변수에 발급받은 Key를 입력합니다.

```python
API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6IjExZTU4YTJjMTllNTQ1YzU5MDVhN2NkMmVkNGFkOWQ2IiwiaCI6Im11cm11cjY0In0="
```

### 5. 프로그램 실행

파일명에 맞게 실행합니다.

```bash
python "main _ 3단계. 개발 및 구현 .py"
```

---

## 사용된 Python 개념

* 변수
* 문자열(String)
* 리스트(List)
* 딕셔너리(Dictionary)
* 함수(Function)
* 조건문(if)
* 예외 처리(try-except)
* API 호출(requests)
* GUI 프로그래밍(tkinter)
* 외부 라이브러리 활용(geopy)

---

## AI 도구 사용 내역

본 프로젝트는 ChatGPT를 활용하여 다음과 같은 도움을 받았습니다.

* 프로젝트 주제 선정 및 구체화
* 프로젝트 제안서 작성
* 설계 문서 작성
* 데이터 구조 설계
* 함수 의사코드 작성
* tkinter GUI 구현 방법 학습
* OpenRouteService API 연동 방법 학습
* 오류 해결 및 디버깅 지원
* README 문서 작성 지원

AI가 제공한 내용을 참고하여 직접 수정 및 테스트를 진행하였으며, 최종 구현과 검증은 직접 수행하였습니다.

---

## 한계와 다음 단계

### 현재 한계

* 이동 경로를 지도 위에 시각화하지 못함
* 검색 기록 저장 기능 미구현
* GPS 현재 위치 자동 탐색 기능 미구현
* 이동 수단별 경로 비교 기능 미구현

### 향후 개선 계획

* 지도 시각화 기능 추가
* 검색 기록 저장 기능 추가
* 도보/자동차/자전거 경로 비교 기능 추가
* 현재 위치 기반 거리 계산 기능 추가
* 사용자 인터페이스(UI) 개선

---

## 개발자 정보

* 개발자 : 이동휘
* 프로젝트명 : GeoPath Tracker
* 개발 언어 : Python
