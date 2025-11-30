# Configuration constants for the public-lite repo.

# Redacted for public repository.
# In production, this contains a highly-tuned system prompt.
ANALYSIS_SYSTEM_PROMPT = """
You are an expert in personality psychology and cognitive analysis.
Conduct an analysis based on:
1. Demographics
2. Personality (OCEAN, HEXACO, MBTI, Enneagram)
3. Pathology & Neurosis
4. Ideology & Values
5. Cognitive Abilities

[...Full prompt logic redacted for IP protection...]
"""

# Default weights for matching algorithm (generic demo values)
MATCH_WEIGHTS = {
    "O": 0.30,  # OCEAN
    "H": 0.25,  # HEXACO
    "M": 0.10,  # MBTI
    "IQ": 0.20, # Cognitive dimension
    "D": 0.15,  # Dark Triad / risk factors
}
