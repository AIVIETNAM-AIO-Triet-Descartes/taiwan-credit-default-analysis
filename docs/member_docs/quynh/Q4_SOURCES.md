# Q4 — Bàn giao nguồn ngoài, milestone 1 (TV1)

Ngày kiểm tra: **2026-11-14**. Trạng thái: **đề xuất nguồn để nhóm review**.
Đây là tài liệu nguồn và khả thi, chưa phải câu trả lời phân tích Q4.

## 1. Nguồn và độ bao phủ

**Financial Supervisory Commission (FSC), Taiwan** — *Important Credit Card Business and Financial Information*.
Đã tải và xem sáu PDF, mỗi file một trang, tiêu đề đúng tháng **4–9/2005**.
Chú thích ghi nguồn số liệu do ngân hàng công bố (*Sources: Disclosed by banks*).
Mỗi bảng có thông tin tổ chức phát hành, dòng **Total** và định nghĩa chỉ tiêu.

| Tháng | PDF chính thức |
|---|---|
| 2005-04 | [FSC tháng 4](https://www.fsc.gov.tw/fckdowndoc?file=/9404_Credit+Card.pdf&flag=doc) |
| 2005-05 | [FSC tháng 5](https://www.fsc.gov.tw/fckdowndoc?file=/9405_Credit+Card.pdf&flag=doc) |
| 2005-06 | [FSC tháng 6](https://www.fsc.gov.tw/fckdowndoc?file=/9406_Credit+Card.pdf&flag=doc) |
| 2005-07 | [FSC tháng 7](https://www.fsc.gov.tw/fckdowndoc?file=/9407_Credit+Card.pdf&flag=doc) |
| 2005-08 | [FSC tháng 8](https://www.fsc.gov.tw/fckdowndoc?file=/9408_Credit+Card.pdf&flag=doc) |
| 2005-09 | [FSC tháng 9](https://www.fsc.gov.tw/fckdowndoc?file=/9409_Credit+Card.pdf&flag=doc) |

Một số link có thể không được máy tìm kiếm đọc nhưng vẫn tải được bằng HTTP trực tiếp.
Manifest [q4_fsc_manifest.json](q4_fsc_manifest.json) chứa URL, kỳ báo cáo, tên file,
dung lượng và SHA-256 của từng bản đã kiểm tra; không chứa đường dẫn tuyệt đối của máy cá nhân.

## 2. Chỉ báo đề xuất và cách đọc

| Mức ưu tiên | Tên cột nguồn | Ý nghĩa / cách dùng |
|---|---|---|
| Chính, chờ nhóm chốt | Revolving balance | Phần dư nợ gốc phát sinh lãi tín dụng xoay vòng trong tháng (chú thích 2.5); dùng dòng Total |
| Bổ sung | Deliquency Ratio (3 months to 6 months) | Tỷ lệ quá hạn 3–6 tháng theo định nghĩa FSC; giữ đúng tên gốc và dòng Total |
| Có sẵn, chưa bắt buộc chọn | Deliquency Ratio (over 6 months) | Tỷ lệ quá hạn trên 6 tháng; không tự cộng hai tỷ lệ |

- Các khoản tiền trong bảng dùng **nghìn NT$**. Muốn chuyển sang NT$ nhân 1.000;
  phải ghi phép chuyển đổi. Không đồng nhất Revolving balance với BILL_AMT.
- Tên gốc viết *Deliquency*. Giữ nguyên khi trích tên; đây là lỗi chính tả của nguồn.
- Hai tỷ lệ được diễn giải theo dạng phần trăm trong chuỗi công bố FSC; tiêu đề PDF
  lịch sử không ghi rõ ký hiệu %. Khi phân tích cần giữ chú thích/nguồn để đối chiếu.
- Chú thích 2.6 mô tả delinquency dựa trên khoản phải thu và thanh toán tối thiểu;
  không mặc định mẫu số của tỷ lệ là số người hoặc số thẻ.
- Dùng dòng **Total** có sẵn, không lấy trung bình đơn giản tỷ lệ các ngân hàng.
- Đây là chỉ báo **ngành thẻ**, không phải chỉ báo đại diện toàn bộ nền kinh tế.

## 3. Điều kiện sử dụng và ghi công

[FSC — Government Website Open Information Announcement](https://www.fsc.gov.tw/en/main.jsp?websitelink=artsublink.jsp&dataserno=201605030001&mtitle=Government%20Website%20Open%20Information%20Announcement)
công bố dữ liệu trên website theo **Open Government Data License v1.0**,
yêu cầu ghi công, có ngoại lệ cho nội dung được đánh dấu cần phép riêng.
Chưa thấy dấu yêu cầu xin phép riêng trên sáu bảng thống kê đã kiểm tra.
Đọc [điều khoản OGDL](https://data.gov.tw/en/license) trước khi phân phối lại.

Mẫu ghi công để nhóm hoàn thiện khi đưa vào notebook:

> Financial Supervisory Commission, Taiwan. *Important Credit Card Business and Financial Information*,
> April–September 2005. Nguồn: các URL trong manifest; truy cập 2026-11-14.
> Trích xuất và chuyển đổi do nhóm thực hiện; không phải sản phẩm được FSC xác nhận.

Đồng thời trích URL báo cáo tương ứng bên cạnh bảng/biểu đồ dùng số liệu.
[Danh mục cùng loại trên data.gov.tw](https://data.gov.tw/en/datasets/45209)
ghi Banking Bureau/FSC, cập nhật theo tháng và OGDL v1.0. Không suy từ danh mục này
rằng có dữ liệu 2005: độ bao phủ đã được xác nhận bằng chính sáu PDF.

## 4. Tải lại và kiểm tra snapshot

Từ thư mục gốc repo, dùng Python (script chỉ dùng thư viện chuẩn):

```bash
python scripts/download_q4_sources.py
python scripts/download_q4_sources.py --verify-only
```

Mặc định file được đặt trong `data/raw/q4_fsc/`. Bản tải local đã có thêm
`download_manifest.json` là bản sao manifest; bản có thể tái lập trong Git là
manifest [trong thư mục bàn giao Q4](q4_fsc_manifest.json) mà script đọc.

- File đã có và đúng hash được tái sử dụng; không tự ghi đè file khác snapshot.
- Script kiểm tra dấu PDF, số byte, SHA-256 và sáu kỳ báo cáo trong manifest.
- Hash khác không tự động có nghĩa dữ liệu xấu: có thể FSC cập nhật file. Cần
  đối chiếu lại nội dung, ghi lý do rồi mới sửa manifest; không bỏ kiểm tra để tải cho qua.
- `--verify-only` không dùng mạng; thiếu file thì báo lỗi và hướng dẫn tải.
- Có thể đổi thư mục đích bằng `--output-dir <thu_muc>`.
- PDF và manifest bản sao trong `data/raw/` được gitignore. Chỉ đưa tài liệu,
  manifest trong `docs/` và script tải vào Git.

## 5. Đánh giá theo khung leader

| Tiêu chí | Trạng thái | Bằng chứng / điều còn lại |
|---|---|---|
| E1 — nguồn, URL, giấy phép | Đạt | FSC chính thức, sáu URL, tuyên bố OGDL-Taiwan-1.0 và hướng dẫn ghi công ở mục 3 |
| E2 — độ phân giải tương ứng | Đạt cho hướng mô tả theo tháng | Đủ sáu tháng 4–9/2005; phạm vi ngành khác mẫu khách UCI, cần nêu khi so sánh |
| E3 — ghép có kiểm chứng | Đã kiểm tra trong notebook 02 | UCI 6 dòng, FSC 6 dòng, ghép một-một còn 6 dòng; 0 khóa chỉ có ở UCI và 0 khóa chỉ có ở FSC |
| E4 — tải lại / snapshot | Có | PDF đã lưu local; manifest có hash; script tải/kiểm tra tái lập |

**Bảng trích dùng trong milestone 2.** [Sáu giá trị Revolving balance](q4_fsc_revolving_balance.csv)
lấy từ dòng Total, theo nghìn NT$, kèm tên báo cáo và URL mỗi tháng. Khi tái lập,
chạy lệnh xác minh PDF ở mục 4, đối chiếu tiêu đề tháng và đọc giao điểm dòng Total
với cột Revolving balance. Notebook 02 kiểm tra bảng trích khớp manifest, tổng hợp
UCI theo năm–tháng và ghép một-một với sáu kỳ FSC.

## 6. Giới hạn và việc tiếp theo

- Chỉ sáu quan sát thời gian, không suy luận nhân quả hoặc kết luận thống kê mạnh.
- Tỷ lệ ngành khác tỷ lệ PAY > 0 của mẫu và khác nhãn default tháng kế tiếp.
- Total phản ánh tập đơn vị báo cáo từng tháng; chưa xác minh tập này cố định.
- Chưa dùng các bảng để khẳng định nguyên nhân/bối cảnh khủng hoảng; cách gọi đó
  cần tài liệu lịch sử bổ sung nếu nhóm giữ trong phát biểu Q4.
- Bản M2 trong notebook 02 dùng Total Revolving balance làm chỉ báo FSC. Nhóm review nguồn và phạm vi diễn giải.
- Không thay phát biểu câu hỏi, ma trận D hoặc đánh dấu hoàn thành milestone thay nhóm.

Thông tin bàn giao cho leader: đã có nguồn chính thức đủ sáu tháng và snapshot
có thể tải lại; đề xuất giữ Q4 theo hướng mô tả ngành, dùng Total Revolving balance
làm chỉ báo chính. Chỉ báo và cách phát biểu cuối cùng chờ cả nhóm thống nhất.
