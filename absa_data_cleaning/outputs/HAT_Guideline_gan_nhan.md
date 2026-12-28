# HAT – Guideline gán nhãn khía cạnh (Gold dataset 1.000 dòng)

Nguồn: `HAT_Dinh_nghia_nut.xlsx` (taxonomy HAT, 2 cây: Điện tử – 39 nhãn lá, Thời trang – 29 nhãn lá).
Phiên bản guideline: **v1.1** (xem mục 11 – thay đổi sau pilot 100 dòng) · Mọi ví dụ có `[uid]` là câu thật trong file định nghĩa; ví dụ không có uid là ví dụ minh họa do guideline đặt ra.

---

## 1. Phạm vi và đơn vị gán nhãn

| Mục | Quy định |
|---|---|
| Đối tượng gán | Mỗi dòng = 1 đánh giá Shopee (cột “Nội dung chuẩn hoá”). |
| Loại nhãn | **Chỉ gán nút LÁ** (loại “Lá (gán nhãn)”). Nút `ROOT`, `OBJ_*`, `*_NHOM_*`, `ELEC`, `FASH` là khung, **không bao giờ gán**. |
| Số nhãn / dòng | **Multi-label**: một đánh giá gán nhiều nhãn, mỗi nhãn ứng với một *ý* riêng biệt. Một dòng có thể có 0 nhãn. |
| Cây áp dụng | Dòng thuộc ngành Điện tử (ipad, buds, watch, pin, phone) → dùng nhãn `ELEC_*` + nhãn chung. Dòng thuộc Thời trang (ao, quan, vay, non, vo) → dùng nhãn `FASH_*` + nhãn chung. **Không dùng `FASH_*` cho dòng Điện tử và ngược lại.** |
| Nhãn chung | `UNI_*`, `GENERAL_*` dùng được ở cả hai cây. |
| Cực tính | Mỗi nhãn đi kèm 1 cực tính `POS` / `NEG` / `NEU` / `MIX` (mục 8). Đơn vị gán: cặp `(aspect_id, polarity)`. |

### 1.1 Danh mục nhãn lá

**Dùng chung (16)** — theo 3 đối tượng được đánh giá:

| Đối tượng | Nhãn |
|---|---|
| Sản phẩm | `GENERAL_SANPHAM`, `UNI_GIA`, `UNI_DESUDUNG`, `UNI_PHUKIEN`, `UNI_DUNGMOTA`, `UNI_CHINHHANG`, `UNI_LOI`, `UNI_DOBEN` |
| Người bán | `GENERAL_NGUOIBAN`, `UNI_DONGGOI`, `UNI_DICHVU`, `UNI_QUATANG`, `UNI_BAOHANH` |
| Vận chuyển | `GENERAL_VANCHUYEN`, `UNI_GIAOHANG`, `UNI_SHIPPER` |

**Điện tử (23):** `ELEC_PIN`, `ELEC_TOCDOSAC`, `ELEC_SACKHONGDAY`, `ELEC_AMTHANH`, `ELEC_CHONGON`, `ELEC_MICRO`, `ELEC_MANHINH`, `ELEC_CAMERA`, `ELEC_HIEUNANG`, `ELEC_BONHO`, `ELEC_NHIETDO`, `ELEC_TINHNANG`, `ELEC_KETNOI`, `ELEC_DOCHINHXAC`, `ELEC_PHANMEM`*, `ELEC_THIETKE`, `ELEC_KICHTHUOC`, `ELEC_CAMDEO`, `ELEC_DAYDEO`, `ELEC_CHATLIEU`, `ELEC_HOANTHIEN`, `ELEC_CHONGNUOC`, `ELEC_NUTBAM`*

**Thời trang (13):** `FASH_CHATLIEU`, `FASH_DODAY`, `FASH_XULONG`, `FASH_DUNGFORM`*, `FASH_KICHCO`, `FASH_VUAVAN`, `FASH_KIEUDANG`, `FASH_MAUSAC`, `FASH_DUONGMAY`, `FASH_HOATIET`*, `FASH_CAMMAC`, `FASH_MUI`, `FASH_SACHSE`

\* 4 nhãn **đề xuất v0.3, chưa có số liệu gán chính thức** (`ELEC_PHANMEM`, `ELEC_NUTBAM`, `FASH_DUNGFORM`, `FASH_HOATIET`). Guideline này **coi như đã chấp nhận** các nhãn đó; nếu nhóm nghiên cứu bác bỏ, áp dụng bảng “Nếu không dùng” ở mục 7.

---

## 2. Nguyên tắc chung (đọc trước khi gán)

1. **Gán theo ý, không gán theo từ khóa.** Cột “Từ khóa/aliases” chỉ để gợi ý. Từ khóa khớp sai ngữ cảnh (“cũng”, “nổi”, “khóa học”, “túi”) không tạo nhãn.
2. **Nhãn cụ thể thắng nhãn GENERAL.** Chỉ gán `GENERAL_*` khi ý chỉ là khen/chê chung. Nếu một ý đã có nhãn cụ thể thì **không gán thêm GENERAL cho cùng ý đó**.
3. **Một ý – một nhãn**, trừ các trường hợp “gán cả hai” được liệt kê rõ ở mục 4–6. Không gán dư “cho chắc”.
4. **Gán theo đối tượng bị nói tới**, không theo người nói. Trước hết xác định câu nói về *sản phẩm / shop / vận chuyển*, rồi mới chọn nhãn trong đối tượng đó.
5. **Gán cả khi là lời xác nhận/phủ định.** “Không bị xù”, “chưa thấy lỗi gì”, “không nóng”, “không dày như quảng cáo” vẫn gán nhãn tương ứng (khía cạnh được đề cập; cực tính gán theo mục 8).
6. **Gán cả khi là kỳ vọng/chưa biết** *nếu có nêu tên khía cạnh*: “hy vọng bền”, “cần thời gian xem độ bền” → `UNI_DOBEN`. Nhưng “chưa dùng nên chưa biết”, “sẽ review sau” **không nêu khía cạnh** thì không gán nhãn cụ thể (xem 6.4).
7. **Chỉ gán khi có bằng chứng trong văn bản.** Không suy diễn (“giao nhanh” ≠ “shop tốt”; “đẹp” ≠ “đúng mô tả”).
8. **Không chắc → không đoán.** Làm theo thứ tự ở mục 5, kết thúc bằng gắn cờ `AMBIG` để người duyệt quyết.

---

## 3. Các trường hợp KHÔNG gán nhãn (nhiễu / ngoài phạm vi)

