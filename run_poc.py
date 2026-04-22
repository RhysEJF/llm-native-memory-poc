"""
Main proof of concept runner for LLM-native memory compression.

Tests the hypothesis that LLM-optimized memory formats can achieve
significant token savings while preserving semantic meaning and task performance.
"""

import json
import time
from datetime import datetime
from typing import Dict, List

from sample_memories import SAMPLE_MEMORIES, TEST_QUESTIONS, TASK_SCENARIOS
from memory_compression import CompressionSystem
from task_performance import TaskPerformanceEvaluator

def run_compression_poc():
    """
    Run complete proof of concept for LLM-native memory compression.
    """
    print("🚀 Starting LLM-Native Memory Compression Proof of Concept")
    print("=" * 60)

    # Initialize systems
    compression_system = CompressionSystem()
    task_evaluator = TaskPerformanceEvaluator()

    # Results storage
    results = {
        "timestamp": datetime.now().isoformat(),
        "hypothesis": "LLM-native compressed memories achieve 50-75% token reduction while preserving semantic meaning",
        "methodology": "Compare original vs compressed memories across semantic preservation and task performance tests",
        "memory_compression_results": [],
        "semantic_preservation_results": [],
        "task_performance_results": [],
        "summary": {}
    }

    # Phase 1: Compress all sample memories
    print("\n📦 Phase 1: Compressing Sample Memories")
    print("-" * 40)

    for i, memory in enumerate(SAMPLE_MEMORIES):
        print(f"Compressing memory {i+1}/{len(SAMPLE_MEMORIES)}: {memory['type']} - {memory['id']}")

        # Compress using all strategies
        compression_result = compression_system.compress_memory(
            memory_content=memory['content'],
            memory_type=memory['type']
        )

        # Calculate efficiency for each compression type
        for comp_type, comp_data in compression_result["compressions"].items():
            if "error" not in comp_data:
                efficiency = compression_system.calculate_token_efficiency(
                    original=memory['content'],
                    compressed=comp_data['compressed']
                )
                comp_data.update(efficiency)

        results["memory_compression_results"].append({
            "memory_id": memory['id'],
            "memory_type": memory['type'],
            "original_content": memory['content'],
            "compression_results": compression_result
        })

        # Show best compression for this memory
        best_savings = 0
        best_format = None
        for comp_type, comp_data in compression_result["compressions"].items():
            if "savings_percentage" in comp_data and comp_data["savings_percentage"] > best_savings:
                best_savings = comp_data["savings_percentage"]
                best_format = comp_type

        if best_format:
            print(f"  Best: {best_format} - {best_savings}% token savings")
        else:
            print(f"  Compression failed for memory {memory['id']}")

    # Phase 2: Test semantic preservation
    print("\n🧠 Phase 2: Testing Semantic Preservation")
    print("-" * 40)

    for test_case in TEST_QUESTIONS:
        memory_id = test_case["memory_id"]
        questions = test_case["questions"]

        # Find the compressed versions of this memory
        memory_result = next(
            (r for r in results["memory_compression_results"] if r["memory_id"] == memory_id),
            None
        )

        if not memory_result:
            continue

        print(f"Testing memory: {memory_id}")

        # Test each compression format
        for comp_type, comp_data in memory_result["compression_results"]["compressions"].items():
            if "error" in comp_data:
                continue

            print(f"  Testing {comp_type} compression...")

            # Test all questions for this compression
            test_results = compression_system.test_compression_quality(
                compressed_memory=comp_data['compressed'],
                compression_type=comp_type,
                test_questions=questions
            )

            results["semantic_preservation_results"].append({
                "memory_id": memory_id,
                "compression_type": comp_type,
                "compressed_memory": comp_data['compressed'],
                "test_results": test_results,
                "success_rate": sum(1 for r in test_results if r["success"]) / len(test_results)
            })

            success_rate = sum(1 for r in test_results if r["success"]) / len(test_results) * 100
            print(f"    Success rate: {success_rate}%")

    # Phase 3: Test task performance
    print("\n🎯 Phase 3: Testing Task Performance")
    print("-" * 40)

    for task_scenario in TASK_SCENARIOS:
        print(f"Testing task: {task_scenario['name']}")

        # Get relevant memories in both original and compressed formats
        relevant_originals = []
        relevant_compressed = {}

        for memory_id in task_scenario['relevant_memories']:
            # Find original memory
            original_memory = next(
                (m for m in SAMPLE_MEMORIES if m['id'] == memory_id),
                None
            )
            if original_memory:
                relevant_originals.append(original_memory['content'])

            # Find compressed versions
            memory_result = next(
                (r for r in results["memory_compression_results"] if r["memory_id"] == memory_id),
                None
            )
            if memory_result:
                for comp_type, comp_data in memory_result["compression_results"]["compressions"].items():
                    if "error" not in comp_data:
                        if comp_type not in relevant_compressed:
                            relevant_compressed[comp_type] = []
                        relevant_compressed[comp_type].append(comp_data['compressed'])

        # Test task performance with original vs compressed memories
        task_results = task_evaluator.compare_task_performance(
            task_description=task_scenario['task'],
            original_memories=relevant_originals,
            compressed_memories=relevant_compressed
        )

        results["task_performance_results"].append({
            "task_name": task_scenario['name'],
            "task_description": task_scenario['task'],
            "performance_comparison": task_results
        })

        # Show results summary
        if "comparison" in task_results:
            print(f"  Original memory performance: {task_results['comparison']['original_score']}/10")
            for comp_type, score in task_results['comparison']['compressed_scores'].items():
                print(f"  {comp_type} compressed performance: {score}/10")

    # Phase 4: Generate summary
    print("\n📊 Phase 4: Generating Results Summary")
    print("-" * 40)

    summary = generate_results_summary(results)
    results["summary"] = summary

    # Print summary
    print_results_summary(summary)

    # Save complete results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"poc_results_{timestamp}.json"

    with open(filename, 'w') as f:
        json.dump(results, f, indent=2)

    print(f"\n💾 Complete results saved to: {filename}")
    print(f"📝 View detailed results: cat {filename}")

    return results

