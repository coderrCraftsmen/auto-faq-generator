from transformers import pipeline

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

def generate_faq(text: str):

    # Step 1: Generate 5 questions at once
    q_prompt = f"""
Generate exactly 5 different and non-repeating questions from the text below.
Make them clear and meaningful.

Text:
{text}

Format:
Q1:
Q2:
Q3:
Q4:
Q5:
"""

    q_result = generator(
        q_prompt,
        max_new_tokens=200,
        temperature=0.8,
        do_sample=True,
        top_p=0.9,
        repetition_penalty=1.2
    )

    questions_text = q_result[0]["generated_text"].strip()

    # Split generated questions
    questions = [q.strip() for q in questions_text.split("\n") if q.strip()]

    faqs = []

    # Step 2: Generate answer for each question
    for i, question in enumerate(questions[:5], start=1):

        a_prompt = f"""
Answer this question in a detailed manner using only the given text.
Write at least 4-5 complete sentences.

Text:
{text}

Question:
{question}
"""

        a_result = generator(
            a_prompt,
            max_new_tokens=350,
            temperature=0.7,
            do_sample=True,
            top_p=0.9,
            repetition_penalty=1.2
        )

        answer = a_result[0]["generated_text"].strip()

        faqs.append(f"Q{i}: {question}\nA{i}: {answer}")

    return "\n\n".join(faqs)