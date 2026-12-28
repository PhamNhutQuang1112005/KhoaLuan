# BỘ QUY CHUẨN XÂY DỰNG HIERARCHICAL ASPECT TAXONOMY

*HAT-ABSA v1.1 | Áp dụng cho bài toán Aspect-Based Sentiment Analysis*

**Mục đích tài liệu.** Quy định các nguyên tắc thiết kế, mô tả, kiểm định và quản lý phiên bản taxonomy phân cấp khía cạnh phục vụ nghiên cứu ABSA trong miền thương mại điện tử. Đây là bộ quy chuẩn nội bộ đề xuất cho nghiên cứu, không phải tiêu chuẩn quốc tế bắt buộc duy nhất. Phiên bản 1.1 bổ sung các quy định để áp dụng cho khóa luận: bài toán phân tích cảm xúc theo hạng mục khía cạnh (ACSA) đa nhãn, taxonomy gồm phần khía cạnh chung và phần theo ngành hàng, và đánh giá chéo ngành hàng (xem Phụ lục A và Phụ lục B).

## 1. Phạm vi và mục tiêu

- Phân loại các khía cạnh được đề cập trong nội dung đánh giá thương mại điện tử.
- Tổ chức khía cạnh thành cấu trúc phân cấp có ý nghĩa ngữ nghĩa.
- Chuẩn hóa việc gán nhãn để người gán nhãn và LLM có thể áp dụng nhất quán.
- Hỗ trợ xây dựng dữ liệu huấn luyện và đánh giá mô hình ABSA.
- Cho phép mở rộng taxonomy có kiểm soát và bảo toàn khả năng truy vết.
- Tách phần khía cạnh chung (universal), dùng được cho mọi ngành hàng, khỏi phần khía cạnh theo ngành hàng (domain-specific), để huấn luyện và kiểm thử chéo ngành hàng trên cùng một không gian nhãn.
- Phân biệt khía cạnh thuộc về sản phẩm với khía cạnh thuộc về người bán hoặc đơn vị vận chuyển, vì đánh giá thương mại điện tử thường hướng tới nhiều đối tượng cùng lúc.

## 2. Quy chuẩn cấu trúc phân cấp

| **Mã** | **Quy định**                                                                                                                                                                                                                                   |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| HAT-01 | Taxonomy phải có một nút gốc duy nhất.                                                                                                                                                                                                         |
| HAT-02 | Trong mô hình cây, mỗi nút ngoài nút gốc phải có đúng một nút cha.                                                                                                                                                                             |
| HAT-03 | Quan hệ cha–con phải thể hiện quan hệ khái niệm tổng quát–cụ thể.                                                                                                                                                                              |
| HAT-04 | Các nút cùng cấp nên có vai trò phân loại và mức độ khái quát tương đối nhất quán.                                                                                                                                                             |
| HAT-05 | Không tạo thêm tầng nếu tầng đó không mang lại ý nghĩa phân loại rõ ràng.                                                                                                                                                                      |
| HAT-06 | Cấu trúc không được có chu trình.                                                                                                                                                                                                              |
| HAT-07 | Phải xác định nút nào được phép gán trực tiếp cho dữ liệu (nút gán nhãn). Tập nút gán nhãn không được chứa cặp nút mà nút này là tổ tiên của nút kia; nút cha chỉ dùng để tổng hợp kết quả từ các nút con.                                     |
| HAT-08 | Nếu một khái niệm có nhiều quan hệ ngữ nghĩa, cần phân biệt quan hệ phân cấp chính với quan hệ tham chiếu phụ.                                                                                                                                 |
| HAT-09 | Mỗi nút phải thuộc đúng một phạm vi: chung (universal) hoặc theo ngành hàng (domain-specific). Nút chung không được nằm dưới nút theo ngành hàng, để phần nút chung luôn lọc ra được thành một cấu trúc hợp lệ và giống nhau ở mọi ngành hàng. |
| HAT-10 | Tầng phân nhóm đầu tiên nên dựa trên đối tượng được đánh giá (sản phẩm, người bán, vận chuyển), vì cùng một đánh giá có thể hướng tới nhiều đối tượng khác nhau.                                                                               |
| HAT-11 | Khi thêm ngành hàng mới, chỉ được thêm nút theo ngành hàng; không sửa, xóa hoặc định nghĩa lại nút chung.                                                                                                                                      |

