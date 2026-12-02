# Lab 2: Architectures: A ReAct Agent From Scratch: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Classify a thermostat, a chess engine and a ReAct agent as reactive, deliberative or hybrid, with one reason each.

Thermostat – Reactive Agent: A thermostat is reactive because it responds directly to the current temperature. When the temperature falls below the set level, it switches on the heater. It follows simple condition-action rules without planning.

Chess Engine – Deliberative Agent: A chess engine is deliberative because it examines possible moves, considers their consequences and selects the best move based on its analysis. It uses planning and reasoning before taking action.

ReAct Agent – Hybrid Agent: A ReAct agent is hybrid because it combines reasoning and reacting. It thinks about what to do, performs an action using a tool and observes the result before deciding on the next step.


## Q2. In the trace above, which lines are percepts, and which are actions?

Percepts are the information the agent receives from its environment, while actions are the operations it performs to achieve its goal.
•	Percepts: The original user question and the observations returned by the calculator after each calculation.
•	Actions: The calculator tool calls and their inputs, as well as the final finish action.
•	Observation: The actual result returned by the tool after the agent executes an action. For example, when the agent calls the calculator to multiply 12 by 7, the observation is 84.
The Thought lines represent the agent's reasoning and decision-making process


## Q3. Why do we pass `stop=["Observation:"]` when calling the model?

_We pass stop=["Observation:"] to prevent the model from generating its own observation. The observation must come from the actual execution of a tool by the Python program.
This ensures that the agent receives real results from its tools instead of allowing the model to invent or assume the results. It also helps maintain the correct Thought, Action and Observation sequence.


## Q4. Map the trace above to the BDI terms belief, desire and intention.

The ReAct trace can be connected to the three BDI components as follows:
•	Belief: The information the agent knows, including the user's budget, the prices of the items and the results returned by the calculator.
•	Desire: The goal of helping the trader determine how much money will remain after purchasing the items.
•	Intention: The plan the agent commits to following. It first calculates the total cost of the items and then subtracts that amount from the available budget.
In conclusion, the BDI model helps explain how an intelligent agent uses its knowledge, goals and plans to make decisions and complete tasks.


