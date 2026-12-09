# Chân chống đơn giản – khớp cầu, không ốc, không keo (màn di động 15–16", VESA)

Tấm VESA chữ X có **moay-ơ vuông** giữ nửa trước của ổ cầu. **Nắp khoá xoay** (bayonet: 3 ngàm có dốc xoắn,
vặn 1/6 vòng) giữ nửa sau. Đầu chân là **viên bi Ø30** kẹp giữa hai nửa, nên một khớp lo cả **nghiêng vô cấp**
lẫn **xoay 360°**. Vặn nắp theo chiều kim đồng hồ (nhìn từ sau lưng màn) để kẹp chặt bi, nới ra để chỉnh chân.
Ngoài 4 ốc M4 bắt vào màn thì không cần ốc vít hay keo nào. Có **rãnh gập** hướng ra cạnh ngắn: chân 170 mm gập
gần sát lưng màn mà không ló ra mép. Khi dựng màn dọc, rãnh này hướng xuống bàn và cho chân xuống được các góc thấp.

![Chi tiết](preview_detail.png)
![Các chi tiết tách rời](preview_parts.png)
![Chân gập để cất](preview_folded.png)

## Chi tiết in (`stl/`) – tổng ~74 g nhựa, không chi tiết nào cần support

| File | Mô tả | Nhựa* | Gợi ý in |
|---|---|---|---|
| `1_vesa_plate.stl` | Tấm X 113 mm, moay-ơ vuông 56×56 có ổ cầu nửa trước (cách mặt màn 2 mm) và trụ Ø40 mang 3 ngàm dốc, rãnh rộng 11 mm hướng ra cạnh ngắn; lỗ VESA 75 và 100 | ~27 g | PETG, 4 tường, infill 30 %; mặt áp màn úp xuống bàn in, không cần support (mặt dưới ngàm chìa ra 3 mm) |
| `2_cap.stl` | Nắp Ø62 dày 15 (thành 7.6 mm), 2 tai vặn (trên/dưới), ổ cầu nửa sau, lỗ côn cho cổ chân, rãnh rộng 24 mm, 3 ngàm trong; trần trong vát 45° | ~17 g | PETG, **infill 100 %**; **mặt có ngàm úp xuống bàn in**, không cần support (chỉ còn một gờ chìa 2.6 mm) |
| `3_leg.stl` | Chân 182 mm (170 từ tâm bi tới bàn, tính cả đế): bi Ø30 vát phẳng một bên (cách tâm 10 mm, bằng cạnh thân), cổ Ø10, thân 20×10, 22 mm cuối đặc | ~22 g | PETG, 4 tường, infill 30 %; **in nằm nghiêng, mặt vát của bi và cạnh thân úp xuống bàn in, không cần support** (cổ chân in kiểu cầu nối ~14 mm) |
| `4_foot_boot_TPU.stl` | Đế chữ T: ống xỏ vào đầu chân (thành 1.6 mm, bóp chặt 0.15 mm mỗi bên, không keo) + thanh ngang Ø16 dài 70 mm | ~8 g | **TPU 95A**, 100 % infill; thanh ngang nằm trên bàn in (có mặt phẳng 0.5 mm ở đáy để bám bàn), miệng ống hướng lên |

Các file STL đã được xoay đúng tư thế in, đặt sát mặt bàn (z = 0) và nằm giữa bàn (tâm x/y = 0): chỉ cần mở trong slicer là in, không cần xoay hay bật support.

\* ước tính: 3 tường 0.4 mm + infill 25 %.

Ngoài ra cần 4× M4×10 bắt tấm vào màn. Nên dán thêm một dải cao su mỏng ở mép dưới màn.

## Lắp

1. Bắt tấm VESA vào màn bằng 4 ốc M4. Ấn đế TPU vào đầu chân cho tới khi hết.
2. Luồn nắp vào chân từ phía đuôi chân (mặt có ngàm hướng về phía bi), kéo lên tới cổ.
3. Đặt bi vào ổ cầu trên moay-ơ.
4. Ấn nắp vào sao cho 3 ngàm của nắp lọt vào 3 khe giữa các ngàm của moay-ơ, rồi **vặn theo chiều kim đồng hồ**
   (nhìn từ sau lưng màn). Vặn khoảng 40° thì nắp chạm bi; vặn thêm tới 20° nữa thì càng chặt
   (dốc ngàm còn 0.8 mm để bù sai số in).

Dốc ngàm nghiêng 6°, nhỏ hơn góc ma sát của PETG (~17°), nên nắp tự hãm: lực nén từ bi không làm nắp tự nới ra.

## Dùng

- **Chỉnh góc / xoay màn**: nới nắp chừng 10–20°, đưa chân hoặc xoay màn tới vị trí muốn rồi vặn chặt lại.
- **Màn ngang**: nghiêng được 8.5° → 33°, chân nằm trong vùng côn 48° quanh pháp tuyến tấm. Nên dùng 15–30°.
- **Màn dọc**: xoay màn sao cho **rãnh trên moay-ơ hướng xuống bàn**. Chân đi vào rãnh và lệch được tới 75°,
  nên màn nghiêng được 14.5° → 34°. Ở các góc thấp (chân trong rãnh, dưới ~23°) nắp chỉ vặn chặt được tới khi
  cổ chân chạm mép rãnh nắp (khoảng 12° sau điểm chạm bi), vì vậy vặn vừa tay là được.
