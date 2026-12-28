import openpyxl,re,pandas as pd,collections,pickle,unicodedata
def nfc(s): return unicodedata.normalize('NFC',str(s))
wb=openpyxl.load_workbook('data/processed/HAT_ThoiTrang_Final.xlsx')
nodes={}
for r in wb['Taxonomy'].iter_rows(min_row=4,values_only=True):
    if r[0]: nodes[r[0]]=dict(name=r[1],assign=r[6]=='có',alias=[a.strip().lower() for a in str(r[13] or '').split(';') if a.strip()],inn=str(r[7] or ''),df=str(r[2] or ''))
dom={'DT':pd.read_excel('data/final/do_dien_tu_final.xlsx'),'TT':pd.read_excel('data/final/thoi_trang_final.xlsx')}
def pat_for(domain):
    al={}
    for k,v in nodes.items():
        if not v['assign']: continue
        if domain=='DT' and k.startswith('FASH'): continue
        if domain=='TT' and k.startswith('ELEC'): continue
        for a in v['alias']: al.setdefault(a,[]).append(k)
    return al
BOILER=re.compile(r'hình ảnh (chỉ )?mang tính chất (minh họa|nhận xu)[^.,!]*',re.I)
STOP=set('và là có không rất cũng thì mà của cho nhưng nên này đó với được các những một ở như khi để đã sẽ lại còn nhé nha ạ ơi luôn lắm quá nữa hơn vậy thôi cái con mình tôi shop mọi người tốt ok đẹp ổn hàng sản phẩm giao nhanh ủng hộ mua sao thấy đang bị chưa chứ hay cứ tại vì nếu thế nào gì ra vào lên xuống trong ngoài trên dưới sau trước rồi nói chung giờ hơi khá siêu cực kỳ xin cảm ơn hài lòng 5 sao ưng ý yêu thích vui vẻ'.split())
out={}
for d,df in dom.items():
    al=pat_for(d); rx=re.compile(r'(?<!\w)('+'|'.join(re.escape(a) for a in sorted(al,key=len,reverse=True))+r')(?!\w)',re.I)
    texts=[(rid,nfc(BOILER.sub('',t)).strip()) for rid,t in zip(df.review_id,df['Nội dung chuẩn hoá']) if isinstance(t,str)]
    unc=[];cov=0
    for rid,t in texts:
        toks=re.findall(r'\w+',t.lower())
        if len(toks)<4: continue
        if rx.search(t.lower()): cov+=1
        else: unc.append((rid,t))
    print(d,'rows',len(df),'substantive',cov+len(unc),'có từ khóa nút',cov,'chưa khớp',len(unc))
    c1=collections.Counter(); c2=collections.Counter()
    for rid,t in unc:
        toks=[w for w in re.findall(r'\w+',t.lower()) if not w.isdigit()]
        s=set(w for w in toks if w not in STOP and len(w)>1); c1.update(s)
        s2=set(' '.join(p) for p in zip(toks,toks[1:]) if p[0] not in STOP or p[1] not in STOP); c2.update(s2)
    print(' uni:',[(w,n) for w,n in c1.most_common(70)])
    print(' bi:',[(w,n) for w,n in c2.most_common(50)])
    out[d]=unc
pickle.dump(out,open(r'C:/Users/quang/AppData/Local/Temp/claude/s/536107367659/scratchpad/unc.pkl','wb'))
