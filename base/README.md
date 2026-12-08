# Chân đế màn hình di động 15–16" – VESA, xoay ngang/dọc, chỉnh nghiêng

## Chi tiết in (`stl/`, đã xoay sẵn hướng in, không cần support)

| File | Mô tả | Gợi ý in (PETG) |
|---|---|---|
| `1_base.stl` | Đế 216×210×16 mm, hốc cắm trụ nghiêng 5°, 2 hốc chứa vật nặng, 4 hốc chân cao su Ø10 | 4 tường, infill 25 % |
| `2a_lid_front.stl`, `2b_lid_rear.stl` | Nắp 2 hốc vật nặng (lắp chìm, dán keo) | 100 % |
| `3_upright.stl` | Trụ 30×16 mm, đầu tròn có vành răng, in nằm nghiêng | 5 tường, infill 40 % |
| `4_tilt_bracket.stl` | Giá nghiêng: má có vành răng + tấm trước giữ trục xoay | 5 tường, infill 50 % |
| `5_vesa_plate.stl` | Tấm VESA 118×118×10, lỗ 75×75 và 100×100, 4 lỗ khoá 0/90/180/270° | 4 tường, infill 30 % |
| `6_knob_M8_rotate.stl` | Núm xoay ngang/dọc (đai ốc M8) | 3 tường |
| `7_knob_M6_tilt.stl` | Núm khoá nghiêng (đai ốc M6) | 3 tường |

Bàn in tối thiểu 220×220 (đế 216×210).

## Ốc vít, vật tư

- 2× M5×50 + 2 đai ốc M5: trụ vào đế
- 1× M6×45 + đai ốc M6: trục nghiêng (đầu ốc nằm trong hốc lục giác ở má giá)
- 1× M8×25 + đai ốc + long đền M8: trục xoay ngang/dọc
- 1× M3×10: chốt định vị xoay
- 4× M4 (dài theo lỗ VESA của màn, thường 6–8 mm)
- 4 chân cao su Ø10
- **Vật nặng ~0.6 kg**: bi thép / long đền thép / chì lá cho vào 2 hốc (bi thép đầy 2 hốc ≈ 0.7 kg; cát chỉ ≈ 0.25 kg), dán nắp lại.

## Chỉnh góc nghiêng

Vành răng 36 răng ở đầu trụ ăn khớp với vành răng ở má giá, mỗi nấc 10°.
Nới núm M6 → kéo giá ra ~2 mm → xoay → đẩy vào cho răng ăn khớp → xiết núm.
5 nấc màn hình: **−5°, +5°, +15°, +25°, +35°** so với phương thẳng đứng (trụ đã nghiêng sẵn 5°).
Răng khoá cứng, không dựa vào ma sát: mô-men cần giữ ở góc lớn nhất 0.52 N·m (~37 N trên răng).

## Xoay ngang ↔ dọc

Nới núm M8 ~1 vòng → kéo màn ra 4 mm khỏi chốt M3 → xoay 90° → xiết núm.

## Kiểm tra bằng script (màn 15.6", 1.0 kg, 360×225 mm)

- Va chạm: 0 ở mọi nấc nghiêng, cả màn dọc; mép dưới màn dọc cách mặt đế ≥ 4 mm (nấc −5°).
- Chống lật — lực đẩy ngang ở **mép trên** màn bắt đầu làm lật:

| | Không vật nặng | Có 0.6 kg |
|---|---|---|
| Trường hợp yếu nhất (màn dọc, kéo về phía người dùng) | 3.2 N | **4.4 N** |
| Màn ngang, đẩy ra sau | 6.1 N | 7.1 N |

Đứng yên ở mọi góc và cả 2 hướng; chạm màn cảm ứng bình thường (1–2 N) không lật.
Muốn chắc hơn nữa: dán băng keo 3M VHB dưới chân hoặc tăng vật nặng.

## Chỉnh tham số

Sửa khối `parameters` đầu `build_stand.py` (`LEAN`, `AXIS`, `TILT_STEPS`, `MON_KG`, `BALLAST_KG`, kích thước màn…), chạy:

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b --python build_stand.py
```

Script tự xuất lại STL, ảnh và in bảng va chạm + lực lật cho thông số mới.
