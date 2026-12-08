# Chân chống gọn – 2 chi tiết in, không núm, không trục

Tấm VESA 75 có 4 hốc cắm nghiêng sau lưng + 1 chân phẳng hình chữ A.
Rút chân ra, cắm vào hốc khác là đổi góc / đổi ngang-dọc. Tháo chân ra thì để phẳng, dễ mang theo.

## Chi tiết in (`stl/`)

| File | Kích thước | Gợi ý in (PETG/PLA) |
|---|---|---|
| `1_vesa_plate_sockets.stl` | 95×97×26 mm | mặt trước (mặt áp màn) xuống bàn in, 4 tường, infill 40 %, không support |
| `2_leg.stl` | 140×180×6 mm | in phẳng, 4 tường, infill 40 % |

Vật tư: 4 ốc M4 (theo độ sâu lỗ VESA của màn, thường 6–8 mm) · dải cao su/nỉ dán ở mép chân và mép dưới màn.
Chỉ hỗ trợ VESA 75×75 (hầu hết màn di động). Lần đầu: thử cắm chân, nếu chặt quá chà nhẹ lưỡi chân bằng giấy nhám.

## 4 hốc cắm

| Hốc | Màn | Góc nghiêng màn |
|---|---|---|
| L15 | Ngang | 15° |
| L25 | Ngang | 25° |
| P15 | Dọc | 15° |
| P25 | Dọc | 25° |

Đổi ngang ↔ dọc: xoay cả màn 90° (tấm VESA vẫn bắt nguyên trên màn), cắm chân vào hốc P.
Chiều xoay: cạnh phải của màn (nhìn từ sau, khi màn ngang) thành cạnh trên.
Sai số góc thực tế ±1° (do mép chân dày 6 mm).

## Kiểm tra bằng script (màn 15.6", 1.0 kg)

- 4 hốc: chân không chạm màn, không chạm tấm, các hốc đều còn vách ≥ 1.5 mm.
- Lực ngang ở mép trên làm bắt đầu lật:

| | Kéo về phía mình | Đẩy ra sau | Đẩy ngang |
|---|---|---|---|
| Ngang 15° / 25° | 1.3 / 2.3 N | 5.5 / 7.6 N | 6.0 / 6.8 N |
| Dọc 15° / 25° | 1.3 / 2.3 N | 3.3 / 3.4 N | 2.9 / 2.9 N |

Đứng vững khi để yên và khi chạm cảm ứng. Giống mọi chân chống không đế: kéo mép trên về phía mình là dễ lật nhất — góc 25° vững hơn 15°.

## Chỉnh tham số

Sửa đầu `compact.py` (`SOCKETS` = vị trí + góc mục tiêu, `LEG_L`, `FOOT_W`, kích thước màn) rồi chạy:

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b --python compact.py
```

Script tự giải góc hốc theo góc nghiêng mong muốn, kiểm tra vách hốc, va chạm và lực lật.
