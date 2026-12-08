# Chân chống đơn giản – 3 chi tiết, 2 con ốc, xoay 360° (màn di động 15–16", VESA)

Tấm VESA chữ X; đế tròn mang 2 tai bắt vào tâm tấm bằng 1 ốc M6 → **xoay 360°** (ma sát, lực giữ cố định);
chân dẹt kẹp giữa 2 tai bằng 1 ốc M6 tai hồng → **xiết = giữ góc, nới = gập chân**, nghiêng vô cấp.

![Chi tiết](preview_detail.png)

## Chi tiết in (`stl/`, không cần support) — tổng ~64 g nhựa

| File | Mô tả | Nhựa* | Gợi ý in |
|---|---|---|---|
| `1_vesa_plate.stl` | Tấm X 113 mm, moay-ơ Ø48 dày 10 có hốc lục giác giữ đai ốc nyloc M6 (mở về phía sau, mặt áp màn kín); lỗ VESA 75 và 100 | ~25 g | PETG, 4 tường, infill 30 %; mặt áp màn úp xuống bàn in |
| `2_ear_bracket.stl` | Đế xoay Ø48 dày 8 + 2 tai dày 6; lỗ chìm Ø13 sâu 6 cho đầu ốc + 2 long đền | ~16 g | PETG, 5 tường, infill 40 %; đế úp xuống bàn in |
| `3_leg.stl` | Chân 197 mm (185 từ trục tới bàn), 20×10, đầu tròn R12, đuôi bo R5 | ~24 g | PETG, 4 tường, infill 30 %; in nằm nghiêng |

\* ước tính: 3 tường 0.4 mm + infill 25 %.

## Ốc vít

- **Xoay**: 1× **M6×12 đầu tròn** lục giác chìm (button head, ISO 7380) + 1 **đai ốc nyloc M6** (DIN 985) + 1 long đền phẳng M6 + 1 **long đền sóng M6** (DIN 137 B).
- **Nghiêng**: 1× M6×45 + ốc tai hồng M6 + long đền phẳng + long đền vênh.
- 4× M4×10 vào màn · miếng cao su/silicone dán đầu chân và mép dưới màn.

## Lắp

1. Nhấn đai ốc nyloc M6 vào hốc lục giác ở lưng tấm VESA (phần nhựa xanh của nyloc quay ra ngoài).
2. Đặt đế xoay lên, xỏ M6×12 qua long đền sóng → long đền phẳng → đế → vào nyloc.
3. **Xiết vừa phải** bằng lục giác 4 mm, mỗi lần 1/8 vòng, sau mỗi lần thử xoay đế bằng tay:
   dừng khi xoay **nặng tay đều, buông ra không tự xoay** (mục tiêu ~1.5 N·m, tương đương lực ~8 N ở mép màn).
   Quá nặng thì nới 1/8 vòng. Nyloc giữ nguyên vị trí đã chỉnh.
4. Bắt tấm vào màn bằng 4 ốc M4.
5. Lắp chân giữa 2 tai, xỏ M6×45 (đầu ốc vào hốc lục giác ở tai trái), vặn tai hồng.

Vì sao không tự lỏng / tự chặt khi xoay: đai ốc kẹt trong hốc lục giác nên không quay; khi xoay đế, chỗ trượt là
mặt rộng giữa đế và moay-ơ (ma sát lớn), còn dưới đầu ốc là long đền thép trơn (lực kéo chỉ ~0.19 N·m, nhỏ hơn
lực khoá của nyloc) → ốc đứng yên, lực kẹp giữ nguyên. Long đền sóng bù phần nhựa lún theo thời gian.

Đầu ốc xoay nằm dưới đầu chân: muốn chỉnh lại độ nặng khi xoay thì tháo chân (rút M6×45) trước.

## Dùng

- **Nghiêng**: nới tai hồng, gập chân, xiết tay. Ngang 9° → 33° · Dọc 9° → 34°. Nên dùng 15–30°.
- **Xoay**: xoay màn quanh tâm VESA, góc bất kỳ. Kiểu chân chống thì mép màn tựa bàn nên thực tế dùng ngang hoặc dọc.

## Kiểm tra bằng script (màn 15.6", 1.0 kg, quét mỗi 5°)

- Va chạm: 0 ở mọi góc dùng được.
- Ốc xoay M6×12: xuyên hết nyloc, đầu ốc dừng cách lớp nhựa che phía màn 1.1 mm; đầu ốc chìm trong đế, đầu chân cách 1.6 mm.
- Khớp xoay: giữ 1.5 N·m cần lực kẹp ~300 N (xiết ~0.36 N·m); lực kéo lên đầu ốc khi xoay 0.19 N·m.
- Ma sát nghiêng: tai hồng xiết tay ~1 N·m → kẹp ~830 N → giữ ~4.2 N·m (2 mặt, μ 0.3); cần tối đa 0.52 N·m → dư 8 lần.
- Cụm bản lề nhô sau lưng màn 44 mm.
- Lực ngang ở mép trên làm bắt đầu lật:

| | Kéo về phía mình | Đẩy ra sau | Đẩy ngang |
|---|---|---|---|
| Ngang 9° → 33° | 0.7 → 3.2 N | 8.4 → 10.4 N | 5.9 → 6.2 N |
| Dọc 9° → 34° | 0.7 → 3.4 N | 2.9 → 5.4 N | 2.1 → 2.3 N |

Long đền vênh giữ lực kẹp khi nhựa lún dần; nếu chân tự trôi sau vài tuần, xiết lại tai hồng.

## Chỉnh tham số

Đầu `simple.py`: `LEG_L`, `AXIS_Z` (0 = trục ngay tâm VESA), `HEAD_R`, `EAR_T`, `HUB_T`, `DISC_T`, `CB_D`,
`ROT_HOLD_NM` (độ nặng khi xoay), `ARM_T`, `MON_KG`, kích thước màn.

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b --python simple.py
```