def generate_results_summary(results: Dict) -> Dict:
    """
    Generate summary statistics from PoC results.
    """
    summary = {
        "compression_efficiency": {},
        "semantic_preservation": {},
        "task_performance": {},
        "hypothesis_validation": {}
    }

    # Compression efficiency analysis
    all_savings = []
    compression_type_savings = {}

    for memory_result in results["memory_compression_results"]:
        for comp_type, comp_data in memory_result["compression_results"]["compressions"].items():
            if "savings_percentage" in comp_data:
                all_savings.append(comp_data["savings_percentage"])

                if comp_type not in compression_type_savings:
                    compression_type_savings[comp_type] = []
                compression_type_savings[comp_type].append(comp_data["savings_percentage"])

    if all_savings:
        summary["compression_efficiency"] = {
            "average_savings": round(sum(all_savings) / len(all_savings), 1),
            "max_savings": round(max(all_savings), 1),
            "min_savings": round(min(all_savings), 1),
            "by_compression_type": {
                comp_type: {
                    "average": round(sum(savings) / len(savings), 1),
                    "count": len(savings)
                }
                for comp_type, savings in compression_type_savings.items()
            }
        }

    # Semantic preservation analysis
    preservation_rates = []
    for result in results["semantic_preservation_results"]:
        preservation_rates.append(result["success_rate"])

    if preservation_rates:
        summary["semantic_preservation"] = {
            "average_success_rate": round(sum(preservation_rates) / len(preservation_rates) * 100, 1),
            "tests_passed": sum(preservation_rates),
            "total_tests": len(preservation_rates)
        }

    # Hypothesis validation
    avg_savings = summary["compression_efficiency"].get("average_savings", 0)
    avg_preservation = summary["semantic_preservation"].get("average_success_rate", 0)

    hypothesis_met = avg_savings >= 50 and avg_preservation >= 80

    summary["hypothesis_validation"] = {
        "target_token_savings": "50-75%",
        "achieved_token_savings": f"{avg_savings}%",
        "target_semantic_preservation": ">80%",
        "achieved_semantic_preservation": f"{avg_preservation}%",
        "hypothesis_validated": hypothesis_met,
        "conclusion": "VALIDATED" if hypothesis_met else "PARTIALLY_VALIDATED"
    }

    return summary

def print_results_summary(summary: Dict):
    """
    Print formatted results summary.
    """
    print("🏆 PROOF OF CONCEPT RESULTS")
    print("=" * 40)

    # Compression efficiency
    if "compression_efficiency" in summary:
        comp_eff = summary["compression_efficiency"]
        print(f"📦 Compression Efficiency:")
        print(f"   Average token savings: {comp_eff.get('average_savings', 0)}%")
        print(f"   Range: {comp_eff.get('min_savings', 0)}% - {comp_eff.get('max_savings', 0)}%")

        if "by_compression_type" in comp_eff:
            for comp_type, stats in comp_eff["by_compression_type"].items():
                print(f"   {comp_type}: {stats['average']}% average")

    # Semantic preservation
    if "semantic_preservation" in summary:
        sem_pres = summary["semantic_preservation"]
        print(f"\n🧠 Semantic Preservation:")
        print(f"   Success rate: {sem_pres.get('average_success_rate', 0)}%")
        print(f"   Tests passed: {sem_pres.get('tests_passed', 0)}/{sem_pres.get('total_tests', 0)}")

    # Hypothesis validation
    if "hypothesis_validation" in summary:
        hyp_val = summary["hypothesis_validation"]
        print(f"\n✅ Hypothesis Validation:")
        print(f"   Token savings target: {hyp_val['target_token_savings']}")
        print(f"   Token savings achieved: {hyp_val['achieved_token_savings']}")
        print(f"   Semantic preservation target: {hyp_val['target_semantic_preservation']}")
        print(f"   Semantic preservation achieved: {hyp_val['achieved_semantic_preservation']}")
        print(f"   Result: {hyp_val['conclusion']}")

if __name__ == "__main__":
    try:
        results = run_compression_poc()
    except Exception as e:
        print(f"❌ Error running PoC: {e}")
        import traceback
        traceback.print_exc()