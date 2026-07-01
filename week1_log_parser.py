# Week 1, Day 2: Functions and **kwargs
import json

log_messages = [
    "ERROR 404: User not found in database",
    "INFO 200: Server started successfully",
    "WARNING 500: High memory usage detected"
]

# --- NEW CONCEPTS: Functions ---
# A function is a reusable block of code that takes inputs (arguments) and returns an output.


def parse_log(log_string):
    """Takes a raw log string and returns a structured dictionary."""
    words = log_string.split(" ")

    return {
        "level": words[0],
        "code": int(words[1].replace(":", "")),
        "message": " ".join(words[2:])
    }


# Let's test our function on all logs!
parsed_logs = []
for log in log_messages:
    parsed_logs.append(parse_log(log))

print("--- Parsed Logs ---")
print(json.dumps(parsed_logs, indent=4))

# --- NEW CONCEPTS: **kwargs (Keyword Arguments) ---
# **kwargs allows a function to accept any number of named arguments as a dictionary.
# This is incredibly useful for generating AI Prompts where the inputs might change!


def generate_system_prompt(**kwargs):
    """Generates an LLM system prompt using provided key-value pairs."""
    prompt = "You are an AI assistant analyzing system logs. Here are the details:\n"

    # kwargs is just a dictionary of all the arguments we pass in!
    for key, value in kwargs.items():
        prompt += f"- {key.capitalize()}: {value}\n"

    prompt += "\nPlease provide a summary of the issue and a recommended fix."
    return prompt


# Let's use our first parsed log (the ERROR) to generate a prompt for an AI
first_log = parsed_logs[0]

print("\n--- Generated AI Prompt ---")
# We use ** to unpack our dictionary as keyword arguments into the function
ai_prompt = generate_system_prompt(**first_log)
print(ai_prompt)

print("--- Generating Bulk AI Prompts ---")

for log_dict in parsed_logs:
    # Unpack the current dictionary directly into the prompt generator
    prompt = generate_system_prompt(**log_dict)

print(prompt)
print("-" * 40)  # Visual separator between prompts
