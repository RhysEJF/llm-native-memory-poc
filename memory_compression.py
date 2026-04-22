"""
LLM-Native Memory Compression System
Converts human-readable memories into machine-optimized formats.
"""

import dspy
from typing import Dict, List, Tuple
import json
import re

class MemoryCompressor(dspy.Signature):
    """
    Convert human-readable memory into LLM-optimized machine format.

    Preserve ALL semantic meaning while maximizing token efficiency.
    Use symbols, abbreviations, and compressed notation that LLMs understand.
    """

    memory_content: str = dspy.InputField(description="Human-readable memory content")
    memory_type: str = dspy.InputField(description="Type: person|pattern|solution|context|expertise|relationship")

    compressed_memory: str = dspy.OutputField(description="Machine-optimized compressed format")
    compression_explanation: str = dspy.OutputField(description="Explain the compression symbols and format used")

class SymbolicMemoryCompressor(dspy.Signature):
    """
    Convert memory into symbolic notation optimized for LLM processing.

    Use mathematical/symbolic notation to encode relationships and attributes.
    Focus on maximum semantic density per token.
    """

    memory_content: str = dspy.InputField(description="Human-readable memory")
    memory_type: str = dspy.InputField(description="Memory type for context")

    symbolic_format: str = dspy.OutputField(description="Symbolic mathematical notation")
    symbol_key: str = dspy.OutputField(description="Key explaining symbols used")

class TokenOptimizedCompressor(dspy.Signature):
    """
    Compress memory using the most token-efficient representation possible.

    Use abbreviations, codes, and compact notation while preserving meaning.
    Optimize specifically for LLM token processing efficiency.
    """

    memory_content: str = dspy.InputField(description="Original memory text")
    memory_type: str = dspy.InputField(description="Type of memory")

    token_optimized: str = dspy.OutputField(description="Ultra-compact token-efficient format")
    estimated_token_savings: str = dspy.OutputField(description="Estimated percentage of tokens saved")

class MemoryDecompressor(dspy.Signature):
    """
    Use compressed memory format to answer questions and perform tasks.

    Demonstrate that compressed format preserves semantic meaning
    by successfully completing memory-dependent tasks.
    """

    compressed_memory: str = dspy.InputField(description="Machine-compressed memory format")
    compression_type: str = dspy.InputField(description="Type of compression used")
    task_question: str = dspy.InputField(description="Question or task requiring memory information")

    task_response: str = dspy.OutputField(description="Answer based on compressed memory")
    confidence: str = dspy.OutputField(description="Confidence that compression preserved necessary information")

