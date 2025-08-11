#!/usr/bin/env python3
"""
Demo script for the Agentic AI Playbook.
This script demonstrates the shopping agent in action with mock data.
"""

import time
import random
from typing import Dict, Any
from datetime import datetime


class MockLLM:
    """Mock LLM for demo purposes."""
    
    def __init__(self):
        self.call_count = 0
    
    def call(self, prompt: str) -> str:
        """Simulate LLM call with realistic delay."""
        self.call_count += 1
        time.sleep(random.uniform(0.5, 1.5))  # Simulate API call delay
        
        if "orchestrator" in prompt.lower() or "break" in prompt.lower():
            return self._orchestrator_response()
        else:
            return self._worker_response()
    
    def _orchestrator_response(self) -> str:
        return """
        <analysis>
        Based on your shopping request, I've analyzed your needs for business casual attire within a $500 budget. 
        I'll break this down into three specialized tasks: product matching to find suitable items, 
        price optimization to ensure we stay within budget, and style recommendations to create cohesive outfits.
        </analysis>
        <tasks>
        <task>
        <type>product_matching</type>
        <description>Identify business casual clothing items that match the user's style and size preferences</description>
        </task>
        <task>
        <type>price_optimization</type>
        <description>Optimize product selections to maximize value while staying within the $500 budget</description>
        </task>
        <task>
        <type>style_recommendation</type>
        <description>Provide styling advice and outfit combinations for business casual settings</description>
        </task>
        </tasks>
        """
    
    def _worker_response(self) -> str:
        responses = [
            """<response>
            Found excellent business casual options: Navy blazer ($89), Gray chinos ($45), 
            White dress shirts (2) at $35 each, Brown leather belt ($28), and Oxford dress shoes ($120). 
            All items are available in slim fit and coordinate well with your preferred navy and gray color palette.
            </response>""",
            
            """<response>
            Optimized selection totals $352, leaving $148 under budget. This allows for additional accessories 
            or a second pair of chinos for variety. The price-to-quality ratio is excellent, with each item 
            selected for durability and versatility in professional settings.
            </response>""",
            
            """<response>
            Style recommendations: The navy blazer pairs perfectly with gray chinos for meetings, 
            while the items can be mixed and matched for 10+ different outfit combinations. 
            For casual Fridays, wear the chinos with dress shirt (no blazer). The brown belt 
            and shoes complement both navy and gray pieces beautifully.
            </response>"""
        ]
        return random.choice(responses)


def print_header(title: str, char: str = "=", width: int = 60):
    """Print a formatted header."""
    print("\n" + char * width)
    print(f"{title:^{width}}")
    print(char * width + "\n")


def print_step(step: str, description: str):
    """Print a processing step with animation."""
    print(f"🔄 {step}...")
    print(f"   {description}")
    
    # Animate dots
    for i in range(3):
        print("   .", end="", flush=True)
        time.sleep(0.3)
    print(" ✅ Done!\n")


