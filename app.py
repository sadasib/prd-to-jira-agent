import os
import time

def read_file(filepath):
    """Reads the content of a file."""
    with open(filepath, 'r') as file:
        return file.read()

def generate_mock_tickets():
    """Simulates an LLM response for users without an API key."""
    print("⏳ Simulating AI generation...")
    time.sleep(2) # Give it that authentic "thinking" delay
    return """
# Epic: System-Wide Dark Mode
**Description:** As a user, I want to use the app in dark mode so that it reduces eye strain in low-light environments.

## Story 1: Dark Mode Toggle in Settings
**Description:** As a user, I want a toggle in the settings menu to manually switch between light and dark themes.
**Acceptance Criteria:**
- **Given** the user is on the Settings page, **When** they look at the Display section, **Then** they see a "Dark Mode" toggle switch.
- **Given** the user flips the toggle to "On", **When** the action registers, **Then** the app UI immediately shifts to the dark color palette without restarting.

## Story 2: Persist Theme Preference
**Description:** As a user, I want the app to remember my theme choice the next time I open it.
**Acceptance Criteria:**
- **Given** the user has set the app to Dark Mode, **When** they close and reopen the app, **Then** the app loads directly into Dark Mode.
"""

def generate_jira_tickets(prd_text, api_key):
    """Uses LLM to translate PRD text into Jira tickets."""
    # We put the import here so the script doesn't crash if they don't have the openai library installed in demo mode!
    from openai import OpenAI 
    
    client = OpenAI(api_key=api_key)
    prompt = f"""
    You are an expert Agile Product Manager and Scrum Master.
    Break this PRD down into a structured backlog of Epics and User Stories.
    For each User Story, include: 1. Title, 2. Description, 3. Acceptance Criteria (BDD format).
    PRD Content: {prd_text}
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You format text into Markdown Jira tickets."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print("🤖 Welcome to the PRD-to-Jira Agent!")
    
    # Notice the new prompt here!
    api_key = input("🔑 Enter OpenAI API Key (or press Enter to run Demo Mode): ")
    
    print("\n📄 Reading sample_prd.md...")
    prd_content = read_file("sample_prd.md")
    
    try:
        if not api_key:
            print("💡 No API key provided. Running in Demo Mode...")
            tickets = generate_mock_tickets()
        else:
            print("⚙️ Generating Epics and Stories via OpenAI...")
            tickets = generate_jira_tickets(prd_content, api_key)
            
        output_filename = "jira_backlog_output.md"
        with open(output_filename, "w") as f:
            f.write(tickets)
            
        print(f"\n✅ Success! The agent has written your tickets to '{output_filename}'")
    except Exception as e:
         print(f"\n❌ An error occurred: {e}")
