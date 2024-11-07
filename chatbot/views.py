"""AI chatbot API powered by OpenAI GPT with configurable system prompts and session tracking."""
import json
from django.http import JsonResponse
from django.conf import settings
from rest_framework.decorators import api_view
from .models import Prompt, UserSession


def get_openai_client():
    import openai
    openai.api_key = settings.OPENAI_API_KEY
    return openai


@api_view(['POST'])
def ask_gpt(request):
    """
    Send a message to GPT with a configurable system prompt.
    Supports conversation history for multi-turn dialogue.
    """
    data = request.data
    user_message = data.get("message", "")
    prompt_id = data.get("prompt_id", 1)
    conversation_history = data.get("history", [])

    try:
        system_prompt = Prompt.objects.get(prompt_id=prompt_id).prompt
    except Prompt.DoesNotExist:
        system_prompt = "You are a helpful assistant."

    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(conversation_history)
    messages.append({"role": "user", "content": user_message})

    try:
        openai = get_openai_client()
        response = openai.chat.completions.create(
            model="gpt-4",
            messages=messages,
            max_tokens=2000,
            temperature=0.7,
        )
        reply = response.choices[0].message.content
        return JsonResponse({"reply": reply, "usage": {
            "prompt_tokens": response.usage.prompt_tokens,
            "completion_tokens": response.usage.completion_tokens,
        }})
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


@api_view(['POST'])
def save_customer_info(request):
    """Save customer information and test results."""
    d = request.data
    session = UserSession.objects.create(
        test_id=d.get("test_id", ""), full_name=d.get("full_name", ""),
        email=d.get("email", ""), city=d.get("city", ""),
        promo_code=d.get("promo_code", ""))
    return JsonResponse({"success": True, "id": session.id}, status=201)


@api_view(['POST'])
def save_test_result(request):
    """Save chatbot test/quiz results for a user session."""
    d = request.data
    try:
        session = UserSession.objects.get(test_id=d["test_id"])
        session.test_result = d.get("test_result")
        session.save()
        return JsonResponse({"success": True})
    except UserSession.DoesNotExist:
        return JsonResponse({"error": "Session not found"}, status=404)
