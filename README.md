# RIFTLINGS

리프트링스

**A world beyond the rift.**

잊힌 기억과 물건, 꿈, 감정이 만들어 낸 세계의 틈에서 태어난 몬스터를 발견하고 수집하며 성장시키는 오리지널 판타지 RPG 프로젝트.

## 핵심 게임 루프
카드팩 개봉 → 도감 수집 → 강화·성장 → 몬스터 대전 → 보상·탐험

초기 기획: 카드팩 5장, 무료 게임 재화, +1~+10 강화, 3대3 턴제 대전, 2D 횡스크롤 맵에 배치할 캐릭터. 세부 수치와 구현은 아직 확정 전이다.

## 세계관
| 지역 | 목표 종수 |
|---|---:|
| 이슬의 정원 (Garden of Dew) | 18 |
| 잔향 도시 (Echo City) | 18 |
| 책의 심해 (Sunken Archive) | 18 |
| 유리 사막 (Glass Desert) | 18 |
| 하늘 뒤편 (Beyond the Sky) | 18 |
| 최초의 수호자 (First Guardians) | 10 |
| 합계 | 100 |

## 공식 IP
2026-12-14: RIFTLINGS 명칭 및 이슬의 정원 001–018 개별 캐릭터 확정. 최초 18종은 재생성 없이 보존한다. 합본, 초기 유아틱 시안 및 배경 포함 카드 일러스트는 제외한다.

- [아트 디렉션](docs/art-direction.md)
- [몬스터 데이터](assets/garden-of-dew/manifest.json)

원본 PNG 18장은 모두 [개별 캐릭터 폴더](assets/garden-of-dew/characters/)에 등록했다. 승인된 v1.0 아카이브와 Git blob SHA를 대조하여 바이트 일치 확인을 완료했다. 원본 비율, 알파 채널, 그림자를 그대로 보존했다. 합본 및 배경 일러스트는 제외했다. 게임 코드는 아직 개발 전이다.

## 원본 복구
보관된 v1.0 ZIP이 있다면 아래 명령으로 원본을 복구할 수 있다. 스크립트는 전체 SHA-256 검증 후 복사한다.

```sh
python3 tools/import_garden_of_dew.py /path/to/RIFTLINGS_Garden_of_Dew_001-018_v1.0.zip
```

## 다음 단계
019번부터 잔향 도시의 몬스터 기획 및 제작을 진행한다. 기존 18종은 사용자 승인 없이 재생성하지 않는다.
