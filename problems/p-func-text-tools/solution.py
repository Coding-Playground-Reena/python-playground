# TODO：建立字典 text_tools，用 lambda 實作 lower、remove_spaces、truncate 三個小工具
text_tools = {}

print("Lowercase:", text_tools["lower"]("HELLO PYTHON"))
print("No spaces:", text_tools["remove_spaces"](" Py th on "))
print("Truncated:", text_tools["truncate"]("hellopythonrocks"))
