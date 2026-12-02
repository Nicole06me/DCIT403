# Lab 1: Agents Then and Now: PEAS and Your First LLM Call: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).


## Q1. Give the PEAS description of a self-checkout machine at a supermarket.

**Answer:**

- **Performance Measure:** Accurate scanning of items, correct payment processing, short waiting time, customer satisfaction and prevention of scanning errors.
- **Environment:** Supermarket, customers, products, barcode labels, payment systems and checkout area.
- **Actuators:** Display screen, scanner feedback, payment terminal, receipt printer and automatic gate.
- **Sensors:** Barcode scanner, weighing scale, touchscreen, payment reader and cameras.

## Q2. Is the Campus Info Bot's environment episodic or sequential? Justify your answer using what the bot needs to remember.

**Answer:**

The Campus Info Bot operates in a sequential environment because its responses can depend on previous interactions. It needs to remember earlier messages in the conversation to understand follow-up questions and maintain context. Each interaction can therefore influence the next response.

## Q3. Which part of an LLM agent plays the role of the percept sequence?

**Answer:**

The conversation history, stored as a sequence of messages, plays the role of the percept sequence. It contains the user's previous inputs and other relevant information that the LLM agent uses to understand the current situation and generate an appropriate response.

## Q4. An agent gives a wrong office location because its facts block was out of date. Was it irrational? Explain.

**Answer:**

Not necessarily. The agent may have acted rationally based on the information available in its facts block at the time. However, the information was outdated, causing it to produce an incorrect answer. This shows that an agent's performance depends on the quality and accuracy of the information it receives. Updating its knowledge base would help it provide more accurate responses.