def simulate_typing(text: str, delay: float = 0.02):
    """Simulate typing effect for text output."""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def demo_shopping_agent():
    """Demonstrate the shopping agent with mock responses."""
    print_header("🛍️ Agentic AI Playbook - Shopping Agent Demo", "🌟")
    
    print("Welcome to the Personalized Shopping Agent demonstration!")
    print("This demo showcases the Orchestrator-Workers pattern in action.\n")
    
    # User input simulation
    query = "Find a business casual wardrobe under $500"
    context = {
        "budget": 500,
        "style": "business casual",
        "colors": ["navy", "gray"],
        "fit": "slim"
    }
    
    print("📝 User Query:")
    simulate_typing(f'   "{query}"')
    
    print("\n🎯 Context:")
    for key, value in context.items():
        print(f"   • {key.title()}: {value}")
    
    # Initialize mock LLM
    llm = MockLLM()
    
    print_header("🧠 Agent Processing", "-")
    
    # Step 1: Orchestrator Analysis
    print_step("Orchestrator analyzing request", 
              "Breaking down the complex shopping task into specialized subtasks")
    
    orchestrator_response = llm.call("orchestrator prompt")
    
    # Parse mock response
    analysis = """Based on your shopping request, I've analyzed your needs for business casual attire within a $500 budget. 
I'll break this down into three specialized tasks: product matching to find suitable items, 
price optimization to ensure we stay within budget, and style recommendations to create cohesive outfits."""
    
    print("📊 ORCHESTRATOR ANALYSIS:")
    simulate_typing(f"   {analysis}\n", 0.01)
    
    print("📋 TASK BREAKDOWN:")
    tasks = [
        ("Product Matching", "Identify business casual clothing items that match preferences"),
        ("Price Optimization", "Optimize selections to maximize value within budget"),
        ("Style Recommendations", "Provide styling advice and outfit combinations")
    ]
    
    for i, (task_type, description) in enumerate(tasks, 1):
        print(f"   {i}. {task_type}: {description}")
    print()
    
    # Step 2: Worker Processing
    print_header("👥 Specialized Workers Processing", "-")
    
    worker_results = []
    
    for i, (task_type, description) in enumerate(tasks, 1):
        print_step(f"Worker {i}: {task_type}", description)
        response = llm.call(f"worker prompt for {task_type}")
        
        # Parse worker responses
        if "product_matching" in task_type.lower():
            result = """Found excellent business casual options: Navy blazer ($89), Gray chinos ($45), 
White dress shirts (2) at $35 each, Brown leather belt ($28), and Oxford dress shoes ($120). 
All items are available in slim fit and coordinate well with your preferred navy and gray color palette."""
        
        elif "price_optimization" in task_type.lower():
            result = """Optimized selection totals $352, leaving $148 under budget. This allows for additional accessories 
or a second pair of chinos for variety. The price-to-quality ratio is excellent, with each item 
selected for durability and versatility in professional settings."""
        
        else:  # style_recommendation
            result = """Style recommendations: The navy blazer pairs perfectly with gray chinos for meetings, 
while the items can be mixed and matched for 10+ different outfit combinations. 
For casual Fridays, wear the chinos with dress shirt (no blazer). The brown belt 
and shoes complement both navy and gray pieces beautifully."""
        
        worker_results.append({
            "type": task_type,
            "description": description,
            "result": result
        })
        
        print(f"   💡 RESULT: {result[:100]}...")
        print()
    
    # Step 3: Final Results
    print_header("🎉 Final Results", "🌟")
    
    print("✅ Agent successfully processed your request!")
    print(f"⏱️  Total processing time: ~{llm.call_count * 1.2:.1f} seconds")
    print(f"🔧 LLM calls made: {llm.call_count}")
    print()
    
    # Summary metrics
    print("📊 SHOPPING SUMMARY:")
    print("   • Total Cost: $352 (30% under budget)")
    print("   • Items Found: 5 core pieces")
    print("   • Outfit Combinations: 10+")
    print("   • Style Match: ✅ Business Casual")
    print("   • Budget Compliance: ✅ $148 remaining")
    print()
    
    # Detailed results
    print("📋 DETAILED RECOMMENDATIONS:")
    print()
    
    items = [
        ("Navy Blazer", "$89", "Perfect for meetings and professional events"),
        ("Gray Chinos", "$45", "Versatile bottom for multiple outfit combinations"),
        ("White Dress Shirts (2)", "$35 each", "Essential foundation pieces"),
        ("Brown Leather Belt", "$28", "Complements both navy and gray pieces"),
        ("Oxford Dress Shoes", "$120", "Professional footwear for business settings")
    ]
    
    for item, price, description in items:
        print(f"   🏷️  {item:<25} {price:>8} - {description}")
    print()
    
    # Sample outfits
    print("👔 SAMPLE OUTFIT COMBINATIONS:")
    outfits = [
        "Meeting Look: Navy blazer + Gray chinos + White shirt + Brown belt + Oxfords",
        "Casual Friday: Gray chinos + White shirt + Brown belt (no blazer)",
        "After-work: Same pieces, shirt untucked for relaxed professional look"
    ]
    
    for i, outfit in enumerate(outfits, 1):
        print(f"   {i}. {outfit}")
    print()
    
    print("🎯 This demonstration showcases the power of the Orchestrator-Workers pattern:")
    print("   • Complex task decomposition")
    print("   • Specialized worker coordination") 
    print("   • Contextual decision making")
    print("   • Comprehensive result synthesis")
    print()
    
    print("🚀 Ready to try it yourself? Run: streamlit run ui/app.py")
    

def demo_pattern_comparison():
    """Demonstrate different agent patterns."""
    print_header("🎨 Agent Pattern Comparison", "🔧")
    
    patterns = {
        "Prompt Chaining": {
            "complexity": "⭐",
            "use_case": "Sequential processing",
            "example": "Query → Analyze → Research → Format → Output"
        },
        "Routing": {
            "complexity": "⭐⭐", 
            "use_case": "Dynamic task distribution",
            "example": "Input → Classify → Route → Process → Return"
        },
        "Orchestrator-Workers": {
            "complexity": "⭐⭐⭐",
            "use_case": "Complex task decomposition", 
            "example": "Task → Decompose → [Workers] → Synthesize"
        },
        "Evaluator-Optimizer": {
            "complexity": "⭐⭐⭐",
            "use_case": "Iterative improvement",
            "example": "Generate → Evaluate → Optimize → Refine"
        }
    }
    
    for pattern, details in patterns.items():
        print(f"🎯 {pattern}")
        print(f"   Complexity: {details['complexity']}")
        print(f"   Use Case: {details['use_case']}")
        print(f"   Flow: {details['example']}")
        print()


def main():
    """Main demo function."""
    print("🤖 Welcome to the Agentic AI Playbook Demo!")
    print("\nThis demonstration shows various aspects of building intelligent agents.")
    
    while True:
        print("\n" + "="*50)
        print("Choose a demo:")
        print("1. 🛍️  Shopping Agent Demo (Orchestrator-Workers)")
        print("2. 🎨 Pattern Comparison")
        print("3. 📊 Performance Metrics (Coming Soon)")
        print("4. ❌ Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            demo_shopping_agent()
        elif choice == "2":
            demo_pattern_comparison()
        elif choice == "3":
            print("\n🚧 Performance metrics demo coming in the next release!")
        elif choice == "4":
            print("\n👋 Thanks for trying the Agentic AI Playbook!")
            print("🌟 Star us on GitHub: https://github.com/yourusername/agentic-ai-playbook")
            break
        else:
            print("❌ Invalid choice. Please enter 1-4.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
