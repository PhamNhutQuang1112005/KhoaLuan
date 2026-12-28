import re,pandas as pd,unicodedata,pickle,openpyxl
S=r'C:/Users/quang/AppData/Local/Temp/claude/s/536107367659/scratchpad'
def nfc(s): return unicodedata.normalize('NFC',str(s))
dom={'DT':pd.read_excel('data/final/do_dien_tu_final.xlsx'),'TT':pd.read_excel('data/final/thoi_trang_final.xlsx')}
wb=openpyxl.load_workbook('data/processed/HAT_ThoiTrang_Final.xlsx')
nodetext={}
for r in wb['Taxonomy'].iter_rows(min_row=4,values_only=True):
    if r[0]: nodetext[r[0]]=' '.join(str(x or '') for x in (r[2],r[7],r[13])).lower()
alltext=' '.join(nodetext.values())
C=[ # id, tên gợi ý, ngành, regex, nút gần nhất
('SAN','Sàn thương mại (xu, khiếu nại, ứng dụng Shopee)','BOTH',r'\b(sàn|shopee|lazada|tiktok shop|khiếu nại|hoàn xu|xu\b)','—'),
('THUONGHIEU','Thương hiệu / uy tín hãng','BOTH',r'\b(thương hiệu|hãng|brand|nhãn hiệu)\b','GENERAL/CHINHHANG'),
('ANTOAN','An toàn & sức khỏe khi dùng (dị ứng, kích ứng, cháy nổ, phồng)','BOTH',r'(dị ứng|kích ứng|an toàn|cháy|nổ|bỏng|ngứa da|mẩn)','UNI_LOI / ELEC_NHIETDO'),
('SOSANH','So sánh với đời/sản phẩm khác','BOTH',r'(so với|hơn đời|đời trước|đời cũ|nâng cấp|so sánh)','—'),
('BANLAI','Giá trị giữ giá / bán lại','BOTH',r'(bán lại|giữ giá|mất giá|thanh lý)','UNI_GIA'),
('DOITRA','Đổi trả / hoàn tiền / khiếu nại','BOTH',r'(đổi trả|hoàn tiền|hoàn hàng|trả hàng|đổi size|đổi hàng)','UNI_BAOHANH'),
('HOADON','Hóa đơn / VAT / giấy tờ','BOTH',r'(hóa đơn|vat|phiếu bảo hành|giấy tờ|chứng nhận)','UNI_DICHVU'),
('CHUANBI','Thời gian chuẩn bị / hàng order, pre-order','BOTH',r'(pre ?order|đặt trước|hàng order|chuẩn bị hàng|hết hàng|chờ hàng)','UNI_GIAOHANG'),
('HANGCU','Hàng cũ / đã qua sử dụng / hàng trưng bày','BOTH',r'(hàng cũ|đã qua sử dụng|đã dùng|trưng bày|refurbished|like new|hàng dựng)','UNI_CHINHHANG'),
('PHANMEM','Phần mềm, giao diện, hệ điều hành, cập nhật','DT',r'(phần mềm|giao diện|hệ điều hành|ios|android|harmony|cập nhật|update|ui\b|theme|mặt đồng hồ)','ELEC_TINHNANG'),
('NUTBAM','Nút bấm / phím vật lý / núm xoay','DT',r'(nút bấm|nút nguồn|nút bên|phím|núm|bấm|cần gạt|nút)','ELEC_HOANTHIEN?'),
('CONGSAC','Cổng kết nối & cáp (type-c, lightning, jack)','DT',r'(cổng|type ?c|lightning|jack|cáp)','UNI_PHUKIEN'),
('BAOMAT','Bảo mật & mở khóa (vân tay, face id)','DT',r'(vân tay|face ?id|mở khóa|bảo mật|mật khẩu)','ELEC_TINHNANG'),
('CAMUNG','Cảm ứng / bút cảm ứng / độ nhạy chạm','DT',r'(cảm ứng|bút|pencil|spen|s pen|chạm)','ELEC_MANHINH/HIEUNANG'),
('LOA','Loa ngoài / rung / haptic','DT',r'(loa ngoài|rung|haptic|tiếng loa|loa)','ELEC_AMTHANH'),
('DOTRE','Độ trễ âm thanh/hình (latency)','DT',r'(độ trễ|trễ tiếng|delay|latency|lệch tiếng)','ELEC_KETNOI/AMTHANH'),
('MANHINHPK','Phụ kiện bảo vệ (ốp, dán màn, kính cường lực)','DT',r'(ốp|dán màn|kính cường lực|miếng dán|case|bao da|túi chống sốc)','UNI_PHUKIEN'),
('DENLED','Đèn báo / đèn pin / LED','DT',r'(đèn pin|đèn led|đèn báo|led|đèn)','ELEC_TINHNANG'),
('XUATXU','Xuất xứ / phiên bản (quốc tế, VN/A, năm sản xuất)','DT',r'(quốc tế|vn/a|ll/a|nội địa|xuất xứ|năm sản xuất|bản china|bản global|made in)','UNI_CHINHHANG'),
('TUOITHO','Số lần sạc / chai pin theo thời gian (sức khỏe pin)','DT',r'(chai pin|sức khỏe pin|battery health|chu kỳ sạc|cycle)','ELEC_PIN'),
('GIATUI','Giặt, ủi, bảo quản (nhăn, co rút, ra màu)','TT',r'(giặt|ủi|là ủi|nhăn|phơi|bảo quản|ra màu|lem màu|dây màu)','FASH_CHATLIEU/UNI_DOBEN'),
('HOATIET','Họa tiết, hình in, thêu, logo, mác','TT',r'(họa tiết|hình in|in hình|thêu|logo|mác|tem|chữ in|hình thêu|bong tróc)','FASH_KIEUDANG'),
('TONDANG','Tôn dáng / che khuyết điểm','TT',r'(tôn dáng|hack dáng|che khuyết|lên dáng|dáng đẹp|ăn gian|thon)','FASH_KIEUDANG'),
('PHOIDO','Phối đồ / hợp hoàn cảnh (đi làm, đi chơi, mùa)','TT',r'(phối đồ|dễ phối|đi làm|đi chơi|mùa đông|mùa hè|đi biển|thể thao|tập gym|đi học)','FASH_KIEUDANG'),
('CODAN','Độ co giãn','TT',r'(co giãn|giãn|bai|dão|nhão|xệ)','FASH_CHATLIEU/UNI_DOBEN'),
('LOTLOT','Lớp lót / túi / chi tiết cấu tạo','TT',r'(lớp lót|lót|túi|nắp túi|cạp|cổ áo|tay áo|gấu|ống quần|đũng|dây rút|gót|đế|vành|lưỡi trai)','FASH_DUONGMAY/KIEUDANG'),
('LOHONG','Lộ da / trong suốt / thấu','TT',r'(lộ|xuyên thấu|trong suốt|thấy hết|hở)','FASH_DODAY'),
('TRUOT','Chống trượt / bám chân / độ ôm tất','TT',r'(chống trượt|trượt|tuột gót|tuột|bám chân|ôm chân|cổ tất|gót tất)','FASH_VUAVAN'),
('DOCUNG','Độ cứng / đứng form (mũ, cổ áo, cạp)','TT',r'(đứng form|đứng dáng|cứng cáp|cứng|form cứng|mềm oặt|không đứng)','FASH_KIEUDANG/CHATLIEU'),
('PHUHOP','Đối tượng phù hợp (trẻ em, nam/nữ, bầu, người béo)','TT',r'(bé|trẻ em|con trai|con gái|bầu|người béo|người gầy|nam|nữ|unisex|cho bé|cho con)','FASH_VUAVAN?'),
('KHOAKEO','Khóa kéo / cúc / chốt','TT',r'(khóa kéo|khóa|cúc|nút áo|dây kéo|zip)','FASH_DUONGMAY (đã có)'),
]
rows=[]
for cid,name,dm,rx,near in C:
    rg=re.compile(rx,re.I)
    for d,df in dom.items():
        if dm!='BOTH' and dm!=d: continue
        txt=[(rid,nfc(t)) for rid,t in zip(df.review_id,df['Nội dung chuẩn hoá']) if isinstance(t,str)]
        hit=[(rid,t) for rid,t in txt if rg.search(t)]
        ex=[]
        for rid,t in hit[:400:100]:
            m=rg.search(t); ex.append(t[max(0,m.start()-40):m.end()+40].replace('\n',' '))
        print(f'{cid:11}{d} {len(hit):5}  {name[:40]} | {" || ".join(ex[:2])[:170]}')
        rows.append((cid,name,d,len(hit),near,ex))
pickle.dump(rows,open(S+'/cand.pkl','wb'))
