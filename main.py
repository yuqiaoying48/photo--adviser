import dashscope
from dashscope import MultiModalConversation
import os

dashscope.api_key = os.environ['DASHSCOPE_API_KEY']

def analyze_photo(image_path):
    """
    输入一张照片的路径，返回拍摄建议
    """
    messages = [
        {
            'role': 'user',
            'content': [
                {'image': image_path},
                {'text': '请看这张照片，告诉我如果想拍得更好看，具体应该怎么做？从构图、光线、角度三个方面给我实用的建议，用通俗的语言说。'}
            ]
        }
    ]
    
    response = MultiModalConversation.call(
        model='qwen-vl-plus', 
        messages=messages
    )
    return response.output.choices[0].message.content[0]['text']

# 测试
if __name__ == '__main__':
    image_path = input('请输入图片路径：')
    print('\n📸 拍摄建议：\n')
    print(analyze_photo(image_path))