Lưu ý: Quy tắc mỗi nút có một nút cha áp dụng cho cấu trúc cây. Nếu một nút có nhiều nút cha, cấu trúc đó là đồ thị có hướng không chu trình (DAG), không phải cây thuần túy.

## 3. Quy chuẩn định nghĩa khía cạnh

Mỗi nút taxonomy cần có tối thiểu các trường sau:

| **Trường**        | **Bắt buộc**     | **Mô tả**                                                                                                                     |
|-------------------|------------------|-------------------------------------------------------------------------------------------------------------------------------|
| aspect_id         | Có               | Mã định danh duy nhất và ổn định.                                                                                             |
| aspect_name       | Có               | Tên khía cạnh chuẩn hóa.                                                                                                      |
| definition        | Có               | Định nghĩa rõ phạm vi khái niệm.                                                                                              |
| parent_id         | Có, trừ nút gốc  | Mã nút cha trong cấu trúc cây.                                                                                                |
| scope             | Có               | Phạm vi của nút: chung (universal) hoặc theo ngành hàng (domain-specific); nếu theo ngành hàng thì ghi rõ ngành hàng áp dụng. |
| target_entity     | Có               | Đối tượng được đánh giá: sản phẩm, người bán, vận chuyển hoặc đối tượng khác do taxonomy quy định.                            |
| is_assignable     | Có               | Cho biết nút có được gán trực tiếp cho dữ liệu hay không (HAT-07).                                                            |
| in_scope          | Có               | Các trường hợp thuộc khía cạnh.                                                                                               |
| out_of_scope      | Có               | Các trường hợp không thuộc khía cạnh.                                                                                         |
| positive_examples | Khuyến nghị mạnh | Ví dụ phù hợp với nhãn.                                                                                                       |
| negative_examples | Khuyến nghị mạnh | Ví dụ dễ nhầm nhưng không thuộc nhãn.                                                                                         |
| confusable_with   | Khuyến nghị mạnh | Các nhãn dễ nhầm với nhãn này, kèm quy tắc quyết định chọn nhãn nào (xem mục 4).                                              |
| aliases           | Khuyến nghị      | Các cách diễn đạt tương đương hoặc biến thể.                                                                                  |
| status            | Có               | Trạng thái: thử nghiệm, hoạt động hoặc ngừng sử dụng.                                                                         |
| since_version     | Có               | Phiên bản taxonomy đầu tiên có nút này, phục vụ truy vết (mục 8).                                                             |

### 3.1. Quy tắc đặt tên

- Tên nhãn phải ngắn gọn và thể hiện đúng khái niệm.
- Dùng một quy ước ngôn ngữ nhất quán trong toàn bộ taxonomy. Với khóa luận, aspect_id là mã không dấu (ví dụ ELEC_PIN); aspect_name, định nghĩa và ví dụ dùng tiếng Việt, cùng ngôn ngữ với dữ liệu và hướng dẫn gán nhãn.
- Không tạo nhiều nhãn chỉ vì khác cách viết hoặc từ đồng nghĩa.
- Không dùng nhãn cảm xúc như Tích cực hoặc Tiêu cực (Positive, Negative) làm tên khía cạnh.
- Không dùng tên quá chung như Other hoặc Khác nếu chưa xác định rõ điều kiện sử dụng; riêng nhãn GENERAL phải theo quy định ở mục 4.

Ví dụ: Pin là khía cạnh; Tích cực là nhãn cảm xúc. Hai loại nhãn này phải được quản lý riêng.

## 4. Quy chuẩn phân biệt và xử lý chồng lấn

