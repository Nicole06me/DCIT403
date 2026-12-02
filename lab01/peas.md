
# PEAS Description: Campus Information Bot

## 1. PEAS Framework

| Component | Description |
|---|---|
| Performance Measure | Provides accurate answers, responds clearly, avoids inventing information, and responds within a reasonable time. |
| Environment | Students, campus information, university offices, lecture venues, and the information provided in the facts file. |
| Actuators | Text responses displayed to the user through the terminal. |
| Sensors | User questions and the conversation history received as text input. |

## 2. Environment Properties

### 1. Partially Observable
The bot does not have access to every piece of university information. It only knows the information supplied to it.

### 2. Stochastic
The language model may produce different responses to similar questions, particularly when temperature is increased.

### 3. Sequential
The current response may depend on previous questions and answers in the conversation.

### 4. Static
The environment is treated as static during a conversation because the campus facts do not change while the bot is answering questions.

### 5. Discrete
The interaction takes place through separate text messages and responses.

### 6. Multi-agent
The environment involves at least two interacting participants: the student and the Campus Information Bot.

## 3. Conclusion

The Campus Information Bot is an intelligent agent that receives information through text, processes user questions, and responds using its available campus facts and conversation history.
