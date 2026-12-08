# Chân chống không đế – nghiêng răng 5°, xoay vô cấp (màn di động 15–16", VESA)

Mép dưới màn đặt xuống bàn; một chân bắt vào ngàm VESA chống phía sau, đầu chân bo tròn R5 chạm bàn
(không thanh ngang: màn + đầu chân thành chân ba điểm).

- **Nghiêng**: khớp răng Hirth 72 răng → bước 5°, khoá chắc, không trôi.
- **Xoay**: trục M8 ma sát → góc bất kỳ.

## Chi tiết in (`stl/`, không cần support) — 5 chi tiết, tổng ~79 g nhựa (bản đầu ~186 g)

| File | Mô tả | Nhựa* | Gợi ý in |
|---|---|---|---|
| `1_vesa_plate.stl` | Tấm VESA hình chữ X 113 mm, moay-ơ Ø44 dày 9 (tay 5), lỗ 75 và 100 | ~23 g | PETG, 3 tường, infill 25 % |
| `2_hinge_plate.stl` | Đĩa bản lề Ø44×6 + má răng dày 7; trục nghiêng dưới tâm VESA 45 mm | ~18 g | PETG, 4 tường, infill 40 % |
| `3_leg.stl` | Chân 170 mm (150 từ trục tới bàn), 20×10, đầu khoét rỗng, đuôi bo R5 | ~29 g | PETG, 4 tường, infill 30 %; in nằm nghiêng (bàn ≥ 220 hoặc đặt chéo) |
| `4_knob_M8_rotate.stl` | Núm xoay Ø27 | ~5 g | PETG |
| `5_knob_M6_tilt.stl` | Núm nghiêng Ø30 | ~5 g | PETG |

\* ước tính: 3 tường 0.4 mm + infill 25 %. Slicer sẽ cho con số chính xác.

Răng: cao 0.8 mm trên vành r 12–19.5 mm. In với đầu 0.4, lớp 0.12–0.16 mm, mặt răng hướng lên.

## Ốc vít

M8×20 + đai ốc + long đền vênh · M6×35 + đai ốc + long đền · 4× M4×10 vào màn ·
miếng cao su/silicone dán ở đầu chân và mép dưới màn (chống trượt).
Long đền vênh ở trục M8 giữ lực ma sát khi nhựa lún dần.

## Chỉnh

- **Nghiêng**: nới núm M6 ~1 vòng (đủ để răng nhảy), gập chân, xiết. Mỗi nấc 5° ở chân.
  Màn ngang: 8.5° → 31° (chân 75–105°) · Màn dọc: 9° → 34° (chân 40–85°).
  Cụm bản lề nhô sau lưng màn 47 mm. Trục nghiêng ở dưới tâm nên chân chỉ cần 150 mm.
- **Xoay**: nới núm M8, xoay màn, xiết.
  Kiểu chân chống thì mép màn tựa trên bàn, nên thực tế dùng **ngang hoặc dọc**.

## Kiểm tra bằng script (màn 15.6", 1.0 kg, quét mỗi nấc 5°)

- Răng ăn khớp: chồng lấn 0 ở mọi nấc; lệch 2° thì chồng lấn ~80 mm³ (phép kiểm bắt được lỗi).
- Va chạm: 0 ở mọi nấc (script tự loại nấc nào bị chặn).
- Khớp nghiêng cần giữ tối đa ~0.5 N·m; răng khoá cơ học nên không phụ thuộc lực xiết.
- Lực ngang ở mép trên làm bắt đầu lật (màn 1 kg là trọng lượng chính):

| | Kéo về phía mình | Đẩy ra sau | Đẩy ngang |
|---|---|---|---|
| Ngang 8.5° → 31° | 0.6 → 2.9 N | 7.2 → 7.5 N | 5.2 → 5.5 N |
| Dọc 9° → 34° | 0.7 → 3.4 N | 2.8 → 3.8 N | 1.9 → 2.0 N |

Bỏ thanh ngang Ø16×100 chỉ giảm lực đẩy ngang ~12 % (ngang) / ~20 % (dọc): chỗ tựa chính là mép dưới màn.
Cần vững hơn khi đặt dọc: `FOOT_BAR = True` trong script sẽ xuất lại thanh ngang (+12 g, +1 ốc M4).
Màn nghiêng < 12° thì lực kéo về phía mình < 1 N (dễ đổ về trước khi chạm màn); nên dùng 15–30°.

## Chỉnh tham số

Đầu `kickstand.py`: `TILT_LOCK` (`"teeth"` / `"friction"`), `TILT_TEETH` (72 → 5°, 36 → 10°),
`FREE_ROTATE`, `FOOT_BAR`, `LEG_L`, `HUB_T`/`ARM_T` (độ dày tấm VESA), `MON_KG`, kích thước màn.

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b --python kickstand.py
```