- Hai nhãn không được khác nhau chỉ bởi cách diễn đạt trong khi cùng phạm vi ngữ nghĩa.
- Một đánh giá có thể được gán nhiều nhãn nếu nội dung thực sự đề cập nhiều khía cạnh.
- Không tạo nhãn con chỉ để lưu các từ đồng nghĩa của nhãn cha.
- Nếu chưa đủ bằng chứng để phân biệt hai nhóm, ưu tiên giữ nhãn chung và chỉ tách khi có căn cứ.
- Với câu phù hợp với nhiều nhãn, mỗi cặp nhãn dễ nhầm phải có quy tắc quyết định ghi trong trường confusable_with (ví dụ: tốc độ giao hàng thuộc đối tượng vận chuyển; thái độ và phản hồi của shop thuộc đối tượng người bán).
- Phải phân biệt bốn tình huống: (a) có ý kiến về khía cạnh đã có nhãn thì gán nhãn đó; (b) có ý kiến chung về sản phẩm hoặc dịch vụ mà không nêu khía cạnh cụ thể thì gán GENERAL; (c) không có ý kiến nào về khía cạnh nào thì tập nhãn rỗng, đây là kết quả hợp lệ chứ không phải lỗi; (d) có ý kiến về khía cạnh nằm ngoài taxonomy thì gắn cờ OUT_OF_TAXONOMY để xem xét cập nhật taxonomy.
- GENERAL chỉ dùng khi không xác định được khía cạnh cụ thể; nếu câu đã nêu khía cạnh cụ thể thì không gán thêm GENERAL cho cùng ý kiến. OUT_OF_TAXONOMY không thuộc tập nhãn của phiên bản đang dùng và được thống kê như một chỉ số độ phủ (mục 5).
- Không ép gán một trường hợp vào nhãn gần nhất khi bằng chứng ngữ nghĩa không đủ.

Ví dụ minh họa:

- “Pin dùng được cả ngày” → PIN (khía cạnh theo ngành hàng Điện tử).
- “Giao hàng quá chậm” → giao hàng (khía cạnh chung, đối tượng vận chuyển); “Shop đóng gói ẩu” → đóng gói (khía cạnh chung, đối tượng người bán).
- “Pin sạc rất lâu mới đầy” và “Pin bị phồng sau một tuần” → giữ trong PIN; chỉ tách thành nhãn riêng (thời gian sạc, an toàn pin) khi mẫu thử cho thấy đủ số lượng và người gán nhãn phân biệt được ổn định.

Các ví dụ chỉ mang tính minh họa; nhãn cuối cùng phải tuân theo định nghĩa và phạm vi của taxonomy được phê duyệt. Tên nhãn trong các ví dụ không phải danh sách nhãn chính thức của khóa luận.

## 5. Quy chuẩn bao phủ dữ liệu

- Kiểm tra taxonomy trên mẫu đánh giá đại diện cho dữ liệu đầu vào; mẫu phải được phân tầng theo ngành hàng, loại sản phẩm và số sao để các khía cạnh của sản phẩm ít đánh giá, hoặc có nhiều đánh giá thấp, vẫn có mặt trong mẫu.
- Ghi nhận các khía cạnh chưa được taxonomy bao phủ.
- Phân biệt trường hợp không đề cập khía cạnh (tập nhãn rỗng) với trường hợp có khía cạnh nhưng thiếu nhãn phù hợp (OUT_OF_TAXONOMY), theo mục 4.
- Thống kê tần suất nhãn để phát hiện nhãn quá hiếm, quá rộng hoặc có thể cần điều chỉnh.
- Báo cáo độ phủ và tần suất riêng cho phần nút chung và cho từng ngành hàng, vì phần nút chung phải đủ dùng ở mọi ngành hàng.
- Nêu rõ ngưỡng tối thiểu số lượt gán cho mỗi nút gán nhãn, đủ để đo độ đồng thuận và F1 theo nhãn; nút dưới ngưỡng được xem xét gộp vào nút cha và chỉ giữ nguyên khi có lý do nghiên cứu được ghi lại.
- Không yêu cầu mọi nhãn có tần suất ngang nhau.
- Không loại bỏ khía cạnh quan trọng chỉ vì tần suất thấp nếu khía cạnh đó có giá trị nghiên cứu.

## 6. Quy chuẩn gán nhãn ABSA

Phải xác định rõ bài toán mà taxonomy phục vụ và phân biệt các khái niệm:

| **Khái niệm**      | **Ý nghĩa**                                                                                                                                                                    |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Aspect category    | Nhãn khái niệm dùng để nhóm các cách diễn đạt tương đương. Trong khóa luận, đây là nhãn đầu ra của bài toán phát hiện hạng mục (ACD), gán đa nhãn trên các nút gán nhãn.       |
| Aspect term        | Từ hoặc cụm từ trong văn bản biểu thị khía cạnh, nếu bài toán có yêu cầu trích xuất. Khóa luận không yêu cầu trích xuất; aspect term chỉ là bằng chứng tham khảo khi gán nhãn. |
| Sentiment polarity | Cảm xúc đối với từng khía cạnh, ví dụ tích cực, tiêu cực hoặc trung tính. Khóa luận dùng ba nhãn này, không có nhãn xung đột.                                                  |

