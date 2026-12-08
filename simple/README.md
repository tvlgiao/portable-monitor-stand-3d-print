# Chân chống đơn giản – 2 chi tiết, 1 con ốc (màn di động 15–16", VESA)

Tấm VESA chữ X có 2 tai ngay tâm phía sau; chân dẹt kẹp giữa 2 tai; một ốc M6 xuyên qua tai + chân.
**Xiết ốc = chân giữ góc (ma sát), nới ốc = gập chân.** Góc vô cấp, không răng, không núm.

![Chi tiết](preview_detail.png)

## Chi tiết in (`stl/`, không cần support) — tổng ~51 g nhựa

| File | Mô tả | Nhựa* | Gợi ý in |
|---|---|---|---|
| `1_vesa_plate_ears.stl` | Tấm X 113 mm, moay-ơ Ø48 dày 6, 2 tai dày 6 ngay tâm; lỗ VESA 75 và 100 | ~27 g | PETG, 4 tường, infill 30 %; mặt áp màn úp xuống bàn in |
| `2_leg.stl` | Chân 197 mm (185 từ trục tới bàn), 20×10, đầu tròn R12, đuôi bo R5 | ~24 g | PETG, 4 tường, infill 30 %; in nằm nghiêng |

\* ước tính: 3 tường 0.4 mm + infill 25 %.

## Ốc vít

- 1× **M6×45** + **ốc tai hồng (wing nut) M6** + long đền phẳng + **long đền vênh**. Đầu ốc lục giác nằm trong hốc ở tai trái nên không xoay theo.
- 4× M4×10 vào màn.
- Miếng cao su/silicone dán đầu chân và mép dưới màn.

## Dùng

- **Nghiêng**: nới tai hồng, gập chân, xiết tay. Ngang 9.7° → 35° · Dọc 9.9° → 33°. Nên dùng 15–30°.
- **Ngang ↔ dọc**: tháo 4 ốc M4, xoay tấm 90°, bắt lại (tấm X đối xứng). Đổi vậy để không cần trục xoay riêng.

## Kiểm tra bằng script (màn 15.6", 1.0 kg, quét mỗi 5°)

- Va chạm: 0 ở mọi góc dùng được.
- Ma sát: tai hồng xiết tay ~1 N·m → kẹp ~830 N → giữ ~4.2 N·m (2 mặt, μ 0.3); cần tối đa 0.50 N·m → dư 8 lần.
- Cụm bản lề nhô sau lưng màn 32 mm.
- Lực ngang ở mép trên làm bắt đầu lật:

| | Kéo về phía mình | Đẩy ra sau | Đẩy ngang |
|---|---|---|---|
| Ngang 9.7° → 35° | 0.7 → 3.3 N | 7.8 → 9.7 N | 5.6 → 6.0 N |
| Dọc 9.9° → 33° | 0.8 → 3.2 N | 2.4 → 4.6 N | 1.9 → 2.2 N |

Long đền vênh giữ lực kẹp khi nhựa lún dần; nếu chân tự trôi sau vài tuần, xiết lại tai hồng.

## Chỉnh tham số

Đầu `simple.py`: `LEG_L`, `AXIS_Z` (0 = trục ngay tâm VESA; âm = dưới tâm, chân ngắn hơn), `HEAD_R`, `EAR_T`, `BODY_T`, `ARM_T`, `MON_KG`, kích thước màn.

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b --python simple.py
```
