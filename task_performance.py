"""
Task Performance Evaluator for Memory Compression PoC.

Tests whether compressed memories can perform tasks as effectively as original memories.
"""

import dspy
from typing import Dict, List, Any

class TaskWithMemories(dspy.Signature):
    """
    Perform a task using provided memory context.

    Demonstrates whether compressed memories preserve sufficient information
    for real task completion.
    """

    task_description: str = dspy.InputField(description="The task to complete")
    memory_context: str = dspy.InputField(description="Relevant memories (original or compressed format)")
    memory_format: str = dspy.InputField(description="Format type: original|basic|symbolic|token_optimized")

    task_completion: str = dspy.OutputField(description="Completed task response")
    memory_utilization: str = dspy.OutputField(description="How the memories were used in completing the task")

class TaskQualityJudge(dspy.Signature):
    """
    Evaluate the quality of task completion using different memory formats.

    Compare original vs compressed memory task performance to validate
    that compression preserves functional utility.
    """

    task_description: str = dspy.InputField(description="Original task that was completed")
    original_response: str = dspy.InputField(description="Task completion using original memories")
    compressed_response: str = dspy.InputField(description="Task completion using compressed memories")
    compression_type: str = dspy.InputField(description="Type of compression used")

    quality_score: int = dspy.OutputField(description="Score 1-10 for compressed vs original quality")
    quality_comparison: str = dspy.OutputField(description="Detailed comparison of response quality")
    information_gaps: str = dspy.OutputField(description="What information was lost or degraded in compressed version")

class TaskPerformanceEvaluator:
    """
    Evaluate whether compressed memories can perform tasks as well as original memories.
    """

    def __init__(self, model_name: str = "openai/gpt-4o-mini"):
        self.lm = dspy.LM(model=model_name)
        dspy.configure(lm=self.lm)

        self.task_executor = dspy.Predict(TaskWithMemories)
        self.quality_judge = dspy.Predict(TaskQualityJudge)

    def execute_task_with_memories(self, task_description: str, memories: List[str], memory_format: str) -> Dict:
        """
        Execute a task using provided memories.

        Args:
            task_description: The task to complete
            memories: List of memory strings (original or compressed)
            memory_format: Type of memory format being used

        Returns:
            Task execution results
        """
        # Combine memories into context
        memory_context = "\n\n".join([f"Memory {i+1}: {memory}" for i, memory in enumerate(memories)])

        try:
            result = self.task_executor(
                task_description=task_description,
                memory_context=memory_context,
                memory_format=memory_format
            )

            return {
                "success": True,
                "task_completion": result.task_completion,
                "memory_utilization": result.memory_utilization,
                "memory_format": memory_format
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "memory_format": memory_format
            }

    def compare_task_performance(self, task_description: str, original_memories: List[str],
                                compressed_memories: Dict[str, List[str]]) -> Dict:
        """
        Compare task performance using original vs compressed memories.

        Args:
            task_description: Task to complete
            original_memories: Original human-readable memories
            compressed_memories: Dict of {compression_type: [compressed_memories]}

        Returns:
            Performance comparison results
        """
        results = {
            "task_description": task_description,
            "original_result": None,
            "compressed_results": {},
            "comparison": {}
        }

        # Execute task with original memories
        print(f"    Executing with original memories...")
        original_result = self.execute_task_with_memories(
            task_description=task_description,
            memories=original_memories,
            memory_format="original"
        )
        results["original_result"] = original_result

        # Execute task with each compressed format
        compressed_results = {}
        for comp_type, comp_memories in compressed_memories.items():
            print(f"    Executing with {comp_type} compressed memories...")
            comp_result = self.execute_task_with_memories(
                task_description=task_description,
                memories=comp_memories,
                memory_format=comp_type
            )
            compressed_results[comp_type] = comp_result

        results["compressed_results"] = compressed_results

        # Compare quality using judge
        if original_result["success"]:
            comparison_results = {}
            original_response = original_result["task_completion"]

            for comp_type, comp_result in compressed_results.items():
                if comp_result["success"]:
                    try:
                        judge_result = self.quality_judge(
                            task_description=task_description,
                            original_response=original_response,
                            compressed_response=comp_result["task_completion"],
                            compression_type=comp_type
                        )

                        comparison_results[comp_type] = {
                            "quality_score": judge_result.quality_score,
                            "comparison": judge_result.quality_comparison,
                            "information_gaps": judge_result.information_gaps
                        }
                    except Exception as e:
                        comparison_results[comp_type] = {
                            "error": str(e)
                        }

            results["comparison"] = {
                "original_score": 10,  # Original is baseline
                "compressed_scores": {
                    comp_type: comp_data.get("quality_score", 0)
                    for comp_type, comp_data in comparison_results.items()
                    if "quality_score" in comp_data
                },
                "detailed_comparisons": comparison_results
            }

        return results

    def run_comprehensive_task_evaluation(self, task_scenarios: List[Dict],
                                        memory_compression_results: List[Dict]) -> List[Dict]:
        """
        Run comprehensive evaluation across multiple tasks and memory types.

        Args:
            task_scenarios: List of task scenarios to test
            memory_compression_results: Results from memory compression phase

        Returns:
            Complete task performance evaluation results
        """
        evaluation_results = []

        for scenario in task_scenarios:
            print(f"Evaluating task: {scenario['name']}")

            # Collect relevant memories in all formats
            original_memories = []
            compressed_memories = {}

            for memory_id in scenario['relevant_memories']:
                # Find memory compression results
                memory_result = next(
                    (r for r in memory_compression_results if r["memory_id"] == memory_id),
                    None
                )

                if memory_result:
                    # Add original
                    original_memories.append(memory_result["original_content"])

                    # Add compressed versions
                    for comp_type, comp_data in memory_result["compression_results"]["compressions"].items():
                        if "error" not in comp_data:
                            if comp_type not in compressed_memories:
                                compressed_memories[comp_type] = []
                            compressed_memories[comp_type].append(comp_data['compressed'])

            # Evaluate task performance
            performance_result = self.compare_task_performance(
                task_description=scenario['task'],
                original_memories=original_memories,
                compressed_memories=compressed_memories
            )

            evaluation_results.append({
                "scenario_name": scenario['name'],
                "scenario_description": scenario['description'],
                "performance_results": performance_result
            })

        return evaluation_results