- Một đánh giá có thể chứa nhiều khía cạnh với các cảm xúc khác nhau.
- Đơn vị gán nhãn phải được xác định rõ (đánh giá hoàn chỉnh hoặc câu). Đầu ra là tập cặp (hạng mục, phân cực), mỗi hạng mục chỉ xuất hiện tối đa một lần trong một đơn vị gán nhãn.
- Khi cùng một hạng mục vừa được khen vừa bị chê trong một đơn vị gán nhãn, hướng dẫn phải nêu một cách xử lý duy nhất, vì tập phân cực ba nhãn không có nhãn xung đột. Hướng dẫn cũng phải định nghĩa rõ nhãn trung tính.
- Hướng dẫn gán nhãn phải quy định cách xử lý khía cạnh tường minh và hàm ý. Khía cạnh ẩn (không có từ chỉ khía cạnh, như “Mặc vào hơi chật” thuộc kích cỡ) và cảm xúc hàm ý (không có từ chỉ cảm xúc, như “Pin dùng chưa hết buổi sáng đã hết”) thuộc phạm vi gán nhãn.
- Phải thống nhất cách xử lý phủ định, mỉa mai và trường hợp không xác định được cảm xúc.
- Số sao và các tiêu chí gợi ý sẵn của sàn (cột “Tiêu chí đánh giá”) chỉ là siêu dữ liệu tham khảo; không dùng làm nhãn phân cực hoặc nhãn khía cạnh tham chiếu.
- LLM chỉ được sử dụng các nhãn hợp lệ trong phiên bản taxonomy được cung cấp.
- Kết quả LLM cần được kiểm tra bằng quy tắc cấu trúc và quy trình kiểm định nhãn.

### 6.1. Sử dụng taxonomy trong gán nhãn có hỗ trợ của LLM

- Prompt phải cung cấp đúng phiên bản taxonomy, gồm aspect_id, tên, định nghĩa, in_scope, out_of_scope và ví dụ của các nút gán nhãn.
- Đầu ra của LLM phải có cấu trúc cố định và được kiểm tra tự động với danh sách aspect_id hợp lệ.
- Đầu ra có nhãn không hợp lệ hoặc cờ OUT_OF_TAXONOMY phải được ghi lại để xem xét cập nhật taxonomy; taxonomy không được thay đổi tự động theo đầu ra của LLM.
- Phiên bản taxonomy và phiên bản prompt phải được lưu cùng nhãn do LLM sinh ra.

## 7. Quy chuẩn kiểm định chất lượng

| **Nhóm kiểm định**         | **Nội dung**                                                                                                         |
|----------------------------|----------------------------------------------------------------------------------------------------------------------|
| Structural validity        | Mã nhãn duy nhất; nút cha hợp lệ; không có chu trình.                                                                |
| Semantic validity          | Tên và định nghĩa phản ánh đúng khái niệm.                                                                           |
| Coverage                   | Khả năng bao phủ các khía cạnh trong dữ liệu.                                                                        |
| Distinctness               | Khả năng phân biệt giữa các nhãn.                                                                                    |
| Annotation consistency     | Mức độ nhất quán khi gán nhãn.                                                                                       |
| Practical usability        | Khả năng sử dụng trong gán nhãn của người, trong prompt của LLM và trong huấn luyện mô hình.                         |
| Cross-domain applicability | Phần nút chung đủ dùng cho mọi ngành hàng mà không phải sửa; phần theo ngành hàng không làm thay đổi phần nút chung. |

### 7.1. Chỉ số có thể sử dụng

- Coverage rate: tỷ lệ trường hợp có thể gán vào nhãn hợp lệ theo quy tắc nghiên cứu.
- Tỷ lệ trường hợp cần nhãn dự phòng hoặc chưa xác định.
- Cohen’s Kappa khi có hai người gán nhãn (Krippendorff’s Alpha khi có nhiều hơn hai người hoặc dữ liệu thiếu). Với bài toán đa nhãn, κ tính cho từng nút gán nhãn như một quyết định nhị phân (có hay không được đề cập) rồi lấy trung bình; κ của phân cực chỉ tính trên các cặp (đánh giá, hạng mục) mà cả hai người cùng xác định. Phải nêu rõ tầng taxonomy được dùng.
- Precision, Recall và F1-score để đánh giá dự đoán khía cạnh trên tập có nhãn tham chiếu, báo cáo cả trung bình micro và macro vì dữ liệu mất cân bằng và macro phản ánh rõ hơn các nhãn hiếm.
- Chỉ số đánh giá phân cấp nếu mô hình cần dự đoán ở nhiều tầng.
- Đánh giá chéo ngành hàng chỉ thực hiện trên tập nút chung, vì nút theo ngành hàng không tồn tại ở ngành hàng đích.

