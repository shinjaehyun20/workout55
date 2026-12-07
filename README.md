# Workout 55 — 55분 전신 스트렝스 오프라인 PWA 트래커

[![Tests](https://img.shields.io/badge/pytest-3%20passed-16a34a)](tests/)
[![Offline Ready](https://img.shields.io/badge/Offline-Zero%20CDN-0f766e)](index.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-0f172a)](LICENSE)

지하 헬스장 등 네트워크가 끊긴 환경에서도 100% 오프라인으로 즉시 동작하는 **5×5 기반 55분 전신 웨이트 루틴(DAY A / DAY B) 세트 타이머 및 점진적 과부하 트래커**입니다.

![Workout 55 App Preview](assets/app-preview.png)

## 핵심 기능

- **완전 무의존성 오프라인 구동 (Zero External CDN)**: 외부 폰트·스크립트 요청이 0건인 단일 `index.html` + `manifest.webmanifest` 구조로 모바일 홈 화면에 즉시 추가해 사용할 수 있습니다.
- **워밍업 램프업 & 점진적 과부하 자동 계산**: 주운동(스쿼트·벤치프레스·바벨로우·오버헤드프레스·데드리프트) 목표 중량 기반 워밍업 세트 자동 계산, 휴식 타이머, 전 세트 성공 시 차기 증량(`+2.5kg`) 및 실패 시 디로딩을 자동 반영합니다.
- **로컬 JSON 백업 · 복원**: 서버 가입 없이 기기 `localStorage` 데이터를 한 번의 탭으로 JSON 파일로 내보내거나 복원할 수 있습니다.

## 빠른 시작

```bash
# 정적 파일 서버로 실행하거나 index.html을 브라우저에서 직접 엽니다.
python3 -m http.server 8080
# http://127.0.0.1:8080 접속
```

## 무결성 테스트

```bash
pytest
```

## 라이선스

[MIT License](LICENSE)
