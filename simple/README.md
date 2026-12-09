# Chân chống đơn giản – khớp cầu, không ốc, không keo (màn di động 15–16", VESA)

Tấm VESA chữ X có **moay-ơ vuông** giữ nửa trước của ổ cầu. Nửa sau là một **vòng lót ổ cầu** rời, xẻ một rãnh
(hình chữ C), mặt ngoài vát côn 45°. **Nắp khoá xoay** (bayonet: 3 ngàm có dốc xoắn, vặn 1/6 vòng) có trần côn
45° ép vòng lót xuống và bóp vào bi như đầu kẹp mũi khoan. Đầu chân là **viên bi Ø30** kẹp giữa hai nửa, nên một khớp lo cả **nghiêng vô cấp**
lẫn **xoay 360°**. Vặn nắp theo chiều kim đồng hồ (nhìn từ sau lưng màn) để kẹp chặt bi, nới ra để chỉnh chân.
Ngoài 4 ốc M4 bắt vào màn thì không cần ốc vít hay keo nào. Có **rãnh gập** hướng ra cạnh ngắn: chân 170 mm gập
gần sát lưng màn mà không ló ra mép. Khi dựng màn dọc, rãnh này hướng xuống bàn và cho chân xuống được các góc thấp.

![Chi tiết](preview_detail.png)
![Các chi tiết tách rời](preview_parts.png)
![Chân gập để cất](preview_folded.png)

## Chi tiết in (`stl/`) – tổng ~81 g nhựa, không chi tiết nào cần support

| File | Mô tả | Nhựa* | Gợi ý in |
|---|---|---|---|
| `1_vesa_plate.stl` | Tấm X 113 mm, moay-ơ vuông 56×56 có ổ cầu nửa trước (cách mặt màn 2 mm) và trụ Ø40 mang 3 ngàm dốc, rãnh rộng 11 mm hướng ra cạnh ngắn, chốt nhỏ giữ vòng lót; lỗ VESA 75 và 100 | ~25 g | PETG, 4 tường, infill 30 %; mặt áp màn úp xuống bàn in. Mặt dưới ngàm là mặt côn 45° |
| `2_cap.stl` | Nắp Ø62 dày 17 (thành 7.6 mm), 2 tai vặn (trên/dưới), 3 ngàm trong có mặt côn 45°, trần côn 45° ép vòng lót, lỗ côn cho cổ chân, rãnh rộng 24 mm | ~18 g | PETG, **infill 100 %**; **mặt có ngàm úp xuống bàn in** |
| `3_socket_ring.stl` | Vòng lót ổ cầu (nửa sau): đáy phẳng ở ngang xích đạo bi, mặt ngoài côn 45°, xẻ rãnh 12 mm cho chân gập, khe khoá vào chốt trên moay-ơ | ~2 g | PETG, infill 100 %; **mặt phẳng úp xuống bàn in** (khe khoá là cầu 5 mm) |
| `4_leg.stl` | Chân 182 mm (170 từ tâm bi tới bàn, tính cả đế): bi Ø30 vát phẳng một bên (cách tâm 10 mm, bằng cạnh thân), cổ Ø10 phẳng một bên, thân 20×10 khoét lỗ hình thoi, 22 mm cuối đặc | ~26 g | PETG, 4 tường, infill 30 %; **in nằm nghiêng, mặt vát của bi và cạnh thân úp xuống bàn in** (mặt phẳng của cổ là cầu ~14 mm) |
| `5_foot_boot_TPU.stl` | Đế chữ T: ống xỏ vào đầu chân (thành 1.6 mm, bóp chặt 0.15 mm mỗi bên, không keo) + thanh ngang Ø16 dài 70 mm, mặt dưới có gờ 45° kiểu giọt nước | ~10 g | **TPU 95A**, 100 % infill; gờ của thanh ngang úp xuống bàn in, miệng ống hướng lên |

Các file STL đã được xoay đúng tư thế in, đặt sát mặt bàn (z = 0) và nằm giữa bàn (tâm x/y = 0): chỉ cần mở trong slicer là in, không cần xoay hay bật support.
Script kiểm tra từng file ở tư thế in: không còn mặt nào chìa quá 45° (cả mặt dưới ngàm, trần nắp, mặt ngoài vòng lót
đều là mặt côn 45°), chỉ còn vài cầu ngắn có hai đầu tựa: cổ chân ~14 mm, khe khoá của vòng lót 5 mm, và một gờ 0.3 mm ở đỉnh lòng nắp.

