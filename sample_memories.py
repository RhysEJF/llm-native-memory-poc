"""
Sample memory dataset for testing LLM-native compression.
Based on real memory types from Flow OS system.
"""

SAMPLE_MEMORIES = [
    {
        "id": "person_001",
        "type": "person",
        "content": "John Smith is the CTO at TechCorp. Met at AI conference in San Francisco. Very interested in Flow OS for improving team productivity but has concerns about AI replacing developers. Wants to see ROI calculations before making decision. Email: john@techcorp.com"
    },
    {
        "id": "person_002",
        "type": "person",
        "content": "Sarah Martinez, Product Manager at StartupCo. Connected via LinkedIn. Building a new project management tool. Interested in Flow OS for automating repetitive tasks. Has budget of $10K/month. Prefers hands-on demos over presentations."
    },
    {
        "id": "pattern_001",
        "type": "pattern",
        "content": "When building authentication systems, always implement rate limiting first. Without it, brute force attacks will overwhelm the system. Use exponential backoff and track failed attempts by IP address. Confidence: HIGH. Applied successfully in 5+ projects."
    },
    {
        "id": "pattern_002",
        "type": "pattern",
        "content": "Client meetings are most productive when agenda is shared 24 hours in advance. Include specific questions and expected outcomes. Reduces meeting time by 30% and increases action item completion. Confidence: MEDIUM. Based on 15 client interactions."
    },
    {
        "id": "solution_001",
        "type": "solution",
        "content": "Problem: Git merge conflicts in team of 8 developers. Solution: Implemented pre-commit hooks with automated formatting and branch naming conventions. Result: 90% reduction in merge conflicts, 2 hours saved per week per developer. Tags: git, automation, team-productivity"
    },
    {
        "id": "solution_002",
        "type": "solution",
        "content": "Problem: Customer onboarding taking 3 weeks, causing churn. Solution: Created automated onboarding sequence with progress tracking and proactive check-ins. Result: Reduced onboarding to 5 days, increased retention by 40%. Tags: onboarding, automation, customer-success"
    },
    {
        "id": "context_001",
        "type": "context",
        "content": "Flow OS v2.3 launch scheduled for May 15th. Key features: relationship-aware memory system, GEPA optimization, adversarial training loops. Primary concern: performance with large memory datasets. Testing with 10K+ memories required before launch."
    },
    {
        "id": "context_002",
        "type": "context",
        "content": "Q2 revenue target: $150K ARR. Currently at $89K ARR. Need 12 new enterprise clients at $5K/month average. Pipeline has 25 qualified prospects. Conversion rate target: 50%. Key blocker: demonstrating ROI for AI productivity gains."
    },
    {
        "id": "expertise_001",
        "type": "expertise",
        "content": "Deep expertise in AI agent orchestration and workflow automation. 8+ years building data pipelines and growth systems. Specializes in taking messy ideas and figuring out what the market actually wants. Strong background in first-principles problem solving and cutting through founder bias."
    },
    {
        "id": "expertise_002",
        "type": "expertise",
        "content": "Expert in venture building and growth strategy. Helps founders navigate product-market fit challenges and scale technical teams. Known for translating complex AI concepts into business value propositions. Builds tools that make humans more effective rather than replacing them."
    },
    {
        "id": "relationship_001",
        "type": "relationship",
        "content": "Tom Parker - Enterprise client, TechFlow Industries. Strong relationship, high trust. Uses Flow OS for team coordination. Concerned about scaling to 100+ users. Willing to be reference client for new features. Last interaction: April 18th, discussed memory performance optimization."
    },
    {
        "id": "relationship_002",
        "type": "relationship",
        "content": "Lisa Chen - Former colleague, now VP Engineering at DataCorp. Maintains good relationship, occasional coffee meetings. Could be potential client or partnership opportunity. Interested in AI productivity tools. Skeptical about AI hype, prefers practical solutions."
    }
]

# Test questions for semantic preservation validation
TEST_QUESTIONS = [
    {
        "memory_id": "person_001",
        "questions": [
            "What is John Smith's role and company?",
            "What are his concerns about AI?",
            "What does he want to see before making a decision?"
        ]
    },
    {
        "memory_id": "pattern_001",
        "questions": [
            "What should you implement first in authentication systems?",
            "How confident is this pattern?",
            "How many projects has this been applied to?"
        ]
    },
    {
        "memory_id": "solution_001",
        "questions": [
            "What was the original problem?",
            "What was the solution implemented?",
            "What were the quantified results?"
        ]
    },
    {
        "memory_id": "context_001",
        "questions": [
            "When is the Flow OS v2.3 launch scheduled?",
            "What are the key features?",
            "What is the primary concern?"
        ]
    }
]

# Task scenarios for performance testing
TASK_SCENARIOS = [
    {
        "name": "client_planning",
        "description": "Plan approach for new client based on person and relationship memories",
        "relevant_memories": ["person_001", "relationship_001", "expertise_002"],
        "task": "Create a strategy for approaching John Smith at TechCorp based on available information"
    },
    {
        "name": "technical_problem_solving",
        "description": "Solve technical problem using pattern and solution memories",
        "relevant_memories": ["pattern_001", "solution_001", "solution_002"],
        "task": "Recommend approach for reducing customer onboarding time while maintaining security"
    },
    {
        "name": "business_context_planning",
        "description": "Create business plan using context and expertise memories",
        "relevant_memories": ["context_002", "expertise_001", "expertise_002"],
        "task": "Develop strategy to reach Q2 revenue target of $150K ARR"
    }
]