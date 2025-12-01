class Logger:
    def __init__(self):
        self.logs=[]
    def log(self, t, **kw):
        self.logs.append({"type":t, **kw})
        print("[LOG]", t)
