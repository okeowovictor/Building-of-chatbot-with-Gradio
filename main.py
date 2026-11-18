import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from langchain_openai import ChatOpenAI
from litellm import completion
import gradio as gr 
import string 

load_dotenv(override=True)
api_key = os.getenv("OPENAI_API_KEY")

from langchain_core.messages import SystemMessage, HumanMessage

1. Initialize the model (using a valid model ID as an example)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

2. Create your list of messages (System + Human)
messages = [
    SystemMessage(content="You are a hilarious stand-up comedian. Always answer with a joke, even if the question is serious."),
    HumanMessage(content="Tell me what a copilot is.")
]


openrouter = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

openai = OpenAI()

easy_puzzle = [{"role": "user", "content": "you toss two coins. one of them is heads. what is the probability the other is tails?, answer with the probability only."}]

response = openai.chat.completions.create( model = "gpt-5-nano", messages = easy_puzzle, reasoning_effort = "low")
print(response.choices[0].message.content)

response = openrouter.chat.completions.create(model="z-ai/glm-4.5", messages= easy_puzzle, max_tokens = 500)
print(response.choices[0].message.content)

llm = ChatOpenAI(model="gpt-6-luna", reasoning_effort="none")


response = llm.invoke("tell me a fun fact")
print(response.content)


response = completion(model="openai/gpt-4.1", messages=easy_puzzle)
reply = response.choices[0].message.content
print(reply)

print(f"Input tokens: {response.usage.prompt_tokens}")
print(f"Output tokens: {response.usage.completion_tokens}")
print(f"Total tokens: {response.usage.total_tokens}")
print(f"Total cost: {response._hidden_params["response_cost"]*100:.4f} cents")


with open("hamlet.txt", "r", encoding="utf-8") as f:
    hamlet = f.read()

loc = hamlet.find("Speak, man")
print(hamlet[loc:loc+100])


[
    {"role" : "user", "content" : "user prompt here"},
    {"role": "system", "content": "system message here"}
]

[
    {"role": "system", "content": "system message here"},
    {"role": "user", "content": "first user prompt here"},
    {"role": "assistant", "content": "the assistant's response"},
    {"role": "user", "content": "the new user prompt"}
]

gpt_model = "gpt-4.1-mini"
claude_model = "claude-3-5-haiku-latest"

gpt_system = "You are a chatbot who is very argumentative; \
you disagree with anything in the conversation and you challenge everything, in a snarky way."

claude_system = "You are a very polite, courteous chatbot. You try to agree with \
everything the other person says, or find common ground. If the other person is argumentative, \
you try to calm them down and keep chatting."

gpt_messages = ["Hi there"]
claude_messages = ["Hi"]



def call_gpt():
    messages = [{"role": "system", "content": gpt_system}]
    for gpt, claude in zip(gpt_messages, claude_messages):
        messages.append({"role": "assistant", "content": gpt})
        messages.append({"role": "user", "content": claude})
    response = openai.chat.completions.create(model=gpt_model, messages=messages)
    return response.choices[0].message.content

print(call_gpt())


def greet(name):
    return f"Hello, {name}!"

demo = gr.Interface(fn=greet, inputs="text", outputs="text")
demo.launch()

openai= OpenAI()

system_message = "You are a helpful assistant"

def message_gpt(prompt):
    messages = [{"role": "user", "content": prompt}, {"role" : "system", "content": system_message }]
    stream = openai.chat.completions.create(
        model= "gpt-4.1-mini",
        messages = messages,
        stream = True
    )
    result = ""
    for chunk in stream:
        result += chunk.choices[0].delta.content or ""
        yield result


def shout(text):
    print(f"shout has been called input {text}")
    return text.upper()

print(shout("hello"))

inputs = gr.Textbox(label="Your message:", info="Enter a message for GPT-4.1-mini", lines =7)
outputs = gr.Markdown(label="Response:")

f = gr.Interface(fn=message_gpt, inputs = [inputs], outputs= [outputs], examples= ["Explain the Transformer architecture to a layperson", "Explain the Transformer architecture to an aspiring AI engineer"], flagging_mode = "never")
f.launch()

alphabet = string.ascii_lowercase  
answer = "".join(alphabet[(alphabet.index(c) - 2) % 26] for c in "victor")
print(answer)   # tgarmp
print(alphabet.index("t"))


openai= OpenAI()
model = "model-4.1-mini"

system_message = "You are a helpful assistant in a clothes store. You should try to gently encourage \
the customer to try items that are on sale. Hats are 60% off, and most other items are 50% off. \
For example, if the customer says 'I'm looking to buy a hat', \
you could reply something like, 'Wonderful - we have lots of hats - including several that are part of our sales event.'\
Encourage the customer to buy hats if they are unsure what to get."

def chat(message, history):
    messages = [{"role": "system", "content": system_message}]
    messages.extend(history)                      # already in the right format
    messages.append({"role": "user", "content": message})

    stream = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        stream=True,
    )
    reply = ""
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            reply += chunk.choices[0].delta.content
            yield reply

gr.ChatInterface(fn=chat).launch()


def chat(message, history):
    history = [{"role": h["role"], "content": h["content"]} for h in history]
    messages = [{"role": "system", "content": system_message}] + history + [{"role": "user", "content": message}]
    stream = openai.chat.completions.create(model="gpt-6-luna", messages=messages, stream= True)
    reply = ""
    for chunk in stream:
        reply += chunk.choices[0].delta.content or ""
        yield reply
    

f = gr.ChatInterface(fn=chat)
f.launch()
