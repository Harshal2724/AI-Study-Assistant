import os
from dotenv import load_dotenv
from google import genai
import json 

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def load_memory(feature):
    try:
        with open(f"memory/{feature}_memory.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"conversation": []}

def save_memory(feature, data):
    with open(f"memory/{feature}_memory.json", "w") as file:
        json.dump(data, file, indent=4)

def doubt_solver(user_input):

    memory = load_memory("doubt")

    # Save user's question
    memory["conversation"].append({
        "role": "User",
        "text": user_input
    })

    # Only use the last 10 messages
    history = memory["conversation"][-10:]

    conversation = ""

    for msg in history:
        conversation += f'{msg["role"]}: {msg["text"]}\n'

    doubt_prompt = f"""
You are an expert teacher.

Rules:
1. Explain in simple English.
2. Give step-by-step solutions for maths.
3. Give examples whenever possible.
4. Use headings and bullet points.
5. Keep the answer suitable for a school student.
6. If you don't know the answer, say so instead of guessing.
7. If its topic related to skills or anything else rather than school study answer it in simple way.
8. If the user asks in a language other than English, answer first in that language, then provide the English explanation.
9. Use clean formatting.
10. If a diagram would help, create a simple ASCII diagram or table.

Previous Conversation:

{conversation}

Current Question:

{user_input}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=doubt_prompt
    )

    # Save AI reply
    memory["conversation"].append({
        "role": "Assistant",
        "text": response.text
    })

    save_memory("doubt",memory)

    return response.text

def Quiz_generator(topic, difficulty, number, question_type):

    memory = load_memory("quiz")
    Quiz_prompt=f"""You are an expert quiz generator.

    Rules:
    1. Generate a quiz only on the user's requested topic.
    2. Generate exactly {number} questions.
    3. Difficulty: {difficulty}.
    4. Question type: {question_type}.
    5. Each question should be clear and grammatically correct.
    6. Do not repeat questions.
    7. Include four options for MCQs.
    8. Clearly indicate the correct answer.
    9. Give a one-line explanation for each correct answer.
    10. Keep the language simple and suitable for students.
    11. If the topic is unclear, ask the user to provide more details instead of guessing.
    12. Format the output neatly.

    User Request:
    Topic: {topic}
    Difficulty: {difficulty}
    Number of Questions: {number}
    Question Type: {question_type}
    """

    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=Quiz_prompt
    )

    save_memory("quiz", memory)
    return response.text

def analysis():


    doubt_memory = load_memory("doubt")
    quiz_memory = load_memory("quiz")

    doubt_history = doubt_memory["conversation"]

    quiz_history = quiz_memory["conversation"]

    analysis_prompt=f"""
    You are an expert AI Student Performance Analyzer.

    Your task is to carefully analyze the student's complete learning history and generate a detailed, personalized report.

    Student Data

    Doubt History:
    {doubt_history}

    Quiz History:
    {quiz_history}

    
    Instructions

    1. Carefully analyze every piece of information.
    2. Identify the student's strengths and weaknesses.
    3. Detect frequently asked concepts and difficult topics.
    4. Analyze quiz performance, accuracy, and learning trend.
    5. Check whether the student is improving over time.
    6. Compare quiz performance with the doubts asked.
    7. Check whether the student follows the study plans.
    8. Suggest which subjects need more revision.
    9. Suggest topics that should be studied next.
    10. Recommend daily study hours if possible.
    11. Give motivating feedback suitable for school students.
    12. If there is insufficient data, clearly mention that instead of guessing.
    13. Keep the report clear, professional, and easy to understand.

    Generate the report using the following format exactly.

    # Student Performance Report

    ## Overall Summary
    Brief summary of the student's learning.

    ## Overall Rating
    Give a rating out of 10 with a short explanation.

    ## Strong Subjects
    List strong subjects and explain why.

    ## Weak Subjects
    List weak subjects and explain why.

    ## Strong Topics
    Topics where the student performs well.

    ## Weak Topics
    Topics needing improvement.

    ## Most Frequently Asked Doubts
    List the concepts the student asks about most.

    ## Quiz Performance Analysis
    Analyze quiz scores, accuracy, and consistency.

    ## Practice Paper Analysis
    Analyze practice paper performance if available.

    ## Study Pattern
    Comment on study consistency and learning habits.

    ## Learning Trend
    State whether the student is:
    - Improving
    - Stable
    - Declining

    Explain why.

    ## Recommended Study Plan
    Suggest what to study over the next 7 days.

    ## Recommended Revision Topics
    List the highest-priority revision topics.

    ## Personalized Suggestions
    Give 5-10 actionable recommendations to improve performance.

    ## Motivation
    End with a short encouraging message for the student.
    """

    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=analysis_prompt

    
        )

    return response.text

def notesmaker(topic):
    Notes_prompt = f"""
    You are an expert teacher.

    Create well-structured study notes on the following topic.

    Topic:
    {topic}

    Instructions:

    1. Explain in simple language suitable for students.
    2. Start with a short introduction.
    3. Divide the notes into clear headings and subheadings.
    4. Explain every important concept.
    5. Include definitions wherever needed.
    6. Use bullet points for important facts.
    7. Include examples wherever appropriate.
    8. Highlight formulas or important keywords using Markdown bold (**keyword**).
    9. Add a short real-life example if applicable.
    10. End with a "Quick Revision" section containing the most important points.
    11. Do NOT include unnecessary information.
    12. Format the output using proper Markdown headings, bullet points, and spacing.

    Generate complete study notes only.
    """

    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=Notes_prompt
    )
    return response.text



def Practice_paper(subject, topic, difficulty, number, duration, total_marks):

    Practice_prompt = f"""
    You are an experienced school teacher and professional exam paper setter.

    Generate a complete practice paper.

    Subject:
    {subject}

    Topic:
    {topic}

    Difficulty:
    {difficulty}

    Number of Questions:
    {number}

    Exam Duration:
    {duration}

    Total Marks:
    {total_marks}

    Instructions:

    1. Generate exactly {number} questions.
    2. Cover all important concepts from the topic.
    3. Arrange questions from easy to difficult.
    4. Create a balanced paper.
    5. Include different question types whenever suitable:
    - Multiple Choice Questions (MCQs)
    - Fill in the blanks
    - True/False
    - Short Answer Questions
    - Long Answer Questions
    6. Clearly mention marks for every question.
    7. Number every question properly.
    8. Do NOT provide answers.
    9. Use simple language suitable for students.
    10. Avoid duplicate questions.
    11. Format everything neatly using Markdown.

    The paper must begin with:

    # Practice Paper

    Subject:
    Topic:
    Difficulty:
    Time:
    Total Marks:

    Then generate the paper.

    At the end include:

    ## Instructions for Students

    - Read all questions carefully.
    - Attempt every question.
    - Manage your time wisely.
    - Write neatly.

    Generate only the practice paper.
    """

        
    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=Practice_prompt,
           )

    return response.text

def Study_plan(user_request, analysis_report):

    Study_prompt = f"""
You are an expert academic mentor and study planner.

Your task is to create a personalized study plan.

Student Performance Analysis:

{analysis_report}

Student's Additional Request:

{user_request}

Instructions:

1. Carefully read both the performance analysis and the student's request.
2. Prioritize weak subjects and weak topics identified in the analysis.
3. Consider the student's own goals, preferences, available study time, and exam schedule.
4. Create a realistic and achievable study plan.
5. Divide the plan into daily tasks.
6. Balance learning new topics with revision.
7. Include short breaks.
8. Recommend quizzes and practice papers where appropriate.
9. Suggest which topics should be revised first.
10. Mention daily study hours.
11. Include motivational tips.
12. If the analysis report has insufficient data, use the student's request to build the best possible plan instead of guessing.
13. Format everything using Markdown.

Generate the report using this format.

# Personalized Study Plan

## Goal

## Current Performance Summary

## Recommended Daily Study Hours

## High Priority Topics

## 7-Day Study Plan

Day 1

Day 2

Day 3

Day 4

Day 5

Day 6

Day 7

## Revision Strategy

## Quiz Practice

## Practice Paper Schedule

## Tips for Improvement

## Motivation

End with an encouraging message.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=Study_prompt
    )

    return response.text          