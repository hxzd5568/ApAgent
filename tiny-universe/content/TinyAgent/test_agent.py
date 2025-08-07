from tinyAgent.Agent import Agent
agent = Agent("Qwen/Qwen2.5-Coder-7B-Instruct")
print(agent.system_prompt)

# response, _ = agent.text_completion(text='写一个打印当前时间的算法，保存并执行', history=[])
response, _ = agent.code_completion(text='写一个打印当前时间的算法，将代码部分保存并执行(生成的代码开始和结尾都用3个连续的星号来做记号)', history=[])

print(response)