import openpyxl,pickle,re,pandas as pd,unicodedata
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
S='C:/Users/quang/AppData/Local/Temp/claude/s/536107367659/scratchpad'
def nfc(s): return unicodedata.normalize('NFC',str(s))
def load(f):
    ws=openpyxl.load_workbook(f'data/processed/{f}.xlsx')['Taxonomy']
    hdr=[c.value for c in ws[3]]
    return {r[0]:r for r in ws.iter_rows(min_row=4,values_only=True) if r[0]},hdr
dt,hdr=load('HAT_DienTu_Final'); tt,_=load('HAT_ThoiTrang_Final')
print(hdr)
H=hdr
ix={h:i for i,h in enumerate(H)}
wb=openpyxl.Workbook()
hf=PatternFill('solid',fgColor='1F4E78'); gf={'chung':'E2EFDA','ELEC':'DDEBF7','FASH':'FCE4D6'}
def sheet(ws,head,rows,widths,fills=None):
    ws.append(head)
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=hf; c.alignment=Alignment(wrap_text=True,vertical='center')
    for i,r in enumerate(rows):
        ws.append(r)
        if fills and fills[i]:
            for c in ws[ws.max_row]: c.fill=PatternFill('solid',fgColor=fills[i])
    for i,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='C2'; ws.auto_filter.ref=ws.dimensions
def level(k,tree):
    d=0
    while k!='ROOT': k=tree[k][ix['parent_id']] if 'parent_id' in ix else tree[k][3]; d+=1
    return d
# find column names
col=lambda n:[i for i,h in enumerate(H) if h and n in str(h)]
print({h:i for i,h in enumerate(H)})

# --- Sheet 1: định nghĩa nút
kind=lambda r:('Khung/nhóm (không gán nhãn)' if r[6]!='có' else 'Lá (gán nhãn)')
rows=[];fills=[];diffs=[]
order=list(tt.keys())+[k for k in dt if k not in tt]
for k in order:
    a,b=dt.get(k),tt.get(k); r=b or a
    tree='Cả hai cây' if a and b else ('Chỉ Điện tử' if a else 'Chỉ Thời trang')
    changed=''
    if a and b:
        d=[H[i] for i in (1,2,3,4,6,7,8) if a[i]!=b[i]]
        if d: changed='Thời trang sửa/mở rộng: '+', '.join(d); diffs.append((k,d))
    sc=str(r[4]); f=gf['ELEC'] if k.startswith('ELEC') else gf['FASH'] if k.startswith('FASH') else gf['chung']
    rows.append([k,r[1],tree,r[3],level(k,tt if b else dt),sc,kind(r),r[2],r[7],r[8],r[11] or '',r[13] or '',r[14] or '',
      (a[16] if a else ''),(a[17] if a else ''),(a[18] if a else ''),(b[20] if b else ''),(b[21] if b else ''),(b[22] if b else ''),changed]);fills.append(f)
ws=wb.active; ws.title='Định_nghĩa_nút'
sheet(ws,['aspect_id','Tên nút','Thuộc cây','Nút cha','Cấp','Phạm vi','Loại nút','Định nghĩa (nút này là gì)','Gồm (in_scope)','Không gồm (out_of_scope)','Dễ nhầm với','Từ khóa/aliases','UID minh họa','ĐT: số dòng','ĐT: uid','ĐT: %N2','TT: số dòng','TT: uid','TT: %N2','Khác biệt giữa 2 cây'],rows,[22,26,13,20,5,16,16,50,50,50,22,40,18,9,9,8,9,9,8,30],fills)
print('nodes',len(rows),'diffs',diffs)
# --- Sheet 2: cấu trúc cây
ws2=wb.create_sheet('Cây_phân_cấp')
def tree_rows(tr,tag):
    ch={}
    for k,r in tr.items(): ch.setdefault(r[3],[]).append(k)
    out=[]
    def walk(k,d):
        out.append([tag,'    '*d+k,tr[k][1],d,'Lá' if tr[k][6]=='có' else 'Nhóm'])
        for c in ch.get(k,[]): walk(c,d+1)
    walk('ROOT',0); return out
