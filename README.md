# Hanwha Vision 데이터 처리 자동화 도구

**이미지 데이터 전처리, 시각화 및 데이터 품질 검수 자동화 프로젝트**

이미지 데이터셋의 객체 분포 분석부터 검수 대상 추출, **OpenAI API 기반 영어 설명 생성**, Excel 데이터 병합, **Streamlit 기반 데이터 시각화 및 최종 데이터 검수**까지 지원하는 **Python 기반 데이터 처리 자동화 도구 모음**입니다.

데이터 전처리부터 최종 결과물 검수까지 각 작업 단계에 필요한 기능을 제공하며, 반복적인 데이터 정리 및 검수 작업을 자동화하여 **데이터 처리 효율성, 작업 편의성 및 데이터 품질 관리 효율성**을 높이는 것을 목표로 합니다.

<br>

## 📌 주요 기능

### 1. 데이터 전처리 및 객체 분포 분석

- Labelme JSON 어노테이션을 기반으로 **이미지 및 객체 분포 자동 집계**
- 폴더별 이미지 수와 객체 수 분석
- 여러 무기 유형이 함께 어노테이션된 **복수 무기타입 검수 대상 추출**
- 분석 결과를 Excel 파일로 자동 저장

### 2. OpenAI API 기반 이미지 설명 생성

- 이미지와 Labelme JSON 어노테이션을 활용한 **영어 이미지 설명 자동 생성**
- JSON의 `imagePath`, `shapes` 정보를 기반으로 이미지 및 객체 정보 처리
- 비동기 API 요청을 통한 다중 이미지 처리
- JSONL 체크포인트를 통한 처리 결과 기록 및 재실행 지원
- 실행 로그 저장 및 API 요청 속도 제한 설정 지원

### 3. FP 검수 대상 자동 추출

- 이미지 및 Labelme JSON 파일의 **자동 매칭**
- 객체가 어노테이션된 이미지·JSON 쌍 추출
- GUI 기반 입력 및 출력 경로 설정
- 검수 대상 파일을 지정한 폴더에 자동 복사
- 파일 누락, 이름 충돌, 복사 결과 등을 CSV로 기록

### 4. Streamlit 기반 데이터 전처리 시각화

- 기존 Python 데이터 전처리 로직을 활용한 **웹 기반 분석 대시보드**
- Labelme JSON 및 ZIP 데이터셋 업로드
- 전체 이미지 수, 객체 수, 검수 후보 수 및 분석 소요 시간 제공
- Plotly 기반 클래스별 객체 분포 및 비율 시각화
- 폴더별 데이터 통계 및 이상 현황 분석
- 복수 무기타입 검수 대상 필터링 및 상세 정보 확인
- 원본 이미지 기반 Labelme 어노테이션 시각화
- Excel 분석 결과 다운로드

<br>

## 📁 프로젝트 구성

```text
hanwha-vision-automation/
├── data_preprocessing/          # 객체 분포 분석 및 복수 무기타입 검수
│   ├── folder_object_distribution.py
│   └── multi_weapon_review.py
├── description_generation/      # OpenAI API 기반 이미지 설명 생성
│   ├── config.py                # 데이터셋 및 API 실행 설정
│   └── main.py                  # 이미지 설명 생성 실행
├── description_merge/           # Excel 이미지 설명 병합
│   └── main.py
├── fp_labeling/                 # GUI 기반 FP 검수 대상 추출
│   └── main.py
├── streamlit_app/               # 데이터 전처리 시각화 대시보드
│   └── app.py                   # Streamlit 실행 진입점
├── tests/                       # 기능별 단위 테스트
├── docs/
│   └── images/                  # 기능별 실행 화면
│       ├── fp_labeling_gui.png
│       ├── streamlit_dashboard_main.png
│       └── streamlit_dashboard_analysis.png
├── output/                      # 이미지 설명 및 체크포인트 출력
├── logs/                        # 실행 로그
├── .env.example                 # 환경변수 설정 예시
├── requirements.txt             # Python 패키지 목록
└── README.md
```

<br>

## 📊 Streamlit 데이터 전처리 대시보드

기존 Python CLI 기반 데이터 전처리 기능을 웹 환경으로 확장한 **Labelme Dataset Preprocessing Dashboard**입니다.

데이터셋 업로드부터 객체 분포 분석, 데이터 이상 현황 확인, 복수 무기타입 검수 및 분석 결과 다운로드까지 하나의 웹 인터페이스에서 수행할 수 있습니다.

### 1. 데이터셋 업로드 및 분석 옵션

**분석 옵션**

| 분석 옵션 | 설명 |
|-----------|------|
| 전체 분석 | 객체 분포 분석 및 복수 무기타입 검수 통합 수행 |
| 객체 및 폴더별 분포 분석 | 클래스별 객체 분포 및 폴더별 데이터 통계 분석 |
| 복수 무기타입 검수 | 기존 검수 기준에 따른 검수 후보 추출 |