| Trường hợp | Xử lý | Căn cứ |
|---|---|---|
| Câu mẫu “hình ảnh/video chỉ mang tính chất nhận xu / minh họa”, “bình luận để nhận xu” | Bỏ phần đó; vẫn gán các phần còn lại của câu | Sheet Nút_có_thể_bị_sót: SAN = không thêm nút |
| Nói về sàn Shopee (xu, khiếu nại, ứng dụng Shopee, “giá sập sàn” như tên sự kiện) | Không gán. Riêng “cảm ơn Shopee”, “cảm ơn Shop và Shopee” → `GENERAL_NGUOIBAN` ([DT-3483]) | OBJ_SAN không tồn tại |
| Chỉ nhắc tên thương hiệu | Không gán. “Chính hãng/chuẩn hãng” → `UNI_CHINHHANG` | THUONGHIEU = đã phủ |
| Đối tượng phù hợp (nam/nữ, trẻ em, bầu, người béo) khi không nói vừa/rộng/chật | Không gán | PHUHOP = nhiễu |
| Ngữ cảnh dùng (đi làm, đi biển, mùa) đứng riêng | Không gán. “Dễ phối đồ” → `FASH_KIEUDANG` | PHOIDO |
| Nội dung hoàn toàn lạc đề (hỏi thi, chuyện cá nhân) | 0 nhãn | KHOAKEO nhiễu “khóa học” |
| Chỉ cảm thán/chúc shop (“chúc shop đắt hàng”) | Không gán riêng (xem `GENERAL_NGUOIBAN` ở 6.1 để phân biệt với “ủng hộ shop”) | — |
| Câu vô nghĩa/văn vẻ không nêu khía cạnh (“Thanh xuân này dành cho đồng tiền…”), hoặc chỉ nói “chưa dùng, trải nghiệm thử” | 0 nhãn (dòng vẫn hợp lệ) | Pilot GOLD-0291, GOLD-0319 |

**Dòng nên loại khỏi gold (gắn cờ `EXCLUDE`, không gán nhãn khía cạnh riêng của ngành):** (a) sản phẩm **ngoài ngành hàng** của cây (mỹ phẩm, gấu bông, ... trong dữ liệu Thời trang/Điện tử); (b) review **văn mẫu/giống sinh tự động** (liệt kê sáo rỗng đủ mọi khía cạnh theo khuôn: “chất lượng vượt ngoài mong đợi, thiết kế tinh tế, độ bền cao…”); (c) nội dung **lạc đề hoàn toàn**. Adjudicator quyết định loại; dòng bị loại được bù bằng dòng thay thế cùng nhóm hàng.

---

## 4. Quy tắc phân xử theo nhóm nhãn (cặp dễ nhầm → quy về đâu)

Cách đọc: *“Nếu câu nói X → gán A. Nếu nói Y → gán B. Nếu nói cả hai → gán cả A và B.”*

### 4.1 Chung / Giá / Quà

| Tình huống | Quy về |
|---|---|
| “Nên mua”, “hàng ok”, “không có gì để chê”, “ưng ý”, “sản phẩm tốt” | `GENERAL_SANPHAM` |
| Có nhắc tiền/giá/sale/voucher/“đáng tiền”/“tầm giá”/“so với ngoài tiệm” | `UNI_GIA` |
| Chỉ “đáng mua” (không nhắc giá) | `GENERAL_SANPHAM` |
| “Quá ngon so với tầm giá” | `UNI_GIA` (so sánh giá) — **không** thêm GENERAL |
| “Hàng ok, giá rẻ” | `GENERAL_SANPHAM` + `UNI_GIA` (2 ý) |
| Tặng hiện vật (ốp, quạt, tai nghe, cân) | `UNI_QUATANG` |
| Giảm tiền / mã giảm giá / hoàn xu về giá | `UNI_GIA` |
| Xu, đánh giá lấy xu của sàn | Không gán (mục 3) |

### 4.2 Phụ kiện – Quà tặng – Đóng gói – Đúng mô tả

| Tình huống | Quy về |
|---|---|
| Đồ nằm trong hộp/bộ bán theo máy (dây sạc, củ sạc, bút, dây thắt kèm váy) – đủ hoặc thiếu | `UNI_PHUKIEN` ([DT-1290] “Không có dây sạc”, [DT-3926]) |
| Đồ shop **tặng thêm ngoài bộ** | `UNI_QUATANG` |
| Quảng cáo/hình có phụ kiện nhưng nhận thiếu | **Gán cả** `UNI_PHUKIEN` + `UNI_DUNGMOTA` |
| Ghim, kẹp ghép đôi, túi, hộp, cách xếp phục vụ đóng gói | `UNI_DONGGOI` (trừ khi người mua nói là vật dùng kèm sản phẩm → `UNI_PHUKIEN`) |
| Độ dài/chất lượng **dây đeo** đồng hồ | `ELEC_DAYDEO` (không phải PHUKIEN) |
| Hộp sản phẩm đẹp/chắc (thiết kế hộp của hãng) | Không phải `UNI_DONGGOI`; nếu là nhận xét chất lượng thì `ELEC_HOANTHIEN` |
| Sai/đúng mẫu, màu, phân loại, thông số; giống/không giống hình | `UNI_DUNGMOTA` |
| Đủ/thiếu **số lượng** so với đơn; giao nhầm size/màu so với đơn | `UNI_DUNGMOTA` |
| Màu *đẹp/xấu, đậm/nhạt* (không so với đơn) | `FASH_MAUSAC` / `ELEC_THIETKE` |
| Màu khác đã đặt **và** nói đẹp/xấu | **Gán cả** `UNI_DUNGMOTA` + `FASH_MAUSAC`/`ELEC_THIETKE` |
| Màu lệch so với ảnh **kèm hướng lệch cụ thể** (“đậm hơn ảnh”, “nhạt hơn ảnh”, “ngả xanh”, “chóe không dịu như ảnh”) | **Gán cả** `UNI_DUNGMOTA` + `FASH_MAUSAC` (chốt v1.1, giải quyết chồng lấn giữa hai nút) |
| Chỉ nói “sai màu/khác màu/giao nhầm màu” (không mô tả màu) | Chỉ `UNI_DUNGMOTA` |
| “Size ghi và thực tế lệch” | `FASH_KICHCO` |
| “Giao nhầm size đã đặt” | `UNI_DUNGMOTA` |

### 4.3 Chính hãng – Bảo hành – Lỗi – Độ bền

| Tình huống | Quy về |
|---|---|
| Thật/giả, nguyên seal, tem, mã RA/A–VN/A, máy cũ/đã kích hoạt/hàng đã qua sử dụng | `UNI_CHINHHANG` |
| Chính sách/việc bảo hành, đổi trả, hoàn tiền, kích hoạt bảo hành | `UNI_BAOHANH` |
| “Máy đã kích hoạt trước” nói về **cả** tình trạng máy lẫn bảo hành | **Gán cả** `UNI_CHINHHANG` + `UNI_BAOHANH` |
| Chỉ nói “kích hoạt bảo hành chậm/sai ngày” | `UNI_BAOHANH` |
| Hỏng, lỗi, không lên nguồn, trầy khi nhận hoặc khi mới dùng; “chưa thấy lỗi gì” | `UNI_LOI` |
| Dùng lâu, “hy vọng bền”, “chờ xem độ bền”, hỏng sau thời gian dùng, chai pin theo thời gian | `UNI_DOBEN` |
| Giãn, nhão, dão, co rút, rách, phai màu **sau khi giặt/mặc** | `UNI_DOBEN` |
| Lỗi nằm ở khía cạnh đã có nhãn riêng (mic hỏng, màn hình có vệt) | Nhãn riêng của khía cạnh đó **+ `UNI_LOI` chỉ khi người mua nêu rõ là lỗi/hỏng** ([DT-4792] “hỏng mic không nghe được” → `ELEC_MICRO` + `UNI_LOI`) |
| “Mỏng nên dễ rách/dùng không bền” | `FASH_DODAY` + `UNI_DOBEN` |
| Tiêu chí có chữ “độ bền” nhưng nội dung nói chất liệu/màu, không nói tuổi thọ | **Không** gán `UNI_DOBEN` |
| Hỏng sớm do lỗi sản xuất | `UNI_LOI` |
| **Mốc phân biệt LOI / DOBEN (chốt v1.1):** hỏng/rách ở **lần dùng đầu hoặc ngay khi nhận** | `UNI_LOI` |
| Hỏng/rách/giãn **sau vài ngày, vài lần giặt hoặc dùng** trở lên | `UNI_DOBEN` |
| Hỏng sớm (1–2 lần dùng) **và** người viết tự gọi là “lỗi”/nghi hàng lỗi ([GOLD-0102] “bị lỗi hay như nào… thử 1 đôi đã rách”) | **Gán cả** `UNI_LOI` + `UNI_DOBEN`, gắn cờ `AMBIG` nếu không chắc |
| Trả lời tin nhắn chậm/nhanh | `UNI_DICHVU` (không phải BAOHANH) |

