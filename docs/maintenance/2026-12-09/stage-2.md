# 2026-12-09 점검 2

기준 커밋 `a4171003406c414f7a6817d1e24fc36e4f14429f`

검증 대상 · API 응답 전에 지도가 로드되면 마커가 표시되지 않는 오류

오류 수정 0건. 지정한 회귀 조건과 전체 검사를 통과했습니다.

GitHub에서 열린 이슈의 오류 관련 제목·라벨과 main 푸시의 최근 완료 CI 최대 100건을 조회했습니다. 이 범위의 미해결 신호는 0건입니다.

- `python3 -m pytest -q tests/test_portfolio_boundary.py` · 종료 0 · 0.4초 · 1 passed
- `python3 -m pytest -q tests/test_portfolio_flow.py` · 종료 0 · 0.7초 · 1 passed
- `python3 -m pytest -q` · 종료 0 · 0.8초 · 5 passed

## 독립 경계 조건

```python
from fastapi.testclient import TestClient
from src.api import app

def test_user_selects_signal_window():
    client = TestClient(app)
    points = client.get("/stress/trend?hours=999").json()["points"]
    assert len(points) == 72
    assert len(set(p["ts"] for p in points)) == len(points)
    assert sorted(p["ts"] for p in points) == [p["ts"] for p in points]
```
