from backend.agent.scheduling_agent import SchedulingAgent
def test_agent_basic():
    agent = SchedulingAgent()
    r,ctx = agent.handle_message('I want to book an appointment',{})
    assert 'type of appointment' in r.lower()
