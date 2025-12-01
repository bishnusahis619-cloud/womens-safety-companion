from project.main_agent import run_agent

def respond(x):
    return run_agent(x)

if __name__=='__main__':
    print(respond("Hello"))
