# AI-Powered Language Learning Assistant

Ung dung CLI Python ho tro hoc ngoai ngu bang OpenAI hoac Azure OpenAI API.

## Tinh nang

- Nhap van ban truc tiep bang `--text`
- Doc noi dung tu file `.txt` bang `--file`
- Dich nghia, tom tat, giai thich tu vung, giai thich ngu phap
- Tao cau hoi luyen tap kem dap an
- Xu ly loi dau vao rong, file sai dinh dang, loi API va timeout

## Cai dat

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Cau hinh API key

Ung dung uu tien bien moi truong. Neu khong co bien moi truong, ung dung se doc cau hinh tu:

```text
D:\AIA06_AI\key.txt
```

File nay co the chi chua API key, hoac chua dang nhieu dong:

```text
API Key: your_api_key
Host: https://your-compatible-openai-endpoint
Models: your-model-name
```

### Dung OpenAI API

```powershell
$env:OPENAI_API_KEY="your_openai_api_key"
$env:OPENAI_MODEL="gpt-4o-mini"
$env:OPENAI_BASE_URL="https://your-compatible-openai-endpoint"
```

### Dung Azure OpenAI API

```powershell
$env:AZURE_OPENAI_API_KEY="your_azure_openai_api_key"
$env:AZURE_OPENAI_ENDPOINT="https://your-resource-name.openai.azure.com/"
$env:AZURE_OPENAI_DEPLOYMENT="your-deployment-name"
$env:AZURE_OPENAI_API_VERSION="2024-10-21"
```

Neu ban da luu key trong `D:\AIA06_AI\key.txt`, chi can cau hinh them endpoint va deployment khi dung Azure OpenAI.

## Chay ung dung

Chay che do tuong tac:

```powershell
python app.py
```

Nhap van ban truc tiep:

```powershell
python app.py --text "Learning a new language requires consistent practice and patience."
```

Doc tu file mau:

```powershell
python app.py --file .\samples\transcript.txt
```

Tuy chinh so cau hoi:

```powershell
python app.py --file .\samples\transcript.txt --exercise-count 5
```

## Test cases

- `TC001`: Nhap doan van tieng Anh, ung dung tra ve ban dich tieng Viet.
- `TC002`: Nhap doan van co tu kho, ung dung giai thich tu vung.
- `TC003`: Nhap doan van co ngu phap phuc tap, ung dung giai thich cau truc.
- `TC004`: Yeu cau tao bai tap, ung dung sinh cau hoi luyen tap.
- `TC005`: Upload file `.txt`, ung dung doc va xu ly thanh cong.
- `TC006`: File rong, ung dung bao loi dau vao.
- `TC007`: File khong phai `.txt`, ung dung tu choi xu ly.
- `TC010`: API key sai, ung dung hien thi loi API.
