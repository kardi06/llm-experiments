import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()


def ask(messages):
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=16000,
        messages=messages,
    )
    for block in response.content:
        if block.type == "text":
            print(block.text)
    print("input_tokens:", response.usage.input_tokens)
    print("---")


# Panggilan 1
ask([{"role": "user", "content": "Nama saya Kardi."}])

# Panggilan 2, terpisah dari yang pertama
ask([{"role": "user", "content": "Siapa nama saya?"}])

# Panggilan 3, riwayatnya ikut dikirim
ask(
    [
        {"role": "user", "content": "Nama saya Kardi."},
        {"role": "assistant", "content": "Halo Kardi!"},
        {"role": "user", "content": "Siapa nama saya?"},
    ]
)