Không có một ngưỡng số học duy nhất bắt buộc cho mọi nghiên cứu. Nếu đặt ngưỡng chấp nhận, nghiên cứu phải nêu rõ cơ sở và xem đó là tiêu chí vận hành của đề tài, không mặc nhiên gọi là tiêu chuẩn quốc tế. Ngưỡng vận hành của khóa luận được nêu ở Phụ lục A.

## 8. Quy chuẩn quản lý phiên bản

- Mỗi phiên bản taxonomy phải có mã phiên bản và ngày ban hành.
- Mỗi lần thêm, sửa, gộp, tách hoặc ngừng sử dụng nhãn phải có lý do và lịch sử thay đổi.
- Không tái sử dụng aspect_id cho một khái niệm khác.
- Không âm thầm thay đổi định nghĩa đã được dùng để gán dữ liệu.
- Khi taxonomy thay đổi, phải xác định dữ liệu cũ có cần gán nhãn lại hay không.
- Khi đánh giá mô hình, lưu phiên bản taxonomy tương ứng với dữ liệu huấn luyện và kiểm thử.
- Taxonomy phải được đóng băng trước khi gán nhãn chính thức cho tập Gold; thay đổi sau thời điểm này phải tạo phiên bản mới.
- Phiên bản taxonomy phải được ghi cùng phiên bản hướng dẫn gán nhãn (ví dụ Taxonomy v1.0 đi với Guideline v1.0), vì hướng dẫn được sửa theo kết quả đo độ đồng thuận.
- Thêm ngành hàng mới chỉ tạo phiên bản có thêm nút theo ngành hàng (HAT-11); dữ liệu của các ngành hàng cũ không cần gán nhãn lại.

## 9. Điều kiện nghiệm thu taxonomy

- [ ] Cấu trúc phân cấp hợp lệ về mặt kỹ thuật.
- [ ] Mỗi nhãn có mã định danh và định nghĩa rõ ràng.
- [ ] Tập nút gán nhãn không chứa cặp tổ tiên–hậu duệ; mỗi nút có phạm vi chung hoặc theo ngành hàng, và phần nút chung lọc ra được thành cấu trúc hợp lệ dùng cho cả hai ngành hàng.
- [ ] Các nhãn quan trọng không bị trùng lặp ngữ nghĩa chưa được xử lý.
- [ ] Có định nghĩa chặt cho GENERAL và quy tắc cho tập nhãn rỗng, OUT_OF_TAXONOMY và trường hợp mơ hồ.
- [ ] Đã thử nghiệm gán nhãn trên mẫu thử phân tầng theo ngành hàng, loại sản phẩm và số sao; độ phủ được báo cáo riêng cho phần nút chung và từng ngành hàng.
- [ ] Độ đồng thuận (κ) đạt ngưỡng vận hành, tính ở tầng đã quy định; nếu không đạt thì có ghi nhận việc sửa hướng dẫn và gán nhãn lại.
- [ ] Có báo cáo kiểm định và lịch sử điều chỉnh.
- [ ] Có phiên bản chính thức và hướng dẫn gán nhãn đi kèm.
- [ ] Taxonomy đã được đóng băng trước khi gán nhãn Gold, và prompt của LLM dùng đúng phiên bản đó.

## 10. Quy trình triển khai khuyến nghị

