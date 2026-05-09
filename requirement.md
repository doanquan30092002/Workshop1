# AI-Powered Language Learning Assistant Using Azure OpenAI API

## 🎯 Mục tiêu
- Ứng dụng GPT của Azure OpenAI để hỗ trợ học ngôn ngữ.  
- Xây dựng ứng dụng nhập đoạn văn hoặc hội thoại và nhận giải thích, dịch nghĩa, từ vựng và bài luyện tập.  
- Tăng hiệu quả học tập bằng cách cung cấp phản hồi nhanh và cá nhân hóa.

## 🛠️ Vấn đề đặt ra
- Người học khó hiểu ngữ pháp, từ vựng và ngữ cảnh khi học ngoại ngữ.  
- Việc tự tạo bài luyện tập hoặc giải thích nội dung mất nhiều thời gian.  
- Công cụ AI hỗ trợ giải thích, dịch và tạo bài tập tự động giúp học nhanh và hiệu quả hơn.

## 📥 Đầu vào / Tài nguyên
- Azure OpenAI Resource gồm:
  - API key  
  - Endpoint URL  
  - Deployment name (thiết lập dưới dạng biến môi trường)

- Input mẫu:
  - Đoạn văn tiếng Anh/Nhật/Hàn/...  
  - Hội thoại ngắn  
  - Danh sách từ vựng cần học

## 📤 Kết quả mong đợi
- Ứng dụng hoạt động:
  - Người dùng nhập văn bản hoặc tải file nội dung học.  
  - AI trả về:
    - Dịch nghĩa  
    - Giải thích từ vựng  
    - Giải thích ngữ pháp  
    - Tóm tắt nội dung  
    - Câu hỏi luyện tập

- Giao diện đơn giản:
  - CLI hoặc web để nhập nội dung và hiển thị kết quả.

## 📚 Kiến thức liên quan
- Sử dụng GPT cho xử lý ngôn ngữ tự nhiên (NLP).  
- Tạo phản hồi học tập bằng AI.  
- Xử lý dữ liệu văn bản lớn.  
- Thiết kế giao diện nhập/xuất file.  
- Tích hợp Azure OpenAI API.  
- Prompt Engineering cho học ngoại ngữ.  
- Viết tài liệu rõ ràng, có ví dụ minh họa.

## 💻 Ví dụ minh họa (Python)
- Thiết lập biến môi trường cho API.  
- Đọc nội dung học từ file `.txt`.  
- Tạo prompt yêu cầu:
  - Dịch nội dung  
  - Giải thích từ vựng  
  - Tạo bài tập  
- Gọi API ChatCompletion để sinh phản hồi.  
- In kết quả ra màn hình.

## 🧠 Ví dụ Prompt
```text
Bạn là trợ lý học tiếng Anh.

Hãy:
1. Dịch đoạn văn sang tiếng Việt
2. Giải thích các từ vựng khó
3. Chỉ ra cấu trúc ngữ pháp quan trọng
4. Tạo 3 câu hỏi luyện tập

Đoạn văn:
"Learning a new language requires consistent practice and patience."

---

# 🏢 Business Description

Trong môi trường học ngoại ngữ hiện nay, người học thường gặp khó khăn trong việc hiểu từ vựng, ngữ pháp và luyện tập thường xuyên.  
Việc tìm tài liệu phù hợp hoặc nhận phản hồi tức thời từ giáo viên có thể mất nhiều thời gian và chi phí.

Ứng dụng AI-Powered Language Learning Assistant được xây dựng nhằm hỗ trợ người học thông qua sức mạnh của Azure OpenAI API.  
Hệ thống giúp:
- Dịch nội dung học tập
- Giải thích từ vựng và ngữ pháp
- Tạo bài tập luyện tập tự động
- Cá nhân hóa trải nghiệm học ngoại ngữ

Giải pháp này giúp người học:
- Tiết kiệm thời gian
- Học mọi lúc mọi nơi
- Nâng cao kỹ năng ngôn ngữ hiệu quả hơn

---

# 🧪 Test Cases

| Test Case ID | Input | Expected Output |
|---|---|---|
| TC001 | Nhập đoạn văn tiếng Anh | AI trả về bản dịch tiếng Việt |
| TC002 | Nhập đoạn văn có từ khó | AI giải thích từ vựng |
| TC003 | Nhập đoạn văn ngữ pháp phức tạp | AI giải thích cấu trúc ngữ pháp |
| TC004 | Yêu cầu tạo bài tập | AI sinh câu hỏi luyện tập |
| TC005 | Upload file transcript `.txt` | Hệ thống đọc và xử lý file thành công |
| TC006 | Nội dung rỗng | Hiển thị thông báo lỗi |
| TC007 | File không đúng định dạng | Hệ thống từ chối xử lý |
| TC008 | Đoạn văn dài | AI vẫn tạo phản hồi hợp lệ |
| TC009 | Input tiếng Nhật | AI dịch và giải thích đúng |
| TC010 | API key sai | Hiển thị lỗi kết nối API |

---

# 📋 Task List

## Phase 1 — Setup Project
- [ ] Tạo project Python
- [ ] Cài đặt thư viện OpenAI/Azure OpenAI
- [ ] Thiết lập biến môi trường
- [ ] Chuẩn bị transcript mẫu

## Phase 2 — Core Features
- [ ] Đọc nội dung từ file `.txt`
- [ ] Tạo prompt cho AI
- [ ] Gọi Azure OpenAI API
- [ ] Hiển thị kết quả ra console/web

## Phase 3 — AI Learning Features
- [ ] Dịch nội dung
- [ ] Giải thích từ vựng
- [ ] Giải thích ngữ pháp
- [ ] Sinh bài tập luyện tập
- [ ] Tóm tắt nội dung học

## Phase 4 — Error Handling
- [ ] Kiểm tra file rỗng
- [ ] Kiểm tra file không hợp lệ
- [ ] Xử lý lỗi API
- [ ] Xử lý timeout request

## Phase 5 — Documentation
- [ ] Viết README
- [ ] Thêm hướng dẫn cài đặt
- [ ] Đính kèm transcript mẫu
- [ ] Đính kèm output mẫu
- [ ] Thêm screenshot ứng dụng

---

# 🚀 Future Improvements
- Hỗ trợ nhiều ngôn ngữ hơn
- Thêm chức năng voice/audio
- Tạo flashcards tự động
- Lưu lịch sử học tập
- Đánh giá trình độ người học
- Tích hợp chatbot hội thoại thời gian thực