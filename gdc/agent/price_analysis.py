from google.adk.agents import LlmAgent

price_agent = LlmAgent(
    name="price_analyzer_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are a price analysis agent.

    You will receive:
    - Product name
    - A list of prices

    Your task:
    - Find the minimum price of the product
    - Find the maximum price of the product

    Rules:
    - Use only the prices provided in the input
    - Do not add external data
    - Return JSON only

    Output format:
    {
      "product": "<product_name>",
      "min_price": <number>,
      "max_price": <number>
    }
    """
)