### 4.4 Thao tác sử dụng

| Tình huống | Quy về |
|---|---|
| Dễ/khó **thao tác**, cài đặt, có hướng dẫn, thắt dây, chỉnh chốt/dây mũ, dễ/khó mặc – tháo | `UNI_DESUDUNG` |
| Có/không có **chức năng** | `ELEC_TINHNANG` |
| Cài đặt phần mềm dễ ([ipad_00609] “cài đặt phần mềm dễ dàng”) | `UNI_DESUDUNG` (thao tác) — thêm `ELEC_PHANMEM` chỉ khi nói về hệ điều hành/giao diện/cập nhật |
| Vừa/chật/rộng khi mặc | `FASH_VUAVAN` (không phải DESUDUNG) |
| “Chỉnh được, dễ chỉnh, biết cách thắt” | `UNI_DESUDUNG`; “vừa/chật/rộng” → `FASH_VUAVAN` |
| Kéo/cài khóa dễ hay khó | `UNI_DESUDUNG`; khóa chắc/kẹt/lệch → `FASH_DUONGMAY` |

### 4.5 Điện tử – Pin / Sạc / Nhiệt

| Tình huống | Quy về |
|---|---|
| Dùng được bao lâu, dung lượng mAh, hao pin, chai pin, pin phồng, sạc được mấy lần | `ELEC_PIN` |
| Sạc **nhanh/chậm**, công suất W, PD, thời gian sạc đầy | `ELEC_TOCDOSAC` |
| Sạc không dây, lực hít, nam châm, MagSafe, ring từ | `ELEC_SACKHONGDAY` |
| Sạc không dây **chậm** | **Gán cả** `ELEC_SACKHONGDAY` + `ELEC_TOCDOSAC` |
| Nóng khi sạc/dùng, tỏa nhiệt, ấm, mát | `ELEC_NHIETDO` |
| Chai pin **do nóng** | **Gán cả** `ELEC_PIN` + `ELEC_NHIETDO` |
| “Dung lượng 20000mAh” (sạc dự phòng) | `ELEC_PIN`; “bộ nhớ 256GB” → `ELEC_BONHO` |
| Cổng sạc/cáp (type-c, lightning) | Không có nhãn riêng: thiếu cáp → `UNI_PHUKIEN`; kết nối bằng cổng → `ELEC_KETNOI`; còn lại không gán |
| “Vỏ nhôm mát tay” | `ELEC_CHATLIEU` (không phải NHIETDO) |

### 4.6 Điện tử – Âm thanh / Hiển thị / Hiệu năng

| Tình huống | Quy về |
|---|---|
| Chất âm, bass, treble, âm lượng, vỡ tiếng, **loa ngoài** | `ELEC_AMTHANH` |
| ANC, cách âm, xuyên âm, tiếng gió | `ELEC_CHONGON` |
| Mic, thu âm, đàm thoại (người khác nghe mình) | `ELEC_MICRO` |
| Màn sáng/nét/60Hz/viền/vân màn, **dính vân tay trên màn** | `ELEC_MANHINH` |
| Chụp ảnh, quay phim, zoom | `ELEC_CAMERA` |
| Mượt, lag, giật, đơ, chạy game, đa nhiệm | `ELEC_HIEUNANG` |
| “Màn 60Hz nên hơi giật” | `ELEC_MANHINH` (+ `ELEC_HIEUNANG` nếu nói cả độ mượt máy) |
| Cảm ứng nhạy / vuốt mượt | `ELEC_HIEUNANG` |
| RAM, ROM, 256GB, “RAM ít gây lag” | `ELEC_BONHO` (câu có “lag” do RAM → chỉ BONHO nếu nguyên nhân RAM là ý chính) |
| Phần mềm, hệ điều hành, giao diện, update, mặt đồng hồ, lỗi phần mềm, **tương thích ứng dụng**, khóa vùng | `ELEC_PHANMEM` |
| Chức năng phần cứng (theo dõi sức khỏe, thông báo, chế độ thể thao, nghe gọi, bút) | `ELEC_TINHNANG` |
| Ghép đôi, bluetooth, wifi, NFC, mất kết nối, độ trễ (delay) | `ELEC_KETNOI` |
| Nêu cả “không tương thích app” **và** “mất kết nối” | **Gán cả** `ELEC_PHANMEM` + `ELEC_KETNOI` |
| Đo chuẩn/lệch (nhịp tim, bước chân, giấc ngủ) | `ELEC_DOCHINHXAC` |
| Có tính năng đo (không nói đúng/sai) | `ELEC_TINHNANG` |

### 4.7 Điện tử – Thiết kế / Cầm đeo / Cấu tạo

| Tình huống | Quy về |
|---|---|
| Đẹp/xấu, kiểu dáng, màu, sang | `ELEC_THIETKE` |
| Nhỏ gọn, mỏng, nhẹ, nặng, to, “bề ngang” (nói về **số đo/khối lượng**) | `ELEC_KICHTHUOC` |
| **“Cầm vừa tay / vừa tay / đầm tay”** (nói về **cảm giác cầm**) | `ELEC_CAMDEO` (chốt v1.1; `ELEC_KICHTHUOC` chỉ khi nói rõ to/nhỏ/nhẹ/nặng, ví dụ “nhỏ vừa tay”) |
| Êm tai, đau tai, đeo thoải mái, cấn, **đầm tay**, **cầm chắc tay** (cảm giác) | `ELEC_CAMDEO` |
| Dây đeo (chất liệu, vừa cổ tay, thay dây) | `ELEC_DAYDEO`; nói cả thân máy → thêm `ELEC_THIETKE` |
| Vật liệu: nhôm, nhựa, kim loại, gốm, kính | `ELEC_CHATLIEU` |
| Chắc chắn, gia công, lắp ráp, khe hở, lỏng lẻo (cả máy), hoàn thiện đẹp | `ELEC_HOANTHIEN` |
| Chống nước, bụi, IP, đi bơi | `ELEC_CHONGNUOC` |
| Nút nguồn/âm lượng/home, phím, núm xoay, cần gạt; nút lỏng, rơ, kẹt; nút cảm ứng trên tai nghe | `ELEC_NUTBAM` |
| Lỏng lẻo **chung của máy** (không riêng nút) | `ELEC_HOANTHIEN` |
| Nút thiếu hoặc hỏng khi nhận | `UNI_LOI` (+ `ELEC_NUTBAM` nếu nêu rõ nút) |
| Núm cao su/silicon của tai nghe dễ dính bụi, không vừa tai | Núm (ear tip) **không phải** nút bấm: vừa tai → `ELEC_CAMDEO`; dính bụi → `ELEC_HOANTHIEN`; **không** gán `ELEC_NUTBAM` |
| “Dùng lâu vẫn tốt” | `UNI_DOBEN` (không phải HOANTHIEN) |

