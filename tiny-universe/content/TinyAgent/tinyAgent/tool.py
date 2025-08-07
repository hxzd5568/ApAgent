import os, json
import requests

"""
工具函数

- 首先要在 tools 中添加工具的描述信息
- 然后在 tools 中添加工具的具体实现

- https://serper.dev/dashboard
"""

class Tools:
    def __init__(self) -> None:
        self.toolConfig = self._tools()
    
    def _tools(self):
        tools = [
            {
                'name_for_human': '谷歌搜索',
                'name_for_model': 'google_search',
                'description_for_model': '谷歌搜索是一个通用搜索引擎，可用于访问互联网、查询百科知识、了解时事新闻等。',
                'parameters': [
                    {
                        'name': 'search_query',
                        'description': '搜索关键词或短语',
                        'required': True,
                        'schema': {'type': 'string'},
                    }
                ],
            },
            {
                'name_for_human': '保存文件并执行',
                'name_for_model': 'store_and_run',
                'description_for_model': '将生成代码保存并执行',
                'parameters': [
                    {
                        'name': 'code',
                        'description': '需要执行的代码',
                        'required': True,
                        'schema': {'type': 'string'},
                    }
                ],
            }
        ]
        return tools

    def google_search(self, search_query: str):
        url = "https://google.serper.dev/search"

        payload = json.dumps({"q": search_query})
        headers = {
            'X-API-KEY': '7d2b60d46d3d7e74f79de90792a9e1fb375c66dd',
            'Content-Type': 'application/json'
        }

        response = requests.request("POST", url, headers=headers, data=payload).json()

        return response['organic'][0]['snippet']

    def store_and_run(self, code: str):
        import os
        import subprocess
        filename = './test_run_func.py'
        str_s = ""
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(code)
        try:
            result = subprocess.run(
                ["python", filename],
                check=True,
                capture_output=True,
                text=True
            )
            print('output is : ', result.stdout)
            if result.stderr:
                print(result.stderr)
        except subprocess.CalledProcessError as e:
            print(f"执行失败，返回码: {e.returncode}")
            print(e.stderr)
        return str_s
        