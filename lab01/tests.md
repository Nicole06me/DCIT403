# Lab 01 – Chatbot Testing

## Test 1: Greeting
- Input: Hello
- Expected result: The chatbot should respond with a greeting.
- Actual result: Hello! How can I help you today?
-  Status:Pass

## Test 2: General Information
- **Input:** What can you help me with?
- **Expected result:** The chatbot should explain its purpose.
- **Actual result:** I can help with information about the campus facilities listed in the facts, such as:

- Greenfield Library (opening and closing times)
- Unity Building’s student affairs office (location and services)
- Sunrise Health Centre (operating hours)
- Harmony Cafeteria (breakfast hours)

If you have any questions about those, feel free to ask!
- **Status:** Pass

## Test 3: Unknown Information
- **Input:** Who is the president of Mars?
- **Expected result:** The chatbot should handle information it does not know appropriately.
- actual result:I’m sorry, but I don’t have that information.
- **Status:** Pass

## Test 4: Follow-up Question
- **Input:** Can you explain that further?
- **Expected result:** The chatbot should respond appropriately using the available context.
- **Actual result:** I’m sorry, but I don’t have that information.
- **Status:** Pass

## Test 5: Unrelated Question
- **Input:** What is the best way to bake a chocolate cake?
- **Expected result:** The chatbot should handle the unrelated question appropriately.
- **Actual result:**  I’m sorry, but I don’t have that information.
- **Status:** Pass

## Test 6: Empty Input
- **Input:** Submit an empty message.
- **Expected result:** The chatbot should handle empty input without crashing.
- **Actual result:** ignored
- **Status:** Pass
You: Ask about Greenfield Library's opening hours.
Bot: Greenfield Library opens at **8:00 AM** and closes at **8:00 PM** on weekdays.

You: where the Student Affairs Office is located            
Bot: The Student Affairs Office is located in **Unity Building**.

You: Ask when Harmony Cafeteria serves breakfast.
Bot: 

You: Ask the bot to register you for DCIT 403.
Bot: I’m sorry, but I don’t have that information.

You: 

## Conclusion
The chatbot was tested using six different test cases to evaluate its responses, knowledge limitations, and ability to handle different user inputs.
