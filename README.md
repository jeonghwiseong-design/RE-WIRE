# Circuit MRI

**회로가 달라져도 같은 곳에서 막힌다면, 어느 단계에서 처음 판단이 어긋났는지 찾습니다.**

한양대학교 융합전자공학부 전기회로이론 학습 진단 에이전트  
RE-WIRE · 2026학년도 동계 HY-Agentic AI Challenge · Track 1

[학생 화면 따라가기](docs/issue-index.md)　·　[개발 시작하기](#팀원은-여기서-시작하세요)　·　[검증 결과](docs/functional-spec.md#개발-전에-확인한-범위)　·　[주차별 일정](https://github.com/jeonghwiseong-design/RE-WIRE/milestones)

> **현재 진행 상황**　분압형 RC 회로 3종을 ngspice로 검산했습니다. 아래 대화는 설계 예시이며, 실제 손필기 인식률과 AI 진단 정확도는 아직 측정하지 않았습니다.

## 같은 2 ms, 다른 첫 질문

5 V 전원에 1 kΩ 저항 두 개를 직렬로 연결하고 아래 저항에 1 μF 커패시터를 병렬로 달았습니다. 두 학생 모두 시정수를 **2 ms**라고 적었습니다.

| 사진에 남은 풀이 | 앱이 먼저 묻는 말 |
|---|---|
| **A**　1 kΩ + 1 kΩ = 2 kΩ | “전압원을 0 V로 바꾸면 두 저항의 양 끝은 어디에 연결되나요?” |
| **B**　500 Ω × 1 μF = 0.0005 s | “0.0005초를 밀리초로 바꾸면 얼마인가요?” |

정답은 **0.5 ms**입니다. A에게는 저항을 왜 더했는지, B에게는 단위를 바꾸거나 답을 옮길 때 실수가 있었는지 묻습니다. 답만 보이면 중간식부터 요청합니다.

**다른 단원에서도 같은 실수를 했다면?** 8장 시정수와 15장 차단 주파수를 풀 때 모두 병렬 저항을 더했다면 3장의 노드 연결부터 다시 봅니다. 차단 주파수에서 단위만 틀렸다면 두 오류를 따로 기록합니다.

## 문제 한 장에서 복습까지

| 단계 | 학생이 하는 일 | 앱이 보여줄 것 |
|---|---|---|
| [01　읽기](docs/issue-index.md#02-필기한-사진을-올리면) | 필기한 사진을 올리고 막힌 곳을 고릅니다. | 원본과 다시 그린 회로를 비교합니다. 풀이가 비어 있으면 구할 물리량부터 묻습니다. |
| [02　찾기](docs/issue-index.md#05-왜-틀렸는지-좁혀-가면) | 한 번에 한 질문에 답합니다. | 기본 3회 뒤 동의하면 최대 2회 더 묻습니다. 근거가 부족하면 판단을 보류합니다. |
| [03　고치기](docs/issue-index.md#06-회로를-바꿔-실험하면) | 저항을 바꾸고 시정수를 먼저 예측합니다. | 내 예상과 검산한 파형을 비교한 뒤 새 문제에서 답과 이유를 따로 확인합니다. |
| [04　기억하기](docs/issue-index.md#08-학습을-마치고-돌아오면) | 개념 지도에서 복습할 곳을 고릅니다. | 같은 판단이 반복된 풀이와 복습을 권한 이유를 보여줍니다. |

## 팀원은 여기서 시작하세요

먼저 [역할과 일정 #1](https://github.com/jeonghwiseong-design/RE-WIRE/issues/1)을 함께 확인하세요. **103개**는 기획에서 정한 세부 동작의 수이고, **58개**는 이를 묶은 GitHub 작업 수입니다.

| 하려는 일 | 먼저 열어볼 곳 |
|---|---|
| **기획** · 어떤 답을 근거로 판단할지 정하기 | [두 풀이 비교 #2](https://github.com/jeonghwiseong-design/RE-WIRE/issues/2) → [장별 판단표](docs/functional-spec.md#장별-오류-판단표) |
| **개발** · 사진 인식과 계산 연결하기 | [역할 분리 #3](https://github.com/jeonghwiseong-design/RE-WIRE/issues/3) → [기록 #4](https://github.com/jeonghwiseong-design/RE-WIRE/issues/4) 또는 [RC 계산기 #6](https://github.com/jeonghwiseong-design/RE-WIRE/issues/6) |
| **공동 검수** · 사진 한 장으로 처음부터 확인하기 | [첫 배포 점검 #21](https://github.com/jeonghwiseong-design/RE-WIRE/issues/21) → [검수 시나리오 9개](docs/functional-spec.md#85-인수-시나리오와-자체-검증) |

[58개 작업과 선행 관계](docs/issue-index.md#개발-순서와-선행-작업)　·　[기능명세서](docs/functional-spec.md)　·　[103개 기획 결정](docs/planning-review.md)　·　[전체 이슈](https://github.com/jeonghwiseong-design/RE-WIRE/issues)

<details>
<summary><b>검증 결과와 실행 방법</b></summary>

저장소 최상위 폴더에서 Python 3.10 이상과 ngspice 공유 라이브러리로 실행합니다.

```sh
python3 docs/check_rc.py
```

- **회로**　위쪽 저항을 1·2·3 kΩ으로 바꾼 세 회로의 과도응답과 차단점 이득·위상을 대조했습니다.
- **진단**　같은 응답에 확률 가정을 다르게 적용한 9개 조합 중 하나에서 판단이 달라졌습니다. 이때는 추가 근거를 묻도록 설계했습니다.
- **계산만 확인할 때**　`--math-only`를 붙이면 회로 검산을 건너뜁니다.

[검증 코드](docs/check_rc.py) · [수치와 한계](docs/functional-spec.md#개발-전에-확인한-범위)

</details>

<details>
<summary><b>수업 범위와 참고 교재</b></summary>

Hayt 외 *Engineering Circuit Analysis* 9판 1~15장 중 12·13장을 제외한 13개 장, 91개 절을 기준으로 개념을 연결합니다. 첫 시뮬레이션은 분압형 RC 회로부터 검증합니다.

회로이론을 먼저 듣고 다음 학기 신호와 시스템에서 변환의 의미를 배운 경험을 반영했습니다. s 영역과 주파수 응답이 낯선 학생은 필요할 때만 Ulaby·Yagle의 *Signals & Systems: Theory and Applications* 2판을 참고한 보충 설명을 펼칠 수 있습니다.

</details>

<details>
<summary><b>개발 구조와 사용 기술 보기</b></summary>

![Circuit MRI 초기 구조도](docs/architecture.png)

초기 그림의 질문 횟수는 위 진단 흐름과 최신 기능명세서를 따릅니다.

| 맡은 일 | 도구 |
|---|---|
| 학생 화면 | Streamlit |
| 사진 인식과 설명 | Claude API |
| 원인 추적과 질문 선택 | Python · NetworkX |
| 회로 검산 | ngspice · Python |
| 학습 기록 | SQLite |

</details>

<details>
<summary><b>4주 개발 일정과 제출 기한</b></summary>

| 기간 | 할 일 (순서대로) | 끝났을 때 |
|---|---|---|
| **준비** 12/29~1/3 | ① 신청 제출 ② Claude API 키 발급 ③ 팀원 GitHub 초대 ④ 자체 검수용 문항과 기준표 확정 | **12/31까지 신청 완료** |
| **1주차** 1/4~10 | ① 웹 화면 뼈대와 첫 배포 ② 사진 인식과 확인 화면 ③ ngspice 검산 ④ 13개 장 지식 그래프와 등급표(①~③과 나란히) | 문제 사진을 올리면 회로를 읽고 검산 |
| **2주차** 1/11~17 | ① 베이즈 진단 ② 반례 실험 ③ 설명과 변형 문제 ④ 틀리면 다시 진단하는 순환 | 13개 장의 대표 문항별 전체 경로 점검 |
| **3주차** 1/18~24 | ① 개념 지도와 학습 기록 화면 ② 장별 정확도 점검 ③ 두 팀원 교차 검증 ④ 회귀 테스트 | 테스트 결과와 고칠 목록 |
| **4주차** 1/25~31 | ① 1/27까지 오류 수정 ② 1/28~29 영상(5분 이내)과 발표자료(20쪽 이내) ③ 1/30 최종 점검 | **1/30 제출**, 31일은 예비일 |

제출 후에도 심사가 끝나는 2월 5일까지 웹사이트 링크가 작동해야 합니다.

</details>

---

API 키, 신청 서류, 학생 개인정보는 저장소에 올리지 않습니다.
