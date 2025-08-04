# Use Mistral Generative Models, with streaming response.

import os

from haystack.components.generators.utils import print_streaming_chunk
from haystack.dataclasses import ChatMessage
from haystack_integrations.components.generators.mistral import MistralChatGenerator

# os.environ["MISTRAL_API_KEY"] = "YOUR_MISTRAL_API_KEY"
model = "mistral-medium-latest"

client = MistralChatGenerator(
    model=model,
    streaming_callback=print_streaming_chunk
)

response = client.run(
    messages=[ChatMessage.from_user("What is the best French cheese?")]
)
print(response)

# Reply:
# ======
'''

[ASSISTANT]
The "best" French cheese is subjective and depends on personal taste, but here are some of the most celebrated and iconic French cheeses, each with its own unique character:

### **Top Contenders for the Best French Cheese:**
1. **Camembert de Normandie** – A creamy, buttery, and slightly earthy soft cheese with a bloomy rind. It’s a classic French cheese with a rich, mushroomy flavor.
2. **Brie de Meaux** – Often called the "Queen of Cheeses," this soft, velvety Brie has a delicate, nutty, and slightly tangy taste.
3. **Roquefort** – A legendary blue cheese made from sheep’s milk, aged in natural caves for a sharp, tangy, and slightly salty flavor.
4. **Comté** – A firm, nutty, and slightly sweet Alpine cheese with complex flavors that develop with aging (from fruity to caramel-like).
5. **Reblochon** – A creamy, semi-soft cheese from the Alps with a rich, buttery, and slightly nutty taste—perfect for tartiflette.
6. **Époisses de Bourgogne** – A pungent, washed-rind cheese with a strong aroma and a creamy, almost liquid texture when ripe.
7. **Munster** – A strong-smelling, soft cheese with a smooth, tangy, and slightly spicy flavor.
8. **Beaufort** – A firm, fruity, and slightly floral Alpine cheese, often compared to Gruyère but with a more refined taste.
9. **Saint-Nectaire** – A semi-soft, earthy cheese with a nutty and slightly grassy flavor, great for melting.
10. **Fourme d’Ambert** – A mild, creamy blue cheese with a delicate, slightly sweet taste.

### **Which One Should You Try?**
- **For beginners:** Brie de Meaux or Camembert (mild and creamy).
- **For blue cheese lovers:** Roquefort or Fourme d’Ambert.
- **For strong flavors:** Époisses or Munster.
- **For melting:** Comté or Reblocon (great for fondue or tartiflette).

If you're looking for the most prestigious, **Brie de Meaux** and **Roquefort** are often considered the kings of French cheese. But the best one is ultimately the one you enjoy the most!

Would you like recommendations based on a specific dish or pairing?

{
  "replies": [
    {
      "role": "assistant",
      "content": "The \"best\" French cheese is subjective and depends on personal taste, but here are some of the most celebrated and iconic French cheeses, each with its own unique character:\n\n### Top Contenders for the Best French Cheese:\n1. Camembert de Normandie – A creamy, buttery, and slightly earthy soft cheese with a bloomy rind. It’s a classic French cheese with a rich, mushroomy flavor.\n2. Brie de Meaux – Often called the \"Queen of Cheeses,\" this soft, velvety Brie has a delicate, nutty, and slightly tangy taste.\n3. Roquefort – A legendary blue cheese made from sheep’s milk, aged in natural caves for a sharp, tangy, and slightly salty flavor.\n4. Comté – A firm, nutty, and slightly sweet Alpine cheese with complex flavors that develop with aging (from fruity to caramel-like).\n5. Reblochon – A creamy, semi-soft cheese from the Alps with a rich, buttery, and slightly nutty taste—perfect for tartiflette.\n6. Époisses de Bourgogne – A pungent, washed-rind cheese with a strong aroma and a creamy, almost liquid texture when ripe.\n7. Munster – A strong-smelling, soft cheese with a smooth, tangy, and slightly spicy flavor.\n8. Beaufort – A firm, fruity, and slightly floral Alpine cheese, often compared to Gruyère but with a more refined taste.\n9. Saint-Nectaire – A semi-soft, earthy cheese with a nutty and slightly grassy flavor, great for melting.\n10. Fourme d’Ambert – A mild, creamy blue cheese with a delicate, slightly sweet taste.\n\n### Which One Should You Try?\n- For beginners: Brie de Meaux or Camembert (mild and creamy).\n- For blue cheese lovers: Roquefort or Fourme d’Ambert.\n- For strong flavors: Époisses or Munster.\n- For melting: Comté or Reblocon (great for fondue or tartiflette).\n\nIf you're looking for the most prestigious, Brie de Meaux and Roquefort are often considered the kings of French cheese. But the best one is ultimately the one you enjoy the most!\n\nWould you like recommendations based on a specific dish or pairing?"
    }
  ]
}

'''