# Mô tả Project: AI-Powered Language Learning Assistant

## 1. Tổng quan

AI-Powered Language Learning Assistant là ứng dụng CLI Python hỗ trợ người học ngoại ngữ bằng OpenAI API hoặc Azure OpenAI API. Ứng dụng cho phép người dùng nhập một đoạn văn bản hoặc đọc nội dung từ file `.txt`, sau đó AI sẽ phân tích và trả về các nội dung học tập hữu ích.

Mục tiêu của project là giúp người học tiết kiệm thời gian khi cần dịch nghĩa, hiểu từ vựng, nắm ngữ pháp và tạo bài tập luyện tập từ nội dung có sẵn.

## 2. Vấn đề cần giải quyết

Người học ngoại ngữ thường gặp khó khăn khi:

- Không hiểu nghĩa của đoạn văn hoặc hội thoại.
- Gặp từ vựng/cụm từ mới nhưng không biết cách dùng.
- Gặp cấu trúc ngữ pháp khó.
- Muốn tạo bài tập luyện tập nhưng mất nhiều thời gian.
- Cần phản hồi nhanh và cá nhân hóa theo nội dung đang học.

Ứng dụng này sử dụng AI để xử lý các vấn đề trên một cách tự động.

## 3. Chức năng chính

- Nhập nội dung trực tiếp từ terminal.
- Đọc nội dung học tập từ file `.txt`.
- Dịch nội dung sang tiếng Việt hoặc ngôn ngữ dịch tùy chọn.
- Tóm tắt nội dung ngắn gọn.
- Giải thích từ vựng và cụm từ khó.
- Giải thích các điểm ngữ pháp quan trọng.
- Tạo câu hỏi luyện tập kèm đáp án.
- Xử lý lỗi đầu vào rỗng, file sai định dạng, lỗi kết nối API và timeout.

## 4. Công nghệ sử dụng

- Ngôn ngữ lập trình: Python
- Thư viện API: `openai`
- Nền tảng AI:
  - OpenAI API
  - Azure OpenAI API
  - Endpoint tương thích OpenAI
- Giao diện: CLI
- Định dạng đầu vào file: `.txt`

## 5. Cấu trúc project

```text
Workshop1/
|-- app.py
|-- requirement.md
|-- requirements.txt
|-- README.md
|-- PROJECT_DESCRIPTION.md
|-- .env.example
|-- .gitignore
`-- samples/
    `-- transcript.txt
```

Trong đó:

- `app.py`: File chính của ứng dụng CLI.
- `requirements.txt`: Danh sách thư viện cần cài đặt.
- `README.md`: Hướng dẫn cài đặt, cấu hình và chạy ứng dụng.
- `PROJECT_DESCRIPTION.md`: Tài liệu mô tả project.
- `.env.example`: Mẫu cấu hình biến môi trường.
- `samples/transcript.txt`: File transcript mẫu để kiểm thử ứng dụng.

## 6. Luồng hoạt động

1. Người dùng chạy ứng dụng bằng terminal.
2. Người dùng nhập văn bản trực tiếp hoặc truyền đường dẫn file `.txt`.
3. Ứng dụng kiểm tra đầu vào.
4. Ứng dụng tạo prompt học ngoại ngữ.
5. Ứng dụng gọi OpenAI API hoặc Azure OpenAI API.
6. AI trả về kết quả gồm bản dịch, tóm tắt, từ vựng, ngữ pháp và bài tập.
7. Ứng dụng hiển thị kết quả trên console.

## 7. Cách chạy ứng dụng

Cài đặt thư viện:

```powershell
pip install -r requirements.txt
```

Chạy chế độ tương tác:

```powershell
python app.py
```

Nhập văn bản trực tiếp:

```powershell
python app.py --text "Learning a new language requires consistent practice."
```

Đọc từ file:

```powershell
python app.py --file .\samples\transcript.txt
```

## 8. Đầu vào và đầu ra

### Đầu vào

- Đoạn văn bản ngắn.
- Hội thoại.
- File transcript `.txt`.

### Đầu ra

- Bản dịch.
- Tóm tắt.
- Danh sách từ vựng/cụm từ khó.
- Giải thích ngữ pháp.
- Câu hỏi luyện tập kèm đáp án.

## 9. Xử lý lỗi

Ứng dụng có xử lý các trường hợp:

- Không nhập nội dung.
- File không tồn tại.
- File không phải định dạng `.txt`.
- File rỗng.
- API key sai.
- Không kết nối được API.
- Request API bị timeout.

## 10. Kết quả đạt được

Project đã tạo được một ứng dụng CLI có khả năng hỗ trợ học ngoại ngữ bằng AI. Ứng dụng có thể đọc nội dung từ người dùng, gọi API và trả về kết quả học tập có cấu trúc rõ ràng.

Project phù hợp làm bài tập thực hành về:

- Tích hợp API AI.
- Xử lý ngôn ngữ tự nhiên.
- Prompt Engineering.
- Xây dựng ứng dụng Python CLI.
- Xử lý file và lỗi đầu vào.

## 11. Hướng phát triển

- Xây dựng giao diện web.
- Hỗ trợ upload nhiều loại file hơn.
- Thêm chức năng tạo flashcard.
- Lưu lịch sử học tập.
- Hỗ trợ audio và luyện phát âm.
- Thêm chatbot hỏi đáp theo thời gian thực.