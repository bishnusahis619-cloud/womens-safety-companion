from project.agents.planner import Planner
from project.agents.worker import Worker
from project.agents.evaluator import Evaluator
from project.memory.session_memory import SessionMemory
from project.core.context_engineering import ContextBuilder
from project.core.observability import Logger
from project.core.a2a_protocol import Role, Message

class MainAgent:
    def __init__(self, session_id="default"):
        self.session_id=session_id
        self.planner=Planner()
        self.worker=Worker()
        self.evaluator=Evaluator()
        self.memory=SessionMemory()
        self.logger=Logger()
        self.context=ContextBuilder()

    def handle_message(self, user_input: str):
        state=self.memory.get_state(self.session_id)
        self.memory.update_history(self.session_id,"user",user_input)
        plan=self.planner.plan(user_input,state)
        work=self.worker.work(plan,state)
        final=self.evaluator.evaluate(work)
        return {"response":final["final_text"]}

def run_agent(user_input: str):
    agent=MainAgent()
    return agent.handle_message(user_input)["response"]
