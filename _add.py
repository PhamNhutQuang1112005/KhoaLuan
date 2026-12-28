import openpyxl,re,copy,pandas as pd,unicodedata
from copy import copy as cp
NEW=[ # id,name,parent,scope,def,in,out,confusable,aliases,regex,domain
('ELEC_PHANMEM','Phần mềm & hệ điều hành','ELEC_NHOM_TINHNANG','ngành: Điện tử',
 'Phần mềm, hệ điều hành, giao diện và cập nhật của thiết bị: chạy ổn/lỗi, tiện hay khó dùng ở tầng phần mềm.',
 'Hệ điều hành (iOS, iPadOS, Android, HarmonyOS), giao diện, mặt đồng hồ, cập nhật/update, ứng dụng hệ thống, lỗi phần mềm, tương thích ứng dụng, khóa vùng/khóa tài khoản.',
 'Chức năng phần cứng như theo dõi sức khỏe, thông báo, chế độ thể thao (ELEC_TINHNANG); độ mượt/lag chung (ELEC_HIEUNANG); kết nối bluetooth/wifi (ELEC_KETNOI); thao tác dễ/khó chung (UNI_DESUDUNG).',
 'ELEC_TINHNANG; ELEC_HIEUNANG','phần mềm; hệ điều hành; ios; ipados; android; harmonyos; giao diện; cập nhật; update; mặt đồng hồ; ứng dụng; app; tương thích; lỗi phần mềm',
 r'(phần mềm|hệ điều hành|\bios\b|ipados|android|harmony|giao diện|cập nhật|update|mặt đồng hồ|\bapp\b|ứng dụng)','DT'),
('ELEC_NUTBAM','Nút bấm & phím','ELEC_NHOM_CAUTAO','ngành: Điện tử',
 'Nút vật lý, phím, núm xoay của thiết bị: độ nhạy, độ rơ, độ lỏng, cảm giác bấm.',
 'Nút nguồn, nút âm lượng, nút home, phím bấm, núm xoay, cần gạt; nút lỏng, rơ, kẹt, bấm êm hoặc cứng, nút cảm ứng trên tai nghe nhạy hay không.',
 'Lắp ráp chung lỏng lẻo, khe hở (ELEC_HOANTHIEN); thao tác dễ/khó chung (UNI_DESUDUNG); màn hình cảm ứng (ELEC_MANHINH, ELEC_HIEUNANG); nút thiếu hoặc hỏng khi nhận (UNI_LOI).',
 'ELEC_HOANTHIEN; UNI_DESUDUNG','nút bấm; nút nguồn; nút bên; phím; núm; bấm; cần gạt; nút cảm ứng; nút âm lượng',
 r'(nút bấm|nút nguồn|nút bên|nút âm lượng|nút home|phím|núm|cần gạt|bấm)','DT'),
('FASH_HOATIET','Họa tiết, hình in & nhãn mác','FASH_NHOM_NGOAIHINH','ngành: Thời trang',
 'Họa tiết, hình in, hình thêu, logo, tem mác trên sản phẩm: đẹp, rõ, bền hay bong tróc.',
 'Họa tiết, hình in, in hình, hình thêu, logo, chữ in, tem mác, nhãn mác, tag; in bị bong tróc hoặc phai; họa tiết đúng hoặc khác hình.',
 'Màu nền, độ đậm nhạt (FASH_MAUSAC); kiểu dáng, form (FASH_KIEUDANG); đường may, khóa, cúc (FASH_DUONGMAY); in sai so với mô tả đã đặt (UNI_DUNGMOTA); nhãn mác thật hay giả (UNI_CHINHHANG).',
 'FASH_KIEUDANG; FASH_MAUSAC','họa tiết; hình in; in hình; hình thêu; thêu; logo; chữ in; tem mác; nhãn mác; mác; bong tróc',
 r'(họa tiết|hình in|in hình|hình thêu|thêu|logo|chữ in|tem mác|nhãn mác|\bmác\b|bong tróc)','TT'),
('FASH_DUNGFORM','Độ đứng form','FASH_NHOM_VAI','ngành: Thời trang',
 'Khả năng giữ nguyên hình dáng của sản phẩm khi mặc hoặc đội: đứng form, cứng cáp hay mềm oặt, xẹp, méo.',
 'Đứng form, giữ form, cứng cáp (mũ, cổ áo, cạp quần), mềm oặt, xẹp, méo, nhăn nhúm mất dáng, không đứng dáng, vành mũ cứng hoặc mềm, cổ tất co hoặc nhão giữ dáng.',
 'Loại vải, mềm mịn thô (FASH_CHATLIEU); dày mỏng (FASH_DODAY); giãn, bai, nhão sau nhiều lần giặt (UNI_DOBEN); form kiểu dáng thiết kế rộng hay ôm (FASH_KIEUDANG).',
 'FASH_KIEUDANG; FASH_CHATLIEU; UNI_DOBEN','đứng form; giữ form; đứng dáng; cứng cáp; mềm oặt; xẹp; méo; không đứng; form cứng',
 r'(đứng form|đứng dáng|giữ form|giữ dáng|cứng cáp|mềm oặt|xẹp|méo|không đứng)','TT')]