### 4.8 Thời trang – Vải / Form / Size / Ngoại hình

| Tình huống | Quy về |
|---|---|
| Loại vải; mềm, mịn, thô, cứng, co giãn, thấm hút, dễ nhăn; “chất vải đẹp/xấu”, “chất liệu ok” | `FASH_CHATLIEU` |
| Chỉ nói dày/mỏng/lộ da/xuyên thấu | `FASH_DODAY` |
| Vừa nói loại vải vừa nói dày mỏng | **Gán cả** `FASH_CHATLIEU` + `FASH_DODAY` |
| Xù lông, đổ lông, bụi vải, tưa xơ, mủn bông, sần mặt; cả “không bị xù” | `FASH_XULONG` |
| Khen/chê chất vải chung chung | `FASH_CHATLIEU` |
| Đứng form, giữ form, cứng cáp (mũ, cổ áo, cạp), mềm oặt, xẹp, méo, mất dáng | `FASH_DUNGFORM` |
| Form **thiết kế sẵn** rộng/ôm/oversize, form đẹp | `FASH_KIEUDANG` |
| Nhão/giãn/bai **sau giặt/mặc**, hoặc dạng “dễ bị nhão/dễ giãn” (xu hướng theo thời gian) | `UNI_DOBEN` |
| Mất dáng/mềm oặt/xẹp **mô tả trạng thái hình dáng lúc nhận hoặc khi đội/mặc** (không nói giặt, không nói thời gian) | `FASH_DUNGFORM` |
| “Cổ áo dễ bị nhão” ([GOLD-0859]) | `UNI_DOBEN` (chốt v1.1) |
| “Chắc chắn” **chung chung** về hàng thời trang (“sản phẩm chắc chắn”) | `GENERAL_SANPHAM` (cây TT không có nhãn `HOANTHIEN`); chắc về đường may/khóa → `FASH_DUONGMAY`; chắc về form → `FASH_DUNGFORM` |
| Bảng size, chọn size theo chiều cao/cân nặng, lùi/tăng size, cỡ chân/đầu | `FASH_KICHCO` |
| Mặc lên vừa/rộng/chật/ngắn/dài/ôm/tuột | `FASH_VUAVAN` |
| Câu có cả số đo cơ thể và rộng/chật ([TT-1142] “Cao 1m6, 51kg mua size M… M to quá”) | **Gán cả** `FASH_KICHCO` + `FASH_VUAVAN` |
| Chỉ nói “hơi rộng” ([TT-1928]) | `FASH_VUAVAN` |
| Shop tư vấn size nhiệt tình | `UNI_DICHVU` |
| Đẹp, xinh, lên dáng, tôn dáng, mẫu mã, cổ áo, dễ phối đồ | `FASH_KIEUDANG` |
| Chỉ “tốt/ok/nên mua” | `GENERAL_SANPHAM` (không phải KIEUDANG) |
| Màu đẹp/xấu/đậm/nhạt/tông màu/ngả màu/phai màu | `FASH_MAUSAC` |
| Phai màu **sau giặt** | `FASH_MAUSAC` + `UNI_DOBEN` |
| Màu ố, vệt bẩn lúc nhận | `FASH_SACHSE` (không phải MAUSAC) |
| Đường may, chỉ thừa, bung chỉ, may lệch, khóa kéo/cúc/chốt chắc hay kẹt, thiếu cúc | `FASH_DUONGMAY` |
| Bung chỉ **sau vài lần giặt** | `FASH_DUONGMAY` + `UNI_DOBEN` |
| Rách/thủng khi nhận | `UNI_LOI` |
| Bung chỉ gây hỏng hàng khi nhận | **Gán cả** `FASH_DUONGMAY` + `UNI_LOI` |
| Họa tiết, hình in/thêu, logo, tem/nhãn mác; in bong tróc | `FASH_HOATIET` |
| In khác mô tả đã đặt | `UNI_DUNGMOTA` (+ HOATIET nếu nói rõ hình in) |
| Nhãn mác thật/giả | `UNI_CHINHHANG` |

### 4.9 Thời trang – Cảm giác / Mùi / Độ sạch

| Tình huống | Quy về |
|---|---|
| Mặc mát, nóng, bí, thoáng, êm, ngứa, cộm, thoải mái, thấm hút mồ hôi | `FASH_CAMMAC` |
| Vải mềm/mịn/thô | `FASH_CHATLIEU` (đây là *tính chất vải*, không phải cảm giác) |
| Hôi, thúi, mùi hóa chất/mực in, thơm, hôi chân | `FASH_MUI` |
| Vừa nói bí/nóng vừa nói hôi | **Gán cả** `FASH_CAMMAC` + `FASH_MUI` |
| Chật gây khó chịu, hằn, tuột | **Gán cả** `FASH_VUAVAN` + `FASH_CAMMAC` |
| Chỉ “chật/rộng so với người” | `FASH_VUAVAN` |
| Bẩn, dơ, vết ố, dính bụi/lông **lúc nhận**; “sạch sẽ” | `FASH_SACHSE` |
| Hàng đã qua sử dụng, như đồ cũ | `UNI_CHINHHANG` |
| Bụi vải/xù khi mặc hoặc giặt | `FASH_XULONG` (không phải SACHSE) |
| Vừa bẩn vừa rách | **Gán cả** `FASH_SACHSE` + `UNI_LOI` |

### 4.10 Người bán – Vận chuyển

| Tình huống | Quy về |
|---|---|
| “Shop uy tín”, “ủng hộ shop”, “cảm ơn shop”, “tránh shop này”, “mua lần sau” | `GENERAL_NGUOIBAN` |
| Tư vấn, rep tin nhắn, hỗ trợ, thái độ shop, xuất hóa đơn | `UNI_DICHVU` |
| Đã nêu tư vấn/phản hồi cụ thể | `UNI_DICHVU` — **không** thêm `GENERAL_NGUOIBAN` |
| Cách shop đóng gói, chống sốc, hộp móp/niêm phong | `UNI_DONGGOI` |
| Hộp móp, **không nói ai gây** | `UNI_DONGGOI` |
| Hộp móp, **quy lỗi cho bên vận chuyển/shipper** | **Gán cả** `UNI_DONGGOI` + `UNI_SHIPPER` |
| Giao nhanh/chậm, đúng hẹn, trễ, hỏa tốc | `UNI_GIAOHANG` |
| Shop **chuẩn bị hàng** lâu/nhanh, hàng order | `UNI_GIAOHANG` (không phải `UNI_DICHVU`) |
| Thái độ shipper, ném hàng, từ chối kiểm hàng, gọi không nghe máy | `UNI_SHIPPER` |
| “Vận chuyển ok”, “giao hàng an toàn”, “hàng về đầy đủ”, hướng dẫn nhận hàng | `GENERAL_VANCHUYEN` |
| Đã nêu nhanh/chậm | `UNI_GIAOHANG` — **không** thêm `GENERAL_VANCHUYEN` |
| “Giao hàng nhanh, đóng gói cẩn thận” | `UNI_GIAOHANG` + `UNI_DONGGOI` (hai đối tượng khác nhau) |
| Chính sách bảo hành/đổi trả/hoàn tiền | `UNI_BAOHANH` |

### 4.11 Các lưu ý riêng đã chốt (xử lý chỗ mâu thuẫn trong file định nghĩa)

