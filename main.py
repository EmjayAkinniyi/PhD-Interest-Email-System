from workflow import create_workflow

def main():
    print("=" * 60)
    print("🎓 PhD INTEREST EMAIL SYSTEM")
    print("=" * 60)
    print("\nThis system will:")
    print("1. 🔍 Research Dr. Michael Zhang's work")
    print("2. ✍️  Write a personalized PhD interest email")
    print("3. 👤 Ask for YOUR approval (Human-in-the-Loop)")
    print("4. 📧 Send the email if you approve")
    print("\n" + "=" * 60)
    
    input("\nPress ENTER to start...")
    
    app = create_workflow()
    
    initial_state = {
        "research_data": {},
        "email_content": {},
        "approval": "",
        "send_result": {},
        "messages": []
    }
    
    config = {"configurable": {"thread_id": "phd_email_workflow"}}
    
    print("\n🚀 Starting workflow...\n")
    
    try:
        for output in app.stream(initial_state, config):
            for node_name, node_output in output.items():
                print(f"✓ Completed: {node_name}")
        
        print("\n" + "=" * 60)
        print("🎉 WORKFLOW COMPLETED!")
        print("=" * 60)
        
        final_state = app.get_state(config)
        
        if final_state.values.get("approval") in ["yes", "y"]:
            if final_state.values.get("send_result", {}).get("status") == "success":
                print("\n✅ Email sent successfully to Michael.Zhang@smu.ca")
            else:
                print("\n❌ Email sending failed")
        else:
            print("\n❌ Email sending cancelled by user")
    
    except Exception as e:
        print(f"\n💥 Error occurred: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
