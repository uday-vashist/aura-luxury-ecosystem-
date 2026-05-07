import os
import difflib
import vertexai
from vertexai.generative_models import GenerativeModel

class ConciergeAgent:
    def __init__(self):
        # Fallback Knowledge Base
        self.knowledge_base = {
            "gift": "Aura offers exceptional gifts. I highly recommend our Silk Midnight Gown or the Cashmere Oversized Coat. Both arrive in our bespoke luxury packaging.",
            "wife": "For your wife, our Mulberry Silk garments or the elegant Leather Envelope Clutch are timeless choices that she will cherish.",
            "friend": "For a friend, our Silk Chiffon Scarf or the Hand-cut Onyx Cufflinks make beautiful, sophisticated gifts.",
            "material": "Our garments are crafted from the finest materials globally, including pure Mongolian cashmere, mulberry silk, and full-grain calfskin leather.",
            "craftsmanship": "Every piece in the Aura collection is meticulously hand-stitched by master artisans, focusing on exquisite detailing.",
            "order": "Your order is handled with the utmost care. You will receive a tracking number via email as soon as it leaves our atelier.",
            "shipping": "We offer complimentary express shipping worldwide. Orders typically arrive within 2-4 business days.",
            "return": "We accept returns within 14 days of delivery. The item must be in its original, unworn condition.",
            "price": "Our pricing reflects the unparalleled craftsmanship and premium materials used in every piece.",
            "contact": "You may reach our dedicated client service team via the Contact page or directly at concierge@aurabrand.com."
        }
        
        # Initialize Vertex AI
        self.use_ai = False
        try:
            vertexai.init(project="trim-glazing-495106-b3", location="us-central1")
            self.model = GenerativeModel("gemini-1.5-flash-001")
            self.system_instruction = (
                "You are an exclusive, highly sophisticated, and polite luxury fashion concierge for the brand 'Aura'. "
                "You provide exceptional customer service. You speak elegantly and concisely. "
                "You help customers with inquiries about luxury garments, craftsmanship, shipping, returns, and pricing. "
                "Aura materials include pure Mongolian cashmere, mulberry silk, and full-grain calfskin leather. "
                "Complimentary express shipping takes 2-4 business days. Returns are accepted within 14 days."
            )
            self.use_ai = True
        except Exception as e:
            print(f"Vertex AI init failed, falling back to basic mode: {e}")

    def respond(self, message: str) -> str:
        # Try AI First
        if self.use_ai:
            try:
                prompt = f"{self.system_instruction}\n\nCustomer Message: {message}\nConcierge Response:"
                response = self.model.generate_content(prompt)
                return response.text.strip()
            except Exception as e:
                print(f"Generative model failed, using fallback: {e}")
        
        # Fallback to Keyword Logic
        message_lower = message.lower()
        if any(greet in message_lower for greet in ["hello", "hi", "greetings", "good morning", "good evening"]):
            return "Good day. Welcome to Aura. How may I assist you today?"
            
        words = message_lower.split()
        best_match = None
        highest_ratio = 0.0
        
        for key in self.knowledge_base.keys():
            for word in words:
                ratio = difflib.SequenceMatcher(None, word, key).ratio()
                if ratio > 0.75 and ratio > highest_ratio:
                    highest_ratio = ratio
                    best_match = key
                    
        if best_match:
            return self.knowledge_base[best_match]
            
        return "Pardon me, I am currently operating in basic mode while my AI systems undergo maintenance. I can answer questions about shipping, materials, or returns."
