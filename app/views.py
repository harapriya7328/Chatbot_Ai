from django.shortcuts import render

# Create your views here.


def chatbot_view(request):

    response = ""

    if request.method == "POST":

        user_message = request.POST.get("message").lower()

        if "hello" in user_message:
            response = "Hello! How can I help you?"

        elif "hi" in user_message:
            response = "Hi there!"

        elif "how are you" in user_message:
            response = "I am fine."

        elif "your name" in user_message:
            response = "I am Django ChatBot."

        elif "bye" in user_message:
            response = "Goodbye!"

        else:
            response = "Sorry, I don't understand."

    return render(request, "index.html", {"response": response})