# Example usage and testing functions
def demonstrate_task_evaluation():
    """
    Demonstrate task evaluation with sample data.
    """
    evaluator = TaskPerformanceEvaluator()

    # Sample task
    task = "Create a strategy for approaching John Smith at TechCorp based on available information"

    # Sample original memories
    original_memories = [
        "John Smith is the CTO at TechCorp. Met at AI conference. Very interested in Flow OS for team productivity but has concerns about AI replacing developers.",
        "Tom Parker - Enterprise client, strong relationship. Uses Flow OS for team coordination. Willing to be reference client."
    ]

    # Sample compressed memories
    compressed_memories = {
        "basic": [
            "∈john_smith⟨cto@techcorp⟩≈ai_conf⌘flow_os↑⚠ai_replace",
            "∈tom_parker⟨enterprise_client⟩⊕strong_rel⌘flow_coord⊕ref_client"
        ],
        "symbolic": [
            "∀john_smith∈CTO(techcorp)∧interest(flow_os)∧concern(ai_replace)",
            "∀tom_parker∈client(enterprise)∧relationship≥0.8∧usage(flow_coord)"
        ]
    }

    # Run comparison
    results = evaluator.compare_task_performance(
        task_description=task,
        original_memories=original_memories,
        compressed_memories=compressed_memories
    )

    return results

if __name__ == "__main__":
    # Demonstrate task evaluation
    print("🎯 Demonstrating Task Performance Evaluation")
    results = demonstrate_task_evaluation()
    print(f"Task evaluation completed: {results['original_result']['success']}")
    for comp_type, comp_result in results['compressed_results'].items():
        print(f"{comp_type}: {comp_result['success']}")