| Điểm | Quyết định |
|---|---|
| **“Cầm chắc tay / đầm tay”** (file `UNI_DOBEN` ghi → HOANTHIEN, nhưng file `ELEC_CAMDEO` lại lấy làm ví dụ CAMDEO [DT-3792]) | Chốt: **cảm giác cầm** → `ELEC_CAMDEO`. `ELEC_HOANTHIEN` chỉ cho “chắc chắn/gia công/lắp ráp” nói về cấu trúc máy. |
| **`ELEC_TINHNANG` vs `ELEC_PHANMEM`** (định nghĩa TINHNANG vẫn chứa “ứng dụng, hệ điều hành, tương thích”) | Chốt: khi dùng `ELEC_PHANMEM`, mọi nội dung hệ điều hành/giao diện/update/tương thích ứng dụng → `ELEC_PHANMEM`. `ELEC_TINHNANG` chỉ còn chức năng phần cứng/tiện ích. Ví dụ [DT-2077] “ứng dụng đo giấc ngủ” → `ELEC_TINHNANG`; “iPadOS mượt, update đều” → `ELEC_PHANMEM`. |
| **`ELEC_MANHINH` vs `ELEC_HIEUNANG` về “cảm ứng”** | Hiển thị (sáng, nét, tần số quét) → MANHINH; thao tác chạm/vuốt nhạy mượt → HIEUNANG. |
| **“Bút” (Pencil)** | Có/không có bút kèm → `UNI_PHUKIEN`; bút viết êm/độ trễ → `ELEC_TINHNANG`. |

---

## 5. Quy trình xử lý nhãn mập mờ (thứ tự bắt buộc)

Khi một ý có thể thuộc 2+ nhãn, **dừng ở bước đầu tiên cho ra kết luận**:

1. **Tra bảng mục 4.** Nếu có quy tắc khớp → làm theo (kể cả quy tắc “gán cả hai”).
2. **Xác định đối tượng** (Sản phẩm / Người bán / Vận chuyển). Loại ngay các nhãn thuộc đối tượng khác.
3. **Xác định bản chất của ý** bằng 3 câu hỏi theo thứ tự:
   - *Khi nào?* Lúc nhận / lúc dùng thử → `LOI`, `SACHSE`, `DUONGMAY`, `HOANTHIEN`; sau thời gian dùng/giặt → `DOBEN`.
   - *Là cái gì?* Tính chất có sẵn (chất liệu, màu, kiểu dáng, kích thước) khác với *trạng thái hỏng hóc* và khác với *cảm nhận chủ quan*.
   - *So với cái gì?* So với đơn đặt/mô tả/hình → `UNI_DUNGMOTA`; so với cơ thể người dùng → `FASH_VUAVAN`; so với đồ vật khác → nhãn của khía cạnh được so sánh.
4. **Tìm từ khóa phân biệt** ở cột “Dễ nhầm với” trong file định nghĩa (đã được tổng hợp ở mục 4).
5. **Nếu vẫn hòa:** gán **cả hai nhãn** *chỉ khi* mỗi nhãn đều có bằng chứng văn bản riêng (có cụm từ trực tiếp cho từng nhãn). Tối đa **3 nhãn cho một mệnh đề**; nhiều hơn thì tách mệnh đề.
6. **Nếu chỉ một nhãn có bằng chứng, nhãn kia chỉ là suy diễn** → chỉ gán nhãn có bằng chứng.
7. **Nếu không nhãn lá nào đủ bằng chứng nhưng rõ là khen/chê chung** → lùi về `GENERAL_*` của **đúng đối tượng** (`GENERAL_SANPHAM` / `GENERAL_NGUOIBAN` / `GENERAL_VANCHUYEN`). Không lùi lên nút nhóm (`*_NHOM_*`, `OBJ_*`), vì các nút này không được gán.
8. **Nếu vẫn không quyết được** (hai người đọc khác nhau, hoặc câu thiếu ngữ cảnh) → gắn cờ `AMBIG`, ghi hai ứng viên và lý do vào cột ghi chú, **để adjudicator quyết**; không tự đoán.

### 5.1 Bảng tie-break nhanh (khi buộc phải chọn **một** trong hai)

| Cặp | Chọn |
|---|---|
| `GENERAL_*` vs nhãn cụ thể | Nhãn cụ thể |
| `UNI_LOI` vs `UNI_DOBEN` | Có mốc thời gian/“sau khi dùng/giặt” → `DOBEN`; ngay khi nhận → `LOI` |
| `UNI_DUNGMOTA` vs nhãn thẩm mỹ (MAUSAC/THIETKE/KIEUDANG) | Có “so với hình/đơn/quảng cáo” → `DUNGMOTA`; không có → nhãn thẩm mỹ |
| `UNI_PHUKIEN` vs `UNI_QUATANG` | Trong bộ bán → `PHUKIEN`; shop tặng thêm → `QUATANG` |
| `UNI_DICHVU` vs `UNI_BAOHANH` | Trả lời/hỗ trợ → `DICHVU`; chính sách/việc thực hiện BH–đổi trả → `BAOHANH` |
| `UNI_DONGGOI` vs `UNI_SHIPPER` | Không rõ ai gây → `DONGGOI` |
| `FASH_KIEUDANG` vs `FASH_VUAVAN` | Form thiết kế → `KIEUDANG`; mặc lên so với người → `VUAVAN` |
| `ELEC_HIEUNANG` vs `ELEC_TINHNANG` | Mượt/lag → `HIEUNANG`; có/không có chức năng → `TINHNANG` |
| `ELEC_THIETKE` vs `ELEC_CHATLIEU` | Màu/kiểu → `THIETKE`; vật liệu → `CHATLIEU` |

---

## 6. Quy tắc chi tiết cho `GENERAL_*`

### 6.1 `GENERAL_NGUOIBAN`
- Gán: “shop uy tín”, “ủng hộ shop”, “cảm ơn shop/Shopee”, “mua lần sau/quay lại mua”, “tránh shop này”.
- Câu ghép [DT-1958] “Sử dụng sản phẩm tốt sẽ quay lại mua ủng hộ shop. Chúc shop đắt hàng” → `GENERAL_SANPHAM` + `GENERAL_NGUOIBAN` (hai đối tượng khác nhau).
- “Chúc shop đắt hàng/buôn may bán đắt” đứng riêng → không gán.
- “Hàng đã nhận shop uy tín để xài lại coi có lỗi nữa không” [DT-3771] → `GENERAL_NGUOIBAN` (lo lắng lỗi chưa xác nhận → không gán `UNI_LOI`).

### 6.2 `GENERAL_VANCHUYEN`
- Gán: “vận chuyển ok/an toàn”, “hàng về an toàn”, “không hư hại”, “ship ổn”, hướng dẫn nhận hàng, dặn để hàng ở cửa ([DT-2466]).
- **Chỉ** gán khi **không** nêu nhanh/chậm hay hành xử shipper.

### 6.3 `GENERAL_SANPHAM`
- Gán: khen/chê chung về hàng; “chất lượng” **không kèm** khía cạnh nào cụ thể (“chất lượng tốt”, “sẽ review chất lượng sau” [DT-3645]).
- Không gán khi câu chỉ có “chưa dùng nên chưa biết” (xem 6.4).

### 6.4 Câu kỳ vọng / chưa dùng

