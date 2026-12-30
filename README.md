# gongwen-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần)
abstract arXiv:2612.46061 — *Gongwen's Last Exam: When Should a
Chinese Administrative Draft Change?* (Guangzhe Zhang; nộp
29/12/2026). Chỉ đọc abstract chính thức, không chạy hệ thống gốc.

## Abstract nói gì

Hai bộ sưu tập gồm 72 case hư cấu và 288 prompt trên sáu thể loại
văn bản hành chính Trung Quốc. Trong crossed audit 30 case, bản thảo
nguyên vẹn được tái dùng dưới quyết định đối ngược; theo đối xứng,
mọi sở thích cố định chỉ nhìn tài liệu đạt 50%. Bigram overlap ký tự
đạt 55,8% từ một file và 83,3% khi được thêm file đối ngược khớp.
Chín cấu hình giữ lại từ tám model, mỗi cấu hình trả lời cùng 120
prompt đã sửa; một cấu hình khác bị loại sau khi chấm. Hai reviewer
model độc lập đánh giá mỗi bài nộp và cùng chấp nhận 888/1.080. Chỉ
159/270 tổ hợp cấu hình–case qua cả bốn biến thể. GPT-6.2 Sol dẫn đầu
119 pass, Gemini 4 Neon 117, Kimi K3.1 Pro 111. Trên chín cấu hình,
503 cặp bản thảo cùng prompt có một pass đã xác nhận và một fail.
Overlap một file đứng phía bản được chấp nhận trong 76,3% so sánh.
Bỏ một cấu hình mỗi lần làm thay đổi prompt nào đủ điều kiện và cho
tỉ lệ 71,7–81,1%. Không reviewer người nào kiểm chứng các phán quyết.

## Phát hiện

- **Crossed audit là thiết kế mạnh nhất của bài, nhưng chỉ phủ
  30/72 = 41,67% case**: đối xứng ép mọi sở thích cố định chỉ nhìn
  tài liệu về đúng 50%, nên bất kỳ điểm nào trên 50% đều phải đến
  từ bằng chứng trong hồ sơ chứ không phải gu văn phong. Nhưng
  abstract không nói 30 case được chọn thế nào từ 72, và cả 72 đều
  là case hư cấu — không có case thật nào để neo.
- **Bigram 55,8% → 83,3% không có mẫu số**: chênh 27,5 điểm, lỗi
  giảm tương đối 275/442 ≈ 62,2%. Mẫu số chung nhỏ nhất tương
  thích với cả hai số làm tròn là n=120 (67/120 và 100/120), cũng
  bằng 30 case × 4 biến thể — nhưng đó là khớp số suy ra, không
  phải điều abstract in. Không mẫu số thì không CI, và 55,8% chỉ
  hơn mốc đối xứng 50% có 5,8 điểm ở phía một file.
- **Qua từng bài 82,22% nhưng qua cả bốn biến thể chỉ 58,89%**:
  888/1.080 = 37/45 được hai reviewer cùng chấp nhận, trong khi
  159/270 tổ hợp cấu hình–case qua cả 4 biến thể. 192 fail dồn
  trên 111 tổ hợp hỏng (1,73 fail/tổ hợp); nếu bốn biến thể độc
  lập với p=37/45 thì p⁴ ≈ 45,70%, thấp hơn quan sát 58,89% —
  fail dồn theo case/cấu hình chứ không rải đều. Cận tổ hợp sạch
  given 192 fail là [78, 222], quan sát 159 nằm giữa.
- **Ba dẫn đầu sát nhau, phần còn lại tụt xa**: 119/117/111 trên
  120 (99,17%/97,50%/92,50%), chênh 2 rồi 6 bài. Nhưng trung bình
  chín cấu hình là 98,67 và sáu cấu hình còn lại tổng 541, trung
  bình 90,17 — khoảng cách từ hạng ba xuống trung bình phần còn
  lại (~21 bài) lớn hơn toàn bộ dải của ba dẫn đầu (8 bài).
  Abstract không in điểm sáu cấu hình còn lại hay CI cho chênh
  2 bài ở ngôi đầu.
- **503 cặp bất đồng ít hơn nhiều so với độc lập**: tổng cặp cùng
  prompt là 120 × C(9,2) = 4.320, nên tỉ lệ bất đồng 11,64%.
  Với p=82,22% độc lập, kỳ vọng 2p(1−p) ≈ 29,23% (~1.263 cặp).
  Ít bất đồng hơn hẳn nghĩa là prompt khó/dễ khác nhau rõ, hoặc
  các cấu hình tương quan — abstract không tách hai nguyên nhân,
  và hai reviewer model cùng chấp nhận mà không in tỉ lệ đồng
  thuận từng reviewer hay reviewer người.
- **Loại một cấu hình sau khi chấm làm mọi tỉ lệ có điều kiện**:
  tính cả cấu hình thứ mười, tỉ lệ chấp nhận có thể từ 74,00%
  đến 84,00% tùy số pass không in của nó. Bỏ-một-cấu-hình cho
  71,7–81,1% (dải 9,4 điểm) nhưng mẫu số và tỉ lệ gốc của chỉ số
  đủ-điều-kiện không in; 76,3% overlap đứng phía bản chấp nhận
  cũng không mẫu số (384/503 ≈ 76,34% chỉ là một khớp số khả dĩ).

## Chạy

```bash
python3 -m unittest -v   # 14 test
python3 benchmark.py     # 6 bảng kiểm chứng
```

## English summary

Exact-arithmetic audit of the arXiv:2612.46061 abstract (Gongwen's
Last Exam, 72 fictional cases, 288 prompts, six genres). The crossed
audit covers only 30/72 cases, where symmetry forces any fixed
document-only preference to 50%. Bigram overlap rises 55.8% to 83.3%
(+27.5 points, 62.2% relative error cut) with no denominator printed;
the smallest compatible common denominator is n=120. Joint reviewer
acceptance is 888/1,080 = 82.22%, yet only 159/270 configuration-case
combinations pass all four variants (58.89%), above the 45.70%
independent p^4 — failures cluster. The top three configurations
(119/117/111 of 120) are close, while the other six average 90.17.
Discordant same-prompt pairs are 503/4,320 = 11.64%, far below the
29.23% expected under independence. One configuration was excluded
after scoring (acceptance could be 74–84% with it included), the
leave-one-out range 71.7–81.1% and the 76.3% overlap figure print no
denominators, and no human reviewers validated the judgments.
