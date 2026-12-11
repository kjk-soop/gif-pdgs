# gif-pdgs

## 팩킹 결과물 읽는 법

### 색상 방식
| 방식 | 용량 | 화질 | 설명 |
|---|---|---|---|
| **ic** (indexed color) | ⬇️ 작음 | ⬇️ 낮음 | 팔레트 색상으로 줄인 방식. 같은 크기에서 tc의 약 1/3 용량 |
| **tc** (true color) | ⬆️ 큼 | ⬆️ 높음 | 양자화 전 원본 색상을 그대로 쓰는 방식 |

### 파일 종류
| 파일 | 용도 |
|---|---|
| `128_ic.webp` | 이모지용 |
| `240_ic.png` | 디스코드 스티커용 (APNG). 512 KB를 넘으면 프레임을 버리는 대신 8 px씩(240, 232, …) 줄이며, 파일명의 크기는 실제 크기 |
| `320_ic.webp` | 원본 사이즈 ic |
| `320_tc.webp` | 원본 사이즈 tc |

### 파일명
```
{이름}_{프레임 범위}_{프레임 수}_{재생속도}_{이미지 크기}_{색상 방식}.webp
예) apologize_007-097_54_0.087_320_ic.webp
```
| 항목 | 예 | 뜻 |
|---|---|---|
| 이름 | `apologize` | 포즈 이름 |
| 프레임 범위 | `007-097` | 원본 클립에서 잘라 쓴 프레임 번호 구간 |
| 프레임 수 | `54` | 파일에 실제로 들어간 프레임 수 (ic와 tc는 서로 다를 수 있음) |
| 재생속도 | `0.087` | 프레임 하나가 보이는 시간(초). 0.087 = 87ms |
| 이미지 크기 | `320` | px |
| 색상 방식 | `ic` / `tc` | 위 표 참고 |

폴더의 `_config.json`은 그 포즈를 팩킹할 때 확정된 설정값입니다.

## 320 미리보기 (ic / tc)

클릭하면 해당 팩킹 폴더로 이동합니다.

## discord/pdgs

| pose | ic | tc |
|---|---|---|
| [mask_reveal](discord/pdgs/pack/mask_reveal) | <a href="discord/pdgs/pack/mask_reveal"><img src="discord/pdgs/pack/mask_reveal/mask_reveal_001-121_50_0.077_320_ic.webp" width="160" alt="mask_reveal mask_reveal_001-121_50_0.077_320_ic.webp"></a> | <a href="discord/pdgs/pack/mask_reveal"><img src="discord/pdgs/pack/mask_reveal/mask_reveal_001-121_60_0.104_320_tc.webp" width="160" alt="mask_reveal mask_reveal_001-121_60_0.104_320_tc.webp"></a> |

## discord/pdgs_dummy