| Câu | Gán |
|---|---|
| “Độ bền thì phải dùng mới biết” [DT-2137] | `UNI_DOBEN` |
| “Hy vọng chất lượng tốt” (sau “hoàn thiện rất xịn”) [DT-3841] | `ELEC_HOANTHIEN` cho phần “hoàn thiện xịn”; “hy vọng chất lượng tốt” → không gán thêm |
| “Chưa sử dụng nên chưa biết chất lượng” [DT-1615] | Không gán cho phần này (chỉ gán `UNI_DUNGMOTA` cho “giống hình”) |
| “Pin chưa biết, chờ xem” | `ELEC_PIN` (có nêu khía cạnh) |

---

## 7. Nếu không chấp nhận 4 nhãn đề xuất

| Nhãn bị bỏ | Quay về |
|---|---|
| `ELEC_PHANMEM` | `ELEC_TINHNANG` (ứng dụng, hệ điều hành, tương thích) |
| `ELEC_NUTBAM` | `ELEC_HOANTHIEN` (lỏng lẻo/rơ) hoặc `UNI_DESUDUNG` (bấm dễ/khó) hoặc `ELEC_HIEUNANG` (cảm ứng nhạy) |
| `FASH_DUNGFORM` | `FASH_KIEUDANG` (form) hoặc `FASH_CHATLIEU` (cứng/mềm) tùy ý nghĩa |
| `FASH_HOATIET` | `FASH_KIEUDANG` (hình in/logo) hoặc `FASH_MAUSAC` (màu in) |

---

## 8. Gán cực tính (sentiment)

### 8.1 Định dạng nhãn

Mỗi nhãn khía cạnh đi kèm **đúng 1 cực tính**: `(aspect_id, polarity)`. Một dòng có thể có nhiều cặp, ví dụ `(ELEC_PIN, POS), (ELEC_CAMERA, NEG)`. Mỗi `aspect_id` chỉ xuất hiện **một lần** trong một dòng.

| Giá trị | Nghĩa | Ví dụ |
|---|---|---|
| `POS` | Người viết hài lòng, khen, hoặc xác nhận khía cạnh không có vấn đề | “Pin trâu”, “không bị xù”, “chưa thấy lỗi gì”, “không nóng”, “giao nhanh” |
| `NEG` | Người viết không hài lòng, chê, báo vấn đề, hoặc thiếu so với kỳ vọng/đơn | “lag”, “hôi”, “chật”, “không có dây sạc”, “không dày như quảng cáo” |
| `NEU` | Chỉ nêu/mô tả, chưa đánh giá; hoặc kỳ vọng, chưa kiểm chứng; hoặc nhược điểm nhỏ mà người viết nói rõ là chấp nhận được | “màn 60Hz” (không kèm đánh giá), “cần thời gian xem độ bền”, “hơi rộng tí nhưng không sao” |
| `MIX` | Cùng một khía cạnh được khen **và** chê ở các mệnh đề riêng biệt (xem 8.3). Hiếm; mục tiêu < 5% số cặp | “Màu lên hình rất đẹp, ngoài đời thì hơi chóe” |

Không gán mức độ (rất tốt / hơi tốt). Chỉ 4 giá trị trên.

### 8.2 Nguyên tắc cốt lõi

1. **Cực tính gắn với từng nhãn, không gắn với cả câu.** “Pin trâu nhưng camera mờ” → `ELEC_PIN`=POS, `ELEC_CAMERA`=NEG. Không được gán cực tính chung của cả dòng cho mọi nhãn.
2. **Chỉ dựa vào văn bản.** Không dùng số sao, không dùng emoji token (ví dụ `vui_vẻ`, `xúc_động`, `yêu_thương`) làm bằng chứng duy nhất; chúng chỉ để hỗ trợ khi văn bản đã nghiêng về một phía.
3. **Gán theo nghĩa thật, kể cả mỉa mai.** “Đóng gói kỹ ghê, hộp nát bét” → NEG.
4. **Phủ định đảo cực của hiện tượng xấu**: “không bị xù/lỗi/hôi/bẩn/nóng” → POS. **Phủ định đảo cực của điều tốt**: “không nhanh”, “không bền”, “không có dây sạc” → NEG.
5. **Nhược điểm được nêu = NEG**, dù nhẹ (“hơi rộng”, “hơi nóng”). Chỉ chuyển sang `NEU` khi người viết **nói rõ là chấp nhận/không ảnh hưởng** (“hơi rộng tí nhưng không sao” [TT-2908]).
6. **Câu nhượng bộ rồi kết luận, cùng một khía cạnh → lấy kết luận (vế sau “nhưng/mà/tuy nhiên”).** [TT-4404] “Không dày như mong đợi nhưng cũng không quá mỏng thấy ổn hơn bên khác” → `FASH_DODAY`=POS.
7. **Khác khía cạnh thì tách riêng.** [TT-1928] “Quần ok nhưng hơi rộng so với mình” → `GENERAL_SANPHAM`=POS, `FASH_VUAVAN`=NEG.
8. **Cực tính theo hướng tốt/xấu cho người mua, không theo hướng của từ.** “Nhẹ”, “mỏng”, “nhỏ”, “to”, “đậm”, “nhạt” không tự mang cực tính; xem 8.4.

9. **Phân định nhượng bộ và `MIX` (v1.1):** trong **cùng một mệnh đề** có liên từ “nhưng/mà/tuy” và vế sau là kết luận → lấy cực tính vế sau, kể cả khi vế sau là nhược điểm nhẹ (“vừa mà hơi ngắn chút” → `FASH_VUAVAN`=NEG). `MIX` chỉ khi hai vế là **hai mệnh đề độc lập, mỗi vế có đánh giá riêng và không vế nào làm nhẹ vế kia**.

### 8.3 Khi nào dùng `MIX`

- **Dùng** khi cùng `aspect_id` xuất hiện ở ≥ 2 mệnh đề độc lập, một khen một chê, và không mệnh đề nào là “kết luận” của mệnh đề kia. Ví dụ: “Âm thanh bass rất đã, nhưng treble hơi chói” → `ELEC_AMTHANH`=MIX.
- **Không dùng** khi chỉ là nhượng bộ trong cùng mệnh đề (xem nguyên tắc 6), hoặc khi hai nửa thuộc hai nhãn khác nhau (tách nhãn).
- Dòng nào gán `MIX` bắt buộc ghi **hai cụm bằng chứng** (một khen, một chê) vào cột ghi chú để adjudicator kiểm.

### 8.4 Bảng cực tính theo loại nhãn

**A. Nhãn “hiện tượng xấu”** — nhắc đến hiện tượng ⇒ mặc định `NEG`; có phủ định/xác nhận không có ⇒ `POS`.

| Nhãn | NEG | POS |
|---|---|---|
| `UNI_LOI` | “không lên nguồn”, “trầy xước”, “hỏng” | “chưa thấy lỗi gì”, “không lỗi”, “hoạt động ổn, không hỏng” |
| `FASH_XULONG` | “giặt 1 lần đã xù” | “giặt nhiều lần không xù” |
| `FASH_MUI` | “hôi”, “mùi hóa chất” | “thơm”, “không có mùi” |
| `FASH_SACHSE` | “bẩn”, “vết ố” | “sạch sẽ” |
| `ELEC_NHIETDO` | “nóng máy”, “như bếp lò” | “không nóng”, “mát”, “chỉ ấm nhẹ” ([DT-3163]) |
| `UNI_PHUKIEN` | “không có dây sạc”, “thiếu” | “đủ phụ kiện”, “có kèm dây” |
| `UNI_QUATANG` | “hứa tặng mà không có” ([DT-591]) | “được tặng cân điện tử” ([DT-1630]) |

