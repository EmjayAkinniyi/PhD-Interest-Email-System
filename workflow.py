from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from typing import TypedDict, Annotated
import operator
from agents import research_michael_zhang, write_phd_email, send_email

class State(TypedDict):
    research_data: dict
    email_content: dict
    approval: str
    send_result: dict
    messages: Annotated[list, operator.add]

def research_node(state: State) -> State:
    """Node that performs research on Dr. Michael Zhang"""
    print("\n🔬 [NODE: Research] Starting...")
    research_data = research_michael_zhang()
    state["research_data"] = research_data
    state["messages"].append("Research completed successfully!")
    return state

def write_email_node(state: State) -> State:
    """Node that writes the PhD interest email"""
    print("\n✍️ [NODE: Email Writer] Starting...")
    email_content = write_phd_email(state["research_data"])
    state["email_content"] = email_content
    state["messages"].append("Email drafted successfully!")
    return state

def human_approval_node(state: State) -> State:
    """Human-in-the-Loop: Show email and ask for approval"""
    print("\n" + "="*60)
    print("📧 EMAIL PREVIEW")
    print("="*60)
    print(f"\nSubject: {state['email_content']['subject']}")
    print(f"\nBody:\n{state['email_content']['body']}")
    print("\n" + "="*60)
    
    while True:
        approval = input("\n✅ Do you approve sending this email? (yes/no): ").strip().lower()
        if approval in ['yes', 'y', 'no', 'n']:
            break
        print("Please enter 'yes' or 'no'")
    
    state["approval"] = approval
    state["messages"].append(f"User approval: {approval}")
    return state

def send_email_node(state: State) -> State:
    """Node that sends the email via Gmail"""
    print("\n📨 [NODE: Email Sender] Starting...")
    
    recipient = "Michael.Zhang@smu.ca"
    
    result = send_email(state["email_content"], recipient)
    state["send_result"] = result
    state["messages"].append(f"Email send result: {result['status']}")
    return state

def should_send_email(state: State) -> str:
    """Conditional edge: Check if user approved"""
    if state.get("approval") == "yes" or state.get("approval") == "y":
        return "send"
    else:
        return "end"

def create_workflow():
    """Create the LangGraph workflow with all nodes and edges"""
    
    workflow = StateGraph(State)
    
    workflow.add_node("research", research_node)
    workflow.add_node("write_email", write_email_node)
    workflow.add_node("human_approval", human_approval_node)
    workflow.add_node("send_email", send_email_node)
    
    workflow.set_entry_point("research")
    
    workflow.add_edge("research", "write_email")
    workflow.add_edge("write_email", "human_approval")
    
    workflow.add_conditional_edges(
        "human_approval",
        should_send_email,
        {
            "send": "send_email",
            "end": END
        }
    )
    
    workflow.add_edge("send_email", END)
    
    memory = MemorySaver()
    app = workflow.compile(checkpointer=memory)
    
    return app