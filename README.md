# Circuit MRI

**어려운 회로 문제에서 처음 막힌 개념을 찾아, 새 회로에서도 스스로 풀 수 있는지 확인하는 AI 학습 도우미입니다.**

한양대학교 융합전자공학부 · 전기회로이론 · RE-WIRE  
2026학년도 동계 HY-Agentic AI Challenge · Track 1

[학생의 풀이 따라가기](docs/student-flow.md) · [교재 검증 결과](docs/hayt-checks.md) · [개발 작업](docs/issue-index.md)

## 같은 오답인데 왜 다른 질문을 할까요?

두 학생이 라플라스 변환 문제에서 똑같이 초기 전류 항을 빠뜨렸습니다. 한 줄 위를 보면 이유가 다릅니다.

| 학생이 쓴 풀이 | 먼저 확인할 개념 | 첫 질문 예시 |
|---|---|---|
| A는 처음부터 전류를 0 A로 계산했습니다. | 직류 정상상태 | “인덕터 양단의 전압이 0이면 전류도 0일까요?” |
| B는 1 A로 맞게 구했지만 다음 식에서 빠뜨렸습니다. | 라플라스 변환 | “앞에서 구한 1 A를 어느 식에 반영했나요?” |

A의 초기값을 그대로 넣으면 다음 식은 맞습니다. **앞에서 생긴 실수를 뒤에서 또 틀렸다고 세지 않습니다.** [교재 14.17번 풀이 비교](docs/hayt-checks.md#같은-오답에서-다른-질문이-나오는-사례)

## 사진 한 장에서 복습까지

| 단계 | 앱에서 하는 일 |
|---|---|
| [1. 읽기](docs/student-flow.md#1-읽기) | 문제와 필기를 함께 올립니다. 풀이가 비어 있으면 구할 값부터 확인합니다. |
| [2. 찾기](docs/student-flow.md#2-찾기) | 풀이와 확신도를 바탕으로 원인을 구별할 질문을 하나씩 묻습니다. 근거가 부족하면 판단을 보류합니다. |
| [3. 고치기](docs/student-flow.md#3-고치기) | 회로를 바꿔 결과를 예측하고 파형과 비교합니다. 새 문제에서 답과 이유를 힌트 없이 설명합니다. |
| [4. 기억하기](docs/student-flow.md#4-기억하기) | 다른 단원에서도 같은 판단을 반복했다면 두 풀이를 연결해 먼저 복습할 개념을 보여 줍니다. |

**현재 검증 범위**　회로를 직접 입력해 Hayt 9판 본문 8문항은 교재 답과, 장말 2문항은 별도 계산 및 ngspice와 대조했습니다. 사진 인식부터 진단까지 앱 전체의 정확도는 아직 측정하지 않았습니다.

## 팀원은 여기서 시작하세요

[필수 개발 작업 32건](docs/issue-index.md) · [기능별 완료 기준](docs/functional-spec.md) · [기획 결정과 일정](docs/planning-review.md)

<details>
<summary><b>회로 해석기와 검증 코드 실행하기</b></summary>

저장소 최상위 폴더에서 Python 3.10 이상과 ngspice 공유 라이브러리로 실행합니다.

```sh
python3 -m pip install sympy
python3 docs/check_hayt.py
python3 docs/check_advanced.py
python3 docs/check_rc.py
```

- **회로**　위쪽 저항을 1·2·3 kΩ으로 바꾼 세 회로의 과도응답과 차단점 이득·위상을 대조했습니다.
- **진단**　같은 응답에 확률 가정을 다르게 적용한 9개 조합 중 하나에서 판단이 달라졌습니다. 이때는 추가 근거를 묻도록 설계했습니다.
- **계산만 확인할 때**　`--math-only`를 붙이면 ngspice 대조만 건너뜁니다.

[회로 해석기](docs/circuit_solver.py) · [종속전원 RLC 검증](docs/advanced.md) · [RC 검증 코드](docs/check_rc.py) · [수치와 한계](docs/functional-spec.md#개발-전에-확인한-범위)

</details>

<details>
<summary><b>수업 범위와 참고 교재</b></summary>

Hayt 외 *Engineering Circuit Analysis* 9판 1~15장 중 12·13장을 제외한 13개 장, 91개 절을 기준으로 개념을 연결합니다. 교재 전 범위의 문제 해결 성능은 아직 검증 전입니다.

회로이론을 먼저 듣고 다음 학기 신호와 시스템에서 변환의 의미를 배운 경험을 반영했습니다. s 영역과 주파수 응답이 낯선 학생은 필요할 때만 Ulaby·Yagle의 *Signals & Systems: Theory and Applications* 2판을 참고한 보충 설명을 펼칠 수 있습니다.

</details>

API 키, 신청 서류, 학생 개인정보는 저장소에 올리지 않습니다.