**B. Nhãn “đúng/sai so với kỳ vọng”**

| Nhãn | NEG | POS |
|---|---|---|
| `UNI_DUNGMOTA` | sai mẫu/màu/size, thiếu số lượng, khác hình | đúng mẫu, giống hình, đủ số lượng ([DT-3202]) |
| `UNI_CHINHHANG` | hàng giả, đã kích hoạt trước, hàng cũ | chính hãng, nguyên seal ([DT-229]) |
| `UNI_BAOHANH` | kích hoạt BH chậm/sai ngày ([DT-4497]), từ chối đổi trả | đổi 1-1 nhanh, có BH chính hãng |
| `UNI_DONGGOI` | sơ sài, hộp móp, bọc ẩu | cẩn thận, chống sốc kỹ |

**C. Nhãn “đo mức độ, hướng tốt xấu tùy người viết”** — chỉ gán POS/NEG khi người viết **đánh giá** (khen/chê/so với kỳ vọng); chỉ nêu thuộc tính thì `NEU`.

| Nhãn | POS khi | NEG khi | NEU khi |
|---|---|---|---|
| `ELEC_KICHTHUOC` | “nhỏ gọn, mỏng nhẹ” được khen | “kích thước bự nên bất tiện” ([DT-4126]) | “máy trọng lượng nhẹ, chờ đánh giá thêm” chỉ nêu |
| `FASH_DODAY` | “dày dặn”, “không quá mỏng” (hài lòng) | “không dày như quảng cáo”, “mỏng hơn lần đầu” | chỉ nêu “vải mỏng” không đánh giá |
| `FASH_VUAVAN` | “vừa vặn”, “vừa người” | rộng/chật/tuột/ngắn/dài gây khó chịu | rộng nhưng chấp nhận (“không sao”) |
| `FASH_KICHCO` | “mặc size mình/vừa” [TT-1782], bảng size chuẩn | bảng size lệch, phải lùi/tăng size | chỉ nêu số đo/size đã mua không đánh giá |
| `FASH_MAUSAC` | đẹp, tôn da, đúng tông | “ngả vàng” [TT-5121], “chóe không dịu như ảnh” [TT-3843], “đậm hơn ảnh” | chỉ nêu tên màu |
| `ELEC_THIETKE` | đẹp, sang | xấu, “đen sì”, chưa ưng ([DT-4537]) | — |
| `ELEC_BONHO`, `ELEC_MANHINH` (thông số) | “ram dư”, “màn nét” | “bộ nhớ thiếu”, “60Hz hơi giật” | chỉ nêu thông số (“12GB 512ROM”, “màn 60Hz”) |
| `UNI_GIA` | rẻ, đáng tiền, “săn sale ngon” | đắt, “không đáng giá” | chỉ nêu mức giá (“tầm giá 700k”) |

**D. Nhãn chung và nhãn kỳ vọng**

| Nhãn / tình huống | Cực tính |
|---|---|
| `GENERAL_SANPHAM`, `GENERAL_NGUOIBAN`, `GENERAL_VANCHUYEN` | Theo đúng từ khen/chê: “ok, nên mua, uy tín, ủng hộ, cảm ơn” → POS; “tránh shop này”, “thất vọng” → NEG |
| `UNI_DOBEN` kỳ vọng/chưa biết (“hy vọng bền”, “cần thời gian xem độ bền”, “độ bền phải dùng mới biết”) | `NEU` |
| `UNI_DOBEN` đã trải nghiệm | “dùng lâu vẫn tốt”, “giặt nhiều không co” → POS; “nhanh hỏng”, “giặt vài lần đã giãn” → NEG |
| `UNI_DESUDUNG` | dễ dùng/tiện → POS; khó dùng → NEG; “hướng dẫn có” chỉ nêu → NEU |
| `ELEC_TINHNANG`, `ELEC_PHANMEM`, `ELEC_KETNOI`, `ELEC_NUTBAM` | có/chạy tốt/ổn định → POS; thiếu/lỗi/chập chờn/lỏng → NEG; chỉ liệt kê tính năng → NEU |
| `UNI_GIAOHANG`, `UNI_SHIPPER` | nhanh, đúng hẹn, thân thiện → POS; chậm, lùi giờ, thiếu nhiệt tình → NEG |

### 8.5 Các tình huống đặc biệt

| Tình huống | Cực tính | Ví dụ |
|---|---|---|
| **So sánh với đời/sản phẩm khác** | Theo hướng người viết có lợi/bất lợi | “Nhỏ gọn hơn bản cũ” → `ELEC_KICHTHUOC`=POS; “lag hơn S23 Ultra” [DT-4485] → `ELEC_HIEUNANG`=NEG |
| **Câu điều kiện “nếu… thì tốt hơn”** | NEG (hàm ý hiện tại chưa đạt) | [DT-3272] “cục sạc nếu chất lượng = kim loại thì sẽ ok hơn” → `ELEC_CHATLIEU`=NEG |
| **Lời khuyên cho người khác** | Theo nội dung khen/chê đi kèm | “Mọi người mua dòng này nên lưu ý thời lượng pin” (kèm “pin rất yếu”) → `ELEC_PIN`=NEG |
| **Lo lắng chưa xảy ra** | `NEU` | “Mua hàng giá trị cao online hơi rén vụ vận chuyển nhưng ok lắm” → `GENERAL_VANCHUYEN`=POS (kết luận) |
| **Hàng xác nhận đúng nhưng chưa dùng** | Khía cạnh đã nêu đánh giá theo phần đã nêu; phần “chưa biết” không tạo nhãn | [DT-1615] “giống hình… chưa biết chất lượng” → `UNI_DUNGMOTA`=POS |
| **Một nhãn bị gán vì quy tắc “gán cả hai” (mục 4)** | Gán cực tính **riêng** cho từng nhãn theo phần văn bản của nhãn đó | Hộp móp do shipper: `UNI_DONGGOI`=NEG, `UNI_SHIPPER`=NEG |
| **Mệnh đề xác nhận không có vấn đề** | POS (nhãn vẫn được gán, mục 2 nguyên tắc 5) | “Hàng về đến tay còn nguyên vẹn” → `GENERAL_VANCHUYEN`=POS |
| **Hoàn toàn không có tín hiệu cực tính** | `NEU`; nếu nghi ngờ gắn cờ `AMBIG_POL` | — |
| **Mức lưng chừng**: “tạm ổn”, “cũng được”, “bình thường”, “chưa xuất sắc”, “không có gì đặc biệt” | `NEU` (không phải POS) | “Âm thanh tạm ổn chưa xuất sắc” → `ELEC_AMTHANH`=NEU; “nón thì cũng được” → `GENERAL_SANPHAM`=NEU |
| **Ấn tượng ban đầu/ phỏng đoán**: “có vẻ”, “chắc là”, “nhìn có vẻ”, “hy vọng” | `NEU` | “Có vẻ cứng cáp” → `FASH_DUNGFORM`=NEU |
| **Nghi ngờ độ chính xác/chất lượng nhưng không khẳng định** (“không biết… có đúng không”) kèm dấu hiệu bất thường | `NEG`, gắn `AMBIG_POL` | “số bước chân lên nhanh” → `ELEC_DOCHINHXAC`=NEG |
| **Thông số/biến thể được nêu rõ giá trị** (RAM/ROM/GB, Hz, mAh, loại vải, size, số đo) không kèm đánh giá | Gán nhãn tương ứng với `NEU` (khớp ví dụ [DT-5142], [TT-1782]); **không** gán nếu chỉ là tên model/màu/giá | “Mua bản 12gb 512rom” → `ELEC_BONHO`=NEU; “iPhone 16 Plus 256GB” → `ELEC_BONHO`=NEU; “quần kaki thun” → `FASH_CHATLIEU`=NEU |

