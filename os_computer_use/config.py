# Define the models to use in the agent

from os_computer_use import providers

# grounding_model = providers.OSAtlasProvider()
grounding_model = providers.ShowUIProvider()

# vision_model = providers.FireworksProvider("llama-3.2")
# vision_model = providers.OpenAIProvider("gpt-4o")
# vision_model = providers.AnthropicProvider("claude-3.5-sonnet")
# vision_model = providers.AnthropicProvider("claude-sonnet-4-20250514")
# vision_model = providers.MoonshotProvider("moonshot-v1-vision")
# vision_model = providers.MistralProvider("pixtral")
vision_model = providers.GroqProvider("meta-llama/llama-4-scout-17b-16e-instruct")
# vision_model = providers.OpenRouterProvider("qwen-2.5-vl")
# vision_model = providers.GeminiProvider("gemini-1.5-flash")

# action_model = providers.FireworksProvider("llama-3.3")
# action_model = providers.OpenAIProvider("gpt-4o")
# action_model = providers.AnthropicProvider("claude-3.5-sonnet")
# vision_model = providers.MoonshotProvider("moonshot-v1-vision")
# action_model = providers.MistralProvider("mistral")
# action_model = providers.GroqProvider("llama-3.3")
action_model = providers.GroqProvider("qwen/qwen3-32b")