\* ước tính: 3 tường 0.4 mm + infill 25 %.

Ngoài ra cần 4× M4×10 bắt tấm vào màn. Nên dán thêm một dải cao su mỏng ở mép dưới màn.

## Lắp

1. Bắt tấm VESA vào màn bằng 4 ốc M4. Ấn đế TPU vào đầu chân cho tới khi hết.
2. Luồn nắp vào chân từ phía đuôi chân (mặt có ngàm hướng về phía bi), kéo lên tới cổ. Luồn tiếp vòng lót
   (mặt phẳng hướng về phía bi).
3. Đặt bi vào ổ cầu trên moay-ơ. Đặt vòng lót lên bi sao cho khe khoá ở đáy vòng lót cắm vào chốt trên moay-ơ;
   khi đó rãnh của vòng lót tự nằm đúng chỗ rãnh gập.
4. Ấn nắp vào sao cho 3 ngàm của nắp lọt vào 3 khe giữa các ngàm của moay-ơ, rồi **vặn theo chiều kim đồng hồ**
   (nhìn từ sau lưng màn). Vặn khoảng 40° thì trần nắp chạm vòng lót; vặn thêm tới 20° nữa thì càng chặt
   (dốc ngàm còn 0.8 mm để bù sai số in).

Dốc ngàm nghiêng 6°, nhỏ hơn góc ma sát của PETG (~17°), nên nắp tự hãm: lực nén từ bi không làm nắp tự nới ra.
Vòng lót bị chốt giữ nên không xoay theo nắp.

## Dùng

- **Chỉnh góc / xoay màn**: nới nắp chừng 10–20°, đưa chân hoặc xoay màn tới vị trí muốn rồi vặn chặt lại.
- **Màn ngang**: nghiêng được 8.5° → 33°, chân nằm trong vùng côn 48° quanh pháp tuyến tấm. Nên dùng 15–30°.
- **Màn dọc**: xoay màn sao cho **rãnh trên moay-ơ hướng xuống bàn**. Chân đi vào rãnh và lệch được tới 75°,
  nên màn nghiêng được 14.5° → 34°. Ở các góc thấp (chân trong rãnh, dưới ~23°) nắp chỉ vặn chặt được tới khi
  cổ chân chạm mép rãnh nắp (khoảng 16° sau điểm chạm), vì vậy vặn vừa tay là được.
- Màn dọc ở góc thấp dễ lật hơn nhiều (xem bảng dưới): nên dùng màn dọc từ khoảng 20° trở lên.

## Gập chân để cất

1. Nới nắp cho tới khi **rãnh trên nắp thẳng hàng với rãnh trên moay-ơ** (hướng ra cạnh ngắn của màn).
   Rãnh nắp rộng hơn nên chỉ cần canh trong khoảng −16° → +4° quanh điểm nắp vừa chạm vòng lót.
2. Xoay chân cho mặt rộng 20 mm áp về phía màn, rồi gập chân theo rãnh.
3. Chân nằm nghiêng 85°, gần sát lưng màn. Đầu chân cách tâm 170.6 mm, trong khi mép cạnh ngắn cách tâm 180 mm,
   nên không ló ra ngoài. Cả cụm dày 39 mm sau lưng màn; thanh ngang của đế nằm dọc theo cạnh ngắn.
4. Khi dựng lại: kéo chân ra tới góc muốn rồi vặn chặt nắp.

## Kiểm tra bằng script (màn 15.6", 1.0 kg, quét mỗi 5°)

- Va chạm: 0 ở mọi góc dùng được. Lúc lắp, ngàm nắp đi lọt qua khe (0 mm³ chồng lấn).
- Bi lọt sâu qua mép lỗ vòng lót 1.05 mm mỗi bên, nên không tuột ra được khi nắp đã khoá. Bi kéo ra thì đẩy
  vòng lót vào trần côn của nắp, côn lại bóp vòng lót vào bi, nên vòng chữ C không bung ra được.