sheet(ws2,['Cây','Nút (thụt lề theo cấp)','Tên','Cấp','Loại'],tree_rows(dt,'Điện tử')+tree_rows(tt,'Thời trang'),[14,46,40,6,8])
# --- Sheet 3: ứng viên nút bị sót
cand=pickle.load(open(S+'/cand.pkl','rb'))
V={ # verdict, tên đề xuất, cha đề xuất, lý do
'SAN':('Không thêm nút','—','—','Chủ yếu là câu mẫu “hình ảnh/video chỉ mang tính chất nhận xu” và “giá sập sàn”: là nhiễu/ngoài đối tượng (đã ghi ở Báo_cáo mục f: 9 uid về sàn Shopee). Nếu muốn giữ: cần đối tượng mới OBJ_SAN (HAT-10).'),
'THUONGHIEU':('Đã phủ','—','GENERAL_SANPHAM / UNI_CHINHHANG','Đa số là “chính hãng” (UNI_CHINHHANG). Nhắc tên hãng đơn thuần chưa phải khía cạnh riêng.'),
'ANTOAN':('Nhiễu từ khóa','—','—','Khớp “nổi/an toàn…” sai ngữ cảnh; ca thật (dị ứng, pin phồng) rất ít (đã ở danh sách ngoại lệ V6).'),
'SOSANH':('Đã phủ','—','UNI_GIA','“So với giá/ngoài tiệm” thuộc UNI_GIA; so sánh với đời khác hiếm.'),
'BANLAI':('Dưới ngưỡng','—','—','≤2 dòng.'),
'DOITRA':('Đã phủ','—','UNI_BAOHANH','Nút đã có đủ in_scope đổi trả/hoàn tiền.'),
'HOADON':('Đã phủ (có thể bổ sung in_scope)','—','UNI_DICHVU / UNI_CHINHHANG','Xuất hóa đơn đã nằm trong in_scope UNI_DICHVU.'),
'CHUANBI':('Đã phủ','—','UNI_GIAOHANG','Shop chuẩn bị hàng tính vào thời gian giao (đã ghi trong out_of_scope).'),
'HANGCU':('Nhiễu từ khóa','—','UNI_CHINHHANG','Khớp “cũng/đã dùng” sai; hàng cũ thật đã thuộc UNI_CHINHHANG.'),
'PHANMEM':('ỨNG VIÊN: xem xét tách','ELEC_PHANMEM (Phần mềm & hệ điều hành)','ELEC_NHOM_TINHNANG','Hiện nằm trong ELEC_TINHNANG (ứng dụng, hệ điều hành). Nếu thấy lá TINHNANG quá rộng, tách riêng.'),
'NUTBAM':('ỨNG VIÊN: xem xét','ELEC_NUTBAM (Nút bấm & phím)','ELEC_NHOM_CAUTAO','Hiện chưa có nút rõ: dễ lẫn vào ELEC_HOANTHIEN (lỏng lẻo) hoặc UNI_DESUDUNG.'),
'CONGSAC':('Đã phủ một phần','—','UNI_PHUKIEN / ELEC_KETNOI','Cổng/cáp: chưa có nút riêng; lượng không lớn.'),
'BAOMAT':('Dưới/gần ngưỡng','ELEC_BAOMAT','ELEC_NHOM_TINHNANG','14 dòng; “vân tay” phần lớn là “dính vân tay” (màn bẩn) thuộc ELEC_MANHINH.'),
'CAMUNG':('Đã phủ','—','ELEC_HIEUNANG / ELEC_TINHNANG','Cảm ứng nhạy ở HIEUNANG; “bút” (Pencil) ở TINHNANG. Có thể tách ELEC_BUT nếu cần.'),
'LOA':('Đã phủ','—','ELEC_AMTHANH','Loa nằm trong ELEC_AMTHANH.'),
'DOTRE':('Dưới ngưỡng','—','ELEC_KETNOI','10 dòng.'),
'MANHINHPK':('ỨNG VIÊN: xem xét','—','UNI_PHUKIEN / UNI_DONGGOI','Phần lớn là “bảo vệ/chống sốc” của đóng gói → UNI_DONGGOI; ốp/dán màn bán kèm đã thuộc UNI_QUATANG/PHUKIEN.'),
'DENLED':('Dưới ngưỡng','—','ELEC_TINHNANG','Đa số là “đèn flash/led” hiếm.'),
'XUATXU':('Đã phủ','—','UNI_CHINHHANG','Mã RA/A, VN/A đã có trong in_scope UNI_CHINHHANG.'),
'TUOITHO':('Đã phủ','—','ELEC_PIN','Chai pin đã thuộc ELEC_PIN.'),
'GIATUI':('Đã phủ','—','UNI_DOBEN / FASH_CHATLIEU','Giặt: co rút/ra màu đã thuộc UNI_DOBEN, FASH_CHATLIEU. Ra màu/lem màu có thể thêm vào in_scope FASH_MAUSAC.'),
'HOATIET':('ỨNG VIÊN: nên thêm','FASH_HOATIET (Họa tiết, hình in & logo)','FASH_NHOM_NGOAIHINH','Hình in, thêu, logo, tem mác hiện chưa có nút; đang bị gán lẫn FASH_KIEUDANG. Khoảng 60 dòng, cần thêm ở TT.'),
'TONDANG':('Đã phủ','—','FASH_KIEUDANG','“Lên dáng/tôn dáng” đã có trong in_scope FASH_KIEUDANG.'),
'PHOIDO':('Đã phủ','—','FASH_KIEUDANG','“Dễ phối đồ” đã trong in_scope; ngữ cảnh dùng (đi làm, đi biển) chưa có nút riêng.'),
'CODAN':('Đã phủ','—','FASH_CHATLIEU / UNI_DOBEN','Co giãn ở FASH_CHATLIEU; giãn/bai dão ở UNI_DOBEN.'),
'LOTLOT':('Nhiễu từ khóa','—','FASH_DUONGMAY / FASH_KIEUDANG','Khớp “túi/lót/đế/cổ” lẫn từ thông thường; chi tiết cấu tạo (túi, cổ, cạp) đã ở KIEUDANG/DUONGMAY.'),
'LOHONG':('Đã phủ','—','FASH_DODAY','Lộ/xuyên thấu đã ở in_scope FASH_DODAY.'),
'TRUOT':('Đã phủ','—','FASH_VUAVAN','Tuột/bám chân đã trong in_scope FASH_VUAVAN.'),
'DOCUNG':('ỨNG VIÊN: xem xét','FASH_DUNGFORM (Độ đứng form)','FASH_NHOM_VAI','Đứng form/cứng cáp (mũ, cổ áo) nằm giữa FASH_CHATLIEU và FASH_KIEUDANG; chưa có chỗ rõ.'),
'PHUHOP':('Nhiễu từ khóa','—','FASH_VUAVAN','Khớp “nam/nữ/bé” trong ngữ cảnh chung. Đối tượng phù hợp không phải khía cạnh riêng.'),
'KHOAKEO':('Đã phủ','—','FASH_DUONGMAY','Khóa kéo/cúc đã thuộc FASH_DUONGMAY (nhiễu “khóa học”).'),
}
ws3=wb.create_sheet('Nút_có_thể_bị_sót')
rows=[];fills=[]
for cid,name,d,n,near,ex in cand:
    v=V[cid]; rows.append([cid,name,'Điện tử' if d=='DT' else 'Thời trang',n,v[0],v[1],v[2],v[3],' || '.join(ex[:3])])
    fills.append('FFF2CC' if v[0].startswith('ỨNG VIÊN') else None)
