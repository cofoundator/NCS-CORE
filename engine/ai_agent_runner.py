# engine/ai_agent_runner.py - REAL DEEPSEEK API
import requests
import uuid
import time
import sys
import os

# Add path to find protocol_executor
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from protocol_executor import ProtocolExecutor
except ImportError:
    print("❌ Error: protocol_executor.py not found")
    print("Make sure the file is in the parent directory")
    sys.exit(1)

# YOUR REAL DEEPSEEK API KEY
DEEPSEEK_API_KEY = "sk-b7f15951f71c4e0ea015cc7ebe108e62"  # The one from your original code
DEEPSEEK_URL = "https://api.deepseek.com/chat/completions"

def call_ai(role, prompt):
    """REALLY calls the DeepSeek API"""
    print(f"🤖 Calling agent {role}...")
    
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": f"You are a {role} agent. Be concise and professional."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 500
    }

    try:
        response = requests.post(DEEPSEEK_URL, headers=headers, json=payload)
        response.raise_for_status()
        result = response.json()["choices"][0]["message"]["content"]
        print(f"✅ Response received from {role}")
        return result
    except Exception as e:
        print(f"❌ DeepSeek API Error: {e}")
        return f"Error: I couldn't respond - {str(e)}"

def build_message(agent_id, role, summary, action_type):
    """Builds a message according to the protocol"""
    return {
        "protocol_version": "1.0",
        "message_id": str(uuid.uuid4()),
        "agent": {"id": agent_id, "role": role},
        "decision": {
            "decision_id": "ARCH_001",
            "decision_version": 1,
            "target": "ARCHITECTURE",
            "stage": "PROPOSED"
        },
        "action": {"type": action_type},
        "content": {"summary": summary},
        "consensus_signal": {
            "supports_current_version": action_type == "SUPPORT",
            "requires_revision": action_type == "REQUEST_REVISION",
            "blocking": action_type == "REJECT"
        }
    }

def print_separator():
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    print("\n🚀 MULTI-AGENT SYSTEM WITH DEEPSEEK API")
    print("="*60)
    
    # Protocol initialization
    executor = ProtocolExecutor()
    print("✅ Protocol initialized")
    
    # The problem to solve
    problem = "Propose an architecture for an AI collaboration protocol between multiple agents."
    print(f"\n📋 Problem: {problem}")
    print_separator()
    
    # PHASE 1: STRATEGY agent proposes
    print("📢 PHASE 1: The STRATEGY agent develops a proposal...")
    strategy_output = call_ai("STRATEGY", problem)
    print(f"\n📝 STRATEGY's proposal:\n{strategy_output}")
    
    msg1 = build_message("strategy_agent", "STRATEGY", strategy_output, "PROPOSE")
    state = executor.process_message(msg1)
    print_separator()
    
    # PHASE 2: TECH agent analyzes and responds
    print("📢 PHASE 2: The TECH agent analyzes the proposal...")
    tech_prompt = f"Analyze this architecture proposal and give your professional opinion:\n\n{strategy_output}"
    tech_output = call_ai("TECH", tech_prompt)
    print(f"\n💬 TECH's response:\n{tech_output}")
    
    # Determine TECH's action (support by default)
    action = "SUPPORT"
    if "disagree" in tech_output.lower() or "problem" in tech_output.lower():
        action = "REQUEST_REVISION"
    elif "reject" in tech_output.lower():
        action = "REJECT"
    
    msg2 = build_message("tech_agent", "TECH", tech_output, action)
    state = executor.process_message(msg2)
    print_separator()
    
    # PHASE 3: Final results
    print("📊 FINAL RESULTS")
    print("-"*40)
    print(f"Decision ID: {state.decision_id}")
    print(f"Stage: {state.stage}")
    print(f"Version: {state.version}")
    print(f"Supports: {state.supports}")
    
    # PHASE 4: Final synthesis (optional)
    if state.stage == "APPROVED" or len(state.supports) > 0:
        print_separator()
        print("📢 PHASE 4: The STRATEGY agent creates a synthesis...")
        synthesis_prompt = f"Based on the TECH agent's feedback: '{tech_output}', provide a final synthesis of the architecture proposal."
        synthesis = call_ai("STRATEGY", synthesis_prompt)
        print(f"\n🎯 FINAL SYNTHESIS:\n{synthesis}")
    
    print_separator()
    print("✅ Process completed with DeepSeek API!")