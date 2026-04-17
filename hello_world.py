"""Hello World - AI Setup."""

import os

from openai import OpenAI


def main():
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "Di 'Hola Mundo' de forma creativa."}
        ],
    )

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
