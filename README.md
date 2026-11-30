# 수어 동작 인식 — AI & Machine Learning Final Project

영상에서 MediaPipe 3D 키포인트를 뽑아 한국수어 동작을 분류하는 프로젝트입니다.
지금은 **Assignment 3 (3D Motion Data Post-Processing)** 까지 진행된 상태입니다.

- 대상 수어: 괜찮다(Okay) · 미안하다(Sorry) · 아니다(No)
- 데이터: 국립국어원 한국수어사전 영상 화면 녹화 (원본 영상은 저장소에 올리지 않음)

## 환경

```bash
conda env create -f environment.yml
conda activate ai_ml_final
```

## 실행 순서 (scripts/ 폴더에서)

| 순서 | 파일 | 하는 일 |
|---|---|---|
| 1 | `p1_create_raw_keypoints_local.py` | `data/my_videos/` 영상 → Pose 3D 33점, Hands 21점×2, Pose 2D 좌표 |
| 2 | `p1_2_post_processing_local.py` | 제공된 높이 보정 결과와 내 후처리 결과를 `data/processed_local/` 에 저장 (Unity 용 CSV 포함) |
| 3 | `p1_3_compare_local.py` | 전/후 비교 그래프와 수치 → `data/figures/` |

```bash
python p1_create_raw_keypoints_local.py
python p1_2_post_processing_local.py            # --view Okay 를 붙이면 Viser 로 재생
python p1_3_compare_local.py
```

영상을 넣는 방법: `data/my_videos/<클래스>/<영상>.mp4` (또는 `data/my_videos/<클래스>.mp4`).

## 후처리 (Assignment 3)

| 단계 | 내용 |
|---|---|
| 제공된 방법 | 매 프레임 발끝 높이로 바닥을 맞추는 높이 보정 (`p1_2_post_processing.py`) |
| 0. 2D 보정 | 상체 x·y 를 화면 2D 위치로 맞추고 깊이 z 만 3D 추정값 사용 |
| 1. 수어 구간 자르기 | 손목이 보이고 엉덩이 +15cm 위인 구간 ±10프레임 |
| 2. 팔·손 보간 | 신뢰도 0.5 미만 관절을 선형 보간 |
| 3. 다리 재구성 + 바닥 고정 | 화면 밖 다리를 엉덩이 아래 일직선으로, 바닥은 한 번만 결정 |
| 4. 스무딩 | Savitzky–Golay (창 9, 2차) |
| 5. 손가락 합치기 | MediaPipe Hands 21점×2 를 손목에 부착 → 관절 75개 CSV |

결과 (`data/figures/summary.csv`): 엉덩이 흔들림 평균 −98%, 손목 떨림 평균 −68%.
보고서: `reports/Assignment3_3D_Motion_PostProcessing.pptx`

## Unity 시각화

수업에서 받은 Unity 프로젝트(BlazePose 씬)에서 아래 두 스크립트를 수정했습니다. 수정본은 `unity_scripts/` 에 있습니다.

- `BlazePoseDataFile.cs`: CSV 관절 수를 33으로 고정하지 않고 파일에서 읽음 (75관절 지원)
- `BlazeDataExtraction.cs`: 손 회전·손가락 마디 리타게팅, 반복 재생 / 재생 속도 / 정지

Unity 에서 `CSV Loader: Load CSV File Directory` → `data/processed_local` 선택 →
`*_target.csv`(제공된 방법) 또는 `*_improved.csv`(내 후처리) 번호를 골라 재생합니다.

## 폴더

```
scripts/          키포인트 추출, 후처리, 비교, 학습(p2~p4) 코드
utils/            Viser 시각화
data/raw_keypoints/<클래스>/   Pose 3D 키포인트 (.npz)
data/raw_hands/<클래스>/       Hands 손가락 키포인트 (.npz)
data/raw_pose2d/<클래스>/      Pose 화면 2D 좌표 (.npz)
data/processed_local/          후처리 결과 (.npy, Unity 용 .csv)
data/figures/                  비교 그래프
unity_scripts/                 수정한 Unity 스크립트
reports/                       과제 보고서
```