files={'HAT_DienTu_Final':['ELEC_PHANMEM','ELEC_NUTBAM'],'HAT_ThoiTrang_Final':['ELEC_PHANMEM','ELEC_NUTBAM','FASH_HOATIET','FASH_DUNGFORM']}
dom={'DT':pd.read_excel('data/final/do_dien_tu_final.xlsx'),'TT':pd.read_excel('data/final/thoi_trang_final.xlsx')}
info={}
for n in NEW:
    g=re.compile(n[9],re.I); df=dom[n[10]]
    L=[(rid,unicodedata.normalize('NFC',t)) for rid,t in zip(df.review_id,df['Nội dung chuẩn hoá']) if isinstance(t,str) and g.search(t)]
    info[n[0]]=(len(L),L[:0])
    print(n[0],len(L),[t[:80] for _,t in L[:3]])
def copystyle(src,dst):
    for a,b in zip(src,dst):
        b.font=cp(a.font);b.fill=cp(a.fill);b.border=cp(a.border);b.alignment=cp(a.alignment);b.number_format=a.number_format
for f,ids in files.items():
    wb=openpyxl.load_workbook(f'data/processed/{f}.xlsx'); t=wb['Taxonomy']; c=wb['Cây']
    nc=t.max_column
    for n in NEW:
        if n[0] not in ids: continue
        # Taxonomy: insert after last child of parent (or after parent)
        rows={r[0].value:r[0].row for r in t.iter_rows(min_row=4)}
        par=rows[n[2]]; last=par
        for r in t.iter_rows(min_row=4):
            if r[3].value==n[2]: last=max(last,r[0].row)
        t.insert_rows(last+1); src=t[last]
        vals={0:n[0],1:n[1],2:n[4],3:n[2],4:n[3],5:'sản phẩm',6:'có',7:n[5],8:n[6],9:'đề xuất',10:'v0.3',11:n[7],13:n[8],15:t[rows[n[2]]][15].value+1 if isinstance(t[rows[n[2]]][15].value,int) else None}
        for i,v in vals.items(): t.cell(last+1,i+1,v)
        copystyle(src,t[last+1])
        for col in range(17,t.max_column+1):
            h=str(t.cell(3,col).value or '')
            if h.endswith('tần_suất') or 'n_unique' in h or '%N2' in h: t.cell(last+1,col,'chờ gán nhãn')
            if h.endswith('_cờ'): t.cell(last+1,col,'nút đề xuất v0.3')
        # Cây
        crow={r[2].value:r[0].row for r in c.iter_rows(min_row=4)}
        p=crow[n[2]]; lv=c.cell(p,1).value+1
        ins=p+1
        while ins<=c.max_row and isinstance(c.cell(ins,1).value,int) and c.cell(ins,1).value>=lv: ins+=1
        c.insert_rows(ins); copystyle(c[ins-1],c[ins])
        c.cell(ins,1,lv); c.cell(ins,2,'    '*lv+'• '+n[1]+' (đề xuất)'); c.cell(ins,3,n[0])
        for col in range(4,c.max_column+1): c.cell(ins,col,'chờ gán nhãn' if col in (4,8) else None)
    wb.save(f'data/processed/{f}.xlsx'); print('saved',f)