1.  Nghiên cứu tài liệu ABSA và taxonomy có liên quan, gồm các lược đồ có sẵn như khung thực thể–thuộc tính (E#A) của SemEval, làm cơ sở cho cách tiếp cận từ trên xuống.
2.  Khám phá mẫu dữ liệu đã làm sạch để tìm khía cạnh phổ biến, hiếm và mơ hồ, làm cơ sở cho cách tiếp cận từ dưới lên; các tiêu chí gợi ý sẵn của sàn có thể dùng làm nguồn gợi ý nhãn ứng viên.
3.  Xây dựng taxonomy ban đầu gồm phần nút chung và phần theo ngành hàng, kèm định nghĩa và ví dụ.
4.  Thử nghiệm gán nhãn trên một mẫu thử phân tầng theo ngành hàng, loại sản phẩm và số sao, bằng người gán nhãn và/hoặc LLM.
5.  Đánh giá coverage, chồng lấn, tính nhất quán (κ) và sửa taxonomy có ghi nhận; lặp lại bước 4 và 5 nếu chưa đạt ngưỡng vận hành.
6.  Chốt (đóng băng) phiên bản taxonomy trước khi gán nhãn chính thức, rồi mới gán nhãn tập Gold, chạy gán nhãn có hỗ trợ của LLM và đánh giá trên dữ liệu độc lập.

## 11. Những điều không được coi là yêu cầu cứng

- Taxonomy phải có đúng một số tầng cố định.
- Taxonomy phải có số lượng khía cạnh cố định.
- Mỗi nút cha phải có cùng số lượng nút con.
- Phần theo ngành hàng của các ngành hàng khác nhau phải có cùng số nút gán nhãn.
- Mọi nhãn phải xuất hiện với tần suất tương đương.
- Mỗi đánh giá chỉ được có một nhãn khía cạnh.
- LLM phải tự động tạo toàn bộ taxonomy.

Các quyết định này phụ thuộc vào mục tiêu nghiên cứu, dữ liệu và thiết kế thực nghiệm; chúng không phải yêu cầu phổ quát của ABSA.

## 12. Tài liệu tham khảo khởi đầu

1.  Zhang et al. (2023). A Survey on Aspect-Based Sentiment Analysis: Tasks, Methods, and Challenges. IEEE Transactions on Knowledge and Data Engineering. https://doi.org/10.1109/TKDE.2022.3230975
2.  Brauwers & Frasincar (2022). A Survey on Aspect-Based Sentiment Classification. ACM Computing Surveys. https://doi.org/10.1145/3503044
3.  Neuhaus et al. (2013). Towards Ontology Evaluation across the Life Cycle. NIST. https://www.nist.gov/publications/towards-ontology-evaluation-across-life-cycle
4.  Noy & McGuinness (2001). Ontology Development 101: A Guide to Creating Your First Ontology. Stanford Knowledge Systems Laboratory, Technical Report KSL-01-05.
5.  Liu (2012). Sentiment Analysis and Opinion Mining. Morgan & Claypool, Synthesis Lectures on Human Language Technologies.
6.  Pontiki et al. (2015). SemEval-2015 Task 12: Aspect Based Sentiment Analysis. Proceedings of the 9th International Workshop on Semantic Evaluation (SemEval 2015). Association for Computational Linguistics.
7.  Pontiki et al. (2016). SemEval-2016 Task 5: Aspect Based Sentiment Analysis. Proceedings of the 10th International Workshop on Semantic Evaluation (SemEval-2016). Association for Computational Linguistics.
8.  Landis & Koch (1977). The Measurement of Observer Agreement for Categorical Data. Biometrics, 33(1), 159–174.
9.  Artstein & Poesio (2008). Inter-Coder Agreement for Computational Linguistics. Computational Linguistics, 34(4), 555–596.

## Phụ lục A. Thiết lập vận hành cho khóa luận

Các thiết lập dưới đây lấy từ báo cáo và kế hoạch của khóa luận. Mục ghi “Cần chốt” hoặc “Điền sau” chưa có quyết định hoặc số liệu, không được tự suy đoán.

| **Hạng mục**                         | **Thiết lập của khóa luận**                                                                                                                                                                                                                                                       | **Trạng thái**                        |
|--------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| Bài toán                             | ACSA gồm ACD (đa nhãn: một đánh giá có thể có nhiều hạng mục hoặc không có hạng mục nào) và ASC (ba nhãn: tích cực, tiêu cực, trung tính).                                                                                                                                        | Đã chốt                               |
| Đơn vị gán nhãn                      | Một đánh giá hoàn chỉnh.                                                                                                                                                                                                                                                          | Đã chốt                               |
| Ngành hàng và dữ liệu                | Điện tử (iPad, tai nghe không dây, đồng hồ thông minh, sạc dự phòng, điện thoại) và Thời trang (quần, áo, váy, vớ, nón); đánh giá công khai thu thập từ Shopee.                                                                                                                   | Đã chốt                               |
| Cấu trúc taxonomy                    | Phần nút chung (ví dụ giá, giao hàng, đóng gói, dịch vụ người bán) và phần nút theo ngành hàng (ví dụ pin, màn hình; kích cỡ, chất liệu). Đánh giá chéo ngành hàng: huấn luyện trên một ngành hàng, kiểm thử trên ngành hàng còn lại, chỉ trên nút chung.                         | Hướng đã chốt; danh sách nút điền sau |
| Tầng của nút gán nhãn                | [Cần chốt: các nút gán nhãn nằm ở tầng nào của taxonomy]. Báo cáo hiện quy định tầng này ở chương xây dựng dữ liệu.                                                                                                                                                             | Cần chốt                              |
| Tập Gold và người gán nhãn           | Thí điểm 500 mẫu; tập Gold 500 đến 1.000 đánh giá do hai người gán nhãn thủ công.                                                                                                                                                                                                 | Theo kế hoạch                         |
| Ngưỡng đồng thuận                    | Cohen’s κ ≥ 0,70 (mức “đáng kể” theo Landis & Koch, 1977; cao hơn mốc 0,67 của Artstein & Poesio, 2008). κ của ACD tính theo từng nút gán nhãn rồi lấy trung bình; κ của ASC tính trên các cặp cả hai người cùng xác định. Nếu thấp hơn ngưỡng thì sửa hướng dẫn và gán nhãn lại. | Đã chốt                               |
| Cùng hạng mục vừa khen vừa chê       | Cần một cách xử lý duy nhất (ví dụ gán trung tính, hoặc tách hạng mục nếu tình huống này xuất hiện thường xuyên).                                                                                                                                                                 | Cần chốt                              |
| Định nghĩa nhãn trung tính           | Cần nêu rõ nhãn trung tính gồm những trường hợp nào (nêu sự việc không có thái độ rõ ràng, nửa khen nửa chê, hoặc cả hai).                                                                                                                                                        | Cần chốt                              |
| Ngưỡng tối thiểu số lượt gán mỗi nút | [Điền sau khi chạy mẫu thử]                                                                                                                                                                                                                                                     | Điền sau                              |
| Phiên bản                            | Taxonomy v1.0, rồi Guideline v1.0 (sau thí điểm 500 mẫu), rồi Guideline v2.0 (sau khi đo κ). Taxonomy được đóng băng trước khi gán nhãn Gold.                                                                                                                                     | Theo kế hoạch                         |

## Phụ lục B. Lịch sử thay đổi tài liệu

| **Phiên bản** | **Ngày**               | **Thay đổi và lý do**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|---------------|------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| v1.0          | [Điền ngày ban hành] | Phiên bản đầu tiên.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| v1.1          | 23/10/2026             | Mục 2: sửa HAT-07; thêm HAT-09 đến HAT-11 (phạm vi chung và theo ngành hàng, đối tượng được đánh giá, quy tắc mở rộng). Mục 3: thêm trường scope, target_entity, is_assignable, confusable_with, since_version. Mục 4: quy định GENERAL, tập nhãn rỗng, OUT_OF_TAXONOMY và quy tắc cho nhãn dễ nhầm; thay ví dụ bằng ví dụ theo dữ liệu của khóa luận. Mục 5 và 7: mẫu thử phân tầng, ngưỡng tối thiểu theo nút, cách tính κ cho đa nhãn, đánh giá chéo ngành hàng. Mục 6: đơn vị gán nhãn, xử lý khen–chê, khía cạnh ẩn, mục 6.1 cho LLM. Mục 8 đến 11: đóng băng taxonomy, liên kết với hướng dẫn gán nhãn. Mục 12: sửa đánh số, bổ sung tài liệu tham khảo. Thêm Phụ lục A và B. Lý do: phù hợp với thiết kế ACSA đa nhãn, taxonomy chung cộng theo ngành hàng và đánh giá chéo ngành hàng của khóa luận. |

**Tuyên bố về phạm vi.** HAT-ABSA v1.1 là bộ quy chuẩn nội bộ đề xuất dựa trên các nguyên tắc nghiên cứu ABSA và kiểm định taxonomy/ontology. Khi đưa vào khóa luận, cần mô tả rõ cách áp dụng và cung cấp bằng chứng thực nghiệm tương ứng.