sheet(ws3,['Mã ứng viên','Khía cạnh tìm thấy','Dữ liệu','Số dòng khớp từ khóa (cận trên, chưa duyệt tay)','Kết luận','Tên nút đề xuất','Nút hiện phủ / cha gợi ý','Lý do','Ví dụ trích'],rows,[12,40,10,14,24,34,32,60,80],fills)
# --- Sheet 4: độ phủ
ws4=wb.create_sheet('Độ_phủ_&_ghi_chú')
for r in [
['Phạm vi quét','data/final/do_dien_tu_final.xlsx (5.777 dòng) và thoi_trang_final.xlsx (5.724 dòng), cột “Nội dung chuẩn hoá”; bỏ câu mẫu “hình ảnh/video chỉ mang tính chất nhận xu/minh họa”.'],
['Điện tử','5.041 dòng đủ dài (≥4 từ): 4.622 (91,7%) chứa ≥1 alias của nút lá ELEC_*/UNI_*/GENERAL_*; 419 dòng không khớp alias nào.'],
['Thời trang','5.066 dòng đủ dài: 4.787 (94,5%) chứa ≥1 alias của nút lá FASH_*/UNI_*/GENERAL_*; 279 dòng không khớp.'],
['Từ nổi bật ở phần không khớp','Chủ yếu là câu mẫu nhận xu, “chất lượng” (chung), “chưa biết/chờ xem” (UNI_DOBEN dạng kỳ vọng), “đúng mô tả/đặt X giao Y” (UNI_DUNGMOTA), “tuyệt vời/xịn/đáng mua” (GENERAL). Không thấy khía cạnh mới vượt ngưỡng nào ngoài các ứng viên ở sheet Nút_có_thể_bị_sót.'],
['Kết luận','Cả hai cây gần như bão hòa. Ứng viên đáng cân nhắc: FASH_HOATIET (họa tiết/hình in/logo/tem mác), FASH_DUNGFORM (độ đứng form), ELEC_NUTBAM (nút/phím), ELEC_PHANMEM (tách từ TINHNANG). Các mục khác đã có nút phủ hoặc là nhiễu.'],
['Giới hạn','Quét bằng từ khóa (regex) nên số đếm là cận trên, chưa đọc tay từng dòng; cần người nghiên cứu duyệt trước khi thêm nút (HAT-11: nút chung bị đóng băng; chỉ thêm ELEC_*/FASH_*).'],
['Lưu ý khác biệt 2 cây','Ở file Thời trang, một số nút chung (UNI_DESUDUNG, UNI_PHUKIEN, UNI_DUNGMOTA, UNI_DOBEN, ELEC/FASH_DUONGMAY…) có định nghĩa mở rộng so với file Điện tử, trái V7 “đóng băng”; xem cột “Khác biệt giữa 2 cây” ở Định_nghĩa_nút. Báo_cáo TT mục f vẫn nói “CHƯA sửa chữ nào”: cần thống nhất.']]: ws4.append(r)
ws4.column_dimensions['A'].width=28; ws4.column_dimensions['B'].width=130
for row in ws4.iter_rows():
    row[0].font=Font(bold=True)
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')


