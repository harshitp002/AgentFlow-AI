from app.llm import llm

print("=" * 50)
print("Testing Gemini LLM")
print("=" * 50)

response = llm.invoke("Say hello in one sentence.")

print("\nResponse:")
print(response.content)

print("\n✅ LLM test passed!")