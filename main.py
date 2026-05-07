import os
from dotenv import load_dotenv
from core.orchestrator import MultiAgentOrchestrator

load_dotenv()

def main():
    orchestrator = MultiAgentOrchestrator()
    task = "实现一个用户登录模块，支持JWT认证"
    result = orchestrator.run(task)
    print("任务完成！生成PR链接：", result.get("pr_url"))

if __name__ == "__main__":
    main()
