# AI-Powered Language Learning Assistant Using Azure OpenAI API

## Mục tiêu

- Sử dụng GPT thông qua OpenAI API hoặc Azure OpenAI API để hỗ trợ học ngôn ngữ.
- Xây dựng ứng dụng cho phép nhập đoạn văn hoặc hội thoại và nhận giải thích, dịch nghĩa, từ vựng, ngữ pháp và bài luyện tập.
- Tăng hiệu quả học tập bằng cách cung cấp phản hồi nhanh và cá nhân hóa.

## Vấn đề đặt ra

- Người học khó hiểu ngữ pháp, từ vựng và ngữ cảnh khi học ngoại ngữ.
- Việc tự tạo bài luyện tập hoặc giải thích nội dung mất nhiều thời gian.
- Công cụ AI có thể hỗ trợ giải thích, dịch và tạo bài tập tự động, giúp người học nhanh và hiệu quả hơn.

## Đầu vào / Tài nguyên

- Cấu hình API trong file `.env`, gồm:
  - API key
  - Endpoint URL nếu dùng endpoint OpenAI-compatible hoặc Azure OpenAI
  - Model name hoặc deployment name
- Input mẫu:
  - Đoạn văn tiếng Anh, Nhật, Hàn hoặc ngôn ngữ khác
  - Hội thoại ngắn
  - Danh sách từ vựng cần học
  - File transcript `.txt`

## Kết quả mong đợi

Ứng dụng hoạt động với các khả năng:

- Người dùng nhập văn bản hoặc truyền file nội dung học.
- AI trả về:
  - Bản dịch
  - Giải thích từ vựng
  - Giải thích ngữ pháp
  - Tóm tắt nội dung
  - Câu hỏi luyện tập
- Giao diện CLI đơn giản để nhập nội dung và hiển thị kết quả.

## Kiến thức liên quan

- Sử dụng GPT cho xử lý ngôn ngữ tự nhiên.
- Tạo phản hồi học tập bằng AI.
- Xử lý dữ liệu văn bản.
- Thiết kế giao diện nhập/xuất file dạng CLI.
- Tích hợp OpenAI API hoặc Azure OpenAI API.
- Prompt Engineering cho học ngoại ngữ.
- Viết tài liệu rõ ràng, có ví dụ minh họa.

## Ví dụ minh họa bằng Python

Ứng dụng cần thực hiện các bước:

- Thiết lập biến môi trường hoặc file `.env` cho API.
- Đọc nội dung học từ file `.txt`.
- Tạo prompt yêu cầu:
  - Dịch nội dung
  - Giải thích từ vựng
  - Giải thích ngữ pháp
  - Tạo bài tập
- Gọi API chat completion để sinh phản hồi.
- In kết quả ra màn hình.

## Ví dụ Prompt

```text
Bạn là trợ lý học tiếng Anh.

Hãy:
1. Dịch đoạn văn sang tiếng Việt
2. Giải thích các từ vựng khó
3. Chỉ ra cấu trúc ngữ pháp quan trọng
4. Tạo 3 câu hỏi luyện tập

Đoạn văn:
"Learning a new language requires consistent practice and patience."
```

## Business Description

Trong môi trường học ngoại ngữ hiện nay, người học thường gặp khó khăn trong việc hiểu từ vựng, ngữ pháp và luyện tập thường xuyên. Việc tìm tài liệu phù hợp hoặc nhận phản hồi tức thời từ giáo viên có thể mất nhiều thời gian và chi phí.

Ứng dụng AI-Powered Language Learning Assistant được xây dựng nhằm hỗ trợ người học thông qua sức mạnh của OpenAI API hoặc Azure OpenAI API.

Hệ thống giúp:

- Dịch nội dung học tập
- Giải thích từ vựng và ngữ pháp
- Tạo bài tập luyện tập tự động
- Cá nhân hóa trải nghiệm học ngoại ngữ

Giải pháp này giúp người học:

- Tiết kiệm thời gian
- Học mọi lúc mọi nơi
- Nâng cao kỹ năng ngôn ngữ hiệu quả hơn

## Test Cases

| Test Case ID | Input | Expected Output |
|---|---|---|
| TC001 | Nhập đoạn văn tiếng Anh | AI trả về bản dịch tiếng Việt |
| TC002 | Nhập đoạn văn có từ khó | AI giải thích từ vựng |
| TC003 | Nhập đoạn văn có ngữ pháp phức tạp | AI giải thích cấu trúc ngữ pháp |
| TC004 | Yêu cầu tạo bài tập | AI sinh câu hỏi luyện tập |
| TC005 | Upload file transcript `.txt` | Hệ thống đọc và xử lý file thành công |
| TC006 | Nội dung rỗng | Hiển thị thông báo lỗi |
| TC007 | File không đúng định dạng | Hệ thống từ chối xử lý |
| TC008 | Đoạn văn dài | AI vẫn tạo phản hồi hợp lệ |
| TC009 | Input tiếng Nhật | AI dịch và giải thích đúng |
| TC010 | API key sai | Hiển thị lỗi kết nối API |

## Task List

### Phase 1 - Setup Project

- [x] Tạo project Python
- [x] Cài đặt thư viện OpenAI/Azure OpenAI
- [x] Thiết lập cấu hình API qua `.env`
- [x] Chuẩn bị transcript mẫu

### Phase 2 - Core Features

- [x] Đọc nội dung từ file `.txt`
- [x] Tạo prompt cho AI
- [x] Gọi OpenAI API hoặc Azure OpenAI API
- [x] Hiển thị kết quả ra console

### Phase 3 - AI Learning Features

- [x] Dịch nội dung
- [x] Giải thích từ vựng
- [x] Giải thích ngữ pháp
- [x] Sinh bài tập luyện tập
- [x] Tóm tắt nội dung học

### Phase 4 - Error Handling

- [x] Kiểm tra nội dung rỗng
- [x] Kiểm tra file không hợp lệ
- [x] Xử lý lỗi API
- [x] Xử lý timeout request

### Phase 5 - Documentation

- [x] Viết README
- [x] Thêm hướng dẫn cài đặt
- [x] Đính kèm transcript mẫu
- [x] Thêm tài liệu mô tả project

## Future Improvements

- Hỗ trợ nhiều ngôn ngữ hơn.
- Thêm chức năng voice/audio.
- Tạo flashcards tự động.
- Lưu lịch sử học tập.
- Đánh giá trình độ người học.
- Tích hợp chatbot hội thoại theo thời gian thực.