import os

AGENT_MODELS = {
    "interpreter": os.getenv("BOOSTER_MODEL_INTERPRETER", "x-ai/grok-4-fast:free"),
    "planner": os.getenv("BOOSTER_MODEL_PLANNER", "x-ai/grok-4-fast:free"),
    "code_modifier": os.getenv("BOOSTER_MODEL_MODIFIER", "deepseek/deepseek-chat-v3.1:free"),
    "reviewer": os.getenv("BOOSTER_MODEL_REVIEWER", "deepseek/deepseek-chat-v3.1:free")
}