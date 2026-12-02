
# Campus Information Facts

The following information is fictional and is provided only for testing the Campus Information Bot.

1. The fictional campus library is called Greenfield Library.
2. Greenfield Library opens from 8:00 AM to 8:00 PM on weekdays.
3. The fictional student affairs office is located in Unity Building.
4. The student affairs office handles student enquiries and general support.
5. The fictional campus health centre is called Sunrise Health Centre.
6. Sunrise Health Centre operates from 9:00 AM to 5:00 PM on weekdays.
7. The fictional campus cafeteria is called Harmony Cafeteria.
8. Harmony Cafeteria serves breakfast from 7:00 AM to 10:00 AM.
# DCIT 403 – Laboratory 1
## Test Results and Observations

### 1. LLM Temperature Experiments

**Temperature 0**
### 1. LLM Temperature Experiments

**Temperature 0 – Three Runs**

**Observation:**

The three responses generated at temperature 0 were generally consistent in their explanations. Runs 1 and 3 produced almost identical responses, while Run 2 used slightly different wording and examples. The responses maintained the same general meaning and structure.

**Result:** PASS

**Temperature 1 – Three Runs**

**Observation:**

The three responses generated at temperature 1 showed greater variation in wording, structure and length. Run 1 provided a detailed explanation with a table, Run 2 gave a shorter explanation and included learning as an additional characteristic, while Run 3 presented a more simplified explanation. This demonstrates greater variation in the model's responses at a higher temperature.

**Result:** PASS

**Comparison:**

At temperature 0, the model produced more consistent and predictable responses. At temperature 1, the responses showed greater diversity in wording, structure and presentation. Both settings were able to provide relevant explanations of intelligent agents.
**Result:** PASS

**Comparison:**
Temperature 0 produced more consistent responses, while temperature 1 allowed greater variation and creativity in the generated responses.

---

### 2. Campus Information Bot Test

**Observation:**
The Campus Information Bot successfully started and responded to questions entered through the terminal. It used the information provided in the `facts.md` file to generate its answers.

The bot also demonstrated that it could maintain conversation context by using previous messages when responding to follow-up questions.

When asked about information that was not included in the campus facts, the bot politely indicated that it did not have the required information instead of inventing an answer.

**Result:** PASS

---

### 3. Six Chatbot Tests

**Observation:**
The chatbot was tested using different questions to examine its ability to retrieve campus information, respond to questions, maintain conversation context and handle requests outside its capabilities.

The tests demonstrated that the chatbot followed its instructions and provided responses based on the available campus facts.

**Result:** PASS

---

### 4. Failure Identification and Correction

**Observation:**
During development, the chatbot initially encountered an error because the `facts` variable had not been defined. This was corrected by loading the campus facts from the `facts.md` file before creating the system prompt.

Another issue occurred because the program initially referenced an incorrect facts filename and location. The file path was corrected to point to the actual `facts.md` file inside the `lab01` directory.

After these corrections, the chatbot executed successfully and responded to user questions.

**Result:** PASS

---

### 5. General Laboratory Observations

The laboratory demonstrated how Large Language Models can be integrated into simple software applications using Python.

It also showed that:
- Temperature settings influence the variation and consistency of generated responses.
- A system prompt helps control an LLM's behaviour.
- Providing a knowledge base allows a chatbot to answer questions using specific information.
- Conversation history helps an LLM maintain context during interactions.
- Proper error handling and file management are important when developing AI applications.

### Conclusion

The laboratory activities were completed successfully. The experiments demonstrated the basic operation of an LLM-powered application, the importance of prompt design, and how a chatbot can use a predefined knowledge base to provide information while avoiding unsupported answers.