- Mặt vát của bi (để in không support) cách tâm 10 mm: thử đẩy bi ra theo mọi hướng (bản trước, ổ sau có rãnh
  24 mm), bi vẫn bị chặn; vòng lót bây giờ chỉ xẻ 12 mm nên còn chặn tốt hơn. Vát sâu hơn (cách tâm 5 mm) thì bi
  lọt qua rãnh, nên không dùng.
  Mặt vát nằm ở đầu trục nghiêng của khớp, chỗ ma sát gần như không góp lực giữ, nên lực giữ góc không đổi.
- Chống trượt: màn tựa trên bàn ở 2 điểm (mép dưới màn và đầu chân). Khi khớp đã khoá thì cả cụm là một khối cứng,
  nên chỉ đứng yên thôi thì không cần ma sát ở bàn. Đầu chân chỉ trượt ra khi khớp bị xoay. Đế TPU giữ đầu chân
  không trượt khi chạm, gõ hay đẩy vào màn.
- Lực giữ: vặn nắp ~2 N·m (đẩy bằng ngón cái vào tai vặn) cho lực ép ~100 N lên bi, giữ được ~0.9 N·m.
  Mức cần tối đa là 0.48 N·m, nên dư 1.9 lần (μ 0.3, mỗi ổ cầu tì vào bi ở cánh tay đòn 15 mm). Thấp hơn bản trước
  (2.9 lần) vì ngàm và trần nắp giờ là mặt côn 45°, ma sát ở đó ăn bớt lực vặn. Con số này chưa tính lực bóp ngang
  của vòng lót chữ C vào bi, nên thực tế giữ chặt hơn.
- Lắp nắp: ngàm đi lọt qua khe khi ấn vào, chạm vừa khít khi vặn tới điểm chạm, và hết dốc vẫn không chạm moay-ơ
  (0 mm³ chồng lấn ở cả 3 vị trí).
- Cụm khớp nhô sau lưng màn 25 mm; gập chân thì 39 mm.
- Gập: chân và đế không chạm tấm hay vòng lót; nắp không chạm chân trong khoảng −16° → +4° quanh điểm chạm.
- Độ bền nắp: lực ép trên mặt côn 45° đẩy thành nắp bung ra ngang bằng đúng lực ép. Thành nắp dày 7.6 mm, phần
  đáy nắp dưới rãnh 24 mm vẫn là vòng liền; in nắp 100 % infill.
- Đế chữ T rộng 70 mm: lực đẩy ngang làm lật tăng ~40 % khi màn dọc góc thấp, ~7 % khi màn ngang. Tăng ít vì
  trọng tâm nằm sát mặt màn nên đáy màn quyết định gần hết; đế rộng chủ yếu giúp đầu chân bám bàn chắc hơn.
- Lực ngang ở mép trên làm bắt đầu lật:

| | Kéo về phía mình | Đẩy ra sau | Đẩy ngang |
|---|---|---|---|
| Ngang 8.5° → 33° | 0.7 → 3.3 N | 6.9 → 8.6 N | 5.6 → 6.1 N |
| Dọc 14.5° → 34° | 1.2 → 3.5 N | 0.6 → 3.8 N | 1.0 → 2.3 N |

Nếu sau một thời gian chân tự trôi (nhựa lún), chỉ cần vặn nắp thêm một chút. Nếu nắp đã vặn hết dốc mà vẫn lỏng,
giảm `SOCK_CLR` (ổ ôm bi chặt hơn) rồi in lại vòng lót.

## Chỉnh tham số

Đầu `simple.py`: `BALL_R`, `SOCK_CLR` (khe hở ổ cầu), `MAX_OFF` (góc lệch chân tối đa), `RAMP` / `NOMINAL`
(dốc ngàm và vị trí chạm), `RING_R` (vòng lót), `HUB_W`, `CAP_R`, `NECK_D`, `FOLD_OFF` / `CAP_NOTCH_W` / `SLOT_MID` (rãnh gập), `LEG_L` (chiều dài chân), `BOOT_FIT` (độ bóp của đế TPU), `MON_KG`, kích thước màn.

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b --python simple.py
```

Script in ra các phép kiểm tra: mặt chìa và cầu của từng file ở tư thế in, lắp nắp (chồng lấn khi ấn vào / khi chạm / khi hết dốc), độ giữ bi, va chạm,
góc nghiêng, lực lật và lực giữ khớp ở từng góc chân.
