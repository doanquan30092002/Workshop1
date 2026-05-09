# AI-Powered Language Learning Assistant

Ứng dụng CLI Python hỗ trợ học ngoại ngữ bằng OpenAI hoặc Azure OpenAI API.

## Tính năng

- Nhập văn bản trực tiếp bằng `--text`.
- Đọc nội dung từ file `.txt` bằng `--file`.
- Dịch nghĩa, tóm tắt, giải thích từ vựng và giải thích ngữ pháp.
- Tạo câu hỏi luyện tập kèm đáp án.
- Xử lý lỗi đầu vào rỗng, file sai định dạng, lỗi API và timeout.

## Cài đặt

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Cấu hình API key

Ứng dụng đọc cấu hình từ biến môi trường hoặc file `.env` trong thư mục project.

File `.env` đã được tạo từ `D:\AIA06_AI\key.txt`. File này nằm trong `.gitignore`, không nên commit lên git.

Ví dụ cấu hình OpenAI API hoặc endpoint tương thích OpenAI:

```text
OPENAI_API_KEY=your_api_key
OPENAI_BASE_URL=https://your-compatible-openai-endpoint
OPENAI_MODEL=your-model-name
```

Ví dụ cấu hình Azure OpenAI API:

```text
AZURE_OPENAI_API_KEY=your_azure_openai_api_key
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=your-deployment-name
AZURE_OPENAI_API_VERSION=2024-10-21
```

## Chạy ứng dụng

Chạy chế độ tương tác:

```powershell
python app.py
```

Nhập văn bản trực tiếp:

```powershell
python app.py --text "Learning a new language requires consistent practice and patience."
```

Đọc từ file mẫu:

```powershell
python app.py --file .\samples\transcript.txt
```

Tùy chỉnh số câu hỏi:

```powershell
python app.py --file .\samples\transcript.txt --exercise-count 5
```

## Test cases

- `TC001`: Nhập đoạn văn tiếng Anh, ứng dụng trả về bản dịch tiếng Việt.
- `TC002`: Nhập đoạn văn có từ khó, ứng dụng giải thích từ vựng.
- `TC003`: Nhập đoạn văn có ngữ pháp phức tạp, ứng dụng giải thích cấu trúc.
- `TC004`: Yêu cầu tạo bài tập, ứng dụng sinh câu hỏi luyện tập.
- `TC005`: Upload file `.txt`, ứng dụng đọc và xử lý thành công.
- `TC006`: File rỗng, ứng dụng báo lỗi đầu vào.
- `TC007`: File không phải `.txt`, ứng dụng từ chối xử lý.
- `TC010`: API key sai, ứng dụng hiển thị lỗi API.