class CompressionSystem:
    """
    Complete system for testing LLM-native memory compression.
    """

    def __init__(self, model_name: str = "openai/gpt-4o-mini"):
        # Initialize DSPy with specified model
        self.lm = dspy.LM(model=model_name)
        dspy.configure(lm=self.lm)

        # Initialize compression modules
        self.basic_compressor = dspy.Predict(MemoryCompressor)
        self.symbolic_compressor = dspy.Predict(SymbolicMemoryCompressor)
        self.token_compressor = dspy.Predict(TokenOptimizedCompressor)
        self.decompressor = dspy.Predict(MemoryDecompressor)

    def compress_memory(self, memory_content: str, memory_type: str) -> Dict[str, str]:
        """
        Compress a memory using all three compression strategies.

        Returns:
            Dict with compression results and metadata
        """
        results = {
            "original": memory_content,
            "type": memory_type,
            "compressions": {}
        }

        # Basic compression
        try:
            basic_result = self.basic_compressor(
                memory_content=memory_content,
                memory_type=memory_type
            )
            results["compressions"]["basic"] = {
                "compressed": basic_result.compressed_memory,
                "explanation": basic_result.compression_explanation
            }
        except Exception as e:
            results["compressions"]["basic"] = {"error": str(e)}

        # Symbolic compression
        try:
            symbolic_result = self.symbolic_compressor(
                memory_content=memory_content,
                memory_type=memory_type
            )
            results["compressions"]["symbolic"] = {
                "compressed": symbolic_result.symbolic_format,
                "symbol_key": symbolic_result.symbol_key
            }
        except Exception as e:
            results["compressions"]["symbolic"] = {"error": str(e)}

        # Token-optimized compression
        try:
            token_result = self.token_compressor(
                memory_content=memory_content,
                memory_type=memory_type
            )
            results["compressions"]["token_optimized"] = {
                "compressed": token_result.token_optimized,
                "estimated_savings": token_result.estimated_token_savings
            }
        except Exception as e:
            results["compressions"]["token_optimized"] = {"error": str(e)}

        return results

    def test_compression_quality(self, compressed_memory: str, compression_type: str,
                               test_questions: List[str]) -> List[Dict]:
        """
        Test whether compressed memory can answer questions correctly.

        Args:
            compressed_memory: The compressed memory format
            compression_type: Which compression strategy was used
            test_questions: Questions to test semantic preservation

        Returns:
            List of test results
        """
        results = []

        for question in test_questions:
            try:
                response = self.decompressor(
                    compressed_memory=compressed_memory,
                    compression_type=compression_type,
                    task_question=question
                )

                results.append({
                    "question": question,
                    "answer": response.task_response,
                    "confidence": response.confidence,
                    "success": True
                })
            except Exception as e:
                results.append({
                    "question": question,
                    "error": str(e),
                    "success": False
                })

        return results

    def calculate_token_efficiency(self, original: str, compressed: str) -> Dict:
        """
        Calculate token efficiency gains from compression.

        Simple approximation: 4 characters per token average.
        """
        original_chars = len(original)
        compressed_chars = len(compressed)

        # Rough token estimation (4 chars per token average)
        original_tokens = original_chars / 4
        compressed_tokens = compressed_chars / 4

        if original_tokens == 0:
            return {"error": "Empty original text"}

        compression_ratio = compressed_tokens / original_tokens
        savings_percentage = (1 - compression_ratio) * 100

        return {
            "original_chars": original_chars,
            "compressed_chars": compressed_chars,
            "original_tokens_est": round(original_tokens, 1),
            "compressed_tokens_est": round(compressed_tokens, 1),
            "compression_ratio": round(compression_ratio, 3),
            "savings_percentage": round(savings_percentage, 1)
        }

def demonstrate_compression_formats():
    """
    Show different compression format examples for documentation.
    """
    examples = {
        "Basic Structured": {
            "original": "John Smith is the CTO at TechCorp. Met at AI conference. Interested in Flow OS but concerned about AI replacing developers.",
            "compressed": "∈john_smith⟨cto@techcorp⟩≈ai_conf⌘flow_os↑⚠ai_replace"
        },
        "Symbolic Mathematical": {
            "original": "Authentication pattern: Always implement rate limiting first. High confidence. Applied to 5+ projects.",
            "compressed": "∀auth_sys→rate_limit∈priority[1]∧confidence∈[0.9,1.0]∧applications≥5"
        },
        "Token Optimized": {
            "original": "Problem: Git merge conflicts. Solution: Pre-commit hooks. Result: 90% reduction, 2hrs saved/dev/week.",
            "compressed": "P:git_conflicts→S:pre_commit_hooks→R:90%↓+2h/dev/wk"
        }
    }

    return examples

if __name__ == "__main__":
    # Demonstrate different compression formats
    examples = demonstrate_compression_formats()
    print("=== Compression Format Examples ===")
    for name, example in examples.items():
        print(f"\n{name}:")
        print(f"Original: {example['original']}")
        print(f"Compressed: {example['compressed']}")

        # Calculate token savings
        original_tokens = len(example['original']) / 4
        compressed_tokens = len(example['compressed']) / 4
        savings = (1 - compressed_tokens / original_tokens) * 100
        print(f"Token savings: ~{savings:.0f}%")