| pose | ic | tc |
|---|---|---|
| [arms_crossed_disgust](discord/pdgs_dummy/pack/arms_crossed_disgust) | <a href="discord/pdgs_dummy/pack/arms_crossed_disgust"><img src="discord/pdgs_dummy/pack/arms_crossed_disgust/arms_crossed_disgust_084-114_31_0.052_320_ic.webp" width="160" alt="arms_crossed_disgust arms_crossed_disgust_084-114_31_0.052_320_ic.webp"></a> | <a href="discord/pdgs_dummy/pack/arms_crossed_disgust"><img src="discord/pdgs_dummy/pack/arms_crossed_disgust/arms_crossed_disgust_084-114_31_0.052_320_tc.webp" width="160" alt="arms_crossed_disgust arms_crossed_disgust_084-114_31_0.052_320_tc.webp"></a> |
| [bottle_drink](discord/pdgs_dummy/pack/bottle_drink) | <a href="discord/pdgs_dummy/pack/bottle_drink"><img src="discord/pdgs_dummy/pack/bottle_drink/bottle_drink_003-097_77_0.064_320_ic.webp" width="160" alt="bottle_drink bottle_drink_003-097_77_0.064_320_ic.webp"></a> | <a href="discord/pdgs_dummy/pack/bottle_drink"><img src="discord/pdgs_dummy/pack/bottle_drink/bottle_drink_003-097_95_0.052_320_tc.webp" width="160" alt="bottle_drink bottle_drink_003-097_95_0.052_320_tc.webp"></a> |
| [helltaker_dance](discord/pdgs_dummy/pack/helltaker_dance) | <a href="discord/pdgs_dummy/pack/helltaker_dance"><img src="discord/pdgs_dummy/pack/helltaker_dance/helltaker_dance_049-092_12_0.067_320_ic.webp" width="160" alt="helltaker_dance helltaker_dance_049-092_12_0.067_320_ic.webp"></a> | <a href="discord/pdgs_dummy/pack/helltaker_dance"><img src="discord/pdgs_dummy/pack/helltaker_dance/helltaker_dance_049-092_44_0.018_320_tc.webp" width="160" alt="helltaker_dance helltaker_dance_049-092_44_0.018_320_tc.webp"></a> |
| [pajama_goodnight](discord/pdgs_dummy/pack/pajama_goodnight) | <a href="discord/pdgs_dummy/pack/pajama_goodnight"><img src="discord/pdgs_dummy/pack/pajama_goodnight/pajama_goodnight_003-097_73_0.067_320_ic.webp" width="160" alt="pajama_goodnight pajama_goodnight_003-097_73_0.067_320_ic.webp"></a> | <a href="discord/pdgs_dummy/pack/pajama_goodnight"><img src="discord/pdgs_dummy/pack/pajama_goodnight/pajama_goodnight_003-097_95_0.052_320_tc.webp" width="160" alt="pajama_goodnight pajama_goodnight_003-097_95_0.052_320_tc.webp"></a> |
| [point_laugh](discord/pdgs_dummy/pack/point_laugh) | <a href="discord/pdgs_dummy/pack/point_laugh"><img src="discord/pdgs_dummy/pack/point_laugh/point_laugh_050-097_48_0.052_320_ic.webp" width="160" alt="point_laugh point_laugh_050-097_48_0.052_320_ic.webp"></a> | <a href="discord/pdgs_dummy/pack/point_laugh"><img src="discord/pdgs_dummy/pack/point_laugh/point_laugh_050-097_48_0.052_320_tc.webp" width="160" alt="point_laugh point_laugh_050-097_48_0.052_320_tc.webp"></a> |
| [popcorn_sunglasses](discord/pdgs_dummy/pack/popcorn_sunglasses) | <a href="discord/pdgs_dummy/pack/popcorn_sunglasses"><img src="discord/pdgs_dummy/pack/popcorn_sunglasses/popcorn_sunglasses_021-079_59_0.052_320_ic.webp" width="160" alt="popcorn_sunglasses popcorn_sunglasses_021-079_59_0.052_320_ic.webp"></a> | <a href="discord/pdgs_dummy/pack/popcorn_sunglasses"><img src="discord/pdgs_dummy/pack/popcorn_sunglasses/popcorn_sunglasses_021-079_59_0.052_320_tc.webp" width="160" alt="popcorn_sunglasses popcorn_sunglasses_021-079_59_0.052_320_tc.webp"></a> |
| [red_top_ribbon](discord/pdgs_dummy/pack/red_top_ribbon) | <a href="discord/pdgs_dummy/pack/red_top_ribbon"><img src="discord/pdgs_dummy/pack/red_top_ribbon/red_top_ribbon_003-046_44_0.064_320_ic.webp" width="160" alt="red_top_ribbon red_top_ribbon_003-046_44_0.064_320_ic.webp"></a> | <a href="discord/pdgs_dummy/pack/red_top_ribbon"><img src="discord/pdgs_dummy/pack/red_top_ribbon/red_top_ribbon_003-046_44_0.064_320_tc.webp" width="160" alt="red_top_ribbon red_top_ribbon_003-046_44_0.064_320_tc.webp"></a> |
| [sad_fins_droop](discord/pdgs_dummy/pack/sad_fins_droop) | <a href="discord/pdgs_dummy/pack/sad_fins_droop"><img src="discord/pdgs_dummy/pack/sad_fins_droop/sad_fins_droop_015-097_60_0.038_320_ic.webp" width="160" alt="sad_fins_droop sad_fins_droop_015-097_60_0.038_320_ic.webp"></a> | <a href="discord/pdgs_dummy/pack/sad_fins_droop"><img src="discord/pdgs_dummy/pack/sad_fins_droop/sad_fins_droop_015-097_60_0.048_320_tc.webp" width="160" alt="sad_fins_droop sad_fins_droop_015-097_60_0.048_320_tc.webp"></a> |
| [touhou_reimu_combined](discord/pdgs_dummy/pack/touhou_reimu_combined) | <a href="discord/pdgs_dummy/pack/touhou_reimu_combined"><img src="discord/pdgs_dummy/pack/touhou_reimu_combined/touhou_reimu_combined_015-193_179_0.024_320_ic.webp" width="160" alt="touhou_reimu_combined touhou_reimu_combined_015-193_179_0.024_320_ic.webp"></a> | <a href="discord/pdgs_dummy/pack/touhou_reimu_combined"><img src="discord/pdgs_dummy/pack/touhou_reimu_combined/touhou_reimu_combined_001-193_193_0.026_320_tc.webp" width="160" alt="touhou_reimu_combined touhou_reimu_combined_001-193_193_0.026_320_tc.webp"></a> |

## hd_size/pdgs

| pose | ic | tc |
|---|---|---|
| [op01_wide_room](hd_size/pdgs/pack/op01_wide_room) | - | - |
| [op02_closeup_focus](hd_size/pdgs/pack/op02_closeup_focus) | - | - |
| [op03_lowangle_hero](hd_size/pdgs/pack/op03_lowangle_hero) | - | - |
| [op04_arcade_shooter](hd_size/pdgs/pack/op04_arcade_shooter) | - | - |
| [op06_motorcycle_ride](hd_size/pdgs/pack/op06_motorcycle_ride) | - | - |
