import openpyxl,re,random,pandas as pd,unicodedata
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
random.seed(2026)
nfc=lambda s:unicodedata.normalize('NFC',str(s))
nodes={}
for r in openpyxl.load_workbook('data/processed/HAT_ThoiTrang_Final.xlsx')['Taxonomy'].iter_rows(min_row=4,values_only=True):
    if r[0] and r[6]=='có': nodes[r[0]]=(r[1],[a.strip().lower() for a in str(r[13] or '').split(';') if a.strip()])
D={'DT':'do_dien_tu_final','TT':'thoi_trang_final'}
BAD=re.compile(r'nhận xu|mang tính chất|minh họa',re.I)
TOTAL={'DT':500,'TT':500}; NONE_N=20
out=[];alloc=[]
for d,f in D.items():
    df=pd.read_excel(f'data/final/{f}.xlsx')
    ids=[k for k in nodes if not (d=='DT' and k.startswith('FASH')) and not (d=='TT' and k.startswith('ELEC'))]
    rx={k:re.compile(r'(?<!\w)('+'|'.join(re.escape(a) for a in sorted(nodes[k][1],key=len,reverse=True))+r')(?!\w)',re.I) for k in ids}
    rows={};seen=set()
    for _,r in df.iterrows():
        t=r['Nội dung chuẩn hoá']
        if not isinstance(t,str): continue
        t=nfc(t).replace('\n',' ').strip(); n=len(t.split()); key=re.sub(r'\W+',' ',t.lower())
        if n<5 or n>80 or BAD.search(t) or key in seen: continue
        seen.add(key)
        m={k:rx[k].findall(t.lower()) for k in ids if rx[k].search(t.lower())}
        rows[r['review_id']]=dict(id=r['review_id'],prod=r['product'],star=r['Số sao'],text=t,m=m)
    cand={k:[i for i,v in rows.items() if k in v['m']] for k in ids}
    avail={k:len(v) for k,v in cand.items()}
    cap=TOTAL[d]-NONE_N
    base=12; rem=cap-base*len(ids)
    w={k:avail[k]**0.5 for k in ids}; sw=sum(w.values())
    target={k:min(avail[k],base+rem*w[k]/sw) for k in ids}
    cov={k:0 for k in ids}; sel={}
    while len(sel)<cap:
        open_=[k for k in ids if any(i not in sel for i in cand[k]) and cov[k]<target[k]]
        if not open_:
            nt={k:min(avail[k],target[k]*1.3+1) for k in ids}
            if all(nt[k]<=target[k] for k in ids): break
            target=nt; continue
        k=min(open_,key=lambda k:cov[k]/target[k])
        pool=[i for i in cand[k] if i not in sel]
        pool.sort(key=lambda i:(len(rows[i]['m']),random.random()))
        pick=random.choice(pool[:max(5,len(pool)//3)])
        sel[pick]=k
        for kk in rows[pick]['m']: cov[kk]+=1
    # không khớp nút nào
    none=[i for i,v in rows.items() if not v['m'] and i not in sel]; random.shuffle(none)
    for i in none[:NONE_N]: sel[i]='(không khớp nút nào)'
    for i,k in sel.items():
        v=rows[i]
        out.append([v['id'],d,v['prod'],v['star'],v['text'],k,'; '.join(f'{x}' for x in v['m']) or '',
          '; '.join(f"{x}: {', '.join(sorted(set(a.lower() for a in v['m'][x])))}" for x in v['m']),'','','',''])
    for k in ids: alloc.append([k,nodes[k][0],d,avail[k],round(target[k]),cov[k],sum(1 for i,kk in sel.items() if kk==k)])
    print(d,len(sel),min(cov.values()),sorted(cov.items(),key=lambda x:x[1])[:4])
random.shuffle(out)
for n,r in enumerate(out,1): r.insert(0,f'GOLD-{n:04d}')
wb=openpyxl.Workbook(); hf=PatternFill('solid',fgColor='1F4E78')
def put(ws,head,rows,wd):
    ws.append(head)
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=hf; c.alignment=Alignment(wrap_text=True)
    for r in rows: ws.append(r)
    for i,w in enumerate(wd,1): ws.column_dimensions[get_column_letter(i)].width=w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
put(wb.active,['gold_id','Dữ liệu','product','review_id','Số sao','Nội dung chuẩn hoá','Nút được chọn để phủ','Các nút gợi ý (từ khóa)','Từ khóa khớp','Nhãn nút (gold) - người gán điền','Cảm xúc từng nút (+/0/-)','Người gán','Ghi chú'],
    [[r[0],r[2],r[3],r[1],r[4],r[5],r[6],r[7],r[8],r[9],r[10],r[11],r[12]] for r in out],[10,8,9,12,6,70,22,34,44,26,20,10,25])
wb.active.title='Gold_candidates'
put(wb.create_sheet('Phân_bổ_theo_nút'),['aspect_id','Tên nút','Dữ liệu','Số dòng khớp từ khóa trong kho','Chỉ tiêu','Số mẫu phủ nút (đa nhãn)','Số mẫu chọn riêng cho nút'],alloc,[22,30,8,16,8,14,14])
g=wb.create_sheet('Hướng_dẫn')
for r in [['Mục đích','Tập ứng viên gold: 1.000 comment chọn phân tầng theo nút lá của 2 cây HAT (500 Điện tử, 500 Thời trang).'],
['Cách chọn','Mỗi nút lá có chỉ tiêu tối thiểu 12 mẫu, phần còn lại chia theo căn bậc hai số dòng khớp. Mỗi lượt chọn nút đang thiếu nhất; ưu tiên comment ít nút gợi ý (nhãn rõ), bỏ trùng, 5–80 từ, bỏ câu mẫu nhận xu. 40 mẫu không khớp nút nào để kiểm OUT_OF_TAXONOMY.'],
['Lưu ý','Nút gợi ý chỉ dựa từ khóa (aliases), có thể sai/thiếu: người gán phải đọc và điền nhãn thật ở cột J. Comment đa nhãn được tính cho mọi nút gợi ý của nó. 4 nút v0.3 (PHANMEM, NUTBAM, HOATIET, DUNGFORM) là nút đề xuất.'],
['Giới hạn','Chọn theo từ khóa nên thiên lệch về câu có từ khóa; câu ngầm ý (không từ khóa) ít xuất hiện. Cần gán 2 người + tính kappa theo quy tắc dự án.']]: g.append(r)
g.column_dimensions['A'].width=14; g.column_dimensions['B'].width=130
for row in g.iter_rows():
    row[0].font=Font(bold=True)
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
wb.save('outputs/Gold_dataset_candidates_1000.xlsx'); print(len(out))
