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

    # 2. Kirim SELURUH riwayat, tampilkan teks begitu tiba
    print("\nClaude: ", end="", flush=True)
    with client.messages.stream(
        model=MODEL,
        max_tokens=16000,
        messages=messages,
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)

    # 3. Ambil pesan lengkap setelah stream selesai
      response = stream.get_final_message()
    print()

    # 4. Simpan jawaban utuh ke riwayat
    messages.append({"role": "assistant", "content": response.content})

    usage = response.usage
    print(f"[input: {usage.input_tokens} | output: {usage.output_tokens}]\n")