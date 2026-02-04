from ...llm_config import LLMConfig, model_supports_structured_output
from ..baseclass import ResearchAgent
from ..utils.parse_output import create_type_parser
from . import ToolAgentOutput
from deep_researcher.tools.glkb_tool import glkb_tool

INSTRUCTIONS = """
You are a specialized agent designed to handle GLKB-related tasks.
"""

def init_glkb_agent(config: LLMConfig) -> ResearchAgent:
    selected_model = config.fast_model

    return ResearchAgent(
        name="GLKBAgent",
        instructions=INSTRUCTIONS,
        tools=[glkb_tool],
        model=config.fast_model,
        output_type=ToolAgentOutput if model_supports_structured_output(selected_model) else None,
        output_parser=create_type_parser(ToolAgentOutput) if not model_supports_structured_output(selected_model) else None
    )
