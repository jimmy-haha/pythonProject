import re

"""
  总结：
   * 当你需要根据条件转换每一个元素时，使用 ... if ... else ... for ...。
   * 当你需要从列表中筛选出符合条件的元素时，使用 ... for ... if ...。
"""

# 我的实现, 处理不了 hello. => .olleh 的情况
# 我的实现, 处理不了 hello. => .olleh 的情况
# 我的实现, 处理不了 hello. => .olleh 的情况

with open("example.txt") as file:
    # words = file.read().split()
    # reversed_words = []
    # 下面只是一个generator, 除非调用它, 否则就是一个空的
    
    # reversed_words = (reversed_words.append(word[::-1]) for word in words)
    
    # 我的实现, 处理不了 hello. => .olleh 的情况
    # for word in words:
    #     reversed_words.append(word[::-1])
    
    words = file.read()
    tokens = re.findall(r'''\w+|\W+''', words)
    lst = [token[::-1] if token.isalnum() else token for token in tokens]

with open("example_reversed.txt", "w") as file:
    file.write("".join(lst))


# 最好的实现
# 最好的实现
# 最好的实现


def reverse_words_in_file(input_file, output_file):
    """
    Reads a file, reverses the letters in each word while keeping
    punctuation and spacing in place, and writes to a new file.
    """
    try:
        with open(input_file, 'r', encoding='utf-8') as f_in:
            content = f_in.read()
            
            """
             1. 使用 re.findall(r'\w+|\W+') 来分割字符串。
               * \w+ 匹配一个或多个单词字符（字母、数字、下划线）。这会匹配到 "goals"。
               * \W+ 匹配一个或多个非单词字符（标点符号、空格等）。这会匹配到 "."。
               * | 表示 "或"。
               * 所以，这个表达式会找到所有“单词块”和“非单词块”，并将它们作为一个列表返回。例如，"Hello world." 会变成 ['Hello', ' ',
                 'world', '.']。
            """
        
        # Find all words and non-words (punctuation/spaces)
        tokens = re.findall(r'''\w+|\W+''', content)
        print(type(tokens))
        
        # Reverse only the parts that are actual words (alphanumeric)
        reversed_tokens = [word[::-1] if word.isalnum() else word for word in tokens]
        
        # Join everything back together
        reversed_content = "".join(reversed_tokens)
        
        with open(output_file, 'w', encoding='utf-8') as f_out:
            f_out.write(reversed_content)
        
        print(f"Successfully reversed content from '{input_file}' to '{output_file}'.")
    
    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# --- Main execution ---
# if __name__ == "__main__":
#     string = """
#         Learning a little each day adds up. Research shows that students who make learning a habit are more likely to reach their goals. Set time aside to learn and get reminders using your learning scheduler.
#     """
#
#     # Let's create a more complex example file to test
#     with open("example.txt", "w", encoding="utf-8") as f:
#         f.write(string.strip())
#
#     # Run the function
#     reverse_words_in_file("example.txt", "example_reversed.txt")
#
#     # You can check the content of 'example_reversed.txt'
#     # It should be: "olleH !dlrow sihT si a ...tset rof .slaog"