- Màn dọc ở góc thấp dễ lật hơn nhiều (xem bảng dưới): nên dùng màn dọc từ khoảng 20° trở lên.

## Gập chân để cất

1. Nới nắp cho tới khi **rãnh trên nắp thẳng hàng với rãnh trên moay-ơ** (hướng ra cạnh ngắn của màn).
   Rãnh nắp rộng hơn nên chỉ cần canh trong khoảng −12° → +4° quanh điểm nắp chạm bi.
2. Xoay chân cho mặt rộng 20 mm áp về phía màn, rồi gập chân theo rãnh.
3. Chân nằm nghiêng 85°, gần sát lưng màn. Đầu chân cách tâm 169.4 mm, trong khi mép cạnh ngắn cách tâm 180 mm,
   nên không ló ra ngoài. Cả cụm dày 39 mm sau lưng màn; thanh ngang của đế nằm dọc theo cạnh ngắn.
4. Khi dựng lại: kéo chân ra tới góc muốn rồi vặn chặt nắp.

## Kiểm tra bằng script (màn 15.6", 1.0 kg, quét mỗi 5°)

- Va chạm: 0 ở mọi góc dùng được. Lúc lắp, ngàm nắp đi lọt qua khe (0 mm³ chồng lấn).
- Bi lọt sâu qua mép lỗ nắp 1.05 mm mỗi bên, nên không tuột ra được khi nắp đã khoá.
- Mặt vát của bi (để in không support) cách tâm 10 mm: thử đẩy bi ra theo mọi hướng, kể cả qua rãnh 24 mm,
  bi vẫn bị nắp chặn. Vát sâu hơn (cách tâm 5 mm, bằng mặt dày của thân) thì bi lọt qua rãnh, nên không dùng.
  Mặt vát nằm ở đầu trục nghiêng của khớp, chỗ ma sát gần như không góp lực giữ, nên lực giữ góc không đổi.
- Chống trượt: màn tựa trên bàn ở 2 điểm (mép dưới màn và đầu chân). Khi khớp đã khoá thì cả cụm là một khối cứng,
  nên chỉ đứng yên thôi thì không cần ma sát ở bàn. Đầu chân chỉ trượt ra khi khớp bị xoay. Chân ngắn làm
  cánh tay đòn lên khớp nhỏ đi, nên dư lực giữ là 2.9 lần (chân 185 mm cũ: 2.6 lần). Đế TPU giữ đầu chân không trượt khi chạm, gõ hay đẩy vào màn.
- Lực giữ: vặn nắp ~2 N·m (đẩy bằng ngón cái vào tai vặn) cho lực ép ~150 N lên bi, giữ được ~1.35 N·m.
  Mức cần tối đa là 0.47 N·m, nên dư 2.9 lần (μ 0.3, mỗi ổ cầu tì vào bi ở cánh tay đòn 15 mm).
- Cụm khớp nhô sau lưng màn 25 mm (bản cũ 44 mm); gập chân thì 39 mm.
- Gập: chân và đế không chạm tấm; nắp không chạm chân trong khoảng −12° → +4° quanh vị trí nắp vừa chạm bi.
- Độ bền nắp: bi tì vào nắp gần xích đạo nên lực ép 150 N thành lực bung ngang lớn gấp 3–4 lần. Thành nắp dày
  7.6 mm (trước 4.6 mm) để chỗ rãnh 24 mm không bị nứt; in nắp 100 % infill.
- Đế chữ T rộng 70 mm: lực đẩy ngang làm lật tăng ~40 % khi màn dọc góc thấp, ~7 % khi màn ngang. Tăng ít vì
  trọng tâm nằm sát mặt màn nên đáy màn quyết định gần hết; đế rộng chủ yếu giúp đầu chân bám bàn chắc hơn.
- Lực ngang ở mép trên làm bắt đầu lật:

| | Kéo về phía mình | Đẩy ra sau | Đẩy ngang |
|---|---|---|---|
| Ngang 8.5° → 33° | 0.7 → 3.3 N | 6.9 → 8.6 N | 5.6 → 6.1 N |
| Dọc 14.5° → 34° | 1.2 → 3.5 N | 0.6 → 3.8 N | 1.0 → 2.3 N |

Nếu sau một thời gian chân tự trôi (nhựa lún), chỉ cần vặn nắp thêm một chút. Nếu nắp đã vặn hết dốc mà vẫn lỏng,
giảm `SOCK_CLR` (ổ ôm bi chặt hơn) rồi in lại nắp.

## Chỉnh tham số

Đầu `simple.py`: `BALL_R`, `SOCK_CLR` (khe hở ổ cầu), `MAX_OFF` (góc lệch chân tối đa), `RAMP` / `NOMINAL`
(dốc ngàm và vị trí chạm bi), `HUB_W`, `CAP_R`, `NECK_D`, `FOLD_OFF` / `CAP_NOTCH_W` / `SLOT_MID` (rãnh gập), `LEG_L` (chiều dài chân), `BOOT_FIT` (độ bóp của đế TPU), `MON_KG`, kích thước màn.

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b --python simple.py
```

Script in ra các phép kiểm tra: lắp nắp (chồng lấn khi ấn vào / khi chạm bi / khi hết dốc), độ giữ bi, va chạm,
góc nghiêng, lực lật và lực giữ khớp ở từng góc chân.
