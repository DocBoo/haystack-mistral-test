# Use Mistral Generative Models

import os
from haystack.dataclasses import ChatMessage
from haystack_integrations.components.generators.mistral import MistralChatGenerator

# os.environ["MISTRAL_API_KEY"] = "YOUR_MISTRAL_API_KEY"
model = "mistral-medium-latest"

client = MistralChatGenerator(model=model)


response = client.run(
    messages=[ChatMessage.from_user("What is the best French cheese?")]
)
print(response)

# Reply:
# ======
'''

{
  "replies": [
    {
      "role": "assistant",
      "content": "The \"best\" French cheese is subjective and depends on personal taste, but there are several iconic varieties that are widely celebrated for their unique flavors, textures, and cultural significance. Here are some of the most renowned French cheeses, often considered among the best:\n\n1. Brie de Meaux\n   - Type: Soft, creamy, cow's milk\n   - Why it's great: Known as the \"Queen of Cheeses,\" it has a rich, buttery flavor with a velvety texture. Best enjoyed at room temperature with a crusty baguette.\n\n2. Camembert de Normandie\n   - Type: Soft, bloomy rind, cow's milk\n   - Why it's great: Similar to Brie but more intense and earthy. It has a creamy interior and a slightly stronger aroma.\n\n3. Roquefort\n   - Type: Blue cheese, sheep's milk\n   - Why it's great: One of the world’s most famous blue cheeses, with a tangy, salty, and slightly spicy flavor. Made in the caves of Roquefort-sur-Soulzon.\n\n4. Comté\n   - Type: Hard, aged, cow's milk\n   - Why it's great: A nutty, complex Alpine cheese that improves with age (from 4 months to over 24 months). Great for melting or eating on its own.\n\n5. Reblochon\n   - Type: Semi-soft, washed rind, cow's milk\n   - Why it's great: Creamy and slightly fruity, it’s a key ingredient in Tartiflette, a classic French potato dish.\n\n6. Époisses de Bourgogne\n   - Type: Soft, washed rind, cow's milk\n   - Why it's great: One of the strongest-smelling cheeses, with a rich, creamy, and slightly spicy flavor. Napoleon reportedly loved it!\n\n7. Munster\n   - Type: Soft, washed rind, cow's milk\n   - Why it's great: A pungent, aromatic cheese from Alsace, often enjoyed with cumin and potatoes.\n\n8. Chèvre (Goat Cheese)\n   - Types: Fresh (like Bûche de Chèvre), aged (like Crottin de Chavignol)\n   - Why it's great: Ranges from mild and tangy to sharp and crumbly. A staple in French cuisine.\n\n9. Beaufort\n   - Type: Hard, cow's milk\n   - Why it's great: A smooth, nutty cheese from the Alps, often compared to Gruyère but with a sweeter profile.\n\n10. Saint-Nectaire\n   - Type: Semi-soft, cow's milk\n   - Why it's great: A rustic, slightly earthy cheese with a creamy texture, perfect for cheese platters.\n\nHonorable Mentions:\n- Pont-l'Évêque (square-shaped, creamy)\n- Livaro (strong, pungent)\n- Bleu d'Auvergne (another excellent blue cheese)\n\nHow to Choose?\n- For beginners: Brie or Camembert (mild and creamy).\n- For bold flavors: Roquefort or Époisses.\n- For melting: Comté or Reblochon.\n- For a picnic: Chèvre or Saint-Nectaire.\n\nFrance has over 1,000 types of cheese, so the best one is truly a matter of personal preference! Would you like recommendations based on a specific taste or dish?"
    }
  ]
}

'''