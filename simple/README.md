# Chân chống đơn giản – khớp cầu, 3 chi tiết, không ốc, không keo (màn di động 15–16", VESA)

Tấm VESA chữ X có **moay-ơ vuông** giữ nửa trước của ổ cầu. **Nắp khoá xoay** (bayonet: 3 ngàm có dốc xoắn,
vặn 1/6 vòng) giữ nửa sau. Đầu chân là **viên bi Ø30** kẹp giữa hai nửa, nên một khớp lo cả **nghiêng vô cấp**
lẫn **xoay 360°**. Vặn nắp theo chiều kim đồng hồ (nhìn từ sau lưng màn) để kẹp chặt bi, nới ra để chỉnh chân.
Ngoài 4 ốc M4 bắt vào màn thì không cần ốc vít hay keo nào.

![Chi tiết](preview_detail.png)
![Các chi tiết tách rời](preview_parts.png)

## Chi tiết in (`stl/`) – tổng ~63 g nhựa

| File | Mô tả | Nhựa* | Gợi ý in |
|---|---|---|---|
| `1_vesa_plate.stl` | Tấm X 113 mm, moay-ơ vuông 56×56 có ổ cầu nửa trước (cách mặt màn 2 mm) và trụ Ø40 mang 3 ngàm dốc; lỗ VESA 75 và 100 | ~27 g | PETG, 4 tường, infill 30 %; mặt áp màn úp xuống bàn in, không cần support (mặt dưới ngàm chìa ra 3 mm) |
| `2_cap.stl` | Nắp Ø54 dày 15, 2 tai vặn, ổ cầu nửa sau, lỗ côn cho cổ chân, 3 ngàm trong | ~13 g | PETG, 5 tường, infill 40 %; **mặt có ngàm úp xuống bàn in**, không cần support |
| `3_leg.stl` | Chân 200 mm (185 từ tâm bi tới bàn): bi Ø30, cổ Ø10, thân 20×10 | ~23 g | PETG, 4 tường, infill 30 %; in nằm nghiêng, **support chỉ dưới viên bi** |

\* ước tính: 3 tường 0.4 mm + infill 25 %.

Ngoài ra cần 4× M4×10 bắt tấm vào màn, và miếng cao su/silicone dán ở đầu chân và mép dưới màn.

## Lắp

1. Bắt tấm VESA vào màn bằng 4 ốc M4.
2. Luồn nắp vào chân từ phía đuôi chân (mặt có ngàm hướng về phía bi), kéo lên tới cổ.
3. Đặt bi vào ổ cầu trên moay-ơ.
4. Ấn nắp vào sao cho 3 ngàm của nắp lọt vào 3 khe giữa các ngàm của moay-ơ, rồi **vặn theo chiều kim đồng hồ**
   (nhìn từ sau lưng màn). Vặn khoảng 40° thì nắp chạm bi; vặn thêm tới 20° nữa thì càng chặt
   (dốc ngàm còn 0.8 mm để bù sai số in).

Dốc ngàm nghiêng 6°, nhỏ hơn góc ma sát của PETG (~17°), nên nắp tự hãm: lực nén từ bi không làm nắp tự nới ra.

## Dùng

- **Chỉnh góc / xoay màn**: nới nắp chừng 10–20°, đưa chân hoặc xoay màn tới vị trí muốn rồi vặn chặt lại.
- Chân lệch tối đa 48° so với pháp tuyến tấm, theo bất kỳ hướng nào, nên dùng được cả màn ngang lẫn dọc.
- Màn ngang nghiêng được 10° → 32°, màn dọc 18° → 34°. Nên dùng trong khoảng 15–30°.

## Kiểm tra bằng script (màn 15.6", 1.0 kg, quét mỗi 5°)

- Va chạm: 0 ở mọi góc dùng được. Lúc lắp, ngàm nắp đi lọt qua khe (0 mm³ chồng lấn).
- Bi lọt sâu qua mép lỗ nắp 1.05 mm mỗi bên, nên không tuột ra được khi nắp đã khoá.
- Lực giữ: vặn nắp ~2 N·m (đẩy bằng ngón cái vào tai vặn) cho lực ép ~150 N lên bi, giữ được ~1.35 N·m.
  Mức cần tối đa là 0.52 N·m, nên dư 2.6 lần (μ 0.3, mỗi ổ cầu tì vào bi ở cánh tay đòn 15 mm).
- Cụm khớp nhô sau lưng màn 25 mm (bản cũ 44 mm).
- Lực ngang ở mép trên làm bắt đầu lật:

| | Kéo về phía mình | Đẩy ra sau | Đẩy ngang |
|---|---|---|---|
| Ngang 10° → 32° | 0.8 → 3.0 N | 7.8 → 9.4 N | 5.6 → 6.0 N |
| Dọc 18° → 34° | 1.6 → 3.3 N | 3.0 → 4.6 N | 1.9 → 2.2 N |

Nếu sau một thời gian chân tự trôi (nhựa lún), chỉ cần vặn nắp thêm một chút. Nếu nắp đã vặn hết dốc mà vẫn lỏng,
giảm `SOCK_CLR` (ổ ôm bi chặt hơn) rồi in lại nắp.

## Chỉnh tham số

Đầu `simple.py`: `BALL_R`, `SOCK_CLR` (khe hở ổ cầu), `MAX_OFF` (góc lệch chân tối đa), `RAMP` / `NOMINAL`
(dốc ngàm và vị trí chạm bi), `HUB_W`, `CAP_R`, `NECK_D`, `LEG_L`, `MON_KG`, kích thước màn.

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b --python simple.py
```

Script in ra các phép kiểm tra: lắp nắp (chồng lấn khi ấn vào / khi chạm bi / khi hết dốc), độ giữ bi, va chạm,
góc nghiêng, lực lật và lực giữ khớp ở từng góc chân.