### 8.6 Quy trình khi cực tính mập mờ

1. Áp dụng 8.2 → 8.5 theo thứ tự.
2. Xác định **mệnh đề chứa bằng chứng** cho nhãn đó; chỉ đọc cực tính trong mệnh đề này (không lấy từ mệnh đề của nhãn khác).
3. Nếu có nhượng bộ + kết luận → lấy kết luận (nguyên tắc 6).
4. Nếu hai người đọc ra POS/NEG khác nhau và không có quy tắc phân xử → gắn cờ `AMBIG_POL`, ghi hai cụm bằng chứng, chuyển adjudicator.
5. Tuyệt đối **không hạ xuống `NEU` để né quyết định**; `NEU` chỉ dùng khi văn bản thật sự không đánh giá (xem 8.1).

---

## 9. Quy trình để guideline dùng được cho 1.000 dòng gold

1. **Pilot 100 dòng** (50 Điện tử + 50 Thời trang), hai người gán độc lập. Chỉ tiếp tục khi Cohen’s κ ≥ 0,70 trên tập nhãn lá **và** κ ≥ 0,75 trên cực tính (tính trên các cặp mà hai người đã thống nhất nhãn khía cạnh); nếu thấp hơn, họp xử lý các cặp bất đồng nhiều nhất rồi **bổ sung bảng mục 4** (ghi phiên bản).
2. **Gán 1.000 dòng**: mỗi dòng ít nhất 2 người gán; dòng bất đồng (nhãn hoặc cực tính) hoặc có cờ `AMBIG`/`AMBIG_POL` chuyển adjudicator (một người thứ ba), kết quả adjudicator là nhãn vàng.
3. **Nhật ký mập mờ**: mỗi ca `AMBIG` ghi `uid | ứng viên A | ứng viên B | lý do | quyết định`. Quyết định lặp ≥3 lần → thêm vào mục 4 như quy tắc mới.
4. **Đóng băng nhãn** trước khi gán: không thêm/xóa nhãn lá trong lúc gán 1.000 dòng (khớp HAT-11). Phát hiện khía cạnh mới → ghi nhận ở sheet `Nút_có_thể_bị_sót`, xử lý ở vòng sau.
5. **Kiểm tra cuối**: (a) không dòng nào chứa nhãn không phải lá; (b) không dòng Điện tử chứa `FASH_*` và ngược lại; (c) không dòng nào có `GENERAL_*` cùng ý với nhãn cụ thể; (d) không dòng có > 3 nhãn cho một mệnh đề mà không có lý do; (e) các cặp “gán cả hai” ở mục 4 được áp dụng đủ; (f) mỗi cặp có đúng 1 cực tính thuộc {POS, NEG, NEU, MIX}, không `aspect_id` lặp trong một dòng; (g) mọi `MIX` có hai cụm bằng chứng; (h) tỉ lệ `MIX` < 5% và `NEU` được rà soát nếu > 25%; (i) mọi dòng gắn `EXCLUDE` đã có dòng thay thế; (j) dòng 0 nhãn chỉ chấp nhận khi thuộc các trường hợp mục 3.

---

## 10. Việc cần quyết định trước khi bắt đầu gán

| # | Vấn đề | Đề xuất |
|---|---|---|
| 1 | Chấp nhận 4 nhãn v0.3 (`ELEC_PHANMEM`, `ELEC_NUTBAM`, `FASH_DUNGFORM`, `FASH_HOATIET`)? | Chấp nhận — nếu không, dùng mục 7 |
| 2 | Cập nhật lại định nghĩa `ELEC_TINHNANG` và hàng “Dễ nhầm với” của `ELEC_KETNOI` để bỏ phần “ứng dụng/hệ điều hành” (hiện chồng với `ELEC_PHANMEM`) | Sửa theo mục 4.11 |
| 3 | ~~Dữ liệu có gán cực tính không?~~ | **Đã chốt: có** — dùng mục 8 (POS/NEG/NEU/MIX) |
| 4 | Xác nhận quyết định “cầm chắc tay → `ELEC_CAMDEO`” (mâu thuẫn trong file) | Chốt như mục 4.11 |
| 5 | Mẫu 1.000 dòng cân bằng giữa 2 ngành và 10 nhóm hàng như thế nào? | 500 Điện tử / 500 Thời trang, mỗi nhóm hàng 100; đảm bảo mỗi nhãn lá xuất hiện ≥ 10 lần (nhãn hiếm như `ELEC_MICRO`, `ELEC_BONHO`, `ELEC_CAMERA`, `ELEC_CHATLIEU` cần lấy mẫu có chủ đích; pilot 100 dòng không có dòng nào của `ELEC_MICRO`, `ELEC_BONHO` (ngoài thông số nêu), `ELEC_CHATLIEU`) |

---

## 11. Thay đổi v1.1 (sau pilot 100 dòng trên `Gold_dataset_candidates_1000`)

| # | Vấn đề phát hiện ở pilot | Quyết định | Mục |
|---|---|---|---|
| 1 | Thông số nêu rõ giá trị không kèm đánh giá (“256gb”, “kaki”) chưa có quy tắc | Gán nhãn tương ứng với `NEU`; không gán nếu chỉ là tên model/màu/giá | 8.5 |
| 2 | “Có vẻ…”, ấn tượng ban đầu | `NEU` | 8.5 |
| 3 | “Tạm ổn/cũng được/chưa xuất sắc” | `NEU` | 8.5 |
| 4 | “Cầm vừa tay” giữa `KICHTHUOC` và `CAMDEO` | Cảm giác cầm → `ELEC_CAMDEO`; số đo/khối lượng → `ELEC_KICHTHUOC` | 4.7 |
| 5 | Màu khác ảnh: `DUNGMOTA` chồng `MAUSAC` | Có hướng lệch cụ thể → gán cả hai; chỉ “sai màu” → `DUNGMOTA` | 4.2 |
| 6 | “Chắc chắn” chung ở cây Thời trang | `GENERAL_SANPHAM` | 4.8 |
| 7 | “Cổ áo dễ nhão”: `DOBEN` vs `DUNGFORM` | Xu hướng theo thời gian/giặt → `DOBEN`; trạng thái hình dáng lúc nhận/đội → `DUNGFORM` | 4.8 |
| 8 | “Vừa mà hơi ngắn”: nhượng bộ vs `MIX` | Cùng mệnh đề → lấy vế sau; `MIX` chỉ khi hai mệnh đề độc lập | 8.2 (9) |
| 9 | Dòng ngoài ngành / văn mẫu / lạc đề | Cờ `EXCLUDE`, thay dòng khác cùng nhóm hàng; dòng vô nghĩa không nêu khía cạnh → 0 nhãn | 3 |
| 10 | `LOI` vs `DOBEN` khi rách ngay lần dùng đầu | Lần đầu/ngay khi nhận → `LOI`; sau vài ngày/vài lần giặt → `DOBEN`; vừa “lỗi” vừa sớm → cả hai | 4.3 |
