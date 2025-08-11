"""
Test suite for the orchestrator-workers shopping agent.
"""

import unittest
from unittest.mock import Mock, patch
import sys
from pathlib import Path

# Add agent-examples to path
current_dir = Path(__file__).parent
agent_examples_dir = current_dir.parent / "agent-examples"
sys.path.append(str(agent_examples_dir))

from orchestrator_workers_shopping_agent import ShoppingAgentOrchestrator, parse_tasks
from orchestrator_workers_prompts import ORCHESTRATOR_PROMPT, WORKER_PROMPT


class TestShoppingAgentOrchestrator(unittest.TestCase):
    """Test cases for ShoppingAgentOrchestrator."""

    def setUp(self):
        """Set up test fixtures."""
        self.orchestrator = ShoppingAgentOrchestrator(
            orchestrator_prompt=ORCHESTRATOR_PROMPT,
            worker_prompt=WORKER_PROMPT
        )

    def test_init(self):
        """Test orchestrator initialization."""
        self.assertEqual(self.orchestrator.orchestrator_prompt, ORCHESTRATOR_PROMPT)
        self.assertEqual(self.orchestrator.worker_prompt, WORKER_PROMPT)

    def test_format_prompt(self):
        """Test prompt formatting."""
        template = "Hello {name}, your budget is ${budget}"
        result = self.orchestrator._format_prompt(template, name="John", budget=500)
        expected = "Hello John, your budget is $500"
        self.assertEqual(result, expected)

    def test_format_prompt_missing_variable(self):
        """Test prompt formatting with missing variable."""
        template = "Hello {name}, your budget is ${budget}"
        with self.assertRaises(ValueError):
            self.orchestrator._format_prompt(template, name="John")

    @patch('orchestrator_workers_shopping_agent.llm_call')
    def test_process(self, mock_llm_call):
        """Test the main process method."""
        # Mock LLM responses
        orchestrator_response = """
        <analysis>
        This is a test analysis of the shopping query.
        </analysis>
        <tasks>
        <task>
        <type>product_matching</type>
        <description>Find products matching criteria</description>
        </task>
        <task>
        <type>price_optimization</type>
        <description>Optimize for budget</description>
        </task>
        </tasks>
        """
        
        worker_response = """
        <response>
        This is a test worker response.
        </response>
        """
        
        mock_llm_call.side_effect = [orchestrator_response, worker_response, worker_response]
        
        result = self.orchestrator.process(
            "Find business casual clothes under $500",
            {"budget": 500}
        )
        
        # Verify result structure
        self.assertIn("analysis", result)
        self.assertIn("worker_results", result)
        self.assertEqual(len(result["worker_results"]), 2)
        
        # Verify worker results
        for worker_result in result["worker_results"]:
            self.assertIn("type", worker_result)
            self.assertIn("description", worker_result)
            self.assertIn("result", worker_result)


class TestParseTasksFunction(unittest.TestCase):
    """Test cases for the parse_tasks function."""

    def test_parse_single_task(self):
        """Test parsing a single task."""
        xml_input = """
        <task>
        <type>product_matching</type>
        <description>Find matching products</description>
        </task>
        """
        
        result = parse_tasks(xml_input)
        expected = [{
            "type": "product_matching",
            "description": "Find matching products"
        }]
        self.assertEqual(result, expected)

    def test_parse_multiple_tasks(self):
        """Test parsing multiple tasks."""
        xml_input = """
        <task>
        <type>product_matching</type>
        <description>Find matching products</description>
        </task>
        <task>
        <type>price_optimization</type>
        <description>Optimize pricing</description>
        </task>
        """
        
        result = parse_tasks(xml_input)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["type"], "product_matching")
        self.assertEqual(result[1]["type"], "price_optimization")

    def test_parse_task_without_type(self):
        """Test parsing task without type (should get default)."""
        xml_input = """
        <task>
        <description>Find matching products</description>
        </task>
        """
        
        result = parse_tasks(xml_input)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["type"], "default")
        self.assertEqual(result[0]["description"], "Find matching products")

    def test_parse_empty_input(self):
        """Test parsing empty input."""
        result = parse_tasks("")
        self.assertEqual(result, [])

    def test_parse_malformed_xml(self):
        """Test parsing malformed XML."""
        xml_input = """
        <task>
        <type>product_matching
        <description>Find matching products</description>
        </task>
        """
        
        result = parse_tasks(xml_input)
        # Should handle gracefully and return what it can parse
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["description"], "Find matching products")


class TestIntegration(unittest.TestCase):
    """Integration tests for the shopping agent."""

    def setUp(self):
        """Set up integration test fixtures."""
        self.orchestrator = ShoppingAgentOrchestrator(
            orchestrator_prompt=ORCHESTRATOR_PROMPT,
            worker_prompt=WORKER_PROMPT
        )

    @patch('orchestrator_workers_shopping_agent.llm_call')
    def test_end_to_end_shopping_flow(self, mock_llm_call):
        """Test complete shopping agent flow."""
        # Mock realistic responses
        orchestrator_response = """
        <analysis>
        The user is looking for business casual clothing within a $500 budget. 
        I'll break this down into product matching, price optimization, and style recommendations.
        </analysis>
        <tasks>
        <task>
        <type>product_matching</type>
        <description>Identify business casual items within budget</description>
        </task>
        <task>
        <type>price_optimization</type>
        <description>Ensure selections stay within $500 budget</description>
        </task>
        <task>
        <type>style_recommendation</type>
        <description>Provide styling advice for business casual look</description>
        </task>
        </tasks>
        """
        
        worker_responses = [
            "<response>Found blazers, chinos, and dress shirts suitable for business casual.</response>",
            "<response>Optimized selection totals $425, leaving $75 for accessories.</response>",
            "<response>Recommend navy blazer with gray chinos for versatile professional look.</response>"
        ]
        
        mock_llm_call.side_effect = [orchestrator_response] + worker_responses
        
        # Execute the process
        result = self.orchestrator.process(
            "Find business casual wardrobe under $500",
            {
                "budget": 500,
                "style": "business casual",
                "user_preferences": {"colors": ["navy", "gray"]}
            }
        )
        
        # Verify comprehensive result
        self.assertIsInstance(result, dict)
        self.assertIn("analysis", result)
        self.assertIn("worker_results", result)
        
        # Verify analysis
        self.assertIn("business casual", result["analysis"])
        self.assertIn("$500", result["analysis"])
        
        # Verify all workers executed
        self.assertEqual(len(result["worker_results"]), 3)
        worker_types = [w["type"] for w in result["worker_results"]]
        expected_types = ["product_matching", "price_optimization", "style_recommendation"]
        self.assertEqual(set(worker_types), set(expected_types))


if __name__ == "__main__":
    unittest.main()
