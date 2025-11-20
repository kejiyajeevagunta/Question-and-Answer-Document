"""
routes/main_routes.py
----------------------
This file defines all web routes for the Q&A application.

It handles:
  - The home page with a text form (for context + question)
  - Processing the input using an LLM
  - Displaying the model's answer
"""

from flask import Blueprint, render_template, request
from transformers import pipeline

# Create a blueprint for modular routes
main_blueprint = Blueprint("main", __name__)

# MODEL_NAME: deepset/roberta-base-squad2
MODEL_NAME = "deepset/roberta-base-squad2"

# Initialize the Hugging Face Question Answering pipeline
qa_pipeline = pipeline("question-answering", model=MODEL_NAME)

@main_blueprint.route("/", methods=["GET", "POST"])
def index():
    """
    Handles both GET and POST requests:
    - GET: Show the input form
    - POST: Process the question and context and return an answer
    """
    if request.method == "POST":
        # Get user input from form fields
        context = request.form["context"]
        question = request.form["question"]

        # Feed data into the model
        result = qa_pipeline({
            "context": context,
            "question": question
        })

        # Extract the best answer
        answer = result["answer"]

        # Render the result page
        return render_template(
            "result.html",
            context=context,
            question=question,
            answer=answer
        )

    # For GET requests, show the input form
    return render_template("index.html")