<p align="center">
  <img src="https://private-user-images.githubusercontent.com/195836177/716971457-c7b31c46-6197-43af-8627-76cc7382088a.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTYyNzM2NTAsIm5iZiI6MTc5NjI3MzM1MCwicGF0aCI6Ii8xOTU4MzYxNzcvNzE2OTcxNDU3LWM3YjMxYzQ2LTYxOTctNDNhZi04NjI3LTc2Y2M3MzgyMDg4YS5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMjAzJTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTIwM1QwNDQ5MTBaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT0zMDRiMWM4MDNlNDZkODMwYjg5ZWNkZGU2NjlhNzNkMTE1Nzc4YTYxMzMzMDhmMTEzZWQyMjFkOTZjODI5YWQ3JlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.M0CdR3pV4XjHwiVLb5Zvw7eU7_3z3llGJLo9fIwaMYU" width="50%" alt="Streamlit 데이터 전처리 대시보드">
</p>

<p align="center">
  <sub>Labelme 데이터셋 업로드 및 분석 옵션 선택 화면</sub>
</p>

### 2. 데이터 분석 결과 시각화

분석 결과를 요약 카드, 인터랙티브 차트 및 테이블 형태로 제공합니다.


<p align="center">
  <img src="https://private-user-images.githubusercontent.com/195836177/716971538-f28fe3bc-e513-44a5-97f3-04e4ec652cd6.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTYyNzM2NTAsIm5iZiI6MTc5NjI3MzM1MCwicGF0aCI6Ii8xOTU4MzYxNzcvNzE2OTcxNTM4LWYyOGZlM2JjLWU1MTMtNDRhNS05N2YzLTA0ZTRlYzY1MmNkNi5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMjAzJTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTIwM1QwNDQ5MTBaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT1lYzY5MWYyZDQ3NzE2ZGM1NmI4MGZmY2U3OTU5MmM5YWRiZDI4ZmZlZmM0YjY3YjEwNzkyZjAxMTE1MjU4OTg0JlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.wkuZqavObtuPy1FnJ0fZ-gGKbm2knywmpH2g9LsMptE" width="50%" alt="데이터 분석 결과 및 객체 분포 시각화">
</p>

<p align="center">
  <sub>분석 결과 요약 및 클래스별 객체 분포 시각화 화면</sub>
</p>

**분석 결과 요약**
- 전체 이미지·객체·검수 후보 수와 분석 소요 시간

**객체 및 폴더별 분포**
- 클래스별 객체 수와 비율, 폴더별 이미지·객체 수 및 이미지당 평균 객체 수
- 클래스 편중·불균형 확인, 폴더별 분포 비교 및 필터링

**데이터 이상 현황**
- 객체가 없는 이미지, JSON 누락·파싱 오류, 이미지와 JSON의 파일명 불일치

### 3. FP 검수 대상 추출

GUI에서 입력 파일 또는 폴더와 결과 저장 폴더를 지정합니다.

<p align="center">
  <img src="https://github.com/user-attachments/assets/b898a330-77c9-4178-84da-1d58dc80fd1a" width="350" alt="FP 검수 대상 추출 GUI">
</p>

<p align="center">
  <sub>입력 경로 설정, 객체 검수 대상 추출 및 처리 결과 로그를 제공하는 GUI 화면</sub>
</p>

- 확장자를 제외한 파일명이 동일한 이미지와 JSON 자동 매칭
- JSON의 `shapes` 배열에 객체 정보가 있는 파일 추출
- 검수 대상 이미지 및 JSON 파일 복사
- 파일 처리 결과와 예외 내역을 CSV로 저장


<br>

## ⚙️ 기술 개요

| 구성 요소 | 설명 |
|-----------|------|
| 개발 언어 | Python 3.10 이상 |
| 데이터 어노테이션 | Labelme JSON, COCO JSON |
| AI 모델 | OpenAI GPT-4.1 |
| AI 연동 | OpenAI API |
| 데이터 처리 | Pandas, 이미지 및 JSON 기반 객체 정보 분석 |
| 데이터 관리 | OpenPyXL, Excel (.xlsx), JSONL, CSV |
| 비동기 처리 | 동시 API 요청 및 요청량 제한 관리 |
| 체크포인트 | JSONL 기반 처리 결과 저장 및 재사용 |
| 웹 대시보드 | Streamlit |
| 데이터 시각화 | Plotly |
| 이미지 처리 | Pillow |
| 상태 관리 | Streamlit Session State |
| GUI | Python Tkinter |
| 데이터 검수 | 파일 누락 확인, JSON 구조 검증 및 객체 수량 집계 |
| 테스트 | unittest |

<br>