from docx import Document

doc = Document(r'c:\Users\myqf8\Desktop\进销存管理系统\AI大模型开发进销存系统需求及实现说明文档.docx')

content = []
for para in doc.paragraphs:
    if para.text.strip():
        content.append(para.text)

with open('需求文档内容.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(content))

print('文档内容已保存到 需求文档内容.txt')