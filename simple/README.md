# Chân chống đơn giản – khớp cầu, không ốc, không keo (màn di động 15–16", VESA)

Tấm VESA chữ X có **moay-ơ vuông** giữ nửa trước của ổ cầu. **Nắp khoá xoay** (bayonet: 3 ngàm có dốc xoắn,
vặn 1/6 vòng) giữ nửa sau. Đầu chân là **viên bi Ø30** kẹp giữa hai nửa, nên một khớp lo cả **nghiêng vô cấp**
lẫn **xoay 360°**. Vặn nắp theo chiều kim đồng hồ (nhìn từ sau lưng màn) để kẹp chặt bi, nới ra để chỉnh chân.
Ngoài 4 ốc M4 bắt vào màn thì không cần ốc vít hay keo nào. Có **rãnh gập** để cất màn: chân nằm gần sát lưng màn,
hướng ra cạnh ngắn bên trái và không ló ra khỏi mép màn.

![Chi tiết](preview_detail.png)
![Các chi tiết tách rời](preview_parts.png)
![Chân gập để cất](preview_folded.png)

## Chi tiết in (`stl/`) – tổng ~64 g nhựa

| File | Mô tả | Nhựa* | Gợi ý in |
|---|---|---|---|
| `1_vesa_plate.stl` | Tấm X 113 mm, moay-ơ vuông 56×56 có ổ cầu nửa trước (cách mặt màn 2 mm) và trụ Ø40 mang 3 ngàm dốc, rãnh gập rộng 11 mm hướng sang trái; lỗ VESA 75 và 100 | ~27 g | PETG, 4 tường, infill 30 %; mặt áp màn úp xuống bàn in, không cần support (mặt dưới ngàm chìa ra 3 mm) |
| `2_cap.stl` | Nắp Ø56 dày 15, 2 tai vặn (trên/dưới), ổ cầu nửa sau, lỗ côn cho cổ chân, rãnh gập rộng 18 mm, 3 ngàm trong | ~14 g | PETG, 5 tường, infill 40 %; **mặt có ngàm úp xuống bàn in**, không cần support |
| `3_leg.stl` | Chân 163 mm (150 từ tâm bi tới bàn, tính cả đế): bi Ø30, cổ Ø10, thân 20×10, 22 mm cuối đặc | ~21 g | PETG, 4 tường, infill 30 %; in nằm nghiêng, **support chỉ dưới viên bi** |
| `4_foot_boot_TPU.stl` | Đế cao su xỏ vào đầu chân, thành 1.6 mm, bóp chặt 0.15 mm mỗi bên (không keo) | ~2 g | **TPU 95A**, 100 % infill; miệng úp xuống bàn in |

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
- Chân lệch tối đa 48° so với pháp tuyến tấm, theo bất kỳ hướng nào, nên dùng được cả màn ngang lẫn dọc.
- Màn ngang nghiêng được 10° → 33°. Nên dùng trong khoảng 15–30°.
- Chân 150 mm chủ yếu dành cho màn ngang: màn dọc chỉ đứng được ở 31–34°. Cần dùng màn dọc thường xuyên thì đặt `LEG_L = 170` (dọc 23–34°, ngang 9–34°).

## Gập chân để cất

1. Nới nắp cho tới khi **rãnh trên nắp thẳng hàng với rãnh trên moay-ơ** (phía bên trái khi nhìn từ sau lưng màn).
   Rãnh nắp rộng hơn rãnh moay-ơ nên lệch ±8° vẫn gập được.
2. Xoay chân cho mặt rộng 20 mm áp về phía màn, rồi hạ chân vào rãnh, sang trái.
3. Chân nằm nghiêng 85° so với pháp tuyến tấm, tức gần sát lưng màn. Đầu chân cách tâm 149 mm, trong khi mép trái
   cách tâm 180 mm, nên không ló ra mép nào. Cả cụm chỉ dày 36 mm sau lưng màn.
4. Khi dựng lại: nhấc chân ra khỏi rãnh, đặt góc, rồi vặn chặt nắp. Lúc nắp chặt thì rãnh nắp lệch khỏi rãnh moay-ơ.

Ở phía có rãnh, bi vẫn không tuột ra được: mép lỗ chỉ hở ra ở một khe rộng 18 mm, còn bi Ø30 lớn hơn cả khe lẫn
lỗ Ø27.9.

## Kiểm tra bằng script (màn 15.6", 1.0 kg, quét mỗi 5°)

- Va chạm: 0 ở mọi góc dùng được. Lúc lắp, ngàm nắp đi lọt qua khe (0 mm³ chồng lấn).
- Bi lọt sâu qua mép lỗ nắp 1.05 mm mỗi bên, nên không tuột ra được khi nắp đã khoá.
- Chống trượt: màn tựa trên bàn ở 2 điểm (mép dưới màn và đầu chân). Khi khớp đã khoá thì cả cụm là một khối cứng,
  nên chỉ đứng yên thôi thì không cần ma sát ở bàn. Đầu chân chỉ trượt ra khi khớp bị xoay. Chân ngắn làm
  cánh tay đòn lên khớp nhỏ đi, nên dư lực giữ tăng từ 2.6 lên 3.6 lần. Đế TPU giữ đầu chân không trượt khi chạm, gõ hay đẩy vào màn.
- Lực giữ: vặn nắp ~2 N·m (đẩy bằng ngón cái vào tai vặn) cho lực ép ~150 N lên bi, giữ được ~1.35 N·m.
  Mức cần tối đa là 0.38 N·m, nên dư 3.6 lần (μ 0.3, mỗi ổ cầu tì vào bi ở cánh tay đòn 15 mm).
- Cụm khớp nhô sau lưng màn 25 mm (bản cũ 44 mm); gập chân thì 36 mm.
- Gập: chân và đế không chạm tấm, nắp không chạm chân trong khoảng ±8° quanh vị trí nắp vừa chạm bi.
- Lực ngang ở mép trên làm bắt đầu lật:

| | Kéo về phía mình | Đẩy ra sau | Đẩy ngang |
|---|---|---|---|
| Ngang 10° → 33° | 0.8 → 3.2 N | 5.7 → 7.3 N | 4.7 → 5.2 N |
| Dọc 31° → 34° | 3.0 → 3.3 N | 1.7 → 2.4 N | 1.3 → 1.5 N |

Nếu sau một thời gian chân tự trôi (nhựa lún), chỉ cần vặn nắp thêm một chút. Nếu nắp đã vặn hết dốc mà vẫn lỏng,
giảm `SOCK_CLR` (ổ ôm bi chặt hơn) rồi in lại nắp.

## Chỉnh tham số

Đầu `simple.py`: `BALL_R`, `SOCK_CLR` (khe hở ổ cầu), `MAX_OFF` (góc lệch chân tối đa), `RAMP` / `NOMINAL`
(dốc ngàm và vị trí chạm bi), `HUB_W`, `CAP_R`, `NECK_D`, `FOLD_OFF` / `CAP_NOTCH_W` (rãnh gập), `LEG_L` (chiều dài chân), `BOOT_FIT` (độ bóp của đế TPU), `MON_KG`, kích thước màn.

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b --python simple.py
```

Script in ra các phép kiểm tra: lắp nắp (chồng lấn khi ấn vào / khi chạm bi / khi hết dốc), độ giữ bi, va chạm,
góc nghiêng, lực lật và lực giữ khớp ở từng góc chân.
