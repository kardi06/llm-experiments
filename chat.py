import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

MODEL = "claude-haiku-5-5"

# Harga dalam USD per 1 juta token
INPUT_PRICE = 0.10
OUTPUT_PRICE = 0.50


def calculate_cost(usage):
    input_cost = usage.input_tokens * INPUT_PRICE
    output_cost = usage.output_tokens * OUTPUT_PRICE
    return (input_cost + output_cost) / 1_000_000

messages = []  # seluruh "ingatan" chatbot ada di sini

print("Ketik 'exit' untuk keluar.\n")
total_cost = 0
while True:
    question = input("Kamu: ").strip()
    if question.lower() == "exit":
        print(f"Total biaya sesi: ${total_cost:.6f}")
        break
    if not question:
        continue

    # 1. Simpan pertanyaan ke riwayat
    messages.append({"role": "user", "content": question})
    print("\nClaude: ", end="", flush=True)
    try:
      with client.messages.stream(
        model=MODEL,
        max_tokens=16000,
        messages=messages,
      ) as stream:
        for text in stream.text_stream:
          print(text, end="", flush=True)
        response = stream.get_final_message()
      print()
    except anthropic.AuthenticationError:
      print("API key salah. Cek file .env.")
      break
    except anthropic.RateLimitError:
      print("Terlalu banyak request. Tunggu sebentar, lalu coba lagi.\n")
      messages.pop()
      continue
    except anthropic.APIConnectionError:
      print("Tidak bisa terhubung. Cek internetmu.\n")
      messages.pop()
      continue
    except anthropic.APIStatusError as e:
      print(f"Error dari API ({e.status_code}): {e.message}\n")
      messages.pop()
      continue

    # 4. Simpan jawaban utuh ke riwayat
    messages.append({"role": "assistant", "content": response.content})

    usage = response.usage
    cost = calculate_cost(usage)
    total_cost += cost
    print(f"[input: {usage.input_tokens}  | output: {usage.output_tokens} | cost: ${cost:.6f}]\n")