# Backward Chaining using Horn Clauses

# Knowledge Base (rules + facts)
rules = {
    "rain": ["cloudy"],
    "wet_grass": ["rain"],
    "slippery_road": ["rain"],
    "traffic": ["slippery_road", "wet_grass"]
}

facts = ["cloudy"]

def backward_chaining(goal):
    print(f"Trying to prove: {goal}")
    
    # If goal is already a known fact
    if goal in facts:
        print(f"{goal} is a known fact.")
        return True

    # If there is a rule that can conclude this goal
    if goal in rules:
        premises = rules[goal]
        print(f"To prove {goal}, need to prove: {premises}")
        
        # Check if all premises are true
        for premise in premises:
            if not backward_chaining(premise):
                print(f"Failed to prove {goal}.")
                return False
        print(f"All premises true, so {goal} is true.")
        return True

    print(f"No rule or fact found for {goal}.")
    return False


# Example query
query = "traffic"
print("\n--- Backward Chaining Process ---")
if backward_chaining(query):
    print(f"\n✅ Goal ({query}) is proven true!")
else:
    print(f"\n❌ Goal ({query}) cannot be proven.")
