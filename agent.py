from llama_cpp import Llama
from helper import search_context

model_path = "models/qwen2.5-0.5b-instruct-q4_K_M.gguf"

llm = Llama(
    model_path=model_path,
    n_ctx=4096,
    n_gpu_layers=-1,
    chat_format="qwen",   
)

def answer_question(question):
    context = search_context(question)
    print("DEBUG CONTEXT:\n", context)


    messages = [
        {
            "role": "system",
            "content": (
                "You are a code QA assistant. "
                "Use ONLY the provided context. "
                "If the answer is not in the context, say: 'Not found in the ingested files.'"
            )
        },
        {
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion: {question}"
        }
    ]

    response = llm.create_chat_completion(
        messages=messages,
        max_tokens=200,
        temperature=0.2,
    )

    answer = response["choices"][0]["message"]["content"].strip()
    return answer
