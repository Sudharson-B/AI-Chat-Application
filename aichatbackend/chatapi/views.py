from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import google.generativeai as genai

# Configure the API key once (you can also do this in settings.py)
genai.configure(api_key="your api key")

@api_view(['POST'])
def process_prompt(request):
    prompt = request.data.get('prompt', '')
    
    try:
        # Create the model
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        # Generate content
        response = model.generate_content(prompt)
        ai_response = response.text
        
        return Response({'response': ai_response}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)