# sync note + drop diff column
for r in ws4.iter_rows():
    if r[0].value=='Lưu ý khác biệt 2 cây':
        r[0].value='Đồng bộ 2 cây'; r[1].value='51 nút dùng chung có nội dung giống hệt nhau ở hai file; định nghĩa các nút UNI_* đã gồm phần mở rộng cho thời trang, trong khi mục (f) Báo_cáo Thời trang vẫn ghi “đề xuất, chưa sửa”: nên cập nhật báo cáo cho khớp.'
    if r[0].value=='Kết luận':
        r[1].value='Đã thêm 4 nút ứng viên (v0.3, trạng thái “đề xuất”): ELEC_PHANMEM, ELEC_NUTBAM (cả 2 cây), FASH_HOATIET, FASH_DUNGFORM (cây Thời trang). Rà soát thêm: các khía cạnh còn lại đều đã có nút phủ, dưới ngưỡng hoặc là nhiễu; chỉ còn 1 mục đáng theo dõi là thương hiệu/uy tín hãng (ELEC ~ vài chục dòng, TT 12 dòng) nhưng đang được GENERAL_SANPHAM/UNI_CHINHHANG phủ nên chưa thêm. Bổ sung in_scope thay vì thêm nút: ELEC_KETNOI (sóng, SIM, 4G/5G), UNI_DUNGMOTA (cổ cao/cổ trung, đặt X giao Y đã có).'
ws.delete_cols(20)
# ví dụ thật từ Minh_chứng
ex={}
for f in ['HAT_DienTu_Final','HAT_ThoiTrang_Final']:
    m=openpyxl.load_workbook(f'data/processed/{f}.xlsx')['Minh_chứng']
    for r in m.iter_rows(min_row=4,values_only=True):
        if r[0] and r[5]: ex.setdefault(r[0],[]).append(f"[{r[3]}] "+str(r[5]).replace(chr(10),' ')[:160])
ws5=wb.create_sheet('Quy_tắc_gán_nhãn',1)
rows=[];fl=[]
for k in order:
    r=tt.get(k) or dt.get(k)
    if r[6]!='có':
        rows.append([k,r[1],'Nhóm/khung (không gán nhãn)',r[2],'Chỉ tổng hợp các nút con: '+str(r[7]),'—','']); 
    else:
        seen=[];
        for e in ex.get(k,[]):
            if e not in seen: seen.append(e)
        rows.append([k,r[1],'Lá',r[2],'GÁN khi câu nói tới: '+str(r[7]),'KHÔNG gán (chuyển nút khác): '+str(r[8]),chr(10).join(seen[:3])])
    fl.append('E2EFDA' if not k[:4] in('ELEC','FASH') else ('DDEBF7' if k.startswith('ELEC') else 'FCE4D6'))
sheet(ws5,['aspect_id','Tên nút','Loại','Ý nghĩa của nút','Quy vào nút này khi','Không quy vào nút này','Câu ví dụ thật (uid)'],rows,[22,26,12,50,60,60,70],fl)
wb.move_sheet(ws5,0)
wb.save('outputs/HAT_Dinh_nghia_nut.xlsx'); print('saved',wb.sheetnames,len(rows))
