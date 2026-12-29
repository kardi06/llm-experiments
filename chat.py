import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

MODEL = "claude-haiku-5-5"

messages = []  # seluruh "ingatan" chatbot ada di sini

print("Ketik 'exit' untuk keluar.\n")

while True:
    question = input("Kamu: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    # 1. Simpan pertanyaan ke riwayat
    messages.append({"role": "user", "content": question})

    # 2. Kirim SELURUH riwayat, bukan hanya pertanyaan terakhir
    response = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        messages=messages,
    )

    # 3. Tampilkan hanya blok teks
    print("\nClaude: ", end="")
    for block in response.content:
        if block.type == "text":
            print(block.text)

    # 4. Simpan jawaban utuh ke riwayat
    messages.append({"role": "assistant", "content": response.content})

    usage = response.usage
    print(f"[input: {usage.input_tokens} | output: {usage.output_tokens}]\n")