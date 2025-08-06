from translate import Translator

# unset https_proxy
# pip install translate

translator = Translator(to_lang='zh')
translator_translate = translator.translate('how do think what I feel when you say things like that ?')
print(translator_translate)
