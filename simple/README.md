# Chân chống đơn giản – 3 chi tiết, 2 con ốc, xoay 360° (màn di động 15–16", VESA)

Tấm VESA chữ X; đế tròn mang 2 tai bắt vào tâm tấm bằng 1 ốc M8 → **xoay 360°** (ma sát);
chân dẹt kẹp giữa 2 tai bằng 1 ốc M6 tai hồng → **xiết = giữ góc, nới = gập chân**, nghiêng vô cấp.

![Chi tiết](preview_detail.png)

## Chi tiết in (`stl/`, không cần support) — tổng ~62 g nhựa

| File | Mô tả | Nhựa* | Gợi ý in |
|---|---|---|---|
| `1_vesa_plate.stl` | Tấm X 113 mm, moay-ơ Ø48 dày 9 có hốc đai ốc M8 ở mặt áp màn; lỗ VESA 75 và 100 | ~24 g | PETG, 4 tường, infill 30 %; mặt áp màn úp xuống bàn in |
| `2_ear_bracket.stl` | Đế xoay Ø48 dày 7 + 2 tai dày 6; lỗ chìm cho đầu ốc M8 | ~15 g | PETG, 5 tường, infill 40 %; đế úp xuống bàn in |
| `3_leg.stl` | Chân 197 mm (185 từ trục tới bàn), 20×10, đầu tròn R12, đuôi bo R5 | ~24 g | PETG, 4 tường, infill 30 %; in nằm nghiêng |

\* ước tính: 3 tường 0.4 mm + infill 25 %.

## Ốc vít

- **Xoay**: 1× M8×10 đầu tròn lục giác chìm (button head, ISO 7380) + 1 đai ốc M8 + long đền vênh mỏng hoặc long đền sóng.
- **Nghiêng**: 1× M6×45 + ốc tai hồng M6 + long đền phẳng + long đền vênh.
- 4× M4×10 vào màn · miếng cao su/silicone dán đầu chân và mép dưới màn.

## Lắp

1. Nhét đai ốc M8 vào hốc lục giác ở mặt trước tấm VESA (mặt áp màn).
2. Đặt đế xoay lên lưng tấm, bắt M8×10 từ phía sau vào đai ốc. Xiết bằng lục giác 5 mm tới mức **tay xoay được màn nhưng màn không tự xoay**.
3. Bắt tấm vào màn bằng 4 ốc M4; màn che hốc nên đai ốc không rơi.
4. Lắp chân giữa 2 tai, xỏ M6 (đầu ốc vào hốc lục giác ở tai trái), vặn tai hồng.

Đầu ốc M8 nằm dưới đầu chân: muốn chỉnh lại độ nặng khi xoay thì tháo chân (rút M6) trước.

## Dùng

- **Nghiêng**: nới tai hồng, gập chân, xiết tay. Ngang 9° → 34° · Dọc 9° → 35°. Nên dùng 15–30°.
- **Xoay**: xoay màn quanh tâm VESA, góc bất kỳ. Kiểu chân chống thì mép màn tựa bàn nên thực tế dùng ngang hoặc dọc.

## Kiểm tra bằng script (màn 15.6", 1.0 kg, quét mỗi 5°)

- Va chạm: 0 ở mọi góc dùng được.
- Ốc M8×10: 11.4 mm từ đáy lỗ chìm tới mặt màn → đầu ốc dừng cách màn 1.4 mm, ăn 5.4 mm ren trong đai ốc.
- Ma sát nghiêng: tai hồng xiết tay ~1 N·m → kẹp ~830 N → giữ ~4.2 N·m (2 mặt, μ 0.3); cần tối đa 0.52 N·m → dư 8 lần.
- Cụm bản lề nhô sau lưng màn 42 mm.
- Lực ngang ở mép trên làm bắt đầu lật:

| | Kéo về phía mình | Đẩy ra sau | Đẩy ngang |
|---|---|---|---|
| Ngang 9° → 34° | 0.7 → 3.2 N | 8.3 → 10.2 N | 5.8 → 6.2 N |
| Dọc 9° → 35° | 0.7 → 3.4 N | 2.8 → 5.3 N | 2.0 → 2.3 N |

Long đền vênh giữ lực kẹp khi nhựa lún dần; nếu chân tự trôi sau vài tuần, xiết lại tai hồng.

## Chỉnh tham số

Đầu `simple.py`: `LEG_L`, `AXIS_Z` (0 = trục ngay tâm VESA), `HEAD_R`, `EAR_T`, `HUB_T`, `DISC_T`, `NUT8_D`,
`BUTTON_H`, `ARM_T`, `MON_KG`, kích thước màn.

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b --python simple.py
```
