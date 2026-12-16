from fastapi import FastAPI
app=FastAPI(title='CodeAssist')
@app.get('/api/health')
def h(): return {'status':'ok','node':'CodeAssist'}
