import asyncio
from typing import Any

from llama_index.llms.ollama import Ollama
from textwrap import dedent
from llama_index.core.agent.workflow import FunctionAgent
from file_parser import ExcelReader

llm = Ollama(
    model="qwen3:latest",
    request_timeout=120.0,
    # Manually set the context window to limit memory usage
    context_window=16000,
)

# get Initiatives and epics from JIRA
def fetch_initiatives_and_epics(file_name: str, sheet_name: str) -> Any:
    """Useful for get Initiatives and epics from the file."""
    reader = ExcelReader(f'../data/{file_name}', f'{sheet_name}')
    result = reader.get_initiatives_and_epics()
    return result

# Create an agent workflow with our calculator tool
extract_initiatives_and_epics_agent = FunctionAgent(
    tools=[fetch_initiatives_and_epics],
    llm=llm,
    system_prompt="You are a helpful assistant that can fetch initiatives and epics from given file. "
                  "call actual tool provided to get the actual data.",
)

create_user_stories_and_test_cases_agent = FunctionAgent(
    name="create_user_stories_and_test_cases_agent",
    description="generates user stories and test cases for given initiative and epic",
    llm=llm,
    system_prompt=dedent(f"""\
    You are a helpful assistant that can create user stories and test cases for given epics. 
    
    <UserStorySummary> 
    A user story is an informal, general explanation of a software feature written from the perspective of the end user. 
    Its purpose is to articulate how a software feature will provide value to the customer.
    It's tempting to think that user stories are, simply put, software system requirements. But they're not.
    </UserStorySummary>
    
    <UseStoryBenefits> 
    Stories keep the focus on the user. A to-do list keeps the team focused on tasks that need to be 
    checked off, but a collection of stories keeps the team focused on solving problems for real users.
    </UseStoryBenefits>
    
    <GuidelinesOfUserStory>
    1. Definition of “done” — The story is generally “done” when the user can complete the outlined task, but make sure to define what that is.
    2. Outline subtasks or tasks — Decide which specific steps need to be completed and who is responsible for each of them.
    3. User personas — For whom? If there are multiple end users, consider making multiple stories.
    4. Ordered Steps — Write a story for each step in a larger process.
    </GuidelinesOfUserStory>
    
    <UserStoryTemplates>
    "As a [persona]": Who are we building this for? We’re not just after a job title, we’re after the persona of the person. 
    Max. Our team should have a shared understanding of who Max is. We’ve hopefully interviewed plenty of Max’s. 
    We understand how that person works, how they think and what they feel. We have empathy for Max.
    “Wants to”: Here we’re describing their intent — not the features they use. What is it they’re actually trying to achieve? 
    This statement should be implementation free — if you’re describing any part of the UI and not what the user goal is you're missing the point.
    “So that”: how does their immediate desire to do something this fit into their bigger picture? 
    What’s the overall benefit they’re trying to achieve? What is the big problem that needs solving?
    
    For example, user stories might look like:
    
    1. As Max, I want to invite my friends, so we can enjoy this service together.
    2. As Sascha, I want to organize my work, so I can feel more in control. 
    3. As a manager, I want to be able to understand my colleagues progress, 
    so I can better report our success and failures. 
    </UserStoryTemplates>
    """),
)

async def main():
    # Run the agent
    print("Executing extract_initiatives_and_epics_agent")
    initiatives_and_epics_response = await extract_initiatives_and_epics_agent.run("get me all initiatives and epics from file: 'Book1.xlsx' and sheet: 'Enterprise Coding Agent Platfor' ", )
    print(str(initiatives_and_epics_response))
    print("Executing create_user_stories_and_test_cases_agent")
    user_query = dedent(f"""\
    For every epic you need to generate detailed user story and respective detailed test cases.
    \n--------------------------------------------------------------------------------------- 
    {str(initiatives_and_epics_response)}.
    \n---------------------------------------------------------------------------------------
    - Never ask any confirmations and wait for user response. 
    - Always follow the guidelines and templates while creating user stories.
    """)
    user_stories_response = await create_user_stories_and_test_cases_agent.run(user_query)
    print(str(user_stories_response))



# Run the agent
if __name__ == "__main__":
    asyncio.run(main())