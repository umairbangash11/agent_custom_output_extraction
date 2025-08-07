from agents import Agent, Runner, RunContextWrapper, function_tool, OpenAIChatCompletionsModel, AsyncOpenAI
from agents.run import RunConfig, RunResult
from agents.items import ToolCallOutputItem
from dotenv import load_dotenv
import os
import asyncio
import re
import json
from agents import enable_verbose_stdout_logging

enable_verbose_stdout_logging()

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables")

# Initialize Gemini client and model
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    openai_client=external_client,
    model="gemini-2.0-flash",
)

# Define your data agent (you'll need to implement this based on your requirements)
@function_tool
async def get_weather(city: str) -> str:
    # Return JSON string
    return f'{{"city": "{city}", "forecast": "sunny"}}'


weather= Agent(
    name="Weather_agent",
    instructions="Get the weather and return it in JSON.",
    tools=[get_weather],
    model=model,
    # Add your agent configuration here
)

# async def extract_json_payload(run_result: RunResult) -> str:
#     for item in reversed(run_result.new_items):
#         if isinstance(item, ToolCallOutputItem) and item.output.strip().startswith("{"):
#             return item.output.strip()
#     return "{}"



#cleanly extracted json
async def extract_json_from_markdown(run_result: RunResult) -> dict:
    for item in reversed(run_result.new_items):
        if isinstance(item, ToolCallOutputItem) and item.output:

            # Case 1: Already a dict
            if isinstance(item.output, dict):
                return item.output

            # Case 2: It's a string
            if isinstance(item.output, str):
                content = item.output.strip()

                # Try extracting from Markdown block
                match = re.search(r"```json\s*(.*?)\s*```", content, re.DOTALL)
                if match:
                    try:
                        return json.loads(match.group(1))
                    except json.JSONDecodeError:
                        continue  # Try next item

                # Try parsing raw JSON
                try:
                    return json.loads(content)
                except json.JSONDecodeError:
                    continue  # Try next item

    raise ValueError("No valid JSON found in tool output")



agent = Agent(
    name="TraigeAgent",
    instructions="Use the weather tool to get weather info and return it in JSON.",
    tools=[weather.as_tool(
        tool_name="get_weather_info",
        tool_description="return the weather info",
        custom_output_extractor=extract_json_from_markdown,
    )],
    model=model,
)

# async def main():
#     # Run the triage agent
#     result = await Runner.run(
#         agent,
#         input="Get the weather for Lahore and return the result in JSON format using get_weather_info tool",
# )
#     print(repr(result.final_output))

async def main():
    result = await Runner.run(
        agent,
        input="Get the weather for Lahore and return the result in JSON format using get_weather_info tool",
    )

    final_json = await extract_json_from_markdown(result)
    print("✅ Final Parsed JSON:\n", final_json)



if __name__ == "__main__":
    asyncio.run(main())