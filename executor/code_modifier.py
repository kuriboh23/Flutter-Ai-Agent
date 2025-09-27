# # code_modifier.py

# from clients.openrouter_client import call_model
# from utils.logger import log
# from config import MODELS

# class CodeModifier:
#     def modify_code(self, file_path: str, instruction: str, original_code: str) -> dict:
#         if not original_code.strip():
#             return {"status": "error", "message": "Booster couldn't read original code before modify."}

#         prompt = (
#             f"You are a Flutter code assistant.\n"
#             f"Task: {instruction}\n\n"
#             f"Here is the current content of {file_path}:\n"
#             f"{original_code.strip()}\n\n"
#             f"Reply ONLY with the modified full file code."
#         )
#         updated_code = call_model(prompt, model=MODELS["router_llm"])

#         # BEFORE WRITE: Compare with original
#         if updated_code.strip() == original_code.strip():
#             return {
#                 "status": "noop",
#                 "message": f"No change made to {file_path}. Code identical."
#             }

#         # Otherwise, write new code as usual
#         try:
#             with open(file_path, "w", encoding="utf-8") as f:
#                 f.write(updated_code)
#             log(f"[✏️] Booster updated {file_path} successfully.")
#             return {
#                 "status": "success",
#                 "instruction": instruction
#             }
#         except Exception as e:
#             return {"status": "error", "message": str(e)}