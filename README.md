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

원본 PNG는 승인된 v1.0 아카이브를 기준으로 관리한다. 현재 저장소에는 명세 및 체크섬이 등록되어 있으며, PNG 원본 18장은 별도 아카이브에서 가져와야 한다. 게임 코드는 아직 개발 전이다.

## 원본 이미지 가져오기
승인된 ZIP을 내려받은 후 저장소 루트에서 실행한다.

```sh
python3 tools/import_garden_of_dew.py /path/to/RIFTLINGS_Garden_of_Dew_001-018_v1.0.zip
git add assets/garden-of-dew/characters
git commit -m "Add approved Garden of Dew original sprites"
git push
```

스크립트는 18장 모두의 SHA-256을 확인한 다음 원본 파일을 그대로 복사한다.
