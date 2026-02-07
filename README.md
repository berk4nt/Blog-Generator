# AI Technical Blog Generator

Gradio ve OpenAI API kullanarak teknik blog yazıları üreten basit bir uygulama.

## Kurulum

1. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

2. `.env.example` dosyasını `.env` olarak kopyalayın ve API key'inizi ekleyin:
```bash
cp .env.example .env
```

3. Uygulamayı çalıştırın:
```bash
python app.py
```

4. Tarayıcıda `http://127.0.0.1:7860` adresine gidin.

## Kullanım

- Blog başlığı girin
- Hedef kitle seçin (Beginner/Intermediate/Advanced)
- Blog uzunluğunu seçin
- İsteğe bağlı anahtar noktalar ekleyin
- Submit butonuna tıklayın

## Gereksinimler

- Python 3.8+
